# Authoring guide

This is the guide for adding or changing content on the CS Cookbook. It covers
where things live, the kinds of page and what each must contain, how to
write so a reader actually learns, how code examples are checked, and how to
build an interactive visual. Read it once end to end; after that, the
[checklist](#checklist-for-a-new-page) at the bottom is usually enough.

## How the site is put together

| Path | What it holds |
| --- | --- |
| `_docs/` | Every content page, as Markdown. The folder path is the URL: `_docs/algorithms/graph/dijkstra.md` is served at `/algorithms/graph/dijkstra/`. |
| `_data/navigation.yml` | The sidebar, section pages and learning order. Every page must appear here exactly once. Its top-level items are the tracks in the top bar's track menu, and its order (depth first) is the order of the Previous and Next links on every page. Two keys change a page's place in that order, but not in the sidebar: `read_before: /some/page/` for a page that is read just before another one, and `aside: true` for a group that the main line goes past. |
| `_data/language_references.yml` | Official documentation links, keyed by page URL, rendered at the end of Languages pages. |
| `_data/papers.yml` | Papers explained on the site, keyed `author-year`. See [Papers](#papers). |
| `_data/glossary/<track>.yml` | A track's glossary. See [The glossary](#the-glossary). |
| `_data/drills.yml` | The click exercises. See [Click exercises](#click-exercises). |
| `_data/tracks/<track>.yml` | A track's learning map: its columns and suggested routes. See [The learning map](#the-learning-map). |
| `_data/home.yml`, `assets/js/home-drawings.js`, `_includes/home-sign.html` | The home page: what it says about each track, the drawing and the small sign of each track, and the list "Start from where you are". A new track needs an entry in the first, a scene in the second and a sign in the third. |
| `_layouts/` | `doc` (normal pages), `section` (index pages that list their children), `home`, `default`. |
| `_includes/` | `viz.html` (embeds a visual), sidebar, breadcrumbs, topic links. |
| `assets/css/site.css` | All styles, including the visual colour language. |
| `assets/js/viz/` | `engine.js` (player and renderer) plus one module per visual type. |
| `assets/js/zoom.js` | Zoom, pan and expand for every visual's stage and the learning map. Nothing to do per visual. |
| `_plugins/` | `front_matter_next.rb`: copies a page's `next:` list to `next_pages`, because Jekyll's own `page.next` hides it. `draw_once.rb`: draws the menu once per build. `lesson_numbers.rb`: numbers the lessons of a track and links "lesson 14.11" in its text. |
| `templates/` | Starting points for each page type and for a visual module. |
| `_data/nettools/`, `_data/netcmds.yml`, `_data/netcases.yml` | The networking tools' reference data, single commands, and the case files. See [Networking pages](#networking-pages). |
| `assets/labs/netlab.sh` | The practice network behind every recorded output of the Networking track. |
| `assets/labs/netguard.sh` | The scenes of the security lessons (signed names, logins at the socket, a sensor, overload, zones, an incident …). `netlab.sh` reads it when somebody asks for one of them. Each scene has its own faults and its own `check`. |
| `assets/labs/netcases.sh` | Eight more small networks, each with one fault, for the page of networks that the reader has never seen, and a ninth with five weak points for the final challenge. |
| `_data/dscases.yml`, `assets/labs/lampshop.py` | The case files of the Distributed Systems track, and the simulated shop behind them. See [Case files](#case-files). |
| `scripts/` | `validate_content.py`, `check_examples.py`, `smoke_visuals.js`, `check_protocols.mjs`, `check_net.mjs`, `check_break_games.mjs`, `check_tools.py`, `check_ds_cases.py`, `check_math.py`, `export_math_figures.py`. |
| `scripts/math_answers/`, `scripts/math_figures/`, `_includes/figures/math/` | The Mathematics track: the second computation of every answer, the programs that draw its figures, and the drawn figures. See [Mathematics lessons](#mathematics-lessons-_docsmath). |

The site is plain Jekyll with no build step for JavaScript. A visual is an ES
module loaded on demand when it scrolls into view.

## Page types

Every content page has a kind. The kind decides which sections
`scripts/validate_content.py` requires, in order. Extra sections are welcome
between them. The folder implies the kind (Data Structures and Algorithms are
topic pages, except for the technique pages, Languages are guides or libraries, Distributed Systems and AI are
concept pages, Networking has its own three kinds, Mathematics pages are lessons); `kind:` in front matter overrides it.

### Topic pages (Data Structures and Algorithms)

Template: [`templates/topic.md`](../templates/topic.md). A topic page takes a
reader who has never heard of the subject to the point where they can build it
alone, recognise when it is needed, and say when it is the wrong tool. Required
sections, in this order:

1. **The problem**: a concrete situation where the naive approach hurts, with numbers.
2. **Building the idea**: the mental model in small steps (`### Step 1: ...`), on one
   example that is carried through the whole page.
3. **What people get wrong**: four to six beliefs in quotation marks, each corrected in
   one or two sentences.
4. **Try it yourself**: an interactive visual, and three to six numbered things to try
   in it. Use the exact labels of its fields and buttons.
5. **Operations and their cost** (or **Cost**): a table, with the reason for each cost.
6. **Build it by hand**: at least three `### Build n: ...` steps, each a fragment of the
   complete program in Python, Rust and Go tabs, then `### Check it` with the output
   and two or three **Break it on purpose** experiments.
7. **Implementation**: the complete programs in Python, Rust and Go tabs.
8. **In your standard library**: what each of the three languages already has, and
   what it lacks.
9. **Put it to work**: two or three small problems solved with the idea, as complete
   programs in all three languages. At least one should not look like the subject at first.
10. **Where it is used** (any heading starting "Where"): real systems and how they use it.
11. **When to use it** (or a heading starting "When" or "Choosing"): a verdict box with
    the situations it fits, and those it does not.
12. **Drawbacks**: what it costs you and when it bites.
13. **What to use instead**: a table of similar situations where something else wins, and why.
14. **How to recognise it**: a small table of phrases from real tasks, and what they mean.
    Then "Change one sentence" (a task that changes its method when one sentence changes),
    and "The question that decides" (what the reader must ask before using the method).
    If the idea has appeared on another page in other clothes, say so.
15. **Check yourself**: about five questions with answers. They need the mental model, not recall.
16. **Practice**: about six exercises from easy to hard, each with an example and its
    result in brackets, so that readers can check their own program. Then a `details`
    block with one hint for each, and one with the solutions.

The solutions are one Python program that prints the results from the exercises, in a
`<details class="check" markdown="1">` block. If they need the page's own program,
begin them with `# Goes below the program above.`, and leave out what is there already.
That is the program under "Implementation", or under "In code" on a technique page.
For the program of a worked problem, write
`# Goes below the program from "Who gets which room?".`, with the heading of that problem.
CI puts the two together and runs them.

No heading before the tenth may start with "Where" or "When", because the
validator would take it for section 10 or 11.

Rules for topic pages:

- **Use the standard libraries only**, in all three languages.
- **The three programs print the same output.** That is the cheapest test there is,
  and the reader can compare them line by line. If you need random numbers, use the
  small generator `x = x * 48271 % 2147483647`, which gives the same sequence
  everywhere.
- **Test against a slow and simple version** inside the program, on a few hundred
  random inputs. Where there is a rival method, let the two check each other.
- **Each experiment under "Break it on purpose" was really run**, and its output is
  on the page. It says which line to change, what happens, and why. An experiment that
  does *not* break anything is welcome if it corrects a belief.
- **The visual and the text use the same example**, so that the numbers agree.
- The list in "Teaching the idea, not summarising it" below applies here, too.

### Technique pages (`kind: technique`)

Template: [`templates/technique.md`](../templates/technique.md). The sections
Dynamic Programming and Greedy use this kind. Such a page does not teach one
data structure or one algorithm but a way of thinking, on a family of problems.
Its goal is that the reader recognises the family in a problem that does not
say its name. Required sections, in this order:

1. **The problem**: one concrete case with numbers, and the obvious attempt that fails.
2. **Building the idea**: small steps on that one case, with the table or the plan
   worked out by hand. It ends with a **recipe card**, a two-column table in
   `<div class="recipe" markdown="1">`. The lines of the card are always the same.
   Dynamic programming: Question, Choices, Rule, Stop, Order, Answer, Cost.
   Greedy: Rule, Why it is safe, What is left, Tested, Cost.
3. **What people get wrong**: beliefs in quotation marks, each corrected.
4. **Try it yourself**: a visual, and numbered things to try in it. `dp-table` draws
   any dynamic program from a few lines in `dp-problems.js`.
5. **In code**: complete programs in Python, Rust and Go tabs, and their output. For
   dynamic programming, the recursive and the iterative version stand side by side
   and check each other. A greedy rule is checked by a judge that tries everything.
6. **Put it to work**: one or two relatives of the problem, as complete programs. Say
   what changed on the recipe card, and what did not.
7. **How to recognise it**: the words and numbers in a problem that give the family
   away, and what looks similar but is something else.
8. **Check yourself**: questions that need the mental model.
9. **Practice**: exercises, then hints, then solutions. The solutions are one complete
   Python program in a `<details class="check" markdown="1">` block, so CI runs them.

All programs of a page print the same output in all three languages, and the text
quotes only numbers that a program on the page or its visual produces.

### Workshops (`kind: list`)

A workshop explains nothing new. It trains one skill that the pages before it have
shown, such as finding the reason why a rule always works. The two greedy workshops
are the models. No sections are required, but these rules make the difference:

- **The help fades.** At first, one sentence is missing. Then the sentences are in
  the wrong order, then somebody makes a mistake, then there are only questions, and
  at the end there is only the problem. Say at the start of each part what is no
  longer there.
- **The reader decides.** Some of the rules are right, some are wrong, and some
  problems belong to neither kind. Do not say which before the reader has decided.
- **Wrong answers teach.** The first parts are [click exercises](#click-exercises),
  and every line has a reply. A wrong line is a mistake that people really make, and
  its reply names the kind of mistake. It never says only "wrong".
- **Hints open one by one**, each in its own `<details class="check">`, and none of
  them gives the answer away. The answer itself comes with the reason, and with a
  complete program and a judge that tries everything, so CI runs it. Keep program
  lines at 80 characters or less: a closed box is narrower than the page.
- **The end sorts readers by where they got stuck**, not by how much they solved, and
  sends each of them to the page that helps.

### Language guides (`_docs/languages/`, outside `frameworks/`)

Template: [`templates/guide.md`](../templates/guide.md). Required: **Why it
matters**, **The mental model**, **Mistakes that bite**, **Check yourself**.
Between the mental model and the mistakes go task sections ("Create, read and
update", "Errors", ...). Cross-language guides put each task in Python, Rust
and Go tabs and usually end with **How the three compare**. Single-language
pages (language features, patterns) use one program per section.

### Library pages (`_docs/languages/frameworks/`)

Template: [`templates/library.md`](../templates/library.md). Required, in
order: **What it's for**, **The mental model**, **A complete example**,
**Mistakes that bite**, **When to use it**, **Alternatives**, **Check
yourself**. The complete example is one realistic program, not a list of
snippets, and it runs without external services (start a local server, use
SQLite in memory, use a mock transport).

### Concept pages (Distributed Systems, AI)

Template: [`templates/concept.md`](../templates/concept.md). For subjects
that are ideas rather than data structures. Required, in order:

1. **The problem**: what goes wrong without the idea, as a concrete situation.
2. **Building the idea**: small steps (`### Step 1: ...`), each term in bold
   and explained where it is first used.
3. **Try it yourself**: an interactive visual (required) and a numbered list
   of things to try, naming the exact buttons.
4. **Getting the data ready** (optional, AI track): where the data comes from
   and how it is cleaned. If present it comes before "Build it by hand".
5. **Build it by hand**: see below.
6. **In code**: `pseudocode` and `python` tabs. The Python tab holds the
   complete program the walkthrough built.
7. **At work: ...** (Distributed Systems): see [From the demo to real work](#from-the-demo-to-real-work).
8. **Where it shows up** (any heading starting "Where"): real systems.
9. **Limits** (or **Drawbacks**, **What goes wrong**).
10. **Check yourself**.

Papers the page explains go between "Where it shows up" and "Limits", each as
a [paper callout](#papers).

Most concept pages also carry **What people get wrong**, straight after
"Building the idea": four to six beliefs a newcomer is likely to hold after a
first read, each quoted in bold and corrected in a sentence or two. Write it
from the mistakes the idea actually invites, not as a recap.

Pages about training a model can also carry **Training it in practice**,
between "In code" and "Where it shows up". Head each part with the symptom, in
the reader's words ("It works for some seeds and not for others"). Then show it
with measured numbers, say what causes it, and give the repair people use, with
the paper that established it where there is one. Keep it to problems that
belong to this technique: general advice lives in
[Training in Practice](../_docs/ai/neural-networks/training-in-practice.md) and
the choice of layers in
[Choosing a Network's Layers](../_docs/ai/neural-networks/choosing-layers.md).
If the numbers come from a separate program, put it at the end in a
`<details class="check" markdown="1">` block. It needs a main guard, so CI runs
it. If they come from changing the page's own program, say which line to change.

#### Teaching the idea, not summarising it

A summary states each fact once and moves on. It is accurate and nobody
learns from it. "Building the idea" has to do five things that a summary
does not. Hold every concept page and every topic page to this list:

1. **The reader feels the problem first.** Open with a situation and real
   numbers, and end "The problem" on the one question the page answers.
2. **The obvious approach is tried and fails.** Show the natural first
   attempt, run it, and point at the exact line where it goes wrong. The real
   design then arrives as a repair, and the reader knows why it is there.
3. **One example is carried all the way through.** Pick one small case (one
   token and four experts, two proposers and three acceptors) and reuse it in
   every step, with its numbers. The page's program must reproduce those
   numbers, so the reader can check the text against the output.
4. **Every rule earns its place.** For each rule or part, say what breaks
   without it. A table of "remove this, and this run fails" is often the
   best paragraph on the page, and each row should be a "Break it on
   purpose" experiment the reader can run.
5. **The program demonstrates the behaviour.** A build that only prints
   shapes or counts teaches nothing. If the page says experts starve, the
   program trains and an expert starves.

Length follows from this and is not a goal. A step is as long as it needs to
be for the reader to predict the next one. Cut any sentence that only restates.

#### Build it by hand

The reader should finish able to write the program alone. The section builds
the page's complete Python program one piece at a time:

```markdown
## Build it by hand

One paragraph: what you will build and how long it is.

### Build 1: The data
(a fragment of the program, then what each part does and why)

### Build 2: ...
### Build 3: ...

### Check it
- The output to expect, and what each line shows.
- **Break it on purpose:** change one thing, say what happens. (Run it for real.)

### Take it further
1. Extensions, each a sentence or two, with the result to compare with in brackets.
(then one box with hints, and one box for each solution)
```

On topic pages, the fragments are shown in Python, Rust and Go tabs, and
"Practice" at the end of the page takes the place of `### Take it further`.

The validator holds it to these rules: at least three `### Build n:` steps,
`### Check it`, on concept pages also `### Take it further`, and every Python fragment's
lines appear in the complete program in the same order (the body of
`if __name__ == "__main__":` is compared without its indentation). A fragment
must not contain the main guard itself, or `check_examples.py` would run it as
a program. So write the program first, then cut it into fragments. The one
exception is a second complete program, one that opens with a docstring and
runs on its own. It is not compared with the first, and CI runs it.

Don't let the reader type 80 lines before the first output. Put a few lines in
between that use the pieces so far, and show what they print. Such a block
begins with the line `# Try what you have so far.`. It is not a part of the
program, and `check_examples.py` runs it below the pieces that stand before it.

On the Networking pages, each task under `### Take it further` says in brackets
which result to expect, so that readers can check their own work. The solutions
follow the tasks: one Python program in a `<details class="check" markdown="1">`
block that begins with `# Goes below the program from "In code".` and prints
those results. CI puts it below the page's program and runs it, and the
validator does not take it for a fragment. Keep its lines at 80 characters or
less.

#### From idea to code

Understanding an idea and being able to write it are two skills, and the
second has to be taught. A finished program with an explanation under it
doesn't do that. Pages with maths in them do it like this:

1. **Climb the ladder.** Write the idea with plain numbers, then with names,
   then as a loop, then as arrays. Each rung is a small change to the one
   before, and the program checks that all rungs agree. Never start at the
   arrays.
2. **Map formula to code, symbol by symbol.** A table with the formula's parts
   on one side and the code on the other.
3. **Backward passes use the mirror method.** One small operation per forward
   line. Then go up from the last line, and write one line per input: blame of
   the input = blame of the result × the slope of that line. The blame on `x`
   is called `d_x`. Show it as a table (forward line, what it read, backward
   line), and check the result by nudging.
4. **Ask the reader to write it first.** Say what the function takes and
   returns and which numbers must come out. Put the solution in a
   `<details class="check" markdown="1">` block underneath.

[Backpropagation](../_docs/ai/neural-networks/backpropagation.md) is the model
for this. Its small network (two inputs, two hidden neurons, one output) is
shared by four pages and lives in `assets/js/viz/net-221-core.js`: change the
numbers there and the pages' text, programs and visuals no longer agree. A page
of pure practice, such as the
[workshop](../_docs/ai/neural-networks/backpropagation-workshop.md), uses
`kind: list`.

#### Exercises with answers

Every exercise under `### Take it further` gives the reader something to compare with:
a number, a sentence, or the lines that must come out, in brackets at its end. Below the
list stand a box with hints, and one `<details class="check" markdown="1">` box for each
solution. A solution is a program with its real output, and with a sentence about what
it shows. Begin it with `# Goes below the program from "In code".`, and leave out what is
there already. CI puts the two together and runs them.

A question that needs no program gets a box with the answer and the reason. An exercise
nobody can check ("think about what happens if...") is not an exercise.

#### From the demo to real work

A simulation shows every step and can be stopped, so it is the best place to understand
an idea. But a reader who has only seen the simulation doesn't know what to type on
Monday. So each page of the Distributed Systems track has a section `## At work: ...`
between "In code" and "Where it shows up". It shows the same idea with the real thing:
real threads, a real database, processes that get killed.

- **It runs on the reader's machine with the standard library.** `sqlite3`, `threading`,
  `asyncio`, `multiprocessing` and `http.server` go a long way. The program is complete
  and has a main guard, so CI runs it.
- **It shows the fault first.** Twenty customers get the same seat, and then one line
  changes. Print both counts.
- **What the program can't show stands in a table**: what the setting is called in
  PostgreSQL, Kafka or Redis, and what it is if nobody changes it. Say where it is
  documented. If a claim is about real software, try it with that software first.
- **It ends with practice**: a few situations from ordinary work, and a decision for each.

#### The unhappy path: "Carry it through"

A page that only shows its idea working teaches a third of the job. At work the system is
already running, some of the damage has happened, and somebody can't be changed. The page
[Carrying It Through](../_docs/distributed-systems/foundations/carrying-it-through.md)
teaches a way to find the rest, in three looks: *what is here already* (what is already
wrong, what can't I change, work that is on its way), *how do I get there* (the steps, in
an order in which the system works after each one, and the way back), and *what happens
to it at work* (attack it, say what it leans on, do the sum that decides).

Each later stage has one page with a section `## Carry it through: ...`, just before
"Where it shows up". When you add a stage, or a page whose repair meets a running system
in a new way, write one:

- **The repair is decided**, as it often is on a job, and it comes from this page. The
  story is a quote of a few lines, with the numbers that the sums need.
- **The reader writes first.** Three `<details class="check" markdown="1">` boxes hold the
  answers, one for each look.
- **It finds something that the page didn't say.** A case that only repeats the method is
  an exercise in copying. Turn a rule from an earlier case around, or let the first idea
  for a fix fail in a program, and say why.
- **Every sum is written out**, and every claim that a run can decide is decided by a run
  on the page.
- Link the new case from the table under "Where it goes on" on the method page.

#### The pitfalls of this topic: "Pitfalls at work"

"Carry it through" teaches a method. It doesn't know what goes wrong with *this* tool. So
every topic page of the track has a section `## Pitfalls at work`, just before "Where it
shows up" (after "Carry it through", if the page has one). The steps of a page show the
idea working and the faults that it was built for. This section is about what the steps
leave out: the faults that come from where the tool is put to use. Readers of a page that
has no such section solved unseen problems about its happy path and missed its pitfalls,
nearly every time.

- **An opening paragraph** that says what the steps covered and what this section adds, and
  that each heading is a question which somebody with experience asks.
- **Two pitfalls, each under a heading that is a question** to ask of one's own system:
  "My place is older than the oldest record that is left. Who tells me?" The reader takes
  the question along, and not the story.
- **Each pitfall in the same four parts.** *It shows itself like this*: the complaint as it
  arrives, with no cause in it. Then why it happens, with a program that stands alone, makes
  it happen and prints the fault and the repair side by side. The output on the page comes
  from a run. Where a program can't show it, measure it on the real software and say on
  which. Then *What to do*, as steps, with the names of the settings in real products. Then
  *The question*, in one sentence.
- **`### Find it yourself`** with three complaints in `<details class="check" markdown="1">`
  boxes. The answer names, in italics, the question that finds it. One of the three may be
  found by neither question, and says so: the two questions are not the whole list.
- **`### More pitfalls, in short`** may stand before "Find it yourself", after a line that
  says what follows. Each entry is a paragraph that begins with its question in bold, then
  how it shows itself, why, and what to do, with the sum where a number decides. A program
  is welcome where ten lines show it, and its output comes from a run. These entries came
  from readers who met new problems and lacked one step, so add to them whenever that
  happens again.
- **Choose pitfalls that are this page's own.** If the same text would fit on another page,
  it belongs on that page, or on Carrying It Through.
- Link each pitfall from the step whose rule it bends, so that a reader of the step meets it.
- Count about 20 minutes for the section in the page's `time`.

Don't call the section "What goes wrong ...": the validator takes a heading that begins
like that for the page's "Limits".

The pages of the last stage have no such section. What readers miss there goes into the
ladders of Choosing the Tool, the cases of the lamp shop, or a story of the Field Test.

A program on a page must end by itself on a slow disk too. One that copies "until
nothing is left" while other threads add rows ended at once here and never on GitHub's
machines. Give such a loop an end that doesn't depend on speed, and keep demos from
waiting for the disk after every row (`PRAGMA synchronous = NORMAL` in SQLite, or one
transaction). `scripts/check_examples.py` stops a program after 240 seconds and names it.

#### Pages that name no topic

At work, nobody says "this is a problem about fencing tokens". The last stage of the
Distributed Systems track trains the step before the tool: which kind of trouble is this?
The pages are of `kind: list`, and there are rules for them besides those for
[workshops](#workshops-kind-list):

- **A story names nothing.** No term from the track, no hint in the title, and nothing in
  the names of the program. Ask somebody who has read only the story what it is about.
- **Some need nothing new.** If every story needs the strongest tool, readers learn to
  reach for it. In a few of them the right answer is to leave things as they are, or one
  line in the database they have.
- **The reader decides before looking**: what is the trouble, what is the cheapest thing
  that holds, and what does it still not catch? Each has a box of its own.
- **An answer says why the others don't hold**, with a number from a program where there
  is one. If the answer changes when one sentence of the story changes, say which one.
- **A broken program comes with a judge.** The judge prints what is wrong in the words of a
  user, and doesn't say where. The solution is a complete program that the judge accepts.

Before writing a protocol visual, write the protocol as plain functions with a
seeded test, then draw it. `raft-core.js` and `paxos.js` are written this way,
and `scripts/check_protocols.mjs` fuzzes them in CI under random crashes,
partitions and message loss, checking the safety properties (one leader per
term, committed entries never disagree, at most one value chosen).

### Networking pages

The Networking track has three kinds of page. All of them share one example:
the practice network that `assets/labs/netlab.sh` builds. The laptop is always
192.168.10.20 and the shop is always 192.0.2.80.

**Every output on a page was recorded, never made up.** Run the command in the
practice network (`sudo ./netlab.sh up`, then `run MACHINE COMMAND`) and paste
what it printed. Where a line is shortened, say so. If you can't record
something, such as the output of a Mac, describe it in words instead.
`netlab.sh break <fault>` causes one of 19 faults, so the "When it breaks"
section can be recorded too.

#### Concept pages (`network`, the default)

Template: [`templates/network.md`](../templates/network.md). A concept page
with two sections of its own. Required, in order: **The problem**, **Building
the idea**, **What people get wrong**, **Try it yourself**, **See it for real**
(the idea in recorded output), **Build it by hand**, **In code**, **When it
breaks** (a table: what you see, what it means, how to check), **Check
yourself**. The rules of concept pages apply, including those for "Build it by
hand".

#### Tool pages (`kind: tool`)

Template: [`templates/tool.md`](../templates/tool.md). One command-line tool,
with two views on one page. *Learn* is the page itself: **What it is for**,
**Your first run**, then levels of your own choice, **What people get wrong**,
**Practise**, **Check yourself**. *Reference* is generated from
`_data/nettools/<tool>.yml` (front matter: `tool: ping`), as is everything on
[All Commands](../_docs/networking/tools/reference.md):

```yaml
name: ping
short: "Ask a machine to answer, and time the reply."
question: "Can I reach that machine?"      # what this tool answers
layer: "The IP layer"
root: "No"                                  # does it need administrator rights?
get: { linux: "how to install it", macos: "..." }
versions: "What the facts were checked against."
example: "ping -c 5 192.0.2.80"             # filled into "Explain a command"
args: ["The machine to ping."]              # what the words without a dash mean
tasks:
  - group: "Everyday"                       # starts a new group
    want: "Check that a machine answers"
    linux: "ping -c 4 192.0.2.80"
    macos: "..."                            # only if it differs; "none" if impossible
    note: "One sentence, if there is a trap."
options:
  - flag: "-t"
    arg: "seconds"
    does: "..."                             # or linux: / macos: when they differ
    only: macos                             # if the other system doesn't have it
    commands: [ping]                        # optional scope for a page with several programs
    eg: "ping -t 10 192.0.2.80"
see: [/networking/tools/traceroute/]
```

`assets/js/explain-core.js` takes a command apart with these options. So every
option used in any example must be in the list: `scripts/check_tools.py` fails
otherwise. On pages that share several programs, `commands` on an option
or word limits it to those exact names from `name` and `aliases`. Leave it
out for a shared meaning. For example, `-B` takes a time in `editcap` and a
buffer size in `tshark`. Keep each spelling and its argument together.
An option with an argument can also supply a `values` map. For example,
`tshark -e dns.id` uses the entry for `dns.id` to explain that column.
Other arguments still get the option's general explanation.
For cross-platform examples that use another tool with its own page, set
`companions: [netstat]` on the referring tool. The local explainer and
`check_tools.py` then use the companion's own options. Reserve `aliases`
for names without a separate reference. Use `alias_notes` to describe each
program separately. An option such as `dscacheutil -a name localhost`
takes a required pair, expressed as `arg: "key value"` with `arity: 2`.
For a Mac-specific utility, `macos_only: true` gives each task a single
`macos` command and keeps it visible for study on both system settings.
Commands that are used once and have no page of their own go into
`_data/netcmds.yml`.

To explain an output piece by piece, mark the pieces with `[[double brackets]]`
and use `anatomy.html`. Keep the fence and the blank lines, they keep the
Markdown tools away from the output:

````markdown
{% capture out %}

```text
$ ping -c 1 192.0.2.80
[[64 bytes]] from 192.0.2.80: [[ttl=61]]
```

{% endcapture %}
{% capture notes %}

1. What the first marked piece means.
2. What the second one means.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}
````

#### Diagnosis pages (`kind: playbook`)

Template: [`templates/playbook.md`](../templates/playbook.md). A way through a
kind of trouble. Required: **The situation**, **The way through**, **Practise**,
**Check yourself**.

The case files are data: `_data/netcases.yml` holds the story, the hints and
the proof of each case, and `assets/data/net-cases/<id>.json` what each command
printed while that fault was active. To add a case, cause the fault, record
the same commands as in the other files, and write the entry. The same commands
must be there for every case, or an extra one would give the answer away.
`repairs` in the same file holds the commands that repair each fault of the lab.
They are shown after the reader has named the cause. Test them: `break`, the
commands, and then `netlab.sh check` must pass.

The four cases below them, in which somebody says "attack", are a set of their
own: `_data/guardcases.yml` and `assets/data/net-guard-cases/`, recorded in the
scene `suspicion` of `assets/labs/netguard.sh`.

The networks on `/networking/diagnosis/unseen-networks/` are in
`assets/labs/netcases.sh`. Each has a `story`, an `up` and a `check` function.
Test a change with `up`, `check` (must fail), the repair from the page, and
`check` again (must pass).

#### Case files

Any page can have such a desk. `{% include case-files.html %}` shows the
networking cases, and this one shows those of the lamp shop on
[When It Breaks](../_docs/distributed-systems/putting-it-together/when-it-breaks.md):

```liquid
{% include case-files.html data="dscases" src="ds-cases" level="4" %}
```

`data` is the file in `_data/`, `src` the folder in `assets/data/`, and `level`
the heading level of a case. A page may hold several desks. A set may bring some things of its own:

- `groups`: the menu, as a list of `[name, [ids of the recordings]]`
- `words`: what one recording is called (`one`, `many`), and the line that is
  shown before the first one (`empty`) and after the last one (`tryit`, in which
  `CAUSE` becomes the name of the cause; it is left out for a cause that has
  commands under `repairs`). For a cause with commands under `repairs`, `break`
  and `check` say what follows `netlab.sh break` and `netlab.sh check`
- `signs`: for each cause, what the reader *would* have seen if it were the right
  one. It answers a wrong choice, after the words "No. If that were the cause, "

The lamp shop is a program, `assets/labs/lampshop.py`. It plays one hour and can
be broken in thirteen ways. After a change in the shop or in the texts, run
`python3 scripts/check_ds_cases.py --write`. It plays all hours again, records
their screens, and checks that whatever a proof quotes in `backticks` really
stands on that screen.

### Mathematics lessons (`_docs/math/`)

Template: [`templates/lesson.md`](../templates/lesson.md). A lesson teaches one
idea of mathematics by hand: no program is needed to follow it, and the
reader works with paper and a pen. The model for voice and depth is
[`_docs/math/algebra-refresher/quadratics.md`](../_docs/math/algebra-refresher/quadratics.md).

Required sections, in this order:

| Section | What goes in it |
| --- | --- |
| **The problem** | A real situation with real numbers in which the obvious approach fails. Ends with the question of the lesson in bold. |
| **Building the idea** | At least two `### Step n:` headings. One idea per step, from a picture where one helps. A term is named after the reader has seen the thing. |
| **Where the formula comes from** (or **Why it works**) | The general derivation, each line with its reason. Ends with a "Rebuild, do not memorise" callout. |
| **Worked by hand** | At least three `### Example n:` headings, with less help each time. See below. |
| **What people get wrong** | Each mistake as people hold it, what is true, and *How to notice:* the check that exposes it. |
| **Your turn** | At least 8 problems (12 is usual), each followed by a folded solution. See below. |
| **In a paper** | A line from a published paper that uses the idea, with one of its numbers rebuilt. |
| **In code** (optional) | A short Python program with `if __name__ == "__main__":` and a small task. Nothing may depend on it. |

**The three examples.** All use the same four moves, in bold: **Asked.**
**Plan.** **Work.** **Close.** Example 1 is worked in full. In Example 2 the
reader does the middle steps, which are folded ("Your move: ... Then open.").
Example 3 is off the usual path: the method fails, or does not apply, or the
problem is not in textbook form. Its solution is folded and names **The wrong
turn** that most people take, with the check that exposes it. Half of the
teaching is in that example, so do not make it a third plain case.

**The problems.** Write each as `**3.**` at the start of a line and number them
through the section, under `### Warm-up`, `### In the wild` and `### Stretch`.
Use settings that the page has not used, and numbers that are not round. Each
solution is a `<details class="check" markdown="1">` with the work, a line
**Check.** that says which check was run and what it gave, and a line
`**Answer:** ...`. Include at least one "find the mistake" and one case that
has no solution, two solutions or too little information.

**Maths.** Set `math: true`. Write every formula as `$$...$$`: inside a
sentence it is set inline, and alone in a paragraph it is displayed. Break a
long chain into lines with `aligned`, because a display wider than the text
column has to be scrolled. Write absolute value as `\lvert x \rvert`. A bare `|`
in a formula starts a table in kramdown, and the validator refuses it.

**Figures.** A static figure is drawn by a function in
`scripts/math_figures/stage_NN.py` and included by name:

```liquid
{% include figure.html name="quadratics-parabola" caption="What to look at." %}
```

`python3 scripts/export_math_figures.py` writes the SVG files to
`_includes/figures/math/`, and CI fails when a file is not up to date. The
figures use the colour classes of the visuals, so they follow the theme. Look
at every new figure in the browser: labels that collide cannot be seen in the
code. A graph that the reader should move is a visual:
`{% include viz.html type="function-plot" family="quadratic" %}`
(families are listed at the top of `assets/js/viz/function-plot.js`).

**Every answer is computed twice.** For each lesson and practice page there is
a function in `scripts/math_answers/stage_NN.py`, registered with the page's
URL. It computes the numbers of the page again, and `says=` names the text
that the solution must contain:

```python
@page(S + "quadratics/")
def quadratics(a):
    a("E1", roots_are(2, -7, 3, 3, 0.5), says="The solutions are 3 and $$\\frac{1}{2}$$")   # a worked example
    a(4, roots_are(3, -5, -2, 2, -1 / 3), says="(a) $$x = 2$$ or $$x = -\\frac{1}{3}$$")   # problem 4
    a.words(12)                                    # problem 12 is an argument, nothing to compute
```

`python3 scripts/check_math.py` fails when a check is false, when the text is
not in that problem's solution, or when a numbered problem has no line. So a
number cannot be changed on the page alone.

**Papers.** Quote a paper's own sentence only when its wording has been
checked against the paper. Otherwise restate it and say "in today's notation".

**Lesson numbers.** The lessons are counted by stage in the order of
`_data/navigation.yml`: the eleventh lesson of Stage 14 is lesson 14.11. The
self-test, the mixed practice and the paper labs have no number (`numbering:`
in `_data/tracks/math.yml`). The number stands in the menu, in the lists of
the section pages and above the title, and "lesson 14.11" in the text becomes
a link when the site is built (`_plugins/lesson_numbers.rb`), so write it
without one. The validator refuses a number that does not exist. A lesson that
is put between two others changes all numbers after it: search for them.

### Practice pages (`kind: practice`)

Template: [`templates/practice.md`](../templates/practice.md). Three pages of
each Mathematics stage are practice pages: a **self-test** before the stage
(two problems per lesson, and a table from missed problems to lessons), the
**mixed practice** after it (problems from the whole stage, in no order and
without labels), and a **paper lab** (a published result rebuilt by hand).
Models: the three pages at the end of `_docs/math/algebra-refresher/`.

Only the problems are required: numbered `**1.**`, `**2.**`, ... through the
whole page, each followed by a folded solution. In the mixed practice every
solution opens with **Recognise it.**, the sign in the wording that gives the
kind of problem away, because choosing the tool is what that page trains. In
a paper lab, set the author's own words in quotation marks and say on the page
that everything else is the page's wording. Every problem needs its line in
`scripts/math_answers/`, as for lessons.

### Survey pages

Template: [`templates/survey.md`](../templates/survey.md). For "where things
stand" pages that report a moving field. Required: **Why it matters**, **The
mental model**, **Where things stand**, **Check yourself**, plus `as_of:` in
front matter. Mark each perishable fact with a dated callout:

```markdown
<div class="callout callout-dated" markdown="1">
**As of December 2026:** Kafka runs without ZooKeeper since 4.0.
</div>
```

The page shows "Checked <month year>" under its title. The validator warns
when `as_of` is more than a year old.

### List pages (`kind: list`)

Reading lists, glossaries and the learning map page. Only their links are
checked.

### Section pages (`index.md`)

Template: [`templates/section.md`](../templates/section.md). Front matter with
`layout: section` and an explicit `permalink:`, then one or two paragraphs
saying what order to read the children in and why. The layout lists the
children from `navigation.yml` with their descriptions, so don't repeat them.

## Front matter

```yaml
---
title: "Heap"                       # quote it if it contains a colon
description: One or two sentences: what the reader will be able to do. Shown on section pages and in search.
level: Beginner | Intermediate | Advanced   # marks the page as written to its template
time: 20 min                        # honest reading time, including the visual
prereqs:                            # URLs of pages this one builds on
  - /data-structures/trees/binary-tree/
next:                               # where to go after this page
  - /algorithms/graph/dijkstra/
requires:                           # third-party packages used by the examples
  python: [pandas]                  # import names
  rust: [serde+derive, tokio+full]  # crate, plus features
  go: [github.com/gin-gonic/gin]    # module paths
lab: llm                            # the page's program is one file of the project in assets/labs/llm/ (see below)
permalink: /languages/frameworks/go/gin/   # only for index.md, or to keep an old URL
kind: concept                       # only to override the kind the folder implies
papers: [lamport-1978]              # ids of the paper callouts on the page, same set
as_of: 2026-12                      # when the dated facts were last checked (survey pages must have it)
math: true                          # load KaTeX: $$x^2$$ inline, $$ on its own lines for display
---
```

`lab:` is for a project whose programs build on one another across pages, as in the capstone under
`/ai/capstone/`. Each page's complete program is one file of `assets/labs/<lab>/`, and later files import
earlier ones. `check_examples.py` puts `assets/labs/<lab>/` and `assets/labs/` on the import path when it runs
such a page, and `scripts/export_labs.py` (its `CAPSTONE` table) writes each file from its page, so add a new
file there. A program run with no arguments must be a rehearsal that needs no downloads and ends within the
time limit on one core.

Two YAML traps catch everyone: an unquoted value that contains a colon followed by a space is a YAML
error (the validator reports it, because Jekyll then silently renders the page
without a layout), and `level:` is what tells the validator to hold the page to
its template. `validate_content.py --strict`, which CI runs, fails on any page
without it.

## Writing so people learn

The reader is a capable person who hasn't met this idea before. The goal is
that they could explain it to someone else afterwards, and know when to use it.

- **Start from a situation, not a definition.** "You run the emergency room
  triage desk..." beats "A heap is a tree-based data structure that...". The
  definition lands better once the reader wants it.
- **Build the mental model in steps.** Each `### Step n` adds one idea to the
  previous one. If a step needs two new ideas, split it.
- **Show, then name.** Walk through an example, then give the term for what
  just happened.
- **Be concrete.** Real numbers, real systems, real error messages. "Postgres
  uses B-trees for its indexes" teaches more than "databases often use trees".
- **Say why, not only what.** Every cost in a table gets a reason. Every
  mistake in "Mistakes that bite" or "What people get wrong" says what goes
  wrong, and what is true or what to do instead.
- **Plain words, short sentences, active voice.** Define a term the first time
  it appears. Avoid filler ("It's important to note that", "In today's world",
  "robust", "seamless", "leverage"). Avoid chains of arrows or em-dashes; write
  the sentence.
- **Be honest about trade-offs.** The drawbacks and alternatives sections
  matter as much as the explanation. Say plainly when something is the wrong
  tool.
- **Check every claim you can.** Outputs, costs and behaviour should come from
  running the code or from the official documentation, not memory. If a fact
  depends on a version, name the version.
- **Use bold for the one phrase per paragraph the reader must not miss**, and
  little else. No exclamation marks.

## Code examples

### Complete programs

Every Python, Rust and Go block that defines an entry point is compiled and run
by `scripts/check_examples.py` (locally and in CI):

- Python: `if __name__ == "__main__":`
- Rust: `fn main()` or `async fn main()` (with `#[tokio::main]`)
- Go: `package main` with `func main()`

Blocks without an entry point (fragments, `_test.go` files, directory trees)
are not run, so keep them short and obviously partial. Show expected output as
comments, either on the line (`print(x)  # 42`) or as a block after the code.
The script checks that programs run, not that the comments are right, so
compare them yourself:

```bash
python3 scripts/check_examples.py --show _docs/path/to/page.md
```

Use fixed inputs and avoid timing or randomness in printed output. If a value
depends on timing, print a comparison (`fast: True`) instead of the number.

### Formatting

- Python: PEP 8, type hints on functions, 4 spaces.
- Rust: `rustfmt` style, edition 2021.
- Go: `gofmt` (tabs). Run `gofmt` on the block before committing.

### Code tabs

````html
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
...
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">
...
</div>
<div class="tab-panel" data-lang="go" markdown="1">
...
</div>
</div>
````

The blank lines around each fenced block matter: without them kramdown doesn't
parse the Markdown inside the `div`.

### Liquid gotchas

Jekyll runs Liquid over the whole page, code blocks included.

- `{{` or `{%` anywhere in a code block breaks the build. In Go and Rust this
  comes from literals like `[]Point{{1, 2}}` or `format!("{{}}")`. Put the inner
  values on their own lines, or restructure. The validator catches it.
- Inside a table, `\|` in a code span renders with the backslash. Write
  `<code>a &#124; b</code>` instead. The validator catches this too.

## Other components

```markdown
<div class="callout callout-tip" markdown="1">
**Rule of thumb:** ...
</div>
```

Callout variants: `callout` (neutral), `callout-tip`, `callout-warn`.

A recipe card (`<div class="recipe" markdown="1">` around a two-column table) sums
up a dynamic program or a greedy rule. See [Technique pages](#technique-pages-kind-technique).

Two ways that a reader can take stand side by side, and one below the other on a phone:
`<div class="roads">` around two `<div markdown="1">`, each with a title
(`<p class="road-name">`) and a numbered list of questions. A bullet point inside a
question says where its answer leads. See the map in
[The Whole Path](../_docs/algorithms/greedy/the-whole-path.md).

### Click exercises

```liquid
{% include drill.html id="ice-why" %}
```

The exercise with this id is in `_data/drills.yml`. There are four kinds:

| `kind` | The reader |
| --- | --- |
| `pick` | chooses the one line that is right. `[gap]` in `text` is filled with it |
| `flaw` | reads an argument, and finds the first line that is not true |
| `order` | builds an argument, one sentence after the other |
| `sort` | gives each line the group that it belongs to |

| Key | What it holds |
| --- | --- |
| `text` | what stands above the lines (optional, Markdown) |
| `ask` | the question |
| `lines` | the lines, each with `text` and `reply`. In `pick` and `flaw`, one of them has `right: true` |
| `done` | the last words, when it is solved. Say what the reader can take along to the next one |

The lines of an `order` exercise are written in a right order, and each one has an `id`.
`after` names the lines that it builds on. The reader may put them in any order that
respects this, so think about which lines are free. A line with a `reply` does not
belong in the argument at all. `mixed` is the order in which the page shows the lines.
If the lines are steps to take and not sentences of an argument, write two texts of
your own: `first` stands in the empty place before the first click, and `early` answers
a click that comes too early.

A `sort` exercise has `bins`, a short key and a name for each group (`old: Old news`).
Each line has the key of its group in `bin`, and two answers: `reply` for the right
group, and `hint` for a wrong one. The hint asks the next question. It never names the
group.

Concept pages use click exercises, too, one or two each. They belong in the middle of
"Building the idea", right after the step whose idea they need.

`assets/js/drill.js` makes the lines clickable, and remembers in the browser what is
solved. An empty `<p class="drill-score"></p>` near the top of a page shows the count.
Without JavaScript, the lines are a list, and the answers are folded.

```html
<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit
- ...
</div>
<div class="verdict-no" markdown="1">
### Poor fit
- ...
</div>
</div>
```

```html
<details class="check">
<summary>A question the reader should be able to answer now?</summary>
<p>The answer, with the reason.</p>
</details>
```

Write check-yourself questions that need the mental model, not recall: "what
happens if...", "why does the example...", "which would you choose when...".

Links between pages: `[Dijkstra](/algorithms/graph/dijkstra/)`. The site is
served from the domain root, so root-relative links work. Official
documentation links for Languages pages go in
`_data/language_references.yml`, not in the page.

## Papers

Papers live once in `_data/papers.yml`, keyed by first author's surname and
year (`lamport-1978`, `ongaro-2014`; add a letter for a second paper in the
same year). The entry holds the citation and the explanation:

```yaml
lamport-2001:
  title: "Paxos Made Simple"
  authors: "Leslie Lamport"
  year: 2001
  venue: "ACM SIGACT News"
  url: "https://..."            # the open version if there is one
  why: "One sentence: why a reader should care."
  tier: landmark                # optional: a paper the field was built on
  problem: |-
    What was stuck before this paper. Two to four sentences.
  idea: |-
    What it says: the mechanism or the argument, in plain words, with the
    paper's own key numbers. This is the longest note.
  impact: |-
    What it changed, what it got wrong or left out, and what came next.
  read: |-
    How to read it: which sections, what to skip, what to have beside you.
  tracks: [distributed-systems]
```

The four notes are Markdown. Write each paragraph on one line, with a blank
line between paragraphs. Every paper has all four: the validator rejects an entry
that is missing any of them.

How much to write depends on the paper. A landmark paper gets 250 to 350
words across the four notes. A minor one gets 100 to 250: a useful paragraph or two,
not a section. Rules for both:

- **Explain it to someone who will not read it.** After the card, the reader
  should know what the paper claims and why anyone cared.
- **Read the source.** Section numbers, table numbers, quotations and
  results must come from the paper, not from memory. If you cannot reach the
  paper, leave the specific out.
- **Say what it did not do.** The gap a paper left is usually why the next
  one on the page exists.
- **Tie it to the page.** "Step 6 on this page is the paper's condition
  P2c" is worth more than a general summary.

A page shows a paper with `{% include paper.html id="lamport-2001" %}`. The
card prints the notes, so the page needs no paragraph after it; add one only
for something specific to that page. Introduce a group of papers with a
sentence that says how they relate. List the same ids in the page's
`papers:` front matter; the validator checks the two match and that every id
exists. `paper-list.html` builds a track's reading list from the same data,
with the notes behind a disclosure, and `paper-timeline.html` its timeline.

## The glossary

Each track that has one keeps it in `_data/glossary/<track>.yml`:

```yaml
- term: "quorum"
  also: ["quorums"]            # other forms to match
  local: ["majority"]          # everyday words, matched only in the home page's section, where they win over another entry's use of the same word
  auto: false                  # optional: never matched automatically
  home: /distributed-systems/replication/quorums/
  definition: "One sentence a newcomer understands."
```

Rules: the `home` page defines the term in **bold** where it first explains
it, and the definition reads on its own. On every other page of the track,
`assets/js/glossary.js` underlines the term's first appearance and shows the
definition with a link home. For an everyday word that is only sometimes the
technical term, set `auto: false` and mark the technical uses by hand with
`{% include term.html t="key" %}`. Run
`validate_content.py --glossary-hints` to list bold phrases that might deserve
an entry.

## The learning map

`_data/tracks/<track>.yml` lists the track's columns (its sections and the groups
inside them, by the last part of their address) and its suggested routes, each a list of page URLs or `all`. The map
page (`{% include learning-map.html track="..." %}`)
draws every page in its column with lines from its `prereqs`, and remembers
which pages the reader has visited. The validator checks that every route
page exists and that `prereqs` never point forward in the reading order.

A route must be closed: if a page is on it, the pages in its `prereqs` are on it, too,
and before it. Otherwise the reader meets words that nobody has explained. A page that
doesn't fit either stays off the route, or the blurb says what to read first.

## Writing a visualization

A visual is a module in `assets/js/viz/<type>.js`. A page embeds it with:

```liquid
{% include viz.html type="heap" %}
{% include viz.html type="memory-model" scenario="rust-move" title="Moves and borrows" %}
```

Any extra parameter becomes a starting value for the field with that name.
Start from [`templates/viz-module.js`](../templates/viz-module.js).

### The idea

The module runs the **real** algorithm and records frames as it goes. A frame
is a description of the picture (a list of primitives) plus one sentence of
narration. The engine draws frames, tweens between them (primitives with the
same `id` glide to their new position), and provides play, step, scrub and
speed controls. Modules never touch the DOM.

### The module contract

```js
import { Recorder, inputError } from "./engine.js";

export default {
  title: "Binary heap",                 // shown above the stage
  size: [720, 360],                     // SVG viewBox width and height
  legend: [["active", "being moved"], ["done", "in place"]],  // or false
  code: ["line one", "line two"],       // pseudocode, or { key: [lines] }
  fields: [                             // inputs above the stage
    { name: "values", label: "Values", value: "5, 3, 8", size: 20 },
    { name: "k", label: "k", type: "number", value: 3 },
    { name: "mode", label: "Mode", type: "select", value: "min",
      options: [{ value: "min", label: "Min-heap", sets: { values: "1, 2" } }],
      keep: false },                    // keep: true = don't restart on change
    { name: "speed", label: "Speed", type: "range", min: 1, max: 9, value: 3,
      keep: true },                     // live: true = rebuild while dragging
    { name: "level", label: "Level", type: "select", value: "a", options: [...],
      keep: true, action: "redraw",     // a kept select may run an action on change
      when: { mode: "min" } },          // only shown while mode is "min"
  ],
  actions: [
    { id: "insert", label: "Insert", primary: true },
    { id: "crash", label: "Crash", when: { mode: "max" } },  // `when` works here too
  ],
  runLabel: "Build",                    // label of the button that calls setup
  layout: "wide",                       // narration under the stage, not beside it
  clickable: true,                      // stage clicks call act("click", ...)

  setup(params, options) {              // build the initial frames
    return { state, frames, code };     // code: optional key into `code`
  },
  act(id, state, params, options) {     // respond to an action button
    return frames;                      // mutate state in place
  },
};
```

- `setup` runs on load, on the run button, and when a select without `keep`
  changes. Throw `inputError("Plain message")` for bad input; it's shown as
  the caption instead of a stack trace.
- `act` is optional; without `actions`, there's just the run button. An
  action with id `run` or `reset` calls `setup` instead, and suppresses the
  automatic run button.
- `act` receives `options.frame`, the index of the frame on screen, for
  actions that work "from here" (drop the next message of a recorded run), and
  for clicks also `x`, `y` (viewBox units) and `target` (the id under the
  pointer). Every click must also be reachable from a button or a field.
- `configure(params)` is optional. It gets the parameters of the include and
  returns parts of the module to replace, such as `fields` or `size`, so one
  module can serve several pages.
- An action that redraws the same run (a display toggle, say) can set
  `frames.startAt = n` on the array it returns: the visual shows frame `n` instead
  of playing from the start. It can also set `frames.set = { field: value }`
  to move an input to match what it did (a click that picks a token also moves
  the slider that picks tokens), so the next rebuild keeps the choice.
  An action that continues a paused run (approving a step, say) sets
  `frames.playFrom = n` instead: the visual jumps to frame `n` and plays on.
- `code` must exist at module level for the pseudocode panel to appear. Keep
  lines under about 27 characters and avoid blank lines.

### Recording frames

```js
const rec = new Recorder(() => draw(state, view));   // draw returns the scene
rec.snap("The new value is smaller than its parent, so they swap.", {
  line: 3,              // highlighted pseudocode line (1-based)
  code: "insert",       // which block of `code` to show, if it's an object
  panels: [{ label: "Comparisons", value: 4, state: "warn" }],
});
return { state, frames: rec.frames };
```

`draw` is called at snap time, so mutate the state, then snap.

### Primitives

| Primitive | Fields |
| --- | --- |
| `node` | `id, x, y, shape: "circle" \| "rect", r` or `w, h`, `label, sub, subPos: "right", state` |
| `edge` | `id, x1, y1, x2, y2, arrow, bend, dashed, label, state` |
| `box` | `id, x, y, w, h, label` (drawn above the top-left corner), `variant: "outline"`, `state` |
| `text` | `id, x, y, text, size, anchor: "start" \| "middle" \| "end", variant: "muted" \| "pointer" \| "title" \| "mono", state, rotate` (degrees, about the anchor point) |
| `path` | `id, points: [[x, y], ...], closed, smooth, width, dashed, fill, arrow, state` |
| `dot` | `id, x, y, r, shape: "circle" \| "cross" \| "square", state` |
| `cell` | `id, x, y, w, h, value` (0 to 1, or -1 to 1 with `scale: "div"`), `label` (a heat-map cell) |

Any primitive takes `opacity`. Boxes also take `hatched: true` (waits and
pauses) and `dashed: true`.

Helpers exported by `engine.js`: `cellRow` (a row of array cells with
indexes), `pointer` (a labelled arrow above or below a cell),
`layoutBinaryTree`, `heapPosition`, `trimLine` (shorten an edge so it stops at
node borders), `parseNumbers`, `rng(seed)` (a seeded generator with `uniform`,
`int`, `chance`, `normal`, `choice`, `shuffle`: never use `Math.random`, so a
visual replays identically), `plot` (axes and scales, returns
`{ prims, sx, sy }`) and `bars` (a bar chart).

`dist.js` holds helpers for distributed systems visuals: `machine` (a node
that can be down, cut off or show a timer), `message` (a message in flight),
`lanes` and `span` (a time-lane diagram), `partition`, `logRow`, `kvTable`,
`ring`, `hash32` (a well-mixed string hash) and `Sim`, a seeded discrete-event
simulator with nodes, timers, crashes, restarts and partitions.
`raft-core.js` is a complete Raft cluster that several visuals share.

For dynamic programming, `dp-table` fills a table by a loop or by recursion,
with arrows to the fields it looks up. A new problem is one more entry in
`dp-problems.js`, picked with `problem="stalls"`: what a field means, which other
fields it needs, and in which order a loop may go.

For greedy rules, `break-it` lets the reader type a small example, and compares a rule
with a judge that tries everything. It also finds the smallest example on which the rule
loses. A new problem is one more entry in `break-games.js`, picked with `game="lift"`.
Add what its page says to `scripts/check_break_games.mjs`, which plays all the games.

For networking, `net-core.js` is a small IPv4 network with real routing, ARP,
switching, NAT and ICMP, and `packet-walk.js` draws a packet's way through it.
`scripts/check_net.mjs` tests it. Two visuals take their content from data, so a
new story needs no new code: `message-ladder` (who says what to whom, in
`ladders.js`) and `net-scene` (boxes and cables, in `net-scenes*.js`; a step can
`show` things that were in `hide` before).

### States and colours

The same colours mean the same thing on every visual:

| State | Meaning |
| --- | --- |
| `active` (amber) | being worked on right now |
| `compare` (rose) | being compared or checked |
| `done` (teal) | finished, in its final place |
| `path` (cobalt) | part of the answer or the route |
| `new` (violet) | just created or inserted |
| `warn` | an error, a conflict, something lost |
| `muted`, `ghost` | not relevant now, or gone |
| `red`, `black` | red-black tree colours |

### Layout tips

- The stage is about 520 px wide on a laptop, so a `720` wide viewBox is shown
  at roughly 0.7 scale. Use text sizes of 14 to 20 and labels of a few
  characters, or make the viewBox narrower (`memory-model.js` uses 560).
- Keep ids stable across frames so things move instead of blinking.
- Captions are full sentences that say **why** something happened, not just
  what ("8 is larger than its parent 5, so the heap order holds and we stop").
- Look at it. Take screenshots in light and dark themes at several steps.

### Testing a visual

```bash
bundle exec jekyll serve                       # terminal 1
node scripts/smoke_visuals.js /data-structures/trees/heaps/   # terminal 2
```

The smoke test presses every action, plays every trace to the end, tries every
option of every select (including those revealed by `when`), and fails on
console errors or error captions. It also clicks every line of every
[click exercise](#click-exercises), and expects an answer each time. It needs Playwright (`npm i -g playwright`).
An `inputError` caption is fine; a real exception is a failure.

To check a module's narration quickly without a browser, import it in Node
with `window` and `document` stubbed, call `setup` and `act`, and print the
captions.

## Checks to run before pushing

```bash
python3 scripts/validate_content.py --strict      # structure, nav, links between pages
python3 scripts/check_examples.py _docs/...       # compile and run the page's programs
npx markdownlint-cli2 "_docs/**/*.md"             # Markdown style
bundle exec jekyll build                          # the site builds
node scripts/smoke_visuals.js /path/              # if the page has a visual
node scripts/check_protocols.mjs                  # if you changed raft-core.js or paxos.js
node scripts/check_net.mjs                        # if you changed net-core.js
node scripts/check_break_games.mjs                # if you changed break-games.js
python3 scripts/check_tools.py                    # if you changed _data/nettools/ or _data/netcases.yml
python3 scripts/check_math.py                     # if you changed a Mathematics page (needs sympy)
python3 scripts/export_math_figures.py --check    # if you changed a figure of the Mathematics track
python3 scripts/check_ds_cases.py                 # if you changed lampshop.py or _data/dscases.yml
```

CI runs all of these (except the visual smoke test), plus a link check over the
built site. It does so for every commit of a pull request, so open a draft
early.

### How CI stays fast

- The programs are split over four machines, and each one runs as many at once
  as it has processors. The job `examples` then fails unless every program of
  every page ran exactly once.
- `scripts/example_seconds.json` lists how long the slow pages take, which makes
  the split even. A page that is missing there is run all the same. After adding
  several slow pages, download the `programs-*` reports of a run into one folder
  and write the list again:
  `python3 scripts/check_examples.py --join <folder> --save-seconds`
- Other programs run at the same time as yours. So a program must not depend on
  having the whole machine, a fixed port or a fixed file in `/tmp`.
- `scripts/check_rest.py` runs the smaller Python checks side by side. A new
  `scripts/check_*.py` or `scripts/export_*.py` is run without a change of the
  workflow. It must not write anything when it only checks. Packages that it
  needs go into `scripts/requirements.txt`.
- `_plugins/draw_once.rb` keeps the site build from drawing the menu again for
  every page.

## Checklist for a new page

1. Pick the page type and copy its template from `templates/` into `_docs/`,
   at the path that should become its URL.
2. Fill in the front matter: `title`, `description`, `level`, `time`,
   `prereqs`, `next`, and `requires` if examples use packages.
3. Add the page to `_data/navigation.yml` under its section, in learning order.
4. Write the sections in order. Write the complete program first, then the
   "Build it by hand" walkthrough from it. For DS&A pages, don't skip where it's
   used, when to use it, drawbacks, and what to use instead. For concept pages,
   add new terms to the track's glossary.
5. Write complete programs for every example and check their output with
   `check_examples.py --show`.
6. For topic pages, add or reuse a visual (see above) and include it under
   "Try it yourself". For Mathematics pages, draw the figures and write the
   page's function in `scripts/math_answers/`.
7. Add official documentation links to `_data/language_references.yml` for
   Languages pages.
8. Point related pages at the new one: add it to their `next:` lists or link
   to it from the text.
9. Run the checks above, look at the page in both themes, and open a PR.

## Cybersecurity exercises

Use the playbook format for a decision a defender has to make. Start with
a report, show how to reach a decision from evidence, and include a repair
and a test that required work still succeeds. Give readers a fresh case
under Practise with a folded worked solution. End with a drill that
explains the consequence of each choice.

Harbor uses synthetic records. The [lab](../assets/labs/harbor.py) is one
downloadable Python file. It creates its tables in memory on each run.
A session label such as a2 is a correlation ID and must never contain a
credential. Distinguish event time from arrival time, missing values from
zero and a possible disclosure from an observed transfer.

- Put each complete lab command on a line beginning with
  `python3 harbor.py`. Add the expected answer under the lesson's filename
  in [check_harbor.py](../scripts/check_harbor.py). For Python examples
  that import harbor use `lab: harbor` and a main guard.
- The case desk uses [_data/securitycases.yml](../_data/securitycases.yml)
  and [one file per case](../assets/data/security-cases/). Use the same
  evidence choices for every case. Include at least one observation
  distinguishing the answer from its closest alternative.
- Run `python3 scripts/export_harbor.py` after editing lab events, effects
  or export jobs. The browser exercises read the generated module. Check
  the corresponding lesson tables and worked solutions. Run
  `node scripts/check_security_visuals.mjs`, `python3 scripts/check_harbor.py`
  and the example checker after changing the fixtures.
