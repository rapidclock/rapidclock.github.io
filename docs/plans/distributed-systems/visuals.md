# Interactive visuals

Every page in the track except the closing survey has one interactive visual.
This file specifies each one precisely enough to build: what is on the stage,
which controls exist, what each control does, and which moments the captions
must explain.

There are 34 new modules and one existing module (`race`) that is reused. The
"Try it yourself" list on each page was written against these specs, so the
control names here and the bold names on the page must match.

## Rules shared by every module

These rules come from the existing engine (`docs/authoring.md`, "Writing a
visualization") and are restated here because they shape every spec below.

- **Frames, not live animation.** A module runs real logic and records frames.
  `setup` returns the opening trace. Each action button calls `act`, mutates
  the state and returns a short trace of 3 to 12 frames that ends on a resting
  frame. The reader can step and scrub every trace.
- **Run the real thing.** Each module implements the actual protocol in a few
  dozen lines (a real Raft election, a real Paxos acceptor, a real G-counter)
  and draws what happened. Nothing is a canned animation. The Python on the
  page and the JavaScript in the module implement the same rules, so they
  agree.
- **Deterministic.** Any randomness uses the seeded generator. The same clicks
  give the same pictures. A **Reset** action exists on every module with
  actions and restores the opening state.
- **Captions say why.** Every frame has one full sentence that explains the
  cause, not only the event. "S3 rejects the vote: it already voted for S1 in
  term 2" is right. "S3 rejects" is not.
- **Actions never crash.** An action that does not apply in the current state
  throws `inputError` with a plain sentence ("There is no leader to crash
  yet."). The smoke test presses every action in every order.
- **Messages travel.** A message is a small labelled token with a stable id.
  It is drawn at the sender in one frame, mid-way in the next and at the
  receiver in the third, so the engine's tween makes it glide. A dropped
  message stops mid-way, turns `warn`, and is gone in the next frame.

### Colour language for this track

The site's states keep their meaning. This is how the track uses them.

| State | Used for |
| --- | --- |
| `active` (amber) | the leader, the coordinator, the node or step acting now |
| `compare` (rose) | a message in flight, a value being checked, a candidate |
| `done` (teal) | committed, acknowledged, agreed, delivered |
| `path` (cobalt) | the second group, the second client, the other side |
| `new` (violet) | just written and not yet replicated or committed |
| `warn` | lost, stale, conflicting, double-charged, rejected |
| `muted` | cut off by a partition, or not involved in this step |
| `ghost` | crashed |

### Shared helpers

Most modules use the helper module `assets/js/viz/dist.js`, specified in
[site-features.md](site-features.md). It provides the ring layout for a
cluster, lanes for space-time diagrams, message tokens, the partition line,
log rows and a small deterministic simulation kernel. Sliders, click-on-stage
actions, the seeded generator and the plot helper are engine additions shared
with the AI track and are also listed there.

### Build priority

All 34 are wanted. If the build has to be staged, do them in this order.

| Tier | Modules | Why |
| --- | --- | --- |
| 1 | `raft`, `paxos`, `spacetime`, `quorum`, `majority`, `two-phase-commit`, `hash-ring`, `retry-storm`, `crdt`, `linearizability` | The ideas that are hardest to get from text |
| 2 | `store-buffer`, `bounded-buffer`, `cas-stack`, `rpc-retry`, `replication`, `replicated-log`, `fencing`, `cap-partition`, `isolation`, `partitioned-log`, `gossip`, `stream-window`, `durable-replay`, `truetime` | A picture helps a lot |
| 3 | `actors`, `availability`, `two-generals`, `clock-drift`, `byzantine-generals`, `partitioning`, `saga`, `distributed-txn`, `sim-explorer`, `cas-manifest` | Simple to build, or the text carries the idea |

## Concurrency on one machine

All five modules in this stage share one idea: **the reader is the scheduler**.
Each thread, core or actor has its own step button, nothing moves until a
button is pressed, and the caption says what that one step did. These modules
need only the engine. They do not use `dist.js`.

### `race` (existing)

Used on [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md)
with its default mode, and on [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md)
with `mode="mutex"`. No changes. The first page uses the unsafe and atomic
counter modes. The second uses the mutex mode and the two-lock scenarios,
deadlock and ordered.

### `bounded-buffer`

Used on [Waiting for a Condition: Semaphores and Condition Variables](pages/concurrency/waiting-and-signalling.md).

- **Purpose.** Show what a condition variable does, why a woken thread must
  check again, how a wake-up can be lost, and that a full buffer makes the
  producer wait.
- **Stage** (680 x 360). A buffer of two slots in the centre. A lock drawn as
  a padlock above it, labelled with its holder. One producer on the left and
  two consumers on the right, each a box showing its current line of
  pseudocode. Below the buffer, two waiting areas, "waiting for an item" and
  "waiting for room", and a strip labelled "woken, needs the lock".
- **Fields.** `recheck` select: while (default), if. `preset` select: Free
  play (default), Lost wake-up.
- **Actions.** **Step producer** (primary), **Step consumer 1**, **Step
  consumer 2**, **Reset**. Stepping a thread that cannot run (it is asleep, or
  waiting for a lock someone else holds) raises the usual `inputError`, with a
  sentence saying what the thread is waiting for.
- **Logic.** A real monitor, the same as the page's program: acquire, test the
  condition, wait (release the lock and sleep in one step), notify (move one
  sleeper to the woken strip), re-acquire. With `recheck: if` a woken consumer
  continues without testing again. In the Lost wake-up preset, release and
  sleep are two separate steps for the consumers.
- **Key frames.** A consumer finds the buffer empty and moves to the waiting
  area, and the padlock opens in the same frame. The producer's notify moves
  that consumer to the woken strip, and the caption says it is only eligible
  to run. The other consumer takes the item first. Then, under while, the
  first consumer tests again and returns to waiting (`done` caption: "It
  checked again, so nothing went wrong"). Under if, it takes from an empty
  buffer: the slot flashes `warn` and the module stops until Reset. Buffer
  full: the producer moves to "waiting for room", with a caption that names
  backpressure. Lost wake-up preset: the producer's notify finds the waiting
  area empty and fades out as `warn`, and the consumer then sleeps for ever.
- **Panels.** Items produced, items consumed, wake-ups sent, wake-ups that
  found nobody.
- **Stuck state.** When no thread can run, the caption says who is waiting
  for what, and every Step raises `inputError`.

### `store-buffer`

Used on [Memory Models: What Another Thread Can See](pages/concurrency/memory-visibility.md).

- **Purpose.** Show that with store buffers both threads can read 0 after both
  have written 1, an outcome no interleaving of the source lines allows, and
  that a fence removes it.
- **Stage** (680 x 340). Two cores side by side. Each shows its two-line
  program with a marker on the next instruction, a store buffer drawn as a
  short queue, and one register (`r0`, `r1`). Shared memory sits between
  them as two cells, `x` and `y`. Under the stage, a 2 by 2 grid of the four
  possible results, each cell lit once the reader has produced it.
- **Fields.** `mode` select: No buffers, Store buffers (default). `fence`
  select: Off, Fence after write. `preset` select: Two flags (default), Spin
  on a flag.
- **Actions.** **Step core 0** (primary), **Step core 1**, **Drain core 0**,
  **Drain core 1**, **Reset**. Drain on an empty buffer raises `inputError`. With
  the fence on, so does Step on a core whose own buffer holds something and
  whose next instruction is a read ("Core 0 may not read until its own write
  has reached memory").
- **Logic.** The model from the page's program. A write goes to the core's own
  buffer, or straight to memory in No buffers mode. Drain moves the oldest
  buffered write to memory. A read takes the newest matching value in the
  core's own buffer if there is one, and otherwise reads memory.
- **Key frames.** A write lands in the buffer as `new` while the memory cell
  still shows 0, with the caption "Core 0 believes x is 1. Nobody else can see
  that yet." A read of the other variable shows the value travelling from
  memory to the register. After both reads return 0 and both buffers drain,
  memory shows 1 and 1, both registers show 0, and the `0, 0` grid cell lights
  as `warn`. With the fence on, the `0, 0` cell can no longer be reached.
- **Spin on a flag preset.** Core 0 runs `while not done: pass` and core 1
  sets `done`. A `hoist` select (Off, On) models the compiler moving the read
  out of the loop. With it on, core 0's register is loaded once, core 1's
  write reaches memory, and core 0 keeps looping on its old copy. The caption
  names the cure on the page: make the flag atomic or guard it with a lock.
- **Panels.** Results seen so far out of the possible ones (3 in No buffers
  mode or with the fence, 4 with buffers).

### `cas-stack`

Used on [Atomics and Compare-and-Swap: Sharing Without Locks](pages/concurrency/atomics-and-cas.md).

- **Purpose.** Show the look, compute, commit loop, a failed compare-and-swap
  leading to a retry, and the ABA problem with its repair.
- **Stage** (680 x 360). In Stack mode: nodes A, B and C as boxes linked by
  arrows, a `head` box pointing at the top with a small version number beside
  it. Two thread panels, each listing what that thread has read so far ("saw
  head = A, below = B, version 0") and its next step. In Counter mode: one
  cell holding the counter, and the same two panels.
- **Fields.** `mode` select: Counter, Stack (default). `stamps` select: Off,
  Version stamps. `preset` select: Free play, ABA.
- **Actions.** **Step thread 1** (primary), **Step thread 2**, **Reset**. In
  Stack mode, `op1` and `op2` selects choose each thread's next operation:
  Pop, Push A, Push D.
- **Logic.** Real compare-and-swap on `head` (or on the counter). An
  operation is two steps, read then compare-and-swap, so the other thread can
  always be stepped in between. A popped node is marked freed and drawn
  `ghost`. With stamps on, every successful swap adds one to the version, and
  the comparison includes it. In the ABA preset thread 2 has a fixed queue of
  three operations, and each press of Step thread 2 runs one of them from
  start to finish.
- **Key frames.** Counter: both threads read 0, the first swap succeeds
  (`done`), the second fails (`warn`, caption "The counter is no longer the 0
  this thread saw. It throws its 1 away and reads again."), and the retry
  succeeds. ABA preset: thread 1 has already read and is paused. Three steps
  of thread 2 pop A, pop B and push A, with B turning `ghost`. Thread 1's swap
  then succeeds, and `head` points at the freed node: the arrow turns `warn`
  and the caption says the comparison saw the same name and could not see the
  three changes. With stamps on, the same step fails because the version is 3
  and thread 1 expected 0.
- **Panels.** Swaps tried, swaps that failed, current version.

### `actors`

Used on [Message Passing: Actors and Channels](pages/concurrency/message-passing.md).

- **Purpose.** Show that a mailbox turns concurrent requests into a single
  line, so the owner's state cannot be corrupted, and that the order of
  messages from different senders is still a race.
- **Stage** (680 x 340). An account actor in the centre showing its balance,
  with its mailbox drawn as a row of envelopes. A sender actor on each side
  with its list of messages still to send. Messages are tokens that travel
  from a sender into the mailbox.
- **Fields.** `preset` select: Deposits (default), Deposit and withdraw, Ask
  then act, Waiting on each other. `mailbox` select: Unbounded, Limit of 4.
  `speed` slider, sender messages per account step, 1 to 4, default 1.
- **Actions.** **Deliver from left** (primary) and **Deliver from right**
  move that sender's next message into the mailbox. **Handle next message**
  lets the account process the oldest one. **Reset**. Each is offered only
  when it applies: otherwise it raises the usual `inputError`.
- **Logic.** A real mailbox queue per actor, as in the page's program. Handle
  next message takes the oldest envelope and runs the account's handler to
  completion in one trace. With a limit, a send to a full mailbox leaves the
  token waiting at the sender.
- **Key frames.** Deposits: whatever order the reader chooses, the balance
  ends at the total, and the caption on the last message says why. Deposit
  and withdraw: the withdrawal handled first is refused (`warn`), and the
  caption says no data was damaged and the result still depended on order.
  Ask then act: the reply "balance is 50" travels back to the sender, the
  other sender's withdrawal is handled, and the first sender's withdrawal
  arrives too late. Waiting on each other: two actors each hold an unread
  request in their mailbox and a "waiting for reply" label, and every action
  except Reset raises `inputError`, saying who is waiting for whom. Unbounded mailbox with `speed` above 1: the row of
  envelopes grows off the stage, with a counter. Limit of 4: the senders
  wait.
- **Panels.** Balance, messages waiting, withdrawals refused.

## Foundations

### `availability`

Used on [Why Distribute, and What It Costs](pages/foundations/why-distributed.md).

- **Purpose.** Show that needing all machines makes a system worse than one
  machine, needing any makes it far better, and needing a majority sits in
  between and does not improve from 3 to 4.
- **Stage** (640 x 300). A row of up to 20 dots, one per machine. Below it, a
  strip of 52 cells, one per week of a simulated year. A marker moves along
  the strip.
- **Fields.** `machines` slider, 1 to 20, default 1. `reliability` select:
  99%, 99.9% (default), 99.99%. `rule` select: Need all, Need any, Need a
  majority.
- **Logic.** For each machine, draw outages for the year from the seeded
  generator so that total downtime matches the chosen reliability, with a mean
  outage of four hours. The system is down at an instant when the rule is not
  met. A week cell is `warn` when the system was down at any point in it.
- **Trace.** One frame per week, 52 frames. Dots that are down that week are
  `ghost`. The first week in which the system goes down gets a caption that
  names the machine and the rule, for example "Week 14: machine 7 is down for
  three hours. The system needs every machine, so it is down too."
- **Panels.** Each machine up (the setting). System up, computed from the
  formula on the page. Expected downtime per year. Downtime in this simulated
  year. The computed figure for a majority of 4 must come out lower than for a
  majority of 3, matching the page's table.
- **Must show.** 20 machines with Need all gives many red weeks. Three
  machines with Need any gives none at 99.9%.

### `two-generals`

Used on [Partial Failure and the Unreliable Network](pages/foundations/partial-failure.md).

- **Purpose.** Show that no number of acknowledgements makes both sides
  certain, because the sender of the last message never learns whether it
  arrived.
- **Stage** (640 x 320). Camp A on the left, camp B on the right, a valley
  between them. Under each camp, a belief list that grows by one line per
  delivered message.
- **Actions.** **Send messenger** (primary) sends the next message in the
  chain and delivers it. **Send and capture** sends the next message and loses
  it in the valley. **Reset**.
- **Logic.** Messages alternate direction: the plan from A, an
  acknowledgement from B, an acknowledgement of that from A, and so on. Each
  delivery adds one fact to the receiver's list ("B has the plan", "B knows
  that I know B has the plan"). The sender of the most recent message always
  shows a final line in `warn`: "I cannot tell whether my last messenger
  arrived."
- **Panels.** Would A attack? Would B attack? Each reads "not safe" with the
  reason, whatever the reader does.
- **Key captions.** After a captured acknowledgement: "A sees exactly what it
  would see if the plan itself had been captured. It cannot tell the two
  apart." After six rounds, further sends throw the input error "Six rounds is
  enough to see the pattern. The last messenger is always in doubt."

### `rpc-retry`

Used on [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md).

- **Purpose.** Show that a retry after a lost reply runs the operation twice,
  that an idempotency key prevents it, and that the key must be saved in the
  same transaction as the effect.
- **Stage** (680 x 340). Three lanes drawn left to right as client, network
  and server. The server box shows the account's charges as a list and the
  idempotency table as rows of `key: result`.
- **Fields.** `fault` select: None, Drop the request, Drop the reply, Crash
  after charging and before saving the key. `key` select: No key, Idempotency
  key, Key saved atomically with the charge.
- **Actions.** **Send** (primary) sends the charge once with the chosen fault.
  **Retry** resends the same request with no fault. **Reset**.
- **Trace for Send.** Request token leaves the client. Depending on the
  fault: it is lost in the network lane; or it arrives, the server charges
  and replies, and the reply is lost; or the server charges and then turns
  `ghost` before writing the key row, then restarts. The client's timer bar
  fills and the caption reads "The client has heard nothing. It cannot tell
  which of these happened."
- **Trace for Retry.** With no key, the server charges again and the second
  charge is `warn`. With a key that is in the table, the server returns the
  stored result and the caption says so. With a key and the crash fault, the
  key row is missing, so the server charges twice. With the atomic option,
  the crash rolls back the charge and the key together, so the retry charges
  once.
- **Panels.** Requests sent. Charges made (turns `warn` at 2).

## Time and order

### `clock-drift`

Used on [Why You Cannot Trust the Clock](pages/time/physical-clocks.md).

- **Purpose.** Show drift, the sawtooth that synchronization produces, a
  write lost because the later write got the earlier timestamp, and how an
  asymmetric network fools NTP.
- **Stage** (680 x 340). A plot with true time on the horizontal axis and
  clock error in milliseconds on the vertical axis. One line for server A
  (runs fast) and one for server B (runs slow). Under the plot, a single
  register box showing the stored value and its timestamp.
- **Fields.** `sync` select: No sync, NTP sync. `network` select: Symmetric,
  Asymmetric (slow replies). Drift is fixed and exaggerated so the effect is
  visible in a few seconds: A gains 40 ms per second, B loses 30 ms per
  second.
- **Actions.** **Run 10 seconds** (primary) advances time. **Write via A**
  and **Write via B** stamp a write with that server's clock and apply
  last-write-wins to the register. **Reset**.
- **Logic.** NTP sync runs every 4 seconds using the four-timestamp exchange
  from the page and steps the clock by the computed offset. With the
  asymmetric network, the reply takes longer than the request, so the
  computed offset is wrong by half the difference, and the panel shows the
  estimate next to the true offset.
- **Key frames.** A write via A followed by a later write via B whose
  timestamp is smaller: the register keeps A's value, B's write is `warn`,
  and the caption reads "B's write happened later, but B's clock is behind,
  so its timestamp is smaller and last-write-wins throws it away."
- **Panels.** Clock A error. Clock B error. Gap between them. With NTP on:
  estimated offset and true offset.

### `spacetime`

Used on [Lamport Clocks and Happens-Before](pages/time/lamport-clocks.md) with `mode="lamport"`
and on [Vector Clocks and Detecting Conflicts](pages/time/vector-clocks.md) with `mode="vector"`.

- **Purpose.** The standard space-time diagram, with the reader able to step
  through events, compare any two, and add messages.
- **Stage** (700 x 340). Three horizontal lanes labelled P1, P2 and P3. Events
  are dots on the lanes. Messages are diagonal arrows from a send dot to a
  receive dot. The default scenario has ten events and three messages and
  includes one receive whose Lamport counter jumps by more than one, and at
  least two pairs of concurrent events whose Lamport numbers differ.
- **Fields.** `mode` select: Lamport, Vector. Changing it keeps the same run
  and relabels the events. `order` select: Off, Total order (Lamport mode
  only).
- **Actions.** Click an event to select it. Clicking a second event compares
  the two. **Add message** draws a new message between the two selected events
  if they are on different lanes and the arrow would point forward in time.
  **Reset**.
- **Trace on load.** One frame per event in a valid execution order. The
  event's label appears as it is computed: a number in Lamport mode, a vector
  such as `[2,1,0]` in vector mode. Pseudocode shows the three rules and the
  highlighted line follows the rule being applied. On the jump, the caption
  reads "P3 was at 1. The message carries 4. It takes the larger and adds one,
  so it jumps to 5."
- **Compare.** The two events turn `compare`. If one happened before the
  other, the chain of arrows and lane segments that connects them turns
  `path`. If not, both get a dashed outline and the panel says "Concurrent".
  In vector mode the panel lists the two vectors entry by entry with a tick or
  cross per entry and the verdict. In Lamport mode the panel shows both
  numbers and, for a concurrent pair, adds "The numbers differ, but neither
  event could have influenced the other."
- **Total order.** Each event gains a small rank badge in `(counter, id)`
  order, and a strip under the stage lists the events in that order.
- **Add message.** All labels after the new receive are recomputed and the
  changed ones flash `new`. Pairs that were concurrent and are now ordered
  are named in the caption.

### `truetime`

Used on [Hybrid Clocks and TrueTime](pages/time/hybrid-clocks.md).

- **Purpose.** Show that a timestamp is an interval, that waiting out the
  interval guarantees order, and how a hybrid logical clock behaves when a
  fast node talks to a slow one.
- **Stage** (700 x 340). A true-time axis. Two rows, one per data centre.
  Each transaction is drawn as a band from earliest to latest with a tick at
  its chosen timestamp.
- **Fields.** `mode` select: TrueTime, HLC. `commit_wait` select: Off, On.
  `uncertainty` slider, 1 to 10 ms, default 7. `error` slider, the amount by
  which data centre 2's clock runs behind, 0 up to the uncertainty.
- **Actions (TrueTime).** **Run T1** commits in data centre 1. **Run T2**
  starts in data centre 2 after T1 has replied. **Reset**.
- **Logic.** T1 picks the latest edge of its band as its timestamp. With
  commit wait off it replies at once. With commit wait on it holds its reply
  until the earliest edge of the current band has passed the timestamp, drawn
  as a hatched "waiting" segment. T2 starts only after T1's reply.
- **Key frames.** Wait off with an error above zero: T2's timestamp is
  smaller than T1's although T2 started after T1 finished. Both ticks turn
  `warn`. Wait on: T2's band lies wholly to the right of T1's tick, whatever
  the error slider says.
- **HLC mode.** Two nodes, each showing physical time, `l` and `c`. Actions:
  **Local event on fast**, **Local event on slow**, **Send fast to slow**,
  **Send slow to fast**. On a receive from the fast node, the slow node's `l`
  jumps to the sender's and `c` becomes the sender's plus one. The caption
  explains which of the three cases in the page's rules applied.
- **Panels.** T1 timestamp. T2 timestamp. Commit wait in ms. In HLC mode: the
  gap between `l` and physical time on the slow node.

## Replication

### `replication`

Used on [Leader and Follower Replication](pages/replication/leader-follower.md).

- **Purpose.** Show replication lag, stale reads, lost acknowledged writes on
  failover, and split brain.
- **Stage** (700 x 360). A client on the left. A leader and two followers,
  each with a log row of numbered cells. A crown marks the leader.
- **Fields.** `mode` select: Asynchronous, Semi-synchronous. `lag` slider, 0
  to 3 writes of delay on follower 2. Follower 1 always lags by at most one.
- **Actions.** **Write** (primary). **Read from leader**. **Read from
  follower 2**. **Crash leader**. **Revive old leader**. **Reset**.
- **Logic.** In asynchronous mode the leader appends, acknowledges the client,
  and ships entries afterwards. In semi-synchronous mode it waits for one
  follower before acknowledging. Acknowledged entries carry a tick. Crash
  leader promotes the follower with the longest log. Revive old leader brings
  the old leader back still believing it leads.
- **Key frames.** A read from follower 2 that returns an older value, in
  `warn`, with the caption "This follower has not received write 4 yet."
  After a crash in asynchronous mode: acknowledged entries that the new leader
  lacks are struck through in `warn` and counted. After revive: two crowns,
  and a write sent to each produces two different logs; the caption names it
  split brain and points to fencing.
- **Panels.** Acknowledged writes. Acknowledged writes lost.

### `linearizability`

Used on [Consistency Models](pages/replication/consistency-models.md).

- **Purpose.** Let the reader check a history by hand the way a checker does:
  put one point inside each operation's bar so that the points, read left to
  right, make sense for a single register.
- **Stage** (700 x 320). Three client lanes. Each operation is a bar from
  call to return labelled `write(1)` or `read -> 0`.
- **Fields.** `example` select: Stale read, Read your writes violated, Legal
  overlap, Concurrent writes.
- **Actions.** **Check** (primary). **Fix the last read** cycles the final
  read's value through the possible values. Bars can be dragged sideways by
  their ends, within their lane and without crossing neighbours. **Reset**.
- **Trace for Check.** A depth-first search, one frame per decision. It picks
  an operation whose bar starts before every unplaced bar ends, drops a dot
  in it, applies it to the register shown at the top, and continues. A read
  that returns something other than the register's value turns `warn` and the
  search backs up. Success: all dots turn `done`, joined by a line, with the
  caption "This order explains every result." Failure: the bar no order can
  satisfy turns `warn`, with a caption that states the reason, for example
  "This read began after write(1) had returned, so it must see 1. It
  returned 0."
- **Must show.** "Read your writes violated" is not linearizable. "Legal
  overlap" is, in one order and not the other.
- **Panels.** Orders tried. Verdict.

### `cap-partition`

Used on [CAP and PACELC](pages/replication/cap-and-pacelc.md).

- **Purpose.** Make the choice during a partition physical: refuse or
  diverge.
- **Stage** (640 x 340). Three nodes in a triangle, each showing its value
  and version, each with a small client beside it.
- **Fields.** `mode` select: CP (majority required), AP (always answer).
  `cut` select: One node alone, All three apart.
- **Actions.** **Partition**. **Heal**. **Write on side A** and **Write on
  side B** (side A is the larger side). **Read on side A**, **Read on side
  B**. **Reset**.
- **Logic.** CP: a write or read succeeds only on a side that holds a
  majority. Otherwise the client gets an error token in `warn` and the
  caption reads "This node cannot reach a majority, so it refuses and stays
  consistent." AP: every node accepts. After writes on both sides the values
  differ and both are marked `warn` as a conflict.
- **Heal.** CP: the lone node copies the newer version and turns `done`. AP:
  the conflict panel shows both values and the caption says something must
  choose, with links in the page text to version vectors and CRDTs.
- **Must show.** With all three apart in CP mode, every write fails.
- **Panels.** Requests refused. Conflicting values.

### `quorum`

Used on [Quorums and Leaderless Replication](pages/replication/quorums.md).

- **Purpose.** Show why `R + W > N` forces a read to meet the latest write,
  and what happens when it does not.
- **Stage** (640 x 360). Five replicas in a ring, each showing `value@version`.
  A client in the centre.
- **Fields.** `n` slider 3 to 5, default 5. `w` slider 1 to N, default 3.
  `r` slider 1 to N, default 3. `repair` select: Read repair off, Read repair
  on.
- **Actions.** **Write** (primary) sends to all live replicas; the first W to
  answer, chosen by the seeded generator, are the write set and turn `done`
  with the new version. The others receive nothing, which stands for replicas
  that are slow. **Read** contacts R random live replicas, outlined in `path`,
  and returns the highest version among them. Click a replica to take it down
  or bring it back. **Reset**.
- **Key frames.** After a read, replicas in both sets get a double outline
  and the caption counts them: "The write reached 3 and the read asked 3.
  With only 5 replicas they must share at least one." With `W = 2, R = 2`,
  a read that misses both written replicas returns the old version in `warn`:
  "No replica in this read saw the write."
- **Read repair.** After a read, stale replicas in the read set receive the
  newest version and flash `new`.
- **Down replicas.** A write or read that cannot reach enough replicas fails
  with a caption that states how many are needed and how many are up.
- **Panels.** `R + W` against `N`, with the verdict "overlap guaranteed" or
  "overlap not guaranteed". Stale reads so far.

### `crdt`

Used on [CRDTs: Merging Without Coordination](pages/replication/crdts.md).

- **Purpose.** Show merging that gives the same answer whatever the order and
  however often it runs, next to a naive merge that does not.
- **Stage** (680 x 340). Two replica cards, A and B, with a sync arrow between
  them. Each card shows the visible value in large type and, in a panel that
  can be opened, the internal state.
- **Fields.** `mode` select: Counter (G-counter), Naive counter, Set
  (add-wins OR-set). `internals` select: Hidden, Shown.
- **Actions (counter modes).** **+1 on A**, **+1 on B**, **Sync** (merges
  both ways), **Sync A to B only**, **Reset**.
- **Actions (set mode).** **Add milk on A**, **Add milk on B**, **Remove milk
  on A**, **Remove milk on B**, **Sync**, **Reset**.
- **Logic.** G-counter: one count per replica, merge takes the entry-wise
  maximum, value is the sum. Naive counter: a single integer; sync adds the
  other side's number, so a second sync double counts, and the alternative
  shown in the caption (take the larger) loses counts. OR-set: every add
  creates a unique tag, a remove deletes only the tags that replica has seen,
  merge unions the tags and the tombstones.
- **Key frames.** Sync twice in counter mode: the second sync changes nothing
  and the caption says the merge is idempotent. Set mode with a remove on A
  and a concurrent re-add on B: after sync the item is present on both,
  because B's new tag was never seen by A's remove.
- **Panels.** Value on A. Value on B. True number of increments, for
  comparison in counter modes.

## Consensus

### `majority`

Used on [Consensus: The Problem](pages/consensus/the-problem.md) and, with
`mode="flexible"`, on [Consensus After Raft](pages/consensus/after-raft.md).

- **Purpose.** Let the reader discover that two majorities always share a
  node, and in flexible mode that only the election quorum and the commit
  quorum need to overlap.
- **Stage** (640 x 340). N nodes in a ring.
- **Fields (default mode).** `nodes` slider 3 to 7, default 5. `size` slider,
  the group size, default 3. `scenario` select: Free play, Split vote.
- **Interaction.** Click a node to cycle it through no group, group 1 (teal),
  group 2 (blue) and both (split fill). The module refuses to add a node to a
  group that is already at its size.
- **Panels.** Nodes in common. Failures tolerated, which is `N - size` when
  two groups of that size must overlap and "none: groups can miss each other"
  when they need not. With 4 nodes and groups of 3 this reads 1, the same as
  for 3 nodes and groups of 2.
- **Key frames.** Two full groups with no common node: both turn `warn` and
  the caption reads "These two groups could each make a decision without
  either knowing about the other." Two full groups that overlap: the shared
  node pulses and the caption reads "This node would tell the second group
  what the first decided."
- **Split vote scenario.** Three acceptors and three proposers with values
  red, green and blue. Each acceptor takes the first proposal to arrive. The
  seeded delivery order gives one vote each. Caption: "Nobody has a majority
  and nobody may change their vote. The system is stuck." A second run where
  one proposer wins two votes and then its acceptor crashes shows the other
  failure: nobody can tell what was chosen.
- **Flexible mode.** Sliders `q1` (election quorum) and `q2` (commit quorum)
  replace `size`. Group 1 is an election quorum of size `q1` and group 2 a
  commit quorum of size `q2`. The panel shows `Q1 + Q2` against `N` and the
  verdict. Click with shift, or use the **Take down** action on a selected
  node, to fail nodes; the panels then show "Can commit?" and "Can elect a
  leader?" for the nodes still up.

### `paxos`

Used on [Paxos: Agreeing on One Value](pages/consensus/paxos.md).

- **Purpose.** Step through single-decree Paxos, message by message, in the
  four situations that explain it.
- **Stage** (720 x 380). Proposers P1 and P2 on the left, each showing its
  ballot and the value it wants. Acceptors A1, A2 and A3 on the right, each
  with two fields: `promised` and `accepted (ballot, value)`. A "chosen" box
  at the top that stays empty until a value is accepted by a majority.
- **Fields.** `scenario` select: One proposer, Late rival, Crash mid-accept,
  Duel. `backoff` select: Off, Random backoff (Duel only).
- **Actions.** The trace on load plays the whole scenario. **Drop next
  message** removes the next message that would be delivered from the current
  frame and recomputes the rest of the run. **Reset**.
- **Pseudocode panel.** The proposer's two phases and the acceptor's two
  handlers, as on the page. The highlighted line follows each message.
- **Scenarios.** P1 wants red and P2 wants blue. The runs must match Step 6
  and the program output on the page.
  - One proposer: prepare(1) to all, three promises, accept(1, red), three
    accepted. The chosen box fills on the second accepted.
  - Late rival: P1 gets red chosen. P2 prepares with ballot 2, and the
    promises carry `(1, red)`. Caption: "P2 wanted blue, but a promise
    reports an accepted value, so P2 must propose red."
  - Crash mid-accept: P1 prepares with ballot 1 at a1 and a2. Its accept(1,
    red) reaches only a1, then P1 turns `ghost`. Red is on one acceptor and
    is not chosen. P2 prepares with ballot 2 at a2 and a3, which have
    accepted nothing, so P2 is free to propose blue and gets it chosen. A
    late accept(1, red) arrives at a2 and is refused. P1 returns, prepares
    with ballot 3 at a1 and a2, hears `(1, red)` and `(2, blue)`, and must
    propose blue. Caption on the last step: "The highest ballot reported is
    2, so P1 has to finish P2's work."
  - Duel: P1 prepare(1), P2 prepare(2), P1's accept is refused, P1
    prepare(3), P2's accept is refused, and so on for four rounds, with the
    ballots climbing and the chosen box empty. With random backoff, one
    proposer waits long enough for the other to finish.
- **Rejections.** A refused message bounces back as a `warn` token with the
  acceptor's promised ballot, and the caption gives the comparison.
- **Invariant panel.** "Values ever chosen", which must never list two
  different values whatever the reader drops.

### `replicated-log`

Used on [From One Value to a Replicated Log](pages/consensus/replicated-log.md).

- **Purpose.** Show state machine replication: same commands, same order,
  same state.
- **Stage** (720 x 380). Three replicas side by side. Each has a log row of
  slots and, under it, a small key-value table that is its state machine. An
  "applied up to" marker sits under each log.
- **Fields.** `dedup` select: Deduplication on, Deduplication off.
  `determinism` select: Deterministic commands, Non-deterministic command.
- **Actions.** **Send command** (primary) sends the next command from a fixed
  list such as `set x 1`, `incr x`, `set y 5`, `incr x`. **Duplicate last
  command** resends the previous command with the same client id and sequence
  number. **Pause replica 3** and **Resume replica 3**. **Reset**.
- **Trace for a command.** The slot turns `new` on the leader, the entry
  travels to the followers, the slot turns `done` once two replicas hold it,
  then each replica's marker advances and its table updates.
- **Key frames.** Paused replica: its log and table stop while the others
  move on; on resume, it applies the missing slots in order and its table
  ends identical. Duplicate with deduplication on: the slot is filled and
  marked "skipped: already applied" on every replica. With deduplication off:
  `incr x` runs twice and the caption says the retry was applied twice
  everywhere, consistently and wrongly. Non-deterministic command: `set t
  now()` gives three different values and the tables turn `warn`.
- **Panels.** Slots committed. States identical: yes or no.

### `raft`

Used on three pages, with `scenario="election"` on
[Raft: Electing a Leader](pages/consensus/raft-leader-election.md),
`scenario="replication"` on
[Raft: Replicating the Log Safely](pages/consensus/raft-log-replication.md) and
`scenario="stale-read"` on
[Raft in Production](pages/consensus/raft-in-production.md).

This is the most important visual in the track and the largest. One module
runs a real Raft implementation on the `dist.js` simulation kernel. The
scenarios choose the cluster size, the starting state and which actions are
offered.

- **Stage** (720 x 420). Servers in a ring. Each server shows its role as a
  label and colour (follower plain, candidate `compare`, leader `active`),
  its term, who it voted for, and an arc around it that drains as its
  election timeout runs down. Next to each server, its log as a row of cells
  with the term number in each cell and a colour per term. A marker shows the
  commit index. Messages are tokens: `RequestVote`, `vote`, `AppendEntries`,
  `ok`, `reject`.
- **Time.** The kernel advances in ticks. **Step** in the engine moves to the
  next interesting event (a timeout, a delivery), not the next tick, so no
  frame is idle.
- **Common actions.** Click a server to select it, then **Crash**,
  **Restart**. **Partition** cuts the selected servers off from the rest.
  **Heal**. **Reset**.

Scenario `election` (five servers):

- **Play** (primary) runs from a cold start until a leader has sent one round
  of heartbeats.
- **Force split vote** sets two followers' timeouts to expire on the same
  tick. Each votes for itself, the other three split, nobody wins, both time
  out again with new random timeouts and one wins the next term.
- **Captions to get right.** A vote granted: "S3 has not voted in term 2 and
  S1's log is at least as up to date, so it grants its vote." A vote refused:
  "S4 already voted for S1 in this term. One vote per term." The restarted
  old leader: "S2 still believes it leads term 1. The heartbeat carries term
  2, which is higher, so S2 steps down." Isolated servers: their terms climb
  on each failed election, and on heal the caption notes that their higher
  term forces a new election, which leads into pre-vote on the production
  page.
- **Panels.** Current term. Leader. Elections held.

Scenario `replication` (five servers):

- **Send command** (primary) appends to the leader, replicates, and commits
  when a majority holds the entry. The commit marker moves and the cells turn
  `done`.
- `preset` select: Fresh cluster, Diverged logs, Figure 8.
- **Diverged logs** loads the exact logs from the top of the page onto the
  leader and two of the followers. The other two followers match the leader. The repair
  trace shows each `AppendEntries` with its `prevLogIndex` and `prevLogTerm`,
  the follower's check in `compare`, the rejection, the leader stepping
  `nextIndex` back, and then the overwrite, with conflicting entries turning
  `warn` before they are replaced.
- **Figure 8** replays the scenario from the Raft paper in five stages, with a
  **Next stage** action. The entry from term 2 that sits on a majority and is
  then overwritten must be shown, followed by the variant in which the leader
  first commits an entry from its own term, after which the old entry is
  safe. Caption: "A leader counts replicas only for entries from its own
  term. Older entries become committed along with them."
- **Election restriction.** Crashing the leader with the diverged preset
  shows a candidate with a short log being refused: "S5's last entry is from
  term 2. Mine is from term 3. I will not vote for a log that is behind
  mine."
- **Panels.** Commit index. Entries committed. Entries overwritten.

Scenario `stale-read` (three servers, a client attached to the leader, one
committed value `x = 1`):

- **Partition leader** isolates the leader. The other two elect a new leader,
  and a second client writes `x = 2` through it.
- **Read (local)** on the old leader returns `x = 1` in `warn`. Caption: "The
  old leader has not heard that it was replaced, so it answers from its own
  state."
- **Read (ReadIndex)** makes the old leader send a heartbeat round first. No
  majority answers, so it refuses the read.
- `scenario` select also offers **Membership** and **Disruptive server**.
  - Membership: a cluster of three moving to a different three. **Swap two at
    once** switches configuration on each server as the message reaches it
    and pauses on the frame where an old majority and a new majority exist
    with no server in common, both outlined, in `warn`. **One at a time**
    adds and removes single servers and the panel shows that every pair of
    majorities overlaps at each step.
  - Disruptive server: one server of five is partitioned and returns.
    `prevote` select: Off, On. Off: it returns with a much higher term and
    deposes a healthy leader. On: its pre-vote is refused because the others
    still hear from the leader, its term never rose, and nothing is
    disturbed.

### `fencing`

Used on [Locks, Leases and Fencing Tokens](pages/consensus/locks-and-leases.md).

- **Purpose.** Show that a lease alone cannot stop a paused client from
  writing after its lease expired, and that a fencing token checked by the
  storage can.
- **Stage** (720 x 360). Four lanes on a shared time axis: lock service,
  client 1, client 2, storage. A lease is a bar on the lock-service lane with
  its holder's name and token number. A pause is a hatched block on a client
  lane. Storage shows its value and the highest token it has seen.
- **Fields.** `fencing` select: Off, On. `lease` slider, 2 to 10 seconds,
  default 4. `check` select: No check, Check lease before write.
- **Actions.** **Client 1 takes the lease** (primary). **Pause client 1**
  starts a pause that lasts 6 seconds. **Client 2 takes the lease and
  writes**. **Resume client 1** makes it carry on and write. **Reset**.
- **Key frames.** Fencing off: client 1's late write lands after client 2's
  and overwrites it; both writes turn `warn`; the caption reads "Client 1
  still believes it holds the lease. Nothing told it otherwise while it was
  paused." Fencing on: storage compares token 33 with its highest seen, 34,
  and rejects; the caption gives the comparison. Check before write, fencing
  off: the pause is placed between the check and the write, the check passes,
  and the write is still late.
- **Lease length.** A short lease expires even during a small pause. A long
  lease with a crashed holder shows client 2 waiting for the whole bar.
- **Panels.** Writers that believed they held the lock at the same time.
  Stale writes accepted. Stale writes rejected.

### `byzantine-generals`

Used on [Byzantine Faults: When Nodes Lie](pages/consensus/byzantine-faults.md).

- **Purpose.** Show why three generals cannot tolerate one traitor and four
  can.
- **Stage** (680 x 380). The commander at the top and lieutenants in a row
  below. Each lieutenant has an inbox listing what it heard: the commander's
  order and each other lieutenant's report of that order. Each loyal
  lieutenant shows its decision, the majority of its inbox.
- **Fields.** `generals` select: 3, 4, 7. The seven-general case runs the
  two-round algorithm and shows only each lieutenant's final tally, not every
  message.
- **Interaction.** Click a general to toggle traitor, drawn in `warn`. For a
  traitor, a small table appears with one cell per recipient; clicking a cell
  flips what the traitor tells that recipient between attack and retreat.
  **Run** (primary) plays the rounds. **Reset**.
- **Key frames.** Three generals: with lieutenant 2 lying, lieutenant 1's
  inbox reads "commander: attack, L2 says: retreat". With the commander
  lying, the reader can arrange the identical inbox. A **Compare** panel
  places the two inboxes side by side with the caption "Lieutenant 1 sees the
  same thing in both worlds, so it cannot know whom to trust." Four generals,
  one traitor: the loyal lieutenants' decisions always match, shown in
  `done`. Four generals, two traitors: decisions can differ, shown in `warn`.
- **Panels.** Traitors. Tolerated with this many generals, `(n - 1) / 3`
  rounded down. Loyal lieutenants agree: yes or no.

## Scaling out

### `partitioning`

Used on [Partitioning: Splitting Data Across Machines](pages/scaling/partitioning.md).

- **Purpose.** Compare range and hash partitioning, and show how many keys
  move when a node is added under each scheme.
- **Stage** (680 x 340). A stream of 60 key chips at the top that drop into
  four (then five) buckets. Each bucket shows its count as a bar.
- **Fields.** `scheme` select: Range, Hash mod N, Fixed slots. `keys` select:
  Timestamps, Random user ids. `hot` select: Off, One hot key.
- **Actions.** **Run** (primary) drops the keys. **Add a node** adds a fifth
  bucket and moves keys. **Reset**.
- **Logic.** Range uses fixed boundaries, so timestamp keys from the current
  hour all land in the last bucket. Hash mod N uses a real hash. Fixed slots
  maps each key to one of 64 slots and each slot to a node; adding a node
  hands it a fifth of the slots.
- **Key frames.** Add a node under Hash mod N: about four fifths of the chips
  turn `warn` and move. Under Fixed slots: about one fifth turn `new` and
  move, all of them to the new bucket. One hot key: a third of all chips
  carry the same key and land in one bucket under every scheme; the caption
  says hashing spreads keys, not load within a key.
- **Panels.** Largest bucket's share. Keys moved, as a count and a
  percentage.

### `hash-ring`

Used on [Consistent Hashing](pages/scaling/consistent-hashing.md).

- **Purpose.** Show the ring, how little moves when a server leaves, why
  virtual nodes are needed, and how a preference list is read off the ring.
- **Stage** (680 x 400). A ring with server points as large dots and 200 keys
  as small dots, coloured by owner. Each server has its own colour, taken
  from a fixed categorical set of four. A bar chart beside the ring shows
  each server's share of keys.
- **Fields.** `vnodes` select: 1, 8, 64. `replicas` select: 1, 3.
- **Actions.** **Remove server** removes the next server in a fixed order.
  **Add server** adds it back. Click a key to show its owner or preference
  list. **Reset**.
- **Logic.** Real hashing of `server-i#j` for points and of key names for
  keys. A key belongs to the first point clockwise.
- **Key frames.** One point per server: visibly unequal arcs, and the bar
  chart shows whatever the real hash gives (the page's program prints 3%,
  1%, 40% and 55%). Remove a server: only its
  keys change colour, all to the clockwise neighbour, and the caption gives
  the count. With 64 points: shares near a quarter each, and on removal the
  keys scatter among all three survivors. Click a key with three replicas: a
  path runs clockwise from the key and marks the first three points that
  belong to distinct servers; points skipped because their server is already
  on the list are marked "same server, skipped".
- **Panels.** Largest share and smallest share. Keys moved by the last
  change.

### `gossip`

Used on [Gossip and Failure Detection](pages/scaling/gossip.md).

- **Purpose.** Show that a rumour reaches everyone in a number of rounds that
  grows with the logarithm of the cluster size, and how SWIM detects a
  failure.
- **Stage** (700 x 380). A grid of nodes on the left. A plot of informed
  nodes per round on the right.
- **Fields.** `mode` select: Rumour, SWIM. `nodes` select: 100, 400. `loss`
  slider, 0 to 50% message loss, default 0.
- **Actions (Rumour).** **Step** runs one round. **Play** (primary) runs to
  the end. **Reset**.
- **Logic.** Each round, every informed node picks one random other node and
  tells it. A thin line flashes from teller to told for that frame. Lost
  messages are drawn dashed in `warn`.
- **Key frames.** The plot's S shape. The caption on the final round gives
  the count: "All 100 nodes know after 13 rounds." With 400 nodes it takes
  only a few rounds more, and the caption makes that comparison.
- **SWIM mode.** Sixteen nodes in a ring. **Kill a node** (click it), then
  **Step** through: a neighbour's direct ping gets no answer; it asks three
  others to ping on its behalf; none succeeds; the target is marked suspected
  in `compare`; after the suspicion timeout it is declared dead in `ghost`,
  and that news spreads by gossip in the next rounds. A second preset, **Slow
  node**, has the direct ping lost but an indirect ping succeed, so no false
  alarm is raised.
- **Panels.** Round. Informed. Messages sent.

### `partitioned-log`

Used on [The Log: Kafka and Event Streaming](pages/scaling/the-log.md).

- **Purpose.** Show a partitioned, append-only log with consumers that keep
  their own offsets.
- **Stage** (720 x 380). A producer on the left. Three partitions as rows of
  cells labelled with key and offset. A consumer group on the right with one
  or two consumers. Each partition row has two pointers per group: "position"
  and "committed".
- **Actions.** **Produce A**, **Produce B**, **Produce C** append a record
  with that key. **Consume** (primary) makes each consumer process one record
  and then commit. **Crash consumer** crashes consumer 1 after processing and
  before committing. **Restart consumer**. **Add consumer**. **New consumer
  group**. **Reset**.
- **Key frames.** The same key always goes to the same partition, with the
  caption giving `hash(key) % 3`. Crash then restart: the position pointer
  falls back to the committed pointer, the record in between is processed
  again and marked `warn` with "processed twice". Add consumer: a rebalance
  frame moves one or two partitions to the new consumer, which starts from
  their committed offsets. New consumer group: a second set of pointers
  appears at offset 0 in `path` and replays everything, while the first
  group's pointers stay where they are.
- **Panels.** Records produced. Records processed. Processed more than once.

### `stream-window`

Used on [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md).

- **Purpose.** Show event time against processing time, and what a watermark
  decides.
- **Stage** (700 x 400). A plot with event time on the horizontal axis and
  arrival time on the vertical axis. One-minute windows are vertical bands.
  Events appear as dots at their coordinates as the arrival clock advances.
  The watermark is a vertical line that moves right. Under the plot, one
  result box per window.
- **Fields.** `time` select: Event time, Processing time. `late` select: Drop,
  Update result. `lateness` slider, 0 to 30 seconds, default 5.
- **Actions.** **Play** (primary). **Reset**.
- **Logic.** A fixed, seeded set of 24 events over four minutes. Most arrive
  within two seconds of happening. Three arrive out of order by a few
  seconds. One arrives 25 seconds late, after its window would normally have
  closed. The watermark is the largest event time seen minus the allowed
  lateness. A window emits when the watermark passes its right edge.
- **Key frames.** An out-of-order event that arrives before the watermark is
  outlined and counted, with a caption. The very late event: with Drop it
  turns `warn` and the result stays wrong by one; with Update result the
  window's box changes from 6 to 7 and flashes `new`. In processing-time mode
  the bands are horizontal, and the late event is counted in the wrong
  window, shown in `warn`.
- **Panels.** Results emitted. Events missed. Delay between a window's end
  and its result.

## Transactions

### `isolation`

Used on [Transactions and Isolation Levels](pages/transactions/isolation.md).

- **Purpose.** Let the reader be the scheduler for two transactions and
  produce each anomaly, then see which isolation level stops it.
- **Stage** (720 x 400). Transaction 1's statements on the left, transaction
  2's on the right, each with a marker on the next statement. In the middle,
  the table of rows. A versions panel that can be opened shows every row's
  version list with the commit timestamp that created each version.
- **Fields.** `example` select: Lost update, Doctors on call. `level` select:
  Read committed, Snapshot isolation, Serializable. `versions` select:
  Hidden, Shown.
- **Actions.** **Step T1**, **Step T2**, **Reset**.
- **Logic.** A real multi-version store. Read committed reads the latest
  committed version at each statement. Snapshot isolation reads as of the
  transaction's start and aborts a commit that wrote a row changed since
  then. Serializable also tracks read sets and aborts a commit when a row it
  read was changed by a transaction that committed after its snapshot.
- **Key frames.** Lost update under read committed: both read 100, both write
  110, the final value is 110 in `warn`, and the caption says one deposit is
  gone. Under snapshot isolation the second commit aborts with "this row
  changed after your snapshot". Doctors on call under snapshot isolation:
  both transactions see two doctors on call, each takes a different doctor
  off, both commit because they wrote different rows, and the table ends with
  nobody on call, in `warn`. Under serializable the second commit aborts with
  "you read a row that another transaction changed".
- **Versions panel.** Arrows from each transaction to the version it reads.
- **Panels.** Outcome of T1. Outcome of T2. Rule broken, if any.

### `two-phase-commit`

Used on [Two-Phase Commit](pages/transactions/two-phase-commit.md).

- **Purpose.** Show the protocol, the commit point, and the blocked state
  when the coordinator dies between the two phases.
- **Stage** (720 x 400). Four lanes on a message timeline: the coordinator
  and three participants. Each lane shows a state badge (working, prepared,
  committed, aborted) and a lock icon while it holds locks. The coordinator
  lane has a small "disk" box showing its log.
- **Fields.** `vote` select: All vote yes, Participant 2 votes no.
  `coordinator` select: Single coordinator, Replicated coordinator.
- **Actions.** **Run** (primary) plays the protocol to the end, or to the
  crash if one has been armed. **Crash coordinator** arms a crash right after
  the votes arrive and before any decision is sent. **Recover coordinator**.
  **Try another transaction** sends a write for a locked row to participant
  1. **Reset**.
- **Key frames.** The commit point: the frame where "commit" is written to
  the disk box, with the caption "From this moment the transaction is
  committed, even though no participant knows yet." Crash: participants sit
  in prepared with locks; the caption says they cannot commit because another
  may have voted no, and cannot abort because the coordinator may have
  decided to commit. Try another transaction: the new write waits on the
  lock, in `warn`. Recover with a logged decision: the coordinator re-sends
  it. Recover with nothing logged: it aborts. Replicated coordinator: the
  crash is followed by a standby reading the decision from a replicated log
  and finishing within a few frames.
- **Panels.** Decision. Time participants spent holding locks.

### `saga`

Used on [Sagas and the Outbox Pattern](pages/transactions/sagas.md).

- **Purpose.** Show a saga as a chain of local commits with compensations,
  what other readers can see in the middle, and the dual-write problem that
  the outbox solves.
- **Stage** (720 x 400). An orchestrator at the top. Three services in a row
  below it, each with a database box showing one row: the order's status, the
  payment, the stock reservation. The orchestrator shows its step list with a
  marker.
- **Fields.** `scenario` select: Order saga, Outbox. `fail` select: Nothing
  fails, Fail at step 3. `refund` select: Refund works, Refund fails twice.
  `outbox` select: Off, On (Outbox scenario).
- **Actions.** **Step** (primary) runs the next saga step. **Read order
  status** shows what another client sees now. **Crash service** (Outbox
  scenario). **Reset**.
- **Key frames.** Fail at step 3: the stock step fails, then the refund and
  the order cancellation run in reverse order, each as its own commit, in
  `path`. Read order status mid-way returns `PENDING`, with the caption that
  a saga has no isolation, so its steps must leave states that are safe to
  see. Refund fails twice: the orchestrator retries with the same idempotency
  key until it succeeds; the caption says a compensation must not be allowed
  to fail for good.
- **Outbox scenario.** One service, its database and a message broker. Outbox
  off: the service writes the order, crashes before publishing, and the event
  is missing in `warn`. Outbox on: the order and an outbox row commit
  together; after the crash and restart a relay reads the outbox row and
  publishes it; a second crash after publishing and before marking the row
  sent publishes it twice, and the consumer drops the duplicate by its id.
- **Panels.** Steps committed. Compensations run. Events published.

### `distributed-txn`

Used on [How Distributed SQL Databases Work](pages/transactions/distributed-sql.md).

- **Purpose.** Put the whole stack in one picture: ranges, a consensus group
  per range, versions, two-phase commit across ranges, and the clock.
- **Stage** (720 x 420). Three region columns. Two range rows. Each range has
  one replica per region, with its leader marked. Range 1 holds account A and
  range 2 holds account B, each with a balance. A transaction coordinator sits
  on the left. A layer label on the right names the layer active in the
  current frame: ranges, replication, versions, commit or clock.
- **Fields.** `commit_wait` select: Off, On. `uncertainty` slider, 1 to 10
  ms.
- **Actions.** **Run transfer** (primary). **Read total at snapshot**. **Kill
  one region**. **Kill two replicas of range 1**. **Revive all**. **Reset**.
- **Trace for a transfer.** Read both balances at the start timestamp. Write
  an intent on A through range 1's leader, which replicates to a majority.
  The same for B in range 2. Prepare both. Write the commit record. With
  commit wait on, a waiting segment appears before the client is answered.
  Resolve intents into committed versions.
- **Key frames.** A snapshot read during the transfer returns the old total,
  and after it the new total, which is the same number; the caption says
  readers never see the money in flight. One region down: every step still
  succeeds, with the caption counting two of three replicas. Two replicas of
  range 1 down: the write intent cannot reach a majority, the transaction
  aborts, and range 2's intent is removed.
- **Panels.** Total of A and B. Commit timestamp. Commit wait in ms.

## Running real systems

### `retry-storm`

Used on [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md).

- **Purpose.** Let the reader push a healthy system into a state where it
  stays down after the trigger is gone, and then see which defences prevent
  it.
- **Stage** (720 x 420). Clients on the left, a queue drawn as a bar that
  fills, a server on the right. Below, a plot over time with three lines:
  demand, offered load (demand plus retries) and goodput (answers that
  arrived before the client gave up).
- **Fields.** `traffic` slider, 20 to 120% of normal, default 80. `retries`
  select: Naive retries, Retry budget. `queue` select: Unbounded, Bounded
  queue. `expired` select: Serve everything, Drop expired.
- **Actions.** **Run 10 seconds** (primary). **Spike** doubles demand for
  five seconds. **Reset**.
- **Logic.** A discrete simulation with the same model and constants as the
  page's Python program, so the goodput figures match the page: capacity 100
  requests per tick, a client timeout, and up to three retries per request
  in naive mode. A request served after its client gave up counts as wasted
  work. A retry budget allows retries up to 10% of first attempts.
- **Key frames.** After the spike with naive retries: the queue is full, the
  server is busy, goodput is zero, and demand is back to 80. Caption: "The
  server is working flat out on requests whose clients have already left.
  Every timeout adds a retry, so the load that keeps it down is now produced
  by the failure itself." Recovery only once the reader drags traffic well
  below normal; the caption states the level at which it recovered. With the
  bounded queue and drop expired, the same spike gives a dip and a return to
  normal within seconds.
- **Panels.** Offered load. Goodput. Queue length. Wasted work as a
  percentage.

### `sim-explorer`

Used on [Testing Distributed Systems](pages/operations/testing.md).

- **Purpose.** Show deterministic simulation: a seed decides every fault, a
  failing seed can be replayed exactly, and a search over seeds finds bugs.
- **Stage** (720 x 400). A client, a lossy network and a payment server at
  the top. A trace panel below listing each event of the run with its
  simulated time. A strip of small squares, one per seed tried, green for
  pass and `warn` for fail.
- **Fields.** `seed` number, default 1. `fault_rate` slider, 0 to 50%,
  default 20. `fix` select: No idempotency key, Idempotency key.
- **Actions.** **Run** (primary) runs the seed in the box and plays its
  trace. **Search seeds** runs seeds upward from 1 until the invariant "never
  charge more than the price" breaks, or 200 seeds pass, then loads the
  failing seed. **Reset**.
- **Logic.** The same system as the page's Python program: a client that
  retries on timeout, a network that drops requests and replies according to
  the seeded generator, and a server that charges. The JavaScript generator
  differs from Python's, so the failing seed number will differ from the
  page's. The page's text says "a seed" and does not depend on the number.
- **Key frames.** In a failing trace, the dropped reply is marked in `warn`
  and the second charge is linked back to it with the caption "This lost
  reply is the cause. The client retried a request that had already
  succeeded." Running the same seed twice gives a trace that is marked
  "identical to the previous run". With the fix on, the search ends with "200
  seeds passed".
- **Panels.** Seeds tried. First failing seed. Amount charged against the
  price.

## The frontier

### `cas-manifest`

Used on [Databases on Object Storage](pages/frontier/object-storage.md).

- **Purpose.** Show that a conditional write on one small manifest object is
  enough to coordinate writers that share nothing else.
- **Stage** (720 x 380). Writer A and writer B on the left. A bucket on the
  right holding data files and one manifest, which shows its version and the
  list of files it names. A reader at the bottom.
- **Fields.** `conditional` select: Conditional writes off, Conditional
  writes on. `scenario` select: Two writers, Zombie writer.
- **Actions.** **A: read manifest**, **A: upload file**, **A: commit**, and
  the same three for B. **Reader: read table**. **Reset**. A **Play race**
  action runs the interleaving from the page for readers who do not want to
  click six buttons.
- **Key frames.** Conditional off: both writers read version 7, both upload,
  A commits version 8 listing file A, and B commits version 8 listing file B.
  File A is still in the bucket and is in no manifest; it is outlined in
  `warn` and the caption says the write was lost without any error.
  Conditional on: B's commit carries "only if the version is still 7", the
  store answers "precondition failed" in `warn`, B re-reads version 8, adds
  its file and commits version 9 with both files.
- **Reader.** Reading while a commit is in flight returns the old list or the
  new list in full. Files uploaded and not yet named are invisible to it.
- **Zombie writer.** A pauses. A new writer C starts with epoch 2 and writes
  the epoch into the manifest. A resumes and tries to commit with epoch 1.
  The conditional write fails because the manifest changed, A re-reads, sees
  the higher epoch and stops. The caption links the idea back to fencing
  tokens.
- **Panels.** Manifest version. Files in the bucket. Files named by the
  manifest.

### `durable-replay`

Used on [Durable Execution](pages/frontier/durable-execution.md).

- **Purpose.** Show how a workflow survives a crash by replaying its journal,
  and the two ways this goes wrong.
- **Stage** (720 x 400). Three columns. Left: the workflow's code, five
  lines, with a marker on the current line. Middle: the journal, a list of
  rows `step: result`. Right: the outside world, a list of side effects that
  have happened (card charged, email sent, parcel booked).
- **Fields.** `steps` select: Plain steps, Idempotent steps. `code` select:
  Deterministic code, Non-deterministic code.
- **Actions.** **Run** (primary) executes to the end or to an armed crash.
  **Crash after step 2**. **Crash between effect and journal**, which crashes
  after step 2's side effect and before its journal row is written.
  **Restart**. **Reset**.
- **Trace for Restart.** The marker starts again at line 1. For each step
  with a journal row, the row turns `path`, its stored result is returned and
  nothing is added to the outside world; the caption reads "The journal
  already has this step, so the code gets the recorded result and the step
  does not run again." At the first step with no row, execution continues for
  real.
- **Key frames.** Crash between effect and journal with plain steps: step 2
  runs again on restart and the outside world lists its effect twice, in
  `warn`. With idempotent steps, the second attempt carries the same key and
  the outside world ignores it. Non-deterministic code: the workflow branches
  on the wall clock, takes the other branch on replay, asks for a step the
  journal does not have at that position, and the run stops in `warn` with
  the caption "Replay only works if the code makes the same requests in the
  same order."
- **Panels.** Steps executed. Steps replayed from the journal. Side effects
  in the outside world.

## Smoke-test expectations

`scripts/smoke_visuals.js` already presses every action and plays every
trace. For this track it should also be run against each page with every
option of each `scenario`, `mode`, `example` and `preset` select, because
those change which actions apply. A module passes when no frame has an error
caption and the console is clean.
