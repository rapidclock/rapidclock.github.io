#!/usr/bin/env python3
"""A small web shop for lamps that can be broken in thirteen ways.

    python3 lampshop.py surprise      something is wrong. Look around, and find out what it is
    python3 lampshop.py slow-bank     an hour with this fault, and all the screens
    python3 lampshop.py normal        an hour in which nothing goes wrong
    python3 lampshop.py               this text, and the list of faults

It belongs to https://rapidclock.github.io/distributed-systems/putting-it-together/when-it-breaks/
Nothing is really slow here, and nothing is sent anywhere. The customers, the web servers,
the database, the bank and all the others are small programs in this file, and one invented
clock moves them. So an hour in the shop takes some seconds. It needs only Python.

    customers -> balancer -> web servers A, B, C, D -> cache
                                                    -> database -> its copy
                                                    -> bank (another company)
                                                    -> queue -> 4 workers -> mails and bills
"""
import heapq
import itertools
import random
import sys
from collections import Counter, defaultdict, deque

OPENS = 13 * 3600 + 20 * 60  # the clock on the wall at the start: 13:20
HOUR = 3600
WARM_UP = 300  # before that, five minutes that nobody looks at
STEP = 300  # one line of a table is five minutes
LAMPS = 12000
PAGES = {"home": 0.25, "lamp": 0.40, "search": 0.15, "my orders": 0.12, "buy": 0.08}

FAULTS = {
    "slow-search": "The new version asks the database far too often",
    "slow-bank": "The bank is slow, and all our web workers wait for it",
    "retry-storm": "Everybody asks again and again, so the database never gets free",
    "cold-cache": "The cache is empty, and the database can't carry the shop alone",
    "hot-row": "Everybody waits for the same row in the database",
    "poison-job": "One job stops every worker that takes it",
    "copy-lag": "The copy of the database is far behind",
    "sick-server": "One of the four web servers is sick",
    "slow-disk": "One web server waits for its own disk, and tells the balancer that it is fine",
    "wrong-clock": "The clock of one server is wrong",
    "leak": "Connections to the database are borrowed and not given back",
    "visitors": "There really are far more visitors than usual",
    "paid-twice": "Two machines both believed that the same job was theirs",
}


def at(clock):
    """'14:05' or '14:05:30' as seconds since the start."""
    h, m, s = (clock + ":00").split(":")[:3]
    return int(h) * 3600 + int(m) * 60 + int(s) - OPENS


def clock(t, seconds=True):
    t = int(OPENS + t)
    return f"{t // 3600:02}:{t // 60 % 60:02}" + (f":{t % 60:02}" if seconds else "")


# ---------------------------------------------------------------- the invented clock


class Time:
    """Small programs that wait for each other. Each `yield` says what it waits for."""

    def __init__(self, seed):
        self.now, self.dice = -WARM_UP, random.Random(seed)
        self.events, self.number = [], itertools.count()

    def later(self, seconds, what, *with_):
        heapq.heappush(self.events, (self.now + seconds, next(self.number), what, with_))

    def when(self, clock_, what, *with_):
        self.later(at(clock_) - self.now, what, *with_)

    def start(self, program):
        self.later(0, self.go_on, program, None)

    def go_on(self, program, value):
        try:
            wait = program.send(value)
        except StopIteration:
            return
        wait(lambda answer=None: self.go_on(program, answer))

    def sleep(self, seconds):
        return lambda go_on: self.later(seconds, go_on)

    def run(self, until):
        while self.events and self.events[0][0] <= until:
            self.now, _, what, with_ = heapq.heappop(self.events)
            what(*with_)


class Desk:
    """So many places, and a line in front of them. Who has no more patience goes away."""

    def __init__(self, time, places):
        self.time, self.places, self.busy, self.line = time, places, 0, deque()
        self.used, self.since = 0.0, time.now

    def enter(self, patience=None):
        def wait(go_on):
            if self.busy < self.places:
                self.count(+1)
                go_on(True)
                return
            ticket = [go_on]
            self.line.append(ticket)
            if patience:
                self.time.later(patience, self.go_away, ticket)
        return wait

    def go_away(self, ticket):
        if ticket[0]:
            self.line.remove(ticket)
            go_on, ticket[0] = ticket[0], None
            go_on(False)

    def leave(self):
        if self.line:
            ticket = self.line.popleft()
            go_on, ticket[0] = ticket[0], None
            self.time.later(0, go_on, True)
        else:
            self.count(-1)

    def count(self, change=0):
        self.used += self.busy * (self.time.now - self.since)
        self.since = self.time.now
        self.busy += change


class Answer:
    """Somebody else will give it. Who waits for it may stop waiting."""

    def __init__(self, time):
        self.time, self.go_on = time, None

    def give(self, value=True):
        if self.go_on:
            go_on, self.go_on = self.go_on, None
            self.time.later(0, go_on, value)

    def within(self, seconds):
        def wait(go_on):
            self.go_on = go_on
            self.time.later(seconds, self.give, None)
        return wait


# ---------------------------------------------------------------- the parts of the shop


class Database:
    def __init__(self, time, name):
        self.time, self.name, self.processors, self.rows = time, name, Desk(time, 4), {}
        self.open, self.number = {}, itertools.count()  # what each connection does
        self.asked, self.spent = Counter(), Counter()
        self.stands_still = 0, 0

    def connect(self, does, text):
        me = next(self.number)
        self.open[me] = [self.time.now, does, text]
        return me

    def work(self, text, seconds, answer, me=None):
        """It works on a question to the end, even if nobody waits for the answer any more."""
        t, mine = self.time, me is None
        if mine:
            me = self.connect("waits for a processor", text)
        yield self.processors.enter()
        begin, end = self.stands_still
        if begin <= t.now < end:
            yield t.sleep(end - t.now)
        if mine:
            self.open[me][1] = "works"
        seconds *= t.dice.uniform(0.7, 1.3)
        yield t.sleep(seconds)
        self.processors.leave()
        if mine:
            del self.open[me]
        part = int(t.now // STEP)
        self.asked[part, text] += 1
        self.spent[part, text] += seconds
        answer.give()

    def row(self, name):
        return self.rows.setdefault(name, Desk(self.time, 1))


class Server:
    def __init__(self, time, name, databases):
        self.name, self.workers = name, Desk(time, 12)
        self.pools = {db: Desk(time, 20) for db in databases}
        self.started, self.clock_off, self.sick = "Monday 06:10", 0.03, False
        self.disk_full, self.slow_disk = 41, False  # the disk: so many percent are used
        self.computed, self.writes = Counter(), []  # seconds of real work, and slow writes


class Request:
    def __init__(self, page, lamp, server, now):
        self.page, self.lamp, self.server, self.start = page, lamp, server, now
        self.end, self.ok, self.left = None, False, None
        self.does, self.steps = "waits for a free worker", []


class Shop:
    def __init__(self, fault="normal", seed=7):
        self.fault, self.time = fault, Time(seed)
        self.dice, t = self.time.dice, self.time
        self.crowd = random.Random(seed)  # dice of their own, so that each fault gets the same crowd
        self.db, self.copy = Database(t, "database"), Database(t, "copy")
        self.servers = [Server(t, name, (self.db, self.copy)) for name in "ABCD"]
        self.cache = {f"lamp {n}": self.dice.uniform(0, 3 * HOUR) for n in range(LAMPS)}
        self.hits, self.misses, self.came = Counter(), Counter(), Counter()
        self.inside, self.done, self.log = {}, [], []
        self.bank_calls, self.bank_open = [], 0
        self.jobs, self.worker, self.jobs_done = deque(), {}, Counter()
        self.order, self.paid, self.payouts = 48000, Counter(), []
        self.busy, self.gauge = defaultdict(list), {}
        self.usual = 24.0  # visitors in a second
        self.changes = [("10:15", "web servers: version 2.81, new pictures on the home page")]
        self.prepare()

    def prepare(self):
        """What is different from an ordinary day. Some of it has nothing to do with the fault."""
        f, t, new = self.fault, self.time, "web servers: version 2.82, "
        change = lambda *what: self.changes.append(what)
        if f == "slow-search":
            change("13:47", new + "the search shows the stars of each lamp")
            change("14:02", "queue: a third kind of job for the newsletter, not used yet")
        elif f == "slow-bank":
            change("13:52", new + "another font")
        elif f == "retry-storm":
            self.usual = 38.0
            change("13:56", "database: more memory, needed a restart of 45 seconds")
            self.db.stands_still = at("13:56"), at("13:56:45")
        elif f == "cold-cache":
            self.usual = 36.0
            change("14:10", "cache: security update, needed a restart of 2 seconds")
            t.when("14:10", self.cache.clear)
        elif f == "hot-row":
            change("13:30", new + "another color for the buttons")
            t.when("14:02", t.start, self.television())
        elif f == "poison-job":
            change("13:35", new + "customers may leave out their country")
            t.when("13:41:12", self.jobs.append, (at("13:41:12"), "bill", 47991))
        elif f == "copy-lag":
            change("13:32", "database: 5 million old reviews loaded, done at 13:34")
            t.when("13:33", self.copy.processors.count, +1)  # it repeats them, one after the other
        elif f == "sick-server":
            change("13:15", new + "writes more into the log")
            t.when("13:52", setattr, self.servers[2], "sick", True)
            for s, full in zip(self.servers, (93, 96, 100, 91)):
                s.disk_full = full
        elif f == "slow-disk":
            change("13:44", new + "a new picture on the page about us")
            t.when("13:52", setattr, self.servers[1], "slow_disk", True)
        elif f == "wrong-clock":
            change("13:41", "server B: new power supply, was off for ten minutes before")
            t.when("13:41", setattr, self.servers[1], "clock_off", 372.4)
            t.when("13:41", setattr, self.servers[1], "started", "today 13:41")
        elif f == "leak":
            change("13:28", new + "a nicer message if a card is refused")
            for clock_ in ("13:48", "14:04"):
                change(clock_, "web servers: all four started again, by Ben. \"Helps every time\"")
                t.when(clock_, self.start_again)
        elif f == "visitors":
            change("13:50", new + "another text on the page about us")
        elif f == "paid-twice":
            change("13:05", "payout machines: a new version of the library for dates")
        t.when("14:00", t.start, self.payout(1, 88))

    def since(self, clock_):
        return self.time.now >= at(clock_)

    def say(self, who, text, details=""):
        self.log.append((self.time.now, who, text, details))

    # ------------------------------------------------------------ customers

    def customers(self):
        while True:
            times = 3.5 if self.fault == "visitors" and self.since("14:01") else 1
            yield self.time.sleep(self.crowd.expovariate(self.usual * times))
            page, = self.crowd.choices(list(PAGES), PAGES.values())
            self.time.start(self.visit(page, int(LAMPS * self.crowd.random() ** 2)))

    def television(self):
        """Somebody shows lamp 7 on television."""
        while True:
            yield self.time.sleep(self.dice.expovariate(9))
            self.time.start(self.visit("buy" if self.dice.random() < 0.55 else "lamp", 7))

    def visit(self, page, lamp):
        t = self.time
        self.came[int(t.now // STEP)] += 1
        # The balancer gives the visitor to the server that has the fewest requests now.
        load = {s: s.workers.busy + len(s.workers.line) for s in self.servers}
        s = self.dice.choice([s for s in self.servers if load[s] == min(load.values())])
        r = Request(page, lamp, s, t.now)
        self.inside[r] = True
        t.later(30, self.hang_up, r)
        ok = yield from self.wait(r, "waits for a free worker", s.workers.enter(30))
        if ok:
            if s.sick:
                ok = False
                yield from self.wait(r, "writes a line into the log", t.sleep(0.003))
                self.say(f"server {s.name}", "can't write to shop.log: no space left", page)
            else:
                if s.slow_disk:  # the disk is dying. Every write waits, and nothing fails
                    slow = t.sleep(self.dice.uniform(0.4, 2.6))
                    yield from self.wait(r, "writes a line into the log", slow)
                    s.writes.append((t.now, r.steps[-1][2]))
                ok = yield from getattr(self, "page_" + page.replace(" ", "_"))(r, s)
            s.workers.leave()
        del self.inside[r]
        r.left = t.now
        if r.end is None:
            r.end, r.ok = t.now, bool(ok)
            self.done.append(r)

    def hang_up(self, r):
        """After 30 seconds the balancer sends an error page, whatever our server does."""
        if r.end is None:
            r.end, r.ok = self.time.now, False
            self.done.append(r)
            self.say("balancer", "no page within 30 s", f"{r.page}, server {r.server.name}")

    def wait(self, r, does, for_):
        """Wait for something, and write down for how long."""
        begin, before, r.does = self.time.now, r.does, does
        result = yield for_
        if self.time.now > begin:
            r.steps.append([begin - r.start, does, self.time.now - begin, ""])
        r.does = before
        return result

    # ------------------------------------------------------------ the five pages

    def page_home(self, r, s):
        ok = yield from self.cached(r, s, "home", 60, "what sells best", 0.4)
        yield from self.draw(r)
        return ok

    def page_lamp(self, r, s):
        ok = yield from self.cached(r, s, f"lamp {r.lamp}", 3 * HOUR, "one lamp", 0.25)
        yield from self.draw(r)
        return ok

    def page_search(self, r, s):
        ok = yield from self.ask(r, s, self.db, "search", 0.3)
        if self.fault == "slow-search" and self.since("13:47"):
            for _ in range(20):  # one question for each lamp that was found
                ok = ok and (yield from self.ask(r, s, self.db, "stars of one lamp", 0.06))
        yield from self.draw(r)
        return ok

    def page_my_orders(self, r, s):
        if not self.logged_in(r, s):
            return False
        ok = yield from self.ask(r, s, self.copy, "my orders", 0.04)
        yield from self.draw(r)
        return ok

    def page_buy(self, r, s):
        db, stock = self.db, f"stock of lamp {r.lamp}"
        if not self.logged_in(r, s) or not (yield from self.borrow(r, s, db)):
            return False
        me = db.connect("waits for the row: " + stock, "buy")
        yield from self.wait(r, "waits for the row: " + stock, db.row(stock).enter())
        db.open[me][1] = "transaction is open, waits for our server"
        yield from self.part(r, me, "one lamp less in stock")
        yes = yield from self.pay(r)
        if yes:
            yield from self.part(r, me, "write the order")
            self.order += 1
            self.jobs.extend((self.time.now, kind, self.order) for kind in ("mail", "bill"))
        db.row(stock).leave()
        if yes or self.fault != "leak" or not self.since("13:28"):
            del db.open[me]
            s.pools[db].leave()
        else:
            db.open[me] = [self.time.now, f"nothing. Lent to server {s.name}", "buy"]
        return True

    # ------------------------------------------------------------ what the pages need

    def draw(self, r):
        time_ = self.dice.uniform(0.008, 0.016)
        yield from self.wait(r, "puts the page together", self.time.sleep(time_))
        r.server.computed[int(self.time.now // STEP)] += time_  # the only step that needs the processor

    def borrow(self, r, s, db):
        ok = yield from self.wait(r, "waits for a free connection", s.pools[db].enter(10))
        if not ok:
            self.say(f"server {s.name}", f"no free connection to the {db.name} within 10 s", r.page)
        return ok

    def ask(self, r, s, db, text, seconds):
        """One question. After three seconds without an answer, our server asks again."""
        if not (yield from self.borrow(r, s, db)):
            return False
        for attempt in ("", ", 2nd try", ", 3rd try"):
            answer = Answer(self.time)
            self.time.start(db.work(text, seconds, answer))
            ok = yield from self.wait(r, f"{db.name}: {text}{attempt}", answer.within(3))
            if ok:
                break
            r.steps[-1][3] = "no answer"
        s.pools[db].leave()
        if not ok:
            self.say(f"server {s.name}", f"no answer from the {db.name}, asked 3 times", r.page)
        return ok

    def part(self, r, me, text):
        """One step inside of a transaction."""
        answer = Answer(self.time)
        self.time.start(self.db.work(text, 0.01, answer, me))
        yield from self.wait(r, f"database: {text}", answer.within(600))

    def cached(self, r, s, key, keep, text, seconds):
        part = int(self.time.now // STEP)
        yield from self.wait(r, f"cache: {key}", self.time.sleep(0.001))
        found = self.cache.get(key, -1) > self.time.now
        r.steps[-1][3] = "found" if found else "not there"
        (self.hits if found else self.misses)[part] += 1
        if not found:
            found = yield from self.ask(r, s, self.db, text, seconds)
            if found:
                self.cache[key] = self.time.now + keep
        return found

    def pay(self, r):
        seconds, begin = 0.2 + self.dice.expovariate(8), self.time.now
        if self.fault == "slow-bank" and self.since("14:01"):
            seconds = self.dice.uniform(24, 44)
        self.bank_open += 1
        yield from self.wait(r, "bank: please charge this card", self.time.sleep(seconds))
        self.bank_open -= 1
        self.bank_calls.append((self.time.now, self.time.now - begin))
        yes = self.dice.random() > 0.06
        r.steps[-1][3] = "yes" if yes else "refused"
        return yes

    def logged_in(self, r, s):
        """Every page gives the customer a new pass. It is good for 300 seconds."""
        wrote = self.dice.choice(self.servers)
        written = self.time.now - self.dice.uniform(5, 120) + wrote.clock_off
        age = self.time.now + s.clock_off - written
        if age > 300:
            self.say(f"server {s.name}", "pass is older than 300 s", f"{r.page}, {age:.0f} s")
            r.steps.append([self.time.now - r.start, "looks at the pass", 0, "too old"])
        return age <= 300

    # ------------------------------------------------------------ queue, workers, payout

    def work_on_jobs(self, n):
        t, starts = self.time, 1
        while True:
            if not self.jobs:
                self.worker[n] = t.now, "has nothing to do", starts
                yield t.sleep(0.25)
                continue
            job = _, kind, order = self.jobs.popleft()
            self.worker[n] = t.now, f"{kind} for order {order}", starts
            if order == 47991:
                yield t.sleep(4)
                self.say(f"worker {n}", "stops: KeyError 'country'", f"{kind} for order {order}")
                self.jobs.appendleft(job)  # nobody has said "done", so the next one gets it
                starts += 1
                self.worker[n] = t.now, "is starting", starts
                yield t.sleep(40)
                continue
            yield t.sleep(self.dice.uniform(0.15, 0.35))
            self.jobs_done[int(t.now // STEP)] += 1

    def payout(self, machine, number):
        """Every day at 14:00, 300 partners get their money. The job is lent for 30 seconds."""
        t, name, begin = self.time, f"machine {machine}", self.time.now
        todo = [p for p in range(1, 301) if not self.paid[p]]
        self.say(name, "has the payout", f"number {number}, {len(todo)} partners to pay")
        lease = [t.now, name, number, "still has it"]
        self.payouts.append(lease)
        for partner in todo:
            if partner == 113 and machine == 1 and self.fault == "paid-twice":
                t.later(29, t.start, self.payout(2, 89))
                yield t.sleep(47)
                self.say(name, "stood still for 47 s, clean-up of the memory")
            yield t.sleep(0.09)
            self.paid[partner] += 1
            if partner % 100 == 0:
                self.say(name, "goes on", f"partner {partner} is paid")
        self.say(name, "is done with the payout", f"{len(todo)} partners paid")
        lease[3] = f"done after {t.now - begin:.0f} s"

    def start_again(self):
        """Ben starts the web servers again. So they get new connections."""
        for s in self.servers:
            s.started = "today " + clock(self.time.now, False)
        for me, (_, does, _) in list(self.db.open.items()):
            if does.startswith("nothing"):
                del self.db.open[me]
                next(s for s in self.servers if does.endswith(s.name)).pools[self.db].leave()

    # ------------------------------------------------------------ the meters

    def meters(self):
        """Every ten seconds, somebody writes down how full everything is."""
        t, old = self.time, Counter()
        desks = {"database": self.db.processors, "copy": self.copy.processors}
        desks |= {s.name: s.workers for s in self.servers}
        while True:
            yield t.sleep(10)
            part = int((t.now - 1) // STEP)
            for name, desk in desks.items():
                desk.count()
                self.busy[part, name].append((desk.used - old[name]) / 10)
                old[name] = desk.used
            rows = sum(len(row.line) for row in self.db.rows.values())
            behind = self.dice.uniform(0.1, 0.4)
            if self.fault == "copy-lag" and self.since("13:33"):
                behind = t.now - at("13:33")
            self.gauge[part] = {
                "open": len(self.db.open), "waiting": len(self.db.processors.line) + rows,
                "jobs": len(self.jobs), "oldest": t.now - self.jobs[0][0] if self.jobs else 0,
                "behind": behind}

    def play(self):
        for program in (self.customers(), self.meters(), *map(self.work_on_jobs, range(1, 5))):
            self.time.start(program)
        self.time.run(HOUR)
        return self


# ---------------------------------------------------------------- the screens


def ms(seconds):
    return f"{seconds * 1000:,.0f} ms"


def under(times, share):
    """So many of all requests are quicker than this: under(times, 0.99) is the p99."""
    return sorted(times)[min(len(times) - 1, int(len(times) * share))] if times else 0


def table(head, rows):
    width = [max(len(str(row[i])) for row in [head, *rows]) for i in range(len(head))]
    return "\n".join("  ".join(str(cell).rjust(w) if i else str(cell).ljust(w)
                               for i, (cell, w) in enumerate(zip(row, width))).rstrip()
                     for row in [head, *rows])


def by_time(head, row):
    return table(["time", *head], [[clock(p * STEP, False), *row(p)] for p in range(HOUR // STEP)])


def average(numbers):
    return sum(numbers) / max(1, len(numbers))


class Screens:
    def __init__(self, shop):
        self.shop, self.last = shop, [r for r in shop.done if r.end >= HOUR - 2 * STEP]

    def numbers(self, requests, seconds):
        times = [r.end - r.start for r in requests]
        bad = average([not r.ok for r in requests])
        return [f"{len(times) / seconds:.1f}/s", f"{bad:.1%}", ms(under(times, .5)), ms(under(times, .99))]

    def visitors(self):
        dice = random.Random(3)
        return "Visitors, Today and a Week Ago", by_time(["today", "a week ago"], lambda p: [
            f"{self.shop.came[p] / STEP:.1f}/s", f"{self.shop.usual * dice.uniform(.96, 1.04):.1f}/s"])

    def pages(self):
        ended = defaultdict(list)
        for r in self.shop.done:
            ended[int(r.end // STEP)].append(r)
        return "All Pages, by Time", by_time(["pages", "errors", "p50", "p99"],
                                             lambda p: self.numbers(ended[p], STEP))

    def bypage(self):
        return "Page by Page, the Last Ten Minutes", table(["page", "pages", "errors", "p50", "p99"], [
            [page, *self.numbers([r for r in self.last if r.page == page], 2 * STEP)] for page in PAGES])

    def servers(self):
        rows = []
        for s in self.shop.servers:
            busy = [b for p in (10, 11) for b in self.shop.busy[p, s.name]]
            pages, bad, _, p99 = self.numbers([r for r in self.last if r.server is s], 2 * STEP)
            rows.append([s.name, pages, bad, p99, f"{average(busy):.1f} of 12"])
        return "Server by Server, the Last Ten Minutes", table(
            ["server", "pages", "errors", "p99", "busy workers"], rows)

    def machines(self):
        rows = []
        for s in self.shop.servers:
            works = sum(s.computed[p] for p in (10, 11)) / (2 * STEP)
            slow = [took for when, took in s.writes if when >= HOUR - 2 * STEP]
            write = "fails" if s.sick else ms(average(slow)) if slow else "0.2 ms"
            rows.append([s.name, f"{works:.0%}", f"{s.disk_full}%", write])
        return "The Four Machines, the Last Ten Minutes", (
            table(["server", "processor", "disk full", "a write"], rows)
            + "\n\nEvery ten seconds, the balancer asks each\nserver: \"Are you there?\" The program\n"
            "answers from its memory. In ten minutes:\n\n"
            + table(["server", "asked", "answered \"yes\""], [[s.name, 60, 60] for s in self.shop.servers]))

    def doing(self):
        does = Counter(r.does.split(",")[0].split(": lamp")[0] if not r.does.startswith("waits for the row")
                       else r.does for r in self.shop.inside)
        line = does.pop("waits for a free worker", 0)
        rows = [f"{n:>4}  {what}" for what, n in does.most_common()] or ["   0  (nobody is inside)"]
        return "What All Web Workers Do Right Now", "\n".join(
            [f"{sum(does.values())} of 48 workers are busy, {line} visitors wait for a free one", *rows])

    def steps(self, r):
        head = (f"{r.page}, {clock(r.start)}, server {r.server.name}: {ms(r.end - r.start)}, "
                f"{'ok' if r.ok else 'error'}\n")
        rows, k = [], 0
        while k < len(r.steps):
            begin, does, took, result = r.steps[k]
            same = [x for x in itertools.takewhile(lambda x: x[1] == does, r.steps[k:])]
            if len(same) > 3:
                took, does = sum(x[2] for x in same), f"{len(same)} times: {does}"
                k += len(same) - 1
            rows.append([ms(begin), ms(took), does + (f": {result}" if result else "")])
            k += 1
        return head + "\n".join([f"{'after':>9}  {'takes':>9}  what"]
                                + [f"{a:>9}  {b:>9}  {c}" for a, b, c in rows])

    def slowone(self):
        """From the slowest five of a hundred, the one that kept its worker the longest."""
        slow = sorted((r for r in self.last if r.left), key=lambda r: r.end - r.start)
        slow = max(slow[int(len(slow) * 0.95):], key=lambda r: sum(
            took for _, does, took, _ in r.steps if does != "waits for a free worker"))
        return "One of the Slow Ones, Step by Step", self.steps(slow)

    def failedone(self):
        """One from the middle, if possible one that has reached a worker."""
        bad = [r for r in self.last if not r.ok and r.left]
        bad = [r for r in bad if len(r.steps) > 1] or bad
        return "One of the Failed Ones, Step by Step", (
            self.steps(bad[len(bad) // 2]) if bad else "(nothing has failed in the last ten minutes)")

    def logs(self):
        log = self.shop.log
        often = Counter((who, text) for t, who, text, _ in log if t >= HOUR - 2 * STEP).most_common(8)
        lines = [f"{n:>6,}x  {who}: {text}" for (who, text), n in often] or ["(nothing)"]
        last = [f"{clock(t)}  {who}: {text}" + f" ({details})" * bool(details)
                for t, who, text, details in log[-10:]]
        return "The Log", "\n".join(["Lines of the last ten minutes, counted:", *lines,
                                     "", "The last ten lines:", *last])

    def db(self):
        d, gauge = self.shop.db, self.shop.gauge
        return "The Database, by Time", by_time(["answers", "busy", "connections", "waiting"], lambda p: [
            f"{sum(n for (q, _), n in d.asked.items() if q == p) / STEP:.1f}/s",
            f"{average(self.shop.busy[p, 'database']) / 4:.0%}", gauge[p]["open"], gauge[p]["waiting"]])

    def dbtop(self):
        d, out = self.shop.db, []
        for title, parts in (("13:20 to 13:30", (0, 1)), ("14:10 to 14:20", (10, 11))):
            spent, asked = Counter(), Counter()
            for (p, text), seconds in d.spent.items():
                if p in parts:
                    spent[text] += seconds
                    asked[text] += d.asked[p, text]
            out.append(title + "\n" + table(["question", "of its work", "answers", "one takes"], [
                [text, f"{seconds / sum(spent.values()):.0%}", f"{asked[text] / 2 / STEP:.1f}/s",
                 ms(seconds / asked[text])] for text, seconds in spent.most_common()]))
        return "What the Database Works On", "\n\n".join(out)

    def dbnow(self):
        groups = defaultdict(list)
        for begin, does, text in self.shop.db.open.values():
            groups[f"{text}: {does}"].append(HOUR - begin)
        rows = [f"{len(ages):>11}  {max(ages):>7,.0f} s  {what}" for what, ages in
                sorted(groups.items(), key=lambda g: -len(g[1]))[:12]]
        return "What the Database Does Right Now", "\n".join(
            ["connections  since up to", *(rows or ["          0"])])

    def cache(self):
        hits, misses = self.shop.hits, self.shop.misses
        return "The Cache, by Time", by_time(["questions", "found"], lambda p: [
            f"{(hits[p] + misses[p]) / STEP:.1f}/s", f"{hits[p] / max(1, hits[p] + misses[p]):.0%}"])

    def copy(self):
        return "The Copy of the Database, by Time", by_time(["busy", "is behind by"], lambda p: [
            f"{average(self.shop.busy[p, 'copy']) / 4:.0%}", f"{self.shop.gauge[p]['behind']:,.1f} s"])

    def bank(self):
        calls = defaultdict(list)
        for end, took in self.shop.bank_calls:
            calls[int(end // STEP)].append(took)
        return "The Bank, by Time", by_time(["answers", "p50", "p99"], lambda p: [
            f"{len(calls[p]) / STEP:.1f}/s", ms(under(calls[p], .5)), ms(under(calls[p], .99))]) + (
            f"\n\n{self.shop.bank_open} questions wait for an answer right now")

    def queue(self):
        gauge = self.shop.gauge
        return "The Queue, by Time", by_time(["jobs done", "waiting", "oldest"], lambda p: [
            f"{self.shop.jobs_done[p] / STEP:.1f}/s", f"{gauge[p]['jobs']:,}", f"{gauge[p]['oldest']:,.0f} s"])

    def workers(self):
        return "The Four Workers of the Queue, Right Now", "\n".join(["worker  started   since  what"] + [
            f"{n:<6}  {starts:>6}x  {HOUR - since:>4.0f} s  {does}"
            for n, (since, does, starts) in sorted(self.shop.worker.items())])

    def payouts(self):
        rows = [[clock(t), name, number, how] for t, name, number, how in self.shop.payouts]
        return "Who Had the Payout?", ("Every day at 14:00, 300 partners get their money. One machine gets\n"
                                       "the job for 30 seconds, and says \"I still work\" every 10 seconds.\n\n"
                                       + table(["from", "who", "number", "end"], rows))

    def changes(self):
        return "What Was Changed Today", "\n".join(f"{when}  {what}" for when, what in sorted(self.shop.changes))

    def clocks(self):
        rows = [[f"server {s.name}", f"{s.clock_off:+.2f} s", s.started] for s in self.shop.servers]
        return "Clocks and Last Starts", table(["machine", "clock is off by", "runs since"], [
            *rows, ["database", "+0.01 s", "Sunday 02:00"], ["copy", "-0.02 s", "Sunday 02:10"],
            ["workers", "+0.02 s", "Monday 06:30"]])

    ALL = ("visitors", "pages", "bypage", "servers", "machines", "doing", "slowone", "failedone", "logs",
           "db", "dbtop", "dbnow", "copy", "cache", "bank", "queue", "workers", "payouts", "changes", "clocks")

    def all(self):
        return {name: getattr(self, name)() for name in self.ALL}


# ---------------------------------------------------------------- at the keyboard


def surprise():
    fault = random.choice(list(FAULTS))
    screens = list(Screens(Shop(fault, random.randrange(10**6)).play()).all().values())
    print("It is 14:20. The phone rings: something is wrong with the shop.\n")
    menu = "\n".join(f"{n:>3}  {title}" for n, (title, _) in enumerate(screens, 1))
    print(menu)
    while (wish := input("\nWhich screen? (a number, m for this menu, or a for the answer) ").strip()) != "a":
        good = wish.isdigit() and 1 <= int(wish) <= len(screens)
        print("\n" + "\n\n".join(screens[int(wish) - 1]) if good else menu)
    print(f"\n{FAULTS[fault]}. See all its screens again: python3 lampshop.py {fault}")


def main(args):
    if args == ["surprise"]:
        surprise()
    elif len(args) == 1 and args[0] in (*FAULTS, "normal"):
        for title, text in Screens(Shop(args[0]).play()).all().values():
            print(f"=== {title} ===\n{text}\n")
    else:
        print(__doc__ + "\nThe faults:\n")
        print("\n".join(f"    {fault:12} {text}" for fault, text in FAULTS.items()))


if __name__ == "__main__":
    main(sys.argv[1:])
