# Presentation Script — Hidden Markov Models

Slides: `slide/main.tex` (`sections/presenter1.tex` + `sections/presenter2.tex`, 24 frames)
Notebook: `demo_presenter2.ipynb`

**How to read this script**

- Quoted blocks (`>`) are what you say. You do not need to memorize them word for word, but know the **opening line** and the **transition line** of every slide by heart.
- `[CLICK]` advances an overlay on the same slide. `[ACTION]` is something you do: point, switch to the notebook, pause.
- ⏱ is the time budget. Frame numbers match the counter in the slide footer.

---

## 0. Timing overview

Target: **30 minutes** before Q&A (Presenter 1: 14', Presenter 2: 16').

| Frame | Slide | Full | 30-min version |
|---|---|---|---|
| 1 | Cover | 0.5' | 0.5' |
| **Presenter 1 — Modeling** | | | |
| 2 | Motivation: Hidden World & Observed Data | 1.5' | 1.5' |
| 3 | Three Core Probability Rules | 1' | 1' |
| 4 | Markov Model | 1' | 1' |
| 5 | Transition Model & Probability Flow | 1.5' | 1.5' |
| 6 | Stationary Distribution & PageRank | 1.5' | 1.5' |
| 7 | HMM & Parameters (π, A, B) | 1.5' | 1.5' |
| 8 | Ghostbusters (Sonar Tracking) | 1.5' | 1.5' |
| 9 | Two Conditional Independence Assumptions | 1' | 1' |
| 10 | Weather HMM: Complete Model | 1' | 1' |
| 11 | From Graph to Joint Probability | 1' | 1' |
| 12 | From Modeling to Inference: Filtering + handoff | 1' | 1' |
| | *Presenter 1 subtotal* | *14'* | *14'* |
| **Presenter 2 — Inference & Coding** | | | |
| 13 | Filtering: Is It Raining Today? | 1.5' | 1.5' |
| 14 | Weather HMM: 5 Days | 2' | 1.5' |
| 15 | Filtering Code & Hand Calculation | 2.5' | 1' |
| 16 | Forward Algorithm | 3' | 2.5' |
| 17 | Robot on a 4×5 Grid | 1' | 1' |
| 18 | Grid Robot: Step by Step | 2' | 1.5' |
| 19 | Particle Filtering | 2' | 1.5' |
| 20 | Demo: Robot Localization | 3' | 2' |
| 21 | Dynamic Bayesian Network | 1.5' | 1' |
| 22 | Real-World Applications overview | 1' | 0.5' |
| 23 | Spoken Digit Recognition | 1.5' | 0.5' |
| 24 | GPS Map Matching + closing | 2' | 1.5' |
| | *Presenter 2 subtotal* | *22.5'* | *16'* |
| | **Total** | **37'** | **30.5'** |

What gets cut in the 30-min version (Presenter 2 only):

- Frame 14: skip the question to the audience.
- Frame 15: run the cell once; do not change `obs`.
- Frame 16: run the comparison cell, skip the benchmark.
- Frame 18: skip the hand calculation for cell (3,2).
- Frame 20: skip the re-run with `M = 20`.
- Frame 21: do not open the notebook.
- Frame 23: one sentence only.

**Clock checkpoints** (from the start of the talk):

| End of frame | Time |
|---|---|
| 6 (PageRank) | 7.5' |
| 12 (handoff) | 14.5' |
| 15 (code) | 18.5' |
| 18 (grid) | 23.5' |
| 20 (demo) | 27' |
| 24 (closing) | 30.5' |

If you are more than 1 minute behind at a checkpoint, drop the next optional item.

---

## 1. Before going on stage

- [ ] Open `demo_presenter2.ipynb` and **Run All**. Check that the Part 3 animation renders.
- [ ] Zoom the notebook to at least 150%, light theme, notifications off.
- [ ] Keep the slide PDF and the notebook as two windows, switch with Alt+Tab.
- [ ] Rehearse the overlay clicks in frames 2, 5, 6, 8, 11: clicking too fast skips the build-up.
- [ ] Key numbers to remember:

| Topic | Number |
|---|---|
| Markov chain (frame 5) | Sun: 100% → 90% → 84%; stationary 75% Sun / 25% Rain |
| Joint probability (frame 11) | 0.5 × 0.9 × 0.7 × 0.9 = 0.2835 |
| Filtering, P(Rain) per day | 0.818 → 0.883 → 0.191 → 0.731 → 0.867 |
| Forward, weather example | P(e₁:₅) = 0.0343; T = 16: brute force ≈ 387 ms, Forward ≈ 0.04 ms |
| Grid robot, top cell | 24% → 88% → 99% |
| Particle demo, error | 4.2 m → ~0.15 m within 5 steps |

- [ ] **Fallback:** if the kernel crashes or the laptop freezes, do *not* debug on stage. Say "the result matches the slide" and move on. Frames 14, 15, 16 and 20 all show the results already.

> ⚠️ **Watch out — two different transition matrices.** Frames 5–6 use a *Markov chain* with A = [[0.9, 0.1], [0.3, 0.7]] in the order (Sun, Rain). From frame 10 onward, the *HMM* uses A = [[0.7, 0.3], [0.3, 0.7]] in the order (Rain, Sun). Presenter 1 should say this explicitly on frame 10 so nobody is confused later.

---

## 2. Presenter 1 — Modeling the Hidden World

### Frame 1 — Cover ⏱ 0.5'

> Good morning, everyone. We are [names], and today we will talk about **Hidden Markov Models**: how an AI agent can reason about something it cannot see, using only noisy observations over time.
>
> The talk has two parts. I will build the model. Then [Presenter 2] will show how to run inference on it, with live code and real-world examples.

---

### Frame 2 — Motivation: Hidden World & Observed Data ⏱ 1.5'

**Goal:** the audience gets the setting: hidden state, noisy evidence, and the need to combine evidence over time.

> Imagine you work in a room with no windows. You have no idea whether it is raining outside. The only clue you get is this: every morning, your colleagues walk in, and you see whether they carry an umbrella.

`[ACTION]` Ask the audience:

> If a colleague walks in with an umbrella, is it definitely raining?

`[CLICK]`

> Not definitely. On rainy days, most people bring one, about 90%.

`[CLICK]`

> But on sunny days, some people still carry one, maybe 20%. Perhaps they checked a bad forecast.

`[CLICK]`

> So a single day is **not enough**. We have to combine observations across days.

`[POINT TO THE DIAGRAM]`

> This is the structure we care about. The weather is the **hidden state**, X_t. The umbrella is what we **observe**, E_t. The hidden state generates the observation; we call that arrow the *emission*.
>
> The same pattern shows up all over AI: speech recognition, robot navigation, patient monitoring. We will come back to these at the end.

**Transition:** "To reason about this, we only need three probability rules."

---

### Frame 3 — Three Core Probability Rules ⏱ 1'

**Goal:** a quick refresher. Do not teach probability; show *why* these three rules lead to the HMM.

> Just a one-minute refresher.
>
> **Product rule:** a joint probability factors into a conditional times a marginal.
>
> **Chain rule:** apply the product rule repeatedly, and any long sequence becomes a product of terms, each conditioned on *the entire history*.
>
> **Conditional independence:** once we know Z, Y tells us nothing extra about X.

`[POINT TO THE 3-BOX DIAGRAM]`

> Here is the storyline. The chain rule is exact but keeps the full history, which is far too expensive. Conditional independence lets us *prune* most of that history. What remains is the Markov model and the HMM: compact and tractable.

**Transition:** "Let's start with the simplest case: states that evolve over time, with no observations yet."

---

### Frame 4 — Markov Model: States Evolving Over Time ⏱ 1'

> A Markov model is a chain of states over time. Its key assumption is the **first-order Markov property**: the next state depends only on the current state, not on the whole past.
>
> Intuitively: to predict tomorrow's weather, knowing today is enough. You don't need the last 30 days.
>
> Two more points. **Stationarity**: the transition probabilities do not change over time. And if you have seen MDPs, a Markov model is simply an MDP **with no actions**: the world evolves on its own.

`[EMPHASIZE]`

> Be careful with one thing. The past and the future are *not* independent. They are independent **given the present**.

**Transition:** "Let's put numbers on it."

---

### Frame 5 — Transition Model & Probability Flow Over Days ⏱ 1.5'

**Goal:** show how a distribution moves through the transition matrix. This is the "Predict" step Presenter 2 will reuse.

> Two states, Sun and Rain. If today is sunny, tomorrow stays sunny with probability 0.9. If today is rainy, tomorrow stays rainy with 0.7, and turns sunny with 0.3. Written as a matrix, that is A. Each row sums to 1.
>
> Suppose Day 1 is known to be sunny: 100% Sun.

`[CLICK]` (the Sun arrows light up, Day 2 bar appears)

> Day 2: we multiply by A. 100% times 0.9 gives **90% Sun**, 10% Rain.

`[CLICK]` (the Rain arrows light up, Day 3 bar appears)

> Day 3: Sun can come from Sun, 0.9 times 0.9, or from Rain, 0.3 times 0.1. That gives **84% Sun**.
>
> This repeated multiplication by A is called the **mini-forward algorithm**. Keep it in mind: it becomes the "Predict" step in Part 2.

**Transition:** "What happens if we keep going forever?"

---

### Frame 6 — Stationary Distribution & Google PageRank ⏱ 1.5'

> If we keep multiplying, starting from 100% Sun, the probability of Sun keeps going down and levels off at **0.75**.

`[CLICK]` (the blue curve appears)

> Now start from the opposite end, 100% Rain. It goes *up* and converges to exactly the same **0.75**.
>
> This limit is the **stationary distribution**: the distribution that no longer changes when you apply A, s = sA. Here it is 75% Sun, 25% Rain, no matter where you start.

`[POINT TO PAGERANK]`

> A famous application is Google's PageRank. Imagine a random surfer who keeps clicking links, and occasionally jumps to a random page. Initially all four pages are equal at 25%.

`[CLICK]`

> In the long run, page B ends up with the largest share, because A, C and D all link to it. PageRank is the stationary distribution of this random walk.

**Transition:** "So far we could see the states. But in our windowless room we can't."

---

### Frame 7 — Hidden Markov Model & Parameters λ = (π, A, B) ⏱ 1.5'

> A Markov chain is not enough when the agent **cannot directly observe** X_t and has to infer it from observations E_t. That is a **Hidden Markov Model**.

`[POINT TO THE GRAPH]`

> Horizontal arrows are **transitions**: hidden states evolve over time. Vertical arrows are **emissions**: each hidden state generates an observation.
>
> An HMM is fully defined by three parameters:
>
> 1. **π**, the initial distribution: how likely each state is at time 1.
> 2. **A**, the transition matrix: the probability of moving from state i to state j.
> 3. **B**, the emission matrix: the probability of seeing observation e in state j.

`[EMPHASIZE]`

> Don't reverse the arrow. The weather *causes* the umbrella, not the other way around. When we infer the weather from the umbrella, we go backward using Bayes' rule.

**Transition:** "Here is a visual example of an HMM in action."

---

### Frame 8 — Ghostbusters (Sonar Tracking) ⏱ 1.5'

**Goal:** see *uncertainty grow* (time passes) and *uncertainty shrink* (observation) on a grid.

> We are hunting a ghost on a 4-by-5 grid. The ghost's cell is the hidden state. We have a sonar that returns a color depending on how far the ghost is.
>
> Step 1: suppose we know exactly where the ghost is: the red cell, probability 1.00.

`[CLICK]`

> Step 2: time passes, and the ghost moves. It usually moves clockwise, here one cell to the right, with 76%, but sometimes drifts or stays. So the belief **spreads out**: the red cell drops to 0.76, and the purple neighbors get 0.06 each. *Uncertainty grows.*

`[CLICK]`

> Step 3: the sonar reads **orange**, meaning "close". Looking at the table, orange is most likely at distance 2. Cells consistent with that reading gain weight, the others lose it. The belief **sharpens** to 0.89. *Uncertainty drops.*
>
> Keep these two movements in mind, spreading then sharpening. They are exactly the two steps of the filtering algorithm in Part 2.

**Transition:** "Underneath this all, an HMM relies on two independence assumptions."

---

### Frame 9 — Two Conditional Independence Assumptions ⏱ 1'

> First, the **hidden Markov assumption**: the next hidden state depends only on the current one.
>
> Second, **conditionally independent emissions**: the observation at time t depends only on the state at time t, nothing else.

`[POINT TO THE DASHED PATH]`

> A common mistake is to think that observations are independent of each other. They are not. Seeing an umbrella yesterday makes rain yesterday likely, which makes rain today likely, which makes an umbrella today likely. The observations are linked *through* the hidden chain. Only once we know X₂ does E₂ become independent of E₁.

**Transition:** "Let's write down the complete weather model we'll use for the rest of the talk."

---

### Frame 10 — Weather HMM: Complete Model ⏱ 1'

> States in the order Rain, Sun. Observations: Umbrella, No umbrella.
>
> - **π** is 50/50.
> - **A**: the weather persists with probability 0.7.
> - **B**: on rainy days, 90% umbrella; on sunny days, 20%.

`[EMPHASIZE]`

> Note that this A is *different* from the Markov chain example a few slides ago. That one was 0.9 / 0.7. From here on, we use this symmetric 0.7 matrix, in the order Rain then Sun.
>
> And our running question: we observed **umbrella on Day 1 and umbrella on Day 2**.

**Transition:** "How do we turn this graph into a probability?"

---

### Frame 11 — From Graph to Joint Probability ⏱ 1'

> Thanks to the two assumptions, the joint probability of a whole sequence factors into three parts: the initial term, a product of transitions, and a product of emissions. One factor per arrow in the graph.

`[CLICK]`

> Concrete example: two rainy days, umbrella both days. Start in rain: 0.5. Umbrella given rain: 0.9. Rain stays rain: 0.7. Umbrella again: 0.9. Multiply: **0.2835**. Each colored factor matches one arrow in the graph.

**Transition:** "That is the probability of *one* specific path. But we don't know the path. So what can we ask?"

---

### Frame 12 — From Modeling to Inference: Filtering ⏱ 1'

`[POINT TO THE TIMELINE]`

> In practice we never see the hidden path. We only have the observations up to now, the green window. The question a real-time agent asks is: **what is the state right now, at time t?** That is called **Filtering**. Asking about the past would be smoothing, about the future prediction, but today we focus on the present.

`[POINT TO THE FORMULA]`

> Formally, we want the belief b_t: the probability of each state at time t, given all evidence so far.

`[POINT TO THE "WHY NOT BRUTE FORCE" BOX]`

> Could we just use the joint probability from the previous slide? We would have to sum over every possible hidden path, and there are N to the power t of them. That explodes very quickly. We need a smarter, recursive algorithm.

**Handoff:**

> So, back to our question: after two days of umbrellas, what is the probability that it's raining today? [Presenter 2] will show you how to compute it.

---

## 3. Presenter 2 — Inference & Coding

### Frame 13 — Filtering: Is It Raining Today? ⏱ 1.5'

**Goal:** the audience remembers the **Predict → Update → Normalize** loop. Everything after this slide builds on it.

> Thank you, [Presenter 1]. We now have π, A and B. My part answers the next question: **given the model, how do we infer the hidden state?**
>
> The quantity we want is called the **belief**, b_t: the probability of each state today, given every observation up to today.

`[POINT TO THE LOOP ON THE RIGHT]`

> Each day, we do three steps.
>
> **One, Predict.** A new day begins and the weather may change, so we push the belief through A. This is the mini-forward step from Part 1. We haven't seen anything new yet, so the belief always becomes *less certain*. In Ghostbusters, this was the spreading.
>
> **Two, Update.** We see the umbrella or not. We multiply by the emission probabilities B: states that explain the observation better get more weight. That was the sharpening.
>
> **Three, Normalize.** Divide by the sum so the probabilities add up to 1.
>
> The key point: b_t already summarizes the whole past. We never need to look back, and each step costs only O(N²).

**Transition:** "Let's run this on five actual days."

---

### Frame 14 — Weather HMM Example: 5 Days of Observations ⏱ 2'

**Goal:** see the belief react to evidence, especially on Day 3.

`[POINT TO THE LEFT COLUMN]`

> Same model as before: 50/50 start, weather persists with 0.7, umbrella with 0.9 when rainy and 0.2 when sunny. Five days of observations: umbrella, umbrella, **no umbrella**, umbrella, umbrella.

`[POINT TO THE CHART]`

> Yellow rings are after Predict, blue dots are after Update.
>
> Day 1, umbrella: P(Rain) goes from 50% to 82%. Day 2, Predict pulls it down to 63%. Why? Overnight the weather might have changed, so we're less sure. Then another umbrella: up to **88%**. That answers Presenter 1's question.

`[ASK THE AUDIENCE]` *(skip if short on time)*

> Day 3, no umbrella. What do you think happens?

> It crashes from 65% to **19%**. "No umbrella" is strong evidence for sun. Two umbrella days then bring it back up to 87%.
>
> Notice the pattern: yellow, the Predict step, always drifts toward 50%. Blue, the Update step, jumps with the evidence.

**Transition:** "This whole chart takes only a few lines of Python."

---

### Frame 15 — Filtering Code & Hand Calculation for Day 2 ⏱ 2.5'

**Goal:** every line of code maps to one step; a hand calculation gives the same number as the machine.

`[POINT TO THE CODE]`

> A and B are exactly as on the previous slide. Inside the loop there are three lines: `b @ A` is Predict, multiplying by a column of B is Update, dividing by the sum is Normalize. On the first day there's no Predict, because no night has passed yet.

`[POINT TO THE RIGHT COLUMN]`

> Let's verify by hand.
>
> **Day 1**, umbrella: 0.5 times 0.9 is 0.45, 0.5 times 0.2 is 0.10. Normalize: 0.45 over 0.55 is 0.818.
>
> **Day 2, Predict**: 0.818 times 0.7, plus 0.182 times 0.3, is 0.627. In words: it rained and kept raining, plus it was sunny and turned to rain.
>
> **Day 2, Update**: umbrella again, multiply by 0.9 and 0.2, normalize, and we get **0.883**.

`[ALT+TAB → NOTEBOOK, RUN PART 1]`

> The notebook prints 0.8182, then 0.8834. That matches the hand calculation and the chart.

`[OPTIONAL]` Change to `observations = [1, 1, 1, 1]` and re-run:

> Four days without an umbrella, and P(Rain) slides toward zero.

`[ALT+TAB → SLIDES]`

**Transition:** "Filtering answers 'what is the weather today'. A different question: how likely is this whole observation sequence?"

---

### Frame 16 — Forward Algorithm ⏱ 3'

**Goal:** Forward is Filtering without normalization; complexity drops from N^T to TN².

> New question: the probability of the **entire observation sequence**, P(e₁:T). Why would we want it? To **compare models**. If two models compete, the one that explains the data better gives a higher P(e₁:T). In a few minutes you'll see speech recognition use exactly this idea.

`[POINT TO THE BRUTE-FORCE FORMULA]`

> The naive approach: list *every* possible weather sequence, compute its joint probability like Presenter 1 did with 0.2835, and sum. With N states and T days, that's N to the power T sequences. For N = 10 and T = 15, that's 10¹⁵. Impossible.

`[POINT TO THE CHART]`

> On a log scale, the red brute-force line grows exponentially, while the blue Forward line is almost flat.

`[POINT TO THE FORWARD FORMULA]`

> Forward uses dynamic programming. We store α_t: the probability of being in state x **and** having seen everything up to t. Each step multiplies by A, then by B: *the same loop as Filtering, just without normalizing*. At the end, summing α gives P(e₁:T). Each step looks at N states times N predecessors, so the cost is O(TN²).

`[ALT+TAB → NOTEBOOK, RUN PART 2]`

> Both methods return exactly **0.0343**. And if we divide α by its sum, we get 0.867, which is the Day 5 filtering result.

`[RUN THE BENCHMARK CELL]` *(skip if short on time)*

> At T = 16, brute force takes about 387 milliseconds, Forward about 0.04. Every 4 extra days make brute force roughly 20 times slower.

> One practical note: for long sequences α becomes tiny and underflows, so in practice we normalize at every step or work in log space.

`[ALT+TAB → SLIDES]`

**Transition:** "So far we only had 2 states. Let's try a problem with more: a robot on a map."

---

### Frame 17 — Example: Robot on a 4×5 Grid ⏱ 1'

**Goal:** same filtering loop, but the state is a location; understand the sensor model.

`[POINT TO THE MAP]`

> A 4-by-5 room. Gray cells are obstacles, which leaves 16 free cells. The robot **doesn't know where it starts**, so every cell gets 1/16. The red arrows are the true path. We know it, the robot doesn't.
>
> **Motion**: when commanded to move, the robot succeeds 80% of the time and slips, staying put, 20%. Moving into a wall means staying put.
>
> **Sensor**: four bits, one per direction, saying "wall or no wall". Each bit is wrong with probability 0.1. If the map at cell x disagrees with the reading on d bits, the likelihood is 0.9 to the (4 − d) times 0.1 to the d. Perfect match: 0.656. One mismatch: 0.073. Two: 0.008.

`[POINT TO THE HAND-CALCULATION BOX]`

> At t = 1, the sensor reports walls to the North and South. Exactly four cells match that, so each gets 24% after normalizing. The robot knows it is in one of four places, but not which one.

**Transition:** "Now let the robot take two steps."

---

### Frame 18 — Grid Robot: Step-by-Step Predict and Update ⏱ 2'

**Goal:** see Predict *shift* belief and Update *filter* it on real boards.

> Top row: after Predict. Bottom row: after Update. The red border is the true position.

`[COLUMN 1]`

> t = 1: uniform 6.25%, then four candidates at 24%.

`[COLUMN 2]`

> t = 2: command **East**. Predict *shifts all four blobs one cell to the right*: you can see the 20% cells right next to where the 24% cells were.
>
> The sensor now reads walls East and South. Among the candidates, only cell (3,2) matches perfectly, so it jumps to **88%**.

`[OPTIONAL — HAND CALCULATION]`

> For example, Predict at (3,2): 24% from the left neighbor times 80% success is 0.192, plus a tiny bit from the cell itself staying put against the wall: about 0.195, as on the board.

`[COLUMN 3]`

> t = 3: command **North**, and the sensor sees only a West wall. Cell (2,2) reaches **99%**. After three readings, the robot has localized itself.

**Transition (important):**

> With 16 cells, we can compute every cell exactly. But what if the map is 100 by 100?

---

### Frame 19 — Particle Filtering ⏱ 2'

**Goal:** why we need approximation, and why the three particle steps are the three filtering steps.

> A 100-by-100 grid has 10⁴ states, so A has 10⁸ entries: 100 million multiplications per Predict. And if positions are continuous real numbers, we can't even list the states.
>
> The idea of Particle Filtering: **stop storing a probability table, and store M particles instead**. Each particle is one hypothesis, "the robot is here". Where particles are dense, probability is high.
>
> An analogy: 200 people each guess where the robot is. When the robot moves, everyone moves their guess. After a sensor reading, good guesses get copied, bad guesses get dropped.

`[POINT TO THE "EQUIVALENT" COLUMN]`

> The three steps match the three steps from the first slide of my part:
>
> - **Propagate**: move each particle by the command plus noise. That's Predict.
> - **Weight**: score each particle by how well it explains the sensor reading. That's Update.
> - **Resample**: draw M new particles according to the weights. That's Normalize.
>
> Cost: O(M) per step, regardless of map size. Our demo uses M = 200.

**Transition:** "Let's watch 200 particles find the robot."

---

### Frame 20 — Demo: Robot Localization in a 10 m × 10 m Room ⏱ 3'

**Goal:** the highlight of Part 2: watch the particle cloud collapse onto the robot.

`[POINT TO THE THREE BOXES]`

> A 10-by-10-meter room with four landmarks in the corners. The robot measures its distance to each landmark, with about 0.8 m of noise. It starts with no idea where it is, so the 200 particles are spread uniformly.

`[ALT+TAB → NOTEBOOK PART 3, PRESS PLAY]`

> *(Stay silent for 3–4 seconds and let the audience watch.)*
>
> The red star is the true robot, the blue triangle is our estimate, the green dots are particles. After two steps, most far-away particles are gone and the cloud tightens around the robot. Within about 5 steps, the error drops from 4.2 m to **around 0.15 m**, and the cloud keeps tracking as the robot moves.

`[OPTIONAL]` Set `N_PARTICLES = 20`, re-run the simulation cell and the animation cell:

> With only 20 particles, the estimate jitters and can drift off the robot. That's sampling error: fewer particles, coarser approximation.

`[ALT+TAB → SLIDES]` (if the notebook fails, point to the four snapshots on the slide and say the same thing)

**Transition:** "Our robot had one position and one kind of sensor. Real robots are more complicated."

---

### Frame 21 — Extension: Dynamic Bayesian Network ⏱ 1.5'

**Goal:** the HMM extends naturally to many variables, and the code barely changes.

`[POINT TO THE DIAGRAM]`

> An HMM has one hidden variable and one observation per step. Real systems have more: a robot has **position and velocity**, and **a range sensor and a compass**. That's a Dynamic Bayesian Network. The arrow from Vel_t to Pos_t+1 says the current velocity determines the next position.

`[POINT TO THE RIGHT COLUMN]`

> With particle filtering, very little changes:
>
> - each particle also stores velocity: (x, y) becomes (x, y, vx, vy);
> - Propagate adds velocity to position;
> - Weight multiplies the likelihoods of the two sensors, because given the state, they are independent.
>
> The Propagate–Weight–Resample loop stays identical.

`[OPTIONAL]` Show the Part 4 cell, point to `weights_dbn = w_dist * w_heading`.

**Transition:** "So where are HMMs used in the real world?"

---

### Frame 22 — Real-World Applications ⏱ 1'

**Goal:** same framework, only X and E change.

> Any problem with three ingredients: something you *can't see*, that *changes over time*, and that *leaves noisy traces*, fits the HMM framework.

`[READ ACROSS "HIDDEN STATE" → "OBSERVATION"]`

> - Speech recognition: hidden is the phoneme being spoken, observed is the audio.
> - Maps and ride-hailing: hidden is the road the car is on, observed is noisy GPS.
> - Robotics: hidden is the pose, observed is lidar, camera, IMU.
> - NLP: hidden is the part-of-speech tag, observed is the word.
> - Biology: hidden is the gene region, observed is the DNA sequence.
>
> Once X, E and the two probability tables are defined, the algorithms we've seen apply directly. Let me zoom into two of them.

---

### Frame 23 — Real-World Example 1: Spoken Digit Recognition ⏱ 1.5' (30-min version: 0.5')

**Goal:** the payoff of the Forward algorithm.

> Simple task: the user says a digit, and the system decides between "one", "two" and "three".

`[POINT TO THE TOP ROW]`

> The audio is cut into frames of about 10 milliseconds. Each frame is one observation e_t.

`[POINT TO THE MIDDLE ROW]`

> Each word has its own HMM. The word "two" is the sound /t/ followed by /u:/, and each sound is split into three states: beginning, middle, end. The self-loops let a sound last several frames, because some people speak fast and others slowly.

`[POINT TO THE THREE BOXES]`

> Given the audio, we run **Forward** on each word model to compute P(audio | word), and pick the word with the highest score. That's why the Forward slide computed P(e₁:T).
>
> Systems like this dominated speech recognition from the 1980s until around 2010. Today neural networks have taken over, but the idea of aligning audio over time remains.

**30-min version — say only:**

> In speech recognition, each word has its own HMM; we run Forward to get P(audio | word) and pick the best. That's what the Forward algorithm is for.

---

### Frame 24 — Real-World Example 2: GPS Map Matching ⏱ 1.5' + closing 0.5'

**Goal:** the most relatable example: the *sequence* resolves what *single points* cannot.

> Last example, one everyone has seen in Google Maps or a ride-hailing app. In a city, GPS drifts by several meters. Where a main road runs parallel to a frontage road, the app must decide which road the car is on.

`[POINT TO THE FIGURE]`

> Yellow dots are raw GPS fixes; the dashed line is the true path. Points 1 to 4 float between the two roads. **From any single point, you cannot tell.**

`[POINT TO THE THREE BOXES]`

> The model: the hidden state is the road segment, the observation is the GPS fix.
>
> - Emission: the closer a fix is to a road, the more likely the car is on it.
> - Transition: cars only switch roads where there's a connection. They can't teleport to the parallel road.
>
> Points 5 and 6 show the car turning at the intersection. To turn there, it must have been on the frontage road. So working backward, points 1 to 4 can only be the frontage road. Live tracking uses Filtering; reprocessing the whole trip uses Viterbi for the most likely route.

**Closing (say while still on frame 24 — there is no summary slide):**

> To wrap up:
>
> 1. **An HMM** is defined by π, A and B, and rests on two independence assumptions.
> 2. **Filtering** repeats Predict and Update to track the hidden state in real time, at O(N²) per step.
> 3. **Forward** is the same loop without normalization; it gives the probability of a whole sequence in O(TN²) instead of N^T.
> 4. **Particle Filtering** handles huge or continuous state spaces with M samples, at O(M) per step.
>
> That concludes our presentation. Thank you, and we're happy to take your questions.

---

## 4. Q&A preparation

### Part 1 — Modeling

**Why is the first-order Markov assumption reasonable? What if it isn't?**
It's an approximation that makes the model tractable. If the future depends on more history, enlarge the state: for example, include velocity, or use the last two days as the state. The DBN slide shows this idea.

**Does every Markov chain have a stationary distribution, and does it always converge to it?**
A finite chain always has one. It is unique and reached from any start if the chain is irreducible (every state reachable) and aperiodic. The weather chain satisfies both, which is why both curves meet at 0.75. To compute it, solve s = sA with the entries of s summing to 1: 0.1·s_Sun = 0.3·s_Rain gives 0.75 / 0.25.

**Why does PageRank need the random jump?**
Without it, the surfer can get stuck in pages with no outgoing links, or in closed loops, and the stationary distribution may not be unique. The random jump makes the chain irreducible and aperiodic. The classic damping factor is 0.85, which means a jump probability of 0.15.

**What's the difference between the joint probability (0.2835) and filtering?**
The joint is the probability of *one specific path* together with the observations. Filtering sums over all paths and conditions on the evidence, giving the probability of the current state.

**Where do π, A and B come from in practice?**
From data. If the hidden states are labeled, count frequencies. If they're truly hidden, learn them with the Baum–Welch algorithm, an EM method.

### Part 2 — Inference

**Filtering vs. smoothing vs. Viterbi?**
Filtering: P(X_t | e₁:t), the current state. Smoothing: P(X_k | e₁:t) with k < t, which revises a past state using later evidence (the forward–backward algorithm). Viterbi: the most likely *sequence*, which is Forward with max instead of sum, plus back-pointers to recover the path.

**Why does Predict pull the belief toward 50%?**
A mixes the two states. With a symmetric A (0.7 / 0.3), the stationary distribution is (0.5, 0.5), and with no evidence the belief drifts there.

**Why is P(e₁:₅) = 0.0343 so small?**
It's the probability of one particular sequence among 2⁵ = 32 possible observation sequences. It shrinks as sequences get longer, which is why we use logs or per-step normalization.

**Is particle filtering exact?**
No, it's a random approximation that converges to the exact answer as M → ∞. With small M, sampling error is large (the M = 20 demo). After repeated resampling, particles can collapse onto a few copies (sample impoverishment), which is why we keep noise in Propagate.

**What if every particle gets near-zero weight?**
None of them is consistent with the sensor, for example if the robot was "kidnapped" to another spot. The notebook resets the weights to uniform in that case. Real systems usually inject a few random particles each step.

**In the grid example, why does cell (2,4) still have 10% at t = 2?**
It receives probability from (2,3) moving East. The sensor reads walls E and S. Cell (2,4) has an East wall but no South wall, so it mismatches on one bit: heavily penalized, but not zero.

**How does the Ghostbusters example relate to Filtering?**
It's the same algorithm. The "elapse" step (belief spreads) is Predict, the "observe" step (belief sharpens) is Update. The grid robot in Part 2 is the same idea with a different sensor.
