# Session 11 (2026-11-20): source analysis

Folder: `11 - 2026-11-20 - Large Language Models and Agents`

**Sources used**
- Slides `CIV E 779 - Lecture 11 (págs. 11-33).pdf`: the full 33-page RL deck. Pages 11–33 belong to S11. Every page 10–33 was read as an image.
- Slides `CIV E 779 - Lecture 12.pdf`: "LLM and Agentic AI", 71 pages. Every page was read as an image, and small figures were re-rendered at 250–300 dpi (p.15, p.25).
- For continuity: the S10 RL transcript `20261106 2 Introduction to Reinforcement Learning_otter_ai_transcript.txt.txt`, which is the start of RL (Lecture 11 pp. 1–11).
- Cross-checks:
  - `CIV E 779 - Final Exam - Sample Questions.pdf`, pp. 37–46.
  - Assignment 6 (CartPole Q-learning plus a 10-question RL quiz).

**There is NO TRANSCRIPT for S11.** No recording, Otter file, `estudio/` folder or student-question record exists for this session. Every statement below comes from the slides, the S10 transcript, the Sample Questions deck or A6. **No instructor quotes are available for S11**, so sections 0, 3 and 8 are short and rely only on text printed on the slides and on cross-references.

Python scripts (scratchpad, not in the repo), all run with `C:\Apps\phd-civil-ualberta\.venv\Scripts\python.exe`:
- `C:\Users\amilc\AppData\Local\Temp\claude\c--Apps-phd-civil-ualberta-machine-learning-final-exam-preparation\6ff01371-ce4e-42b5-8ac0-c81346084a9a\scratchpad\s11\py\qrooms.py`: full rooms run, normalisation, terminal vs non-terminal goal, greedy paths.
- `...\scratchpad\s11\py\qrooms_lib.py`: alternative scenarios (γ = 0.5, 0.9, 0, 1; α = 0.5; goal C; −1 per step).
- `...\scratchpad\s11\py\misc.py`: slide-23 update, ε-greedy probabilities, ε-decay, returns, MCP counts, next-token examples.
- `...\scratchpad\s11\py\cnn15.py`: check of the CNN figure on Lecture 12 p.15.

---

## 0. Final-exam information

**From S11: nothing verbatim.** No audio exists.

**Indirect but strong evidence from the slides and documents:**

| Source | Evidence | Interpretation |
|---|---|---|
| Sample Questions deck, pp. 37–41 and again pp. 42–46 | Two identical copies of the S11 rooms Q-learning example (Lecture 11 slides 25–29): environment, R matrix, Q(B,F) = 100, Q(D,B) = 80, converged table 500/400/320/256, normalised table 100/80/64/51, path C→D→B→F, with α = 1 and γ = 0.8. | **The rooms example is explicitly exam material.** Expect a Q-table update by hand (α = 1, γ = 0.8, or other values), a converged or normalised table, or a greedy path. |
| Sample Questions deck (all 46 pp.) | No LLM, transformer, attention, agent, MCP or RLHF content anywhere (grep and visual check). | The LLM/agentic material (Lecture 12) has no sample question. If it is examined, expect conceptual single-choice, select-all or T/F items. This is an inference, not a stated rule. |
| Assignment 6 (dated Nov 23, 2026, three days after S11), section 2 "Quiz [10 Marks]", "All the questions are single-choice questions" | Ten RL single-choice questions (listed in §4). | Shows the instructors' RL multiple-choice style right after S11. These are good templates for final-exam RL items. |
| Lecture 12 p.71, "Takeaways" | Seven bullet takeaways, written by the instructors. | The most likely source of LLM/agentic exam statements (see §6). |

**Related exam logistics from S10 (RL part, Gao), for continuity.** The transcript only has timestamps (00:15) and (28:31), so this quote sits at roughly 00:15–01:30.
> "some of you ask if we can reschedule the final exam date, but unfortunately it's not scheduled by us by instructors. So, if we want to reschedule it, we need to discuss with the department … we won't change the final exam schedule. I will also put an announcement later. But if any of you have any conflict about the time … you can just email me and Ji Pei [= Qipei]."

At the end of S10 (just before 28:31): "if you have any question for … final project or final exam, you can just ask me or ask on the education platform."

---

## 1. Actual topics in S11, in teaching order

No timestamps or speaker labels exist. The order below is assumed from the slide decks.

**Who lectured is unknown.**
- S10's RL introduction (Lecture 11 pp. 1–11) was given by Yuezhen Gao. In the S10 transcript the speaker says "email me and Ji Pei", meaning herself and Qipei Mei.
- So Gao most likely continued RL in S11.
- The Lecture 12 title page lists both Mei and Gao. Who presented it cannot be confirmed.
- No student presentations are recorded.

### Part A: Reinforcement learning, continued (Lecture 11 pp. 11–33)

| Slides | Content |
|---|---|
| 10–11, 13, 18 | Frozen Lake 4×4 grid (S: Safe, F: Frozen, H: Hole, G: Goal). p.11 has a red pen drawing of the agent on S. p.13 has the hole at row 2, column 2 scribbled over in cyan. These are in-class pen annotations, so the lecturer worked on this slide. Their exact meaning is unknown, possibly "what if this hole were not there / another route". |
| 12 | "How does the agent pick the action? Return: total rewards over all time-steps?" Printed: Total reward = R_t + R_{t+1} + … = Σ R_t. **Handwritten**: γ before R_{t+1}, "γ²R_{t+2} + … γⁿRₙ" and the word **"discount"**. The lecturer added discounting by hand, which shows emphasis. |
| 14 | Return G_t (discounted, γ ∈ [0,1]); policy (deterministic a = π(s), stochastic π(a\|s)); value: state value v_π(s), state-action value (Q-value) q_π(s,a). Boxed question: **"Find the optimal policy to max….(Reward? Return? Value?)"**, followed by the reward / return / value definitions. |
| 15 | Bellman equation for v_π and q_π; why it is useful (two items: the current value, and the one-step reward plus the next value). |
| 16 | "Reinforcement Learning Car" video still (neural network, "Generation 15", fitness). No text content. |
| 17 | RL solution categories: model-based (planning, dynamic programming with a known MDP) vs model-free (RL, estimate the value function of an unknown MDP; agent interacting with the environment). |
| 19 | "Reward Function Matters": Mario screenshot next to Frozen Lake. No text; the implied point is that reward design shapes behaviour. |
| 20–24 | Q-learning: exploration vs exploitation, ε-greedy with decaying ε; improving estimates (Bellman, TD error, α); **off-policy** (current action ε-greedy, target action = highest Q); four-step algorithm summary. |
| 25–29 | **Worked example: rooms A–F, goal F** (α = 1, γ = 0.8). Identical to Sample Questions pp. 37–46. |
| 30–33 | Deep Q Network: goal is to learn the Q-value; table → function f(S,a) → network f(S) that outputs Q for every action; DQN loop (experience replay, random batch, Q network and target network, loss, train Q only, copy weights every T steps); why a target network ("Fixed target to chase", "More stable training"). |

Link to Assignment 6 (released Nov 23): tabular Q-learning on a custom CartPole, with the state discretised into bins, ε-greedy, and sliders for α, γ, ε, ε-decay, episodes and bins. Target: test average reward ≥ 1000. A literature essay on RL challenges in civil engineering. Ten-question single-choice quiz.

### Part B: LLM and agentic AI (Lecture 12, 71 pp.)

| Slides | Block | Content |
|---|---|---|
| 2–8 | The state of LLMs in 2026 | METR task-length chart ("doubles every 3.6 months", 50% reliability); comparison with people (GPQA Diamond, ARC-AGI-2, optimisation contests…); "722 papers in a single drop"; Riemann hypothesis proof "produced with Claude"; models building Revit geometry; **"Reading the trend honestly"** (6 bullets). |
| 9–13 | How is an LLM trained? / key facts | Frontier-model facts, from NLP tasks to general capability, emergent phenomena, key technologies. |
| 14–19 | Transformers | Transformers cartoon; CNN recap (Sobel kernel figure); RNN unfolded (U, V, W); "Attention Is All You Need" (Vaswani et al., 2017); 6 encoders + 6 decoders (Je suis étudiant → I am a student); full architecture with scaled dot-product and multi-head attention. "Attention lets the model relate any two positions directly, however far apart they are in the sequence." |
| 20–22 | Training / prediction | "Cloze exercise": a text becomes (input prefix → next word) examples; GPT-3 = a stack of **96 Transformer Decoders**; few-shot code generation (text → React). |
| 23–26 | In-context learning, prompts | Few-shot ("No gradient updates are performed"); the same sentence labelled by sentiment vs topic depending on the demonstrations; **flipped-label prompt** (volleyball: animal, horse: plant/vegetable, … and the model follows the flipped mapping); "act as a Linux terminal" prompt. |
| 27–28 | RLHF | InstructGPT three steps (SFT → reward model from rankings → PPO); RL loop with a reward predictor trained from human feedback. |
| 29–35 | Agentic AI | Non-agentic (zero-shot, single pass) vs agentic (outline → research → draft → revise loop); "Rise of AI agents" (6 architectures); definition of an agentic workflow; degrees of agenticness and autonomy (Andrew Ng). |
| 36–39 | Benefits | Performance (HumanEval chart), parallelisation, modularity. |
| 40–43 | Applications | Invoice processing, customer email, customer-service agent (steps not known ahead), AI agent creating a podium-tower concrete building model. |
| 44 | What task is agentic AI suited to? | Easier vs harder tasks. |
| 45–50 | Task decomposition | Essay (direct, 3-step, 5-step), customer email, invoice; building-blocks table; tips. |
| 51–54 | Evaluating agentic AI | Objective vs subjective evals, end-to-end vs component-level, traces; competitor-mention eval; LLM as a judge. |
| 55 | SPOT survey | QR code for the course evaluation (CIV E 779 LEC A1), probably done in class. |
| 56–69 | Building agents: MCP, Skills, Harness | Function calling (M×N) vs MCP (M+N); house/shop analogy; MCP architecture and primitives; monitoring-server example (bridge strain); MCP risks; Skills (SKILL.md, progressive disclosure, bridge-load-rating example); skills vs subagents; harness; harness example (planner/generator/evaluator); context engineering; where each sits; MCP vs Skills vs Harness table. |
| 70 | Agentic AI in civil engineering practice | Plausible vs not plausible. |
| 71 | Takeaways | Seven bullets. |

**The deck was revised after the lecture.**
- p.3 cites METR data dated "20 November 2026", the lecture day.
- p.4 says "Best verified scores, late November 2026".
- p.6 cites Nature news of **25 Nov 2026** (correction 26 Nov 2026).

So the posted PDF postdates the lecture. Slides 2–8, and possibly the "Building agents" block after the SPOT slide (pp. 56–69), may not have been presented as they are now. Treat them as lower-certainty material.

**Topics the task brief expected but the slides do NOT cover explicitly**
- Tokens/embeddings: only "about a million tokens of context" (p.10) and "Input Embedding / Positional Encoding" boxes in the architecture figure (p.19).
- Pre-training vs fine-tuning: shown only implicitly, as next-word "cloze" training (p.20) and SFT "fine-tune GPT-3.5 with supervised learning" (p.27).
- RAG: only as a label ("LLM with RAGs and Tool Use", p.31; "Information retrieval → Databases, Retrieval Augmented Generation (RAG)", p.49).
- Hallucination: **never named**. The closest lines are "Design code retrieved, not recalled from training data" (p.61) and "Anything a tool returns is untrusted input" (p.61).
- Do not build exam content on those gaps beyond what is printed.

---

## 2. Nomenclature (as printed on the S11 slides)

### Reinforcement learning (Lecture 11)

| Symbol | Meaning (slides' wording) |
|---|---|
| Agent | "The system you operate" |
| Environment | "The real-world environment with which the agent interacts as part of its operation" |
| s_t, S_t | State at time t: "The current 'state of the world' at t" |
| a_t, A_t | Action at time t; 𝒜 = action set (p.21) |
| R_t | Reward at time t: "A feedback indicates how well agent is doing at t". **Convention: the reward for the action taken at t is R_t**, not R_{t+1}. |
| Episode | "a complete sequence from starting state to end state" |
| MDP | Markov Decision Process. Slide 9 lists "Transition matrix" and "Discount factor". In S10 Gao names the five elements as **S (state), A (action), R (reward), P (transition matrix) and the discount factor**, i.e. ⟨S, A, P, R, γ⟩. |
| γ | Discount factor, γ ∈ [0, 1] |
| G_t | Return = total **discounted** reward |
| π(s), π(a\|s) | Deterministic policy a = π(s); stochastic policy π(a\|s) = ℙ[A_t = a \| S_t = s] |
| v_π(s) | State value = 𝔼_π[G_t \| S_t = s] |
| q_π(s,a), Q(S,A) | State-action value (Q-value) = 𝔼_π[G_t \| S_t = s, A_t = a] |
| α | Learning rate (step size) in the Q update. **α = 1 means the old value is completely replaced** by the target. A6 calls it "Learning Rate (α): how much new information overrides old Q-values". |
| ε, ε_t | Exploration probability in ε-greedy; decays over training iterations |
| Error | TD error = (R + γ Q_next) − Q(S,A) (the slides call it "Estimate error") |
| Current action / Target action | ε-greedy action actually executed / action with the highest Q in the next state (used only in the target) |
| R matrix | Rows = state (room), columns = action (room moved to); entry = reward; "−" = no door (action not available) |
| Q (matrix) | Q-table, rows = state, columns = action; Q̂ = normalised Q-table |
| Q network / Target network, T | DQN online network / frozen copy updated every T steps |

**Notation clashes to watch**
- **S** is the state, but in Frozen Lake "S: Safe" labels the start cell. Gao called it "the starting state" in S10.
- **F**: "Frozen" tile in Frozen Lake vs **room F = goal** in the rooms example.
- **R**: reward R_t vs the R matrix vs R1 (reward of step 1).
- **A**: action / action set vs **room A**.
- **Q** is the Q-value in RL but the **query** in attention (Lecture 12 p.19, Q, K, V).
- Next-state naming: p.22 calls the next state **S3**, p.23–24 call it **S2**.
- **α** keeps its gradient-descent meaning of step size from earlier sessions.

### LLM / agentic (Lecture 12)
- **Q, K, V**: query, key, value in scaled dot-product attention. **h** = number of heads. **N×** = stacked layers. These appear only in the architecture figure (p.19); no formula is printed.
- **M × N vs M + N**: number of integrations for M clients and N tools with function calling vs MCP (p.57).
- Acronyms on the slides:
  - LLM, NLP, CNN, RNN, MoE (mixture-of-experts)
  - SFT (supervised fine-tuning), RLHF (reinforcement learning from human feedback), RM (reward model), PPO (the RL algorithm in RLHF step 3)
  - MCP (Model Context Protocol), RAG (retrieval-augmented generation), API, JSON-RPC
  - SHM, FE, CFD, RFI, CSA S6, SPOT

---

## 3. Evaluation signals

There is no audio, so there are no "important / remember / exam" quotes for S11. The signals below are what can be read from the documents.

1. **The rooms Q-learning example appears twice in the Sample Questions deck** (pp. 37–46). It is the strongest signal of the whole session.
2. **Hand annotations on Lecture 11 pp. 11–13.** The lecturer inked the discount factor into the return formula (p.12) and wrote "discount". Slide 14 then prints "Total **discounted** rewards" in bold. Discounting is clearly emphasised.
3. **Callout boxes on the RL slides:**
   - "Find the optimal policy to max….(Reward? Return? Value?)" (p.14), a question posed to the class.
   - "Off-policy" (p.23).
   - "Update Q-value" (p.23).
   - "Agent interacting with Environment" (p.17).
   - "Normalization" (p.29).
4. **A6 quiz topics** (released Nov 23):
   - RL components (the Robot distractor), definition of RL, role of reward, policy
   - The FALSE statement "assumes the environment is deterministic"
   - ε-greedy exploration, decreasing ε means more exploitation
   - Meaning of the Q-value, Q-learning is model-free, max_a Q(s′,a)

   The final may reuse these concepts.
5. **The A6 hyperparameter list** (α, γ, ε, ε-decay, episodes, number of bins), which A6 asks students to analyse. Questions on "effect of increasing γ / ε-decay / α" are plausible.
6. **Lecture 12 "Takeaways" (p.71)** and **"Reading the trend honestly" (p.8)** are the instructor-curated summaries. If LLM questions appear, they will most likely be paraphrases of these lines.
7. **S10 scope statement (Gao, S10 part 2, ≈00:15–02:00):** "our course is giving you general content on some most common or basic machine learning models. So also for the reinforcement learning, we won't go really in detail for lots of algorithms that we will cover some basic things." Expect the basics (definitions, Q-update, ε-greedy, the rooms table), not advanced RL theory.
8. Skipped or de-emphasised: unknown (no audio). The CNN/RNN slides in Lecture 12 (pp. 15–16) are recap images with no text.

---

## 4. In-lecture quiz / question slides

**S11 has no explicit "Quiz" slide.** Question-style slides whose answers are on the slides:

| # | Slide | Statement (verbatim) | Answer given by the slides | Concept / trick | In Sample Questions? |
|---|---|---|---|---|---|
| Q1 | L11 p.12 | "Return: Total rewards over all time-steps?" | No. Future rewards are **discounted** (handwritten γ, γ², … and "discount"). p.14: G_t = Σ γ^k R_{t+k}. | Plain sum vs discounted sum. With γ < 1 an infinite sum stays finite and near-term rewards count more. | No |
| Q2 | L11 p.14 | "Find the optimal policy to max….(Reward? Return? Value?)" | Answer bullets: "Reward is the reward obtained for a single action. Return is the total all discounted rewards obtained till the end of that episode. Value is the mean Return (aka expected Return) over many episodes." The optimal policy maximises the **value** (expected return); the slide's ordering leads to Value. | Trick: reward is one step; return is one episode; value is an expectation over episodes. | No |
| Q3 | L11 p.15 | "Why is Bellman Equation useful?" | "Work on estimates, two items to compute state-value (and Q-value): value from the current state(-action pair); reward from one step plus the Value from the next state(-action pair)." | Bootstrapping / recursion. | No |
| Q4 | L11 p.21 | "How to take an action?" | Exploration vs exploitation, ε-greedy: random a with probability ε_t, argmax_a′ Q(s,a′) with probability 1 − ε_t; ε decays (more exploration at first, more exploitation later). Figure: Q = 1.4, 1.7, 0.9, 1.2 → exploitation picks **a2 (1.7)**; exploration "randomly pick an action" (a4 shown). | ε schedule direction. | No |
| Q5 | L11 p.22–23 | "How to improve estimates?" | Error = (R1 + γQ(next)) − Q(S1,a1); Q ← Q + α·Error. Q-learning uses the **max** over next actions → off-policy. | Target uses max, not the action actually taken. | No |
| Q6 | L11 p.33 | "Why do we need a second NN (Target Network)?" | "Fixed target to chase"; "More stable training". | Non-stationary targets destabilise training. | No |
| Q7 | L12 p.4 | "How do they compare with people?" | "At the ceiling" on tests where a person can be scored; optimisation contests: 48th percentile in 2025 → 98th; "What is left is what we cannot score — judgment, learning speed, the best people." | | No |
| Q8 | L12 p.9 | "How is LLM Trained?" (section title) | Next-word "cloze" training (p.20) + post-training SFT, RLHF, RL on checkable answers (p.13, 27). | | No |
| Q9 | L12 p.44 | "What task is agentic AI suited to?" | Easier: clear step-by-step process, standard procedures, text assets only. Harder: steps not known ahead of time, plan/solve as you go, multimodal (sound, vision). | | No |
| Q10 | L12 p.49 | "What building blocks do you have?" | Models: LLMs (text generation, tool use, information extraction) and other AI models (PDF-to-text, text-to-speech, image analysis). Tools: API (web search, real-time data, email, calendar), information retrieval (databases, RAG), code execution (basic calculator, data analysis). | | No |
| Q11 | L12 p.50 | "Questions to ask" (tips) | "Can LLM, tool, or both complete each step?" If "no", "consider breaking down into further steps, or adding human-in-the-loop". | | No |
| Q12 | L12 p.62 | "What Is a Skill?" | "A folder with a SKILL.md: name, description, then the procedure in Markdown"; "The description is the trigger". | | No |

No student answers or lecturer explanations are available (no audio).

### Related: Assignment 6 quiz (single choice, instructors' style; answers verified against the slides)

| # | Question (abridged) | Answer | Slide support |
|---|---|---|---|
| 1 | NOT a component of an RL system: Agent / Environment / Reward / **Robot** | D | A robot can *be* the agent (S10), but it is not a component |
| 2 | Best definition of RL | B (agent learns decisions by interacting with an environment) | p.5, p.17 |
| 3 | Role of the reward signal | C (guide the agent toward desirable actions by feedback) | p.9 |
| 4 | Policy | C (strategy mapping states to actions) | p.14 "a mapping from state to action" |
| 5 | FALSE about RL | C ("assumes environment is deterministic") | P can be stochastic; stochastic policy on p.14 |
| 6 | Exploration in ε-greedy | B (random action with probability ε) | p.21 |
| 7 | ε decreases over time → | A (more exploitation) | p.21 graph |
| 8 | Q-value represents | C (expected total discounted future reward for a state-action pair) | p.14, p.31 |
| 9 | True about Q-learning | B (model-free) | p.17 (model-free = RL); A6 had to discretise the continuous state, so option C is false |
| 10 | max_a Q(s′,a) represents | A (maximum Q value from the next state) | p.23–24 |

---

## 5. Worked examples / calculations (all verified in Python)

### WE1: Rooms example (Lecture 11 pp. 25–29 = Sample Questions pp. 37–46)

**Environment.** Rooms A–E, outside = F (the goal). State = room; action = move to an adjacent room (the action is named by the destination room). Target action = highest Q.

**R matrix** (rows = current room, columns = room moved to, "−" = no door):

| s \ a | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| A | − | − | − | − | 0 | − |
| B | − | − | − | 0 | − | 100 |
| C | − | − | − | 0 | − | − |
| D | − | 0 | 0 | − | 0 | − |
| E | 0 | − | − | 0 | − | 100 |
| F | − | 0 | − | − | 0 | 100 |

Doors: A–E, B–D, B–F, C–D, D–E, E–F, plus the self-loop F→F with reward 100.

**Update rule** (p.26):

$$Q(S_t,A_t) \leftarrow Q(S_t,A_t) + \alpha\big(R_t + \gamma \max_a Q(S_{t+1},a) - Q(S_t,A_t)\big)$$

With α = 1 this reduces to $Q(S_t,A_t) = R_t + \gamma\max_a Q(S_{t+1},a)$, here with γ = 0.8.

**Step 1 (episode 1: start at B, move to F),** from an all-zero table:

Q(B,F) = R(B,F) + 0.8·max{Q(F,B), Q(F,E), Q(F,F)} = 100 + 0.8·0 = **100** ✔ (Python: 100.0)

The max runs over the actions available **from F** (B, E, F).

**Step 2 (episode 2: start at D, move to B):**

Q(D,B) = R(D,B) + 0.8·max{Q(B,D), Q(B,F)} = 0 + 0.8·max{0, 100} = **80** ✔ (Python: 80.0)

The episode continues B→F, which gives Q(B,F) = 100 + 0.8·0 = 100 again, because Q(F,·) is still 0.

**Converged table** (Python: 2000 random episodes with purely random actions; an episode ends after a move into F; an episode that starts at F still takes one step; identical result from synchronous sweeps, which converge in 124 sweeps):

| s \ a | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| A | − | − | − | − | 400 | − |
| B | − | − | − | 320 | − | 500 |
| C | − | − | − | 320 | − | − |
| D | − | 400 | 256 | − | 400 | − |
| E | 320 | − | − | 320 | − | 500 |
| F | − | 400 | − | − | 400 | 500 |

This matches the slide exactly ✔.

**Normalisation** (divide by the maximum, 500, and multiply by 100): 400 → 80, 320 → 64, 256 → **51.2** (the slide shows 51, rounded), 500 → 100 ✔.

**Optimal path from C:** C→D (64) → B or E (both 80, a **tie**) → F (100). Python lists both greedy paths, **C→D→B→F and C→D→E→F**. The slide shows "eg. C → D → B → F". The other greedy paths are A→E→F, B→F, D→B→F or D→E→F, and E→F.

**Why 500?** This is not stated on the slides, but it is verified and essential for variants.
- F is **not treated as terminal for bootstrapping**, and it has a self-loop worth 100. So V(F) = max_a Q(F,a) = Q(F,F) satisfies Q(F,F) = 100 + 0.8·Q(F,F), which gives Q(F,F) = 100/(1 − 0.8) = 500.
- Q(B,F) = 100 + 0.8·500 = 500.
- Q(D,B) = 0 + 0.8·500 = 400.
- Q(B,D) = 0.8·400 = 320.
- Q(D,C) = 0.8·Q(C,D) = 0.8·320 = 256.
- General closed form: if action a leads to a room that is d moves from F (d = 0 means the move enters F), then **Q = γ^d · 100/(1 − γ)**, and the normalised value is **Q̂ = 100·γ^d**: 100, 80, 64, 51.2.
- **If F were terminal** (target = R when entering F), the raw converged table is directly 100/80/64/51.2. That is identical to the normalised table (Python ✔). The normalisation removes the 1/(1 − γ) factor.

**Discrepancies on the slide** (see Appendix A):
1. The tables on pp. 26–28 are labelled "Step 1: Initialization Q-table" but already contain Q(B,F) = 100 (and Q(D,B) = 80 on p.27). The true initial table is all zeros.
2. 51 is a rounded 51.2.
3. The C→D→E→F tie is not mentioned.

### WE2: Generic update on the p.23 diagram

Current state S1, current action a1 with Q1 = 4, reward R1 = 2, next state S2 with Q2 = 3, Q3 = 4, **Q4 = 7** (the target action). The slides give no α or γ for this diagram. Verified values:

| α | γ | TD error = 2 + γ·7 − 4 | New Q(S1,a1) |
|---|---|---|---|
| 1 | 0.8 | 3.6 | 7.6 |
| 0.5 | 0.9 | 4.3 | **6.15** |
| 0.1 | 0.9 | 4.3 | 4.43 |
| 0.5 | 0.8 | 3.6 | 5.8 |

If one wrongly used the next action actually taken (SARSA-like, e.g. a2 with Q = 3; α = 0.5, γ = 0.9), the result would be 4 + 0.5(2 + 2.7 − 4) = **4.35**. This is a good distractor.

### WE3: Discounted return and the normalised Q

Path C→D→B→F has rewards 0, 0, 100. With γ = 0.8: G = 0 + 0.8·0 + 0.8²·100 = **64** = Q̂(C,D) ✔.

More checks: rewards 1, 1, 1, 1 with γ = 0.9 → 3.439. Rewards −1, −1, 10 with γ = 0.5 → 1.0. An infinite stream of +1 with γ = 0.9 → 10.

### WE4: ε-greedy (p.21) and A6 ε-decay

**Probabilities.** If the random branch can also select the greedy action (the slide formula says "random a ∈ 𝒜"), then P(greedy) = 1 − ε + ε/|𝒜| and P(any specific other action) = ε/|𝒜|.

| ε | \|𝒜\| | P(greedy) | P(each other action) |
|---|---|---|---|
| 0.2 | 4 | 0.85 | 0.05 |
| 0.1 | 2 | 0.95 | 0.05 |
| 1 | 4 | 0.25 (uniform) | 0.25 |
| 0 | 4 | 1 | 0 (pure exploitation) |

**A6 code.** The update is `epsilon = max(0.05, epsilon*0.99995)` once per episode. That constant is hard-coded; the "Exploration Decay" slider is passed in but **not used**.
- Starting at ε = 1, reaching 0.05 takes ln 0.05 / ln 0.99995 ≈ **59,913 episodes**. The episodes slider maximum is 60,000.
- After the default 2,000 episodes, ε ≈ **0.905**: the agent is still about 90% random.
- If decays 0.9995 or 0.999 were used: about 5,990 and 2,994 episodes.

### WE5: Tabular size → why DQN (A6 / p.31)

CartPole has 4 continuous state variables, discretised into 30 bins each, and 2 actions: 30⁴ × 2 = **1,620,000** Q-entries. With 10 bins: 10⁴ × 2 = 20,000. The table grows exponentially with the number of state variables, which motivates f(S) → Q for all actions (DQN, p.31).

### WE6: MCP integration count (Lecture 12 p.57)

3 clients (chat client, IDE agent, review agent) and 4 tools (solver, sensor DB, design code, issue tracker).
- Function calling: M × N = **12** bespoke integrations ✔.
- MCP: M + N = **7** connections ✔.
- Further checks: 5 and 8 → 40 vs 13; 10 and 20 → 200 vs 30.

### WE7: Next-word training examples (Lecture 12 p.20)

"Second law of robotics : a robot must obey the orders given it by human beings" has 16 word-tokens (the ":" counted as a token). Using every prefix gives 15 (input → next word) pairs. The figure starts from the 5-token prefix "Second law of robotics :" → "a", which would give 11 pairs.

### WE8: Lecture 12 p.15 CNN recap figure (cross-correlation check)

The 7×7 input (rows top to bottom) is:
```
0 0 0  0  0  0 0
0 0 0  75 80 80 0
0 0 75 80 80 80 0
0 0 75 80 80 80 0
0 0 70 75 80 80 0
0 0 0  0  0  0 0
0 0 0  0  0  0 0
```
The kernel is [[−1,−2,−1],[0,0,0],[1,2,1]] (Sobel, horizontal edges), applied as **cross-correlation** (no kernel flip), with valid padding. The 5×5 output, verified:
```
 75  230  315  320  240
 75  155   85    5    0
 -5  -15  -15   -5    0
-75 -230 -315 -320 -240
-70 -215 -300 -315 -240
```
The slide prints **220 / −220** in row 1 col 2 and row 4 col 2. The correct values are **230 / −230**; all other 23 entries match. This is a figure error (Appendix A).

### WE9 (stretch, NOT on the slides): scaled dot-product attention

Only the block diagram (MatMul → Scale → Mask(opt.) → SoftMax → MatMul) is on p.19. If needed, a small example:
- q = [1, 0]; keys k1 = [1, 0], k2 = [0, 1]; d_k = 2.
- Scores = [1, 0]/√2 = [0.707, 0]. Softmax → [0.670, 0.330].
- Values v1 = [10, 0], v2 = [0, 10] → output [6.70, 3.30].
- Without the √d_k scale the weights would be [0.731, 0.269].
- Use only as an optional illustration. The instructors printed no formula.

---

## 6. Conceptual key points and misconceptions (T/F and select-all bank)

### RL (Lecture 11 + S10 continuity)

**True statements (from the slides or transcript)**
- RL = "learn to make a good sequence of decisions"; "closest to the way humans learn: trial and error" (p.5).
- Supervised ML assumes i.i.d. data and known ground truth. In RL, "Data is not i.i.d.: previous outputs influence future inputs!" and "Ground truth answer is not known, only know if we succeeded or failed" (p.6).
- RL has no fixed dataset; the agent learns from interacting with the environment (S10, Gao).
- An episode runs from the starting state to the end (terminal) state (p.9).
- MDP: the current action affects future states. Elements: S, A, R, P (transition matrix), γ (S10).
- Return G_t is the total **discounted** reward, γ ∈ [0,1] (p.14). Reward is one action; return is the discounted total of one episode; value is the mean return over many episodes (p.14).
- Policy maps state → action, either deterministic or stochastic (p.14).
- Bellman: value = one-step reward + γ × value of the next state(-action) (p.15).
- Model-based (planning) = dynamic programming with a **known** MDP (P and R known). Model-free (RL) = estimate the value function of an **unknown** MDP by interacting (p.17). **Q-learning and DQN are model-free.**
- "Reward function matters" (p.19): the agent optimises whatever reward is designed.
- Exploration = gather more information; exploitation = make the best decision given current information (p.21).
- ε-greedy: ε decreases over training, so there is more exploration early and more exploitation late (p.21).
- Q-learning is **off-policy**: it behaves with ε-greedy but updates toward the **max** Q in the next state (p.23).
- Algorithm (p.24): (1) initialise Q to zero and pick the initial state → (2) pick an action with ε-greedy → (3) observe (S, a, R, S′) → (4) update Q with the target max Q(S′,·) → the next state becomes the current state → repeat.
- With α = 1 the update overwrites: Q(S,A) = R + γ max Q(S′,·) (p.26).
- With a converged Q-table, the policy is to follow the max Q in each state (p.29).
- DQN: the network takes the state S and outputs the Q-value of **every** action at once (p.31). Experience replay stores samples, and **random batches** are drawn. A **target network** gives fixed targets; only the Q network is trained; weights are copied to the target every T steps (pp. 32–33).

**Effect of hyperparameters** (slides + A6 + verified scenarios)
- **γ ↑**: future rewards weigh more; values grow (with a goal self-loop, V(goal) = R/(1 − γ): 200 at γ = 0.5, 500 at 0.8, 1000 at 0.9). The normalised values become flatter (γ = 0.9: 100/90/81/72.9; γ = 0.5: 100/50/25/12.5).
- **γ = 0**: myopic. Only Q(B,F) = Q(E,F) = Q(F,F) = 100 and everything else is 0, so from C or D the greedy choice is an arbitrary tie and **no path is learned**.
- **γ = 1 with a rewarding self-loop (or no terminal state)**: values **diverge**. In Python, Q(F,F) grows by 200 every sweep: 200, 400, 600, …
- **α**: α = 1 gives full replacement, which is fine for deterministic problems like the rooms. With α < 1 values approach the target gradually (α = 0.5: Q(B,F) = 50, then 75, …). α too small → slow learning; α large in stochastic environments → noisy estimates.
- **ε too high for too long**: mostly random behaviour (A6: ε ≈ 0.905 after 2,000 episodes). **ε = 0 from the start**: no exploration, which risks getting stuck on poor actions.
- **Number of bins (A6)**: more bins give finer state resolution but an exponentially larger table and slower learning.

**Tempting FALSE statements**
- "Q-learning is on-policy because it uses ε-greedy." (Off-policy: the target uses the max.)
- "Q-learning requires the transition matrix P." (Model-free.)
- "RL needs a labelled dataset / ground truth."
- "RL data are i.i.d."
- "The return is the undiscounted sum of rewards." (The slides define it as discounted.)
- "Value = reward of the best single action."
- "In the rooms example the converged Q(B,F) is 100 because R(B,F) = 100." (100 only after the first update or after normalisation; the converged raw value is 500.)
- "The optimal path from C is unique." (D→B and D→E tie.)
- "Increasing ε over training increases exploitation."
- "DQN trains the target network at every step." (The target stays fixed and is copied every T steps.)
- "Experience replay feeds consecutive samples in order." (A random batch is drawn.)
- "RL assumes a deterministic environment." (A6 Q5 = FALSE.)
- "Tabular Q-learning handles continuous states without modification." (A6 Q9-C is false; discretisation or DQN is needed.)

### LLM and agentic AI (Lecture 12)

**State and trend (pp. 3–8, revised after the lecture, so lower certainty)**
- "Capability is now measured in task length." Per METR, the task length an agent finishes with 50% reliability "doubles every 3.6 months".
- "On every test where a person can be scored too, the models are at the ceiling."
- "Optimization contests: 48th percentile of human entrants in 2025, 98th today."
- "What is left is what we cannot score — judgment, learning speed, the best people."
- Reading the trend honestly (p.8):
  1. "Measured on software and research tasks — not site work."
  2. "Beats skilled humans where the answer is checkable."
  3. "Worse than an expert where feedback is slow."
  4. "Newest error bars span days — improving faster than we can measure."
  5. "Cheap benchmarks resemble training environments, so they inflate."
  6. "Your problem needs your own evaluation."
- "Volume is not understanding"; "Verified is not understood" (pp. 5–6).

**Frontier-model facts (p.10)**
- "Transformer-based — now sparse mixture-of-experts."
- "About a million tokens of context is the baseline."
- "Natively multimodal: text, images, audio, video."
- "Reasoning is a dial: more thinking buys more accuracy."
- "Post-training supplies most of the useful behaviour."
- "The model is not the product. The system around it is."

**From NLP tasks to general capability (p.11)**
- "One model plus a prompt replaced the task-specific zoo."
- What we measure now: reasoning (think before answering), code (work in a real repository), long context (find what matters), tool use (call, read, recover), task completion (end to end).

**Emergent phenomena (p.12)**
- In-context learning ("the task comes from the prompt").
- Instruction following and chain-of-thought.
- Tool use.
- Long-horizon task completion ("hours, unattended").
- **"Caution: some 'jumps' are artefacts of the metric."**

**Key technologies (p.13)**
- Transformer and self-attention (now with sparse MoE).
- In-context learning.
- Post-training: **SFT, RLHF, RL on checkable answers**.
- Inference-time reasoning.
- Tool use, standardised by MCP.
- Context engineering and the harness.

**Architecture (pp. 15–19)**
- CNN: a local kernel slides over the input (recap).
- RNN: a hidden state h is passed step to step with shared weights U (input→hidden), V (hidden→hidden), W (hidden→output); unfolded over time, so processing is sequential.
- Transformer: Vaswani et al. 2017, "Attention Is All You Need" (Google Brain/Research + U. Toronto; "Cited by 285115" on the slide). The abstract on p.17 says it is "based solely on attention mechanisms, dispensing with recurrence and convolutions entirely", "more parallelizable and requiring significantly less time to train".
- Original model: encoder–decoder stack (the figure shows 6 + 6) for translation.
- Components (p.19): input/output embedding, **positional encoding** (added), multi-head attention, **masked** multi-head attention in the decoder, add & norm, feed-forward, linear + softmax output probabilities, outputs "shifted right".
- **"Attention lets the model relate any two positions directly, however far apart they are in the sequence."**
- **GPT-3 is a stack of 96 Transformer *decoders*** (decoder-only) that predicts the next token (p.21).

**Training (p.20)**
- Self-supervised next-word prediction: the "correct output (labels)" are simply the next words of raw text ("Cloze exercise", "Generated training examples").
- No human labelling is needed for pre-training. Note: the slide calls it "cloze", but the examples are left-to-right next-word prediction.

**In-context learning (pp. 23–25)**
- Few-shot = task description + a few examples + the prompt; **"No gradient updates are performed."**
- The same sentence ("The company anticipated its operating profit to improve.") is completed as "Positive" (sentiment demonstrations) or "Finance" (topic demonstrations). The task is inferred from the demonstrations.
- **Flipped labels** (p.25): with deliberately wrong mappings (sports → animal, vegetables → sport, animals → plant/vegetable), the model completes llama/cat/elephant → plant/vegetable, cucumber/peas → sport, rugby → animal. It follows the mapping in the prompt rather than world knowledge.

**Prompts (p.26)**: role / format instructions ("act as a Linux terminal … only reply with the terminal output inside one unique code block … do not write explanations").

**RLHF (pp. 27–28)**: "Aligning language models with user intent".
- Step 1: collect demonstration data and train a supervised policy (a labeler demonstrates; SFT fine-tunes GPT-3.5).
- Step 2: collect **comparison** data; a labeler **ranks** outputs (D > C > A > B); train the **reward model**.
- Step 3: optimise the policy against the RM with **PPO** (an RL algorithm). The PPO policy is initialised from the SFT policy; the reward r_k is used to update the policy.
- p.28 loop: RL algorithm ↔ environment (action / observation); a reward predictor learned from human feedback supplies the predicted reward. This connects S11's RL to LLMs.

**Agentic AI (pp. 30–35)**
- Non-agentic (zero-shot): "type out an essay … from start to finish in one go, without using backspace".
- Agentic: outline → web research? → first draft → consider revisions → revise (iterative loop).
- "An agentic AI workflow is a process where an LLM-based app executes multiple steps to complete a task."
- Ng: "there are different degrees to which systems can be agentic" (adjective "agentic" instead of a binary "agent").
- Autonomy spectrum (p.35):
  - **Less autonomous**: all steps predetermined, all tool use hard-coded, autonomy only in text generation.
  - **Semi-autonomous**: the agent can make some decisions and choose tools; all tools predefined.
  - **Highly autonomous**: the agent makes many decisions autonomously and "can create new tools on the fly".
- Less vs more autonomous essay pipelines (p.34): the more autonomous one lets the LLM choose among tools (web search, news, arXiv; web fetch, pdf-to-text), fetch the 5 best sources, draft, then "reflect and improve draft".

**Benefits (pp. 36–39)**
- "Much better performance". HumanEval: GPT-3.5 non-agentic 48%, GPT-4 non-agentic 67%. Agentic systems (reflection, tool use, planning, multi-agent) reach about 75–95% even with GPT-3.5. **An agentic GPT-3.5 beats a non-agentic GPT-4.**
- "Faster than humans because of parallelization": 3 parallel searches × top 3 = 9 parallel downloads.
- "Modular: can add or update tools, swap out models" (swap the search engine for "new web" or "news", swap the LLM).

**Applications (pp. 40–43)**
- Invoice: 4 required fields (biller, biller address, amount due, due date); PDF-to-text → LLM → update-database tool.
- Customer email: extract key info → orders-database query → draft response → **request human review**.
- Customer-service agent is "more challenging" because the "required steps [are] not known ahead of time".

**Task decomposition (pp. 45–50)**
- Direct generation is "surface level, covers obvious facts only"; a 3-step workflow is "still not good enough"; a 5-step workflow adds a first draft, revision analysis and revise.
- Building blocks (p.49): see Q10 in §4.
- Tip: if neither the LLM nor a tool can complete a step, decompose further or add **human-in-the-loop**.

**Evals (pp. 51–54)**
- **Code-based = objective evals; LLM-as-judge = subjective evals.**
- **End-to-end vs component-level.**
- "Examine traces to perform error analysis."
- Example error: the response mentions competitors ("we're much better than our competitor CompCo"). Objective eval: `if (competitor in response): num_competitor_mentions += 1`.
- LLM as a judge: "Assign the following essay a quality score between 1 and 5".

**MCP (pp. 57–61)**
- "Function calling: every agent wired to every tool by hand" (M × N, each integration "with its own schema, authentication and error handling"). "MCP: publish a tool once, any client can use it" (M + N).
- History: Anthropic, November 2024 → Linux Foundation, December 2025.
- Analogy: "The trade's card" / "the standard terminal" = the MCP server; "the banks agreed on the message, not on the machine".
- Architecture: **three participants (host → client → server)**, "one client per server connection". JSON-RPC. Transports: stdio (local) or streamable HTTP (remote). "Elicitation — the server asks the user". "Stateless — every request carries its own protocol version and capabilities".
- "A server exposes **tools, resources and prompts**"; **"The model still decides what to call, and when."**
- "A tool is a function the model may call; a resource is data it may read." "The server is ordinary Python — the protocol only describes it to the client." Example: `peak_strain(bridge_id, start, end)` on a bridge-monitoring server ("Gauge B3-S07 peaked at 412 µε").
- Where it fits: a solver exposed as a tool; a sensor archive as readable resources; "design code retrieved, not recalled from training data".
- Where it bites: "Anything a tool returns is untrusted input"; "The agent inherits the server's credentials". Rule: "Small tool surface. Narrow scope. Confirm the irreversible."

**Skills (pp. 62–64)**
- A folder with SKILL.md (name, description, procedure); "the description is the trigger"; "open standard since 2025; at the Agentic AI Foundation since October 2026".
- **Progressive disclosure**:
  1. Discovery at startup: name + description only, about tens of tokens each.
  2. Activation when the task matches: the whole SKILL.md body is read into context, kept under 500 lines / 5k tokens.
  3. Execution only if the body says so: references/ are read and scripts/ are run; this costs nothing until called.
- "Write the description for triggering; write the body for doing."
- Example `bridge-load-rating` (CSA S6): "never hand-calculate"; report F, the live-load capacity factor; "Stop and flag any girder with F < 1.0".
- Skill vs subagent: a skill runs in the agent's own context; a subagent has its own context window and reports back. "Choose by where the context should live." A skill makes a repeatable procedure repeatable; a subagent gives isolation and parallel work. **"Start with one agent. Multi-agent is a cost, not a goal."**

**Harness and context (pp. 65–69)**
- "The model is one component. The harness is the rest."; "where most of the engineering effort goes"; "the part you actually control".
- Harness components: system prompt, tools, skills, subagents, memory, governance (approvals, sandboxing, audit logging). **"Changing the harness usually moves performance more than changing the model."**
- Harness example (Anthropic, 24 Mar 2026): planner → generator → evaluator, 5–15 iterations, runs of up to 4 h.
  - "The judge is separate because an agent grading its own work skews positive."
  - "Context reset with a handoff artifact, not compaction in place."
- Context engineering: "Context is a budget, not a container".
  - **Retrieve** (just in time), **compact** (summarise history when the window fills), **isolate** (give a sub-task to a subagent), **offload** (keep state in files).
  - **"More context is not better — irrelevant material measurably costs accuracy."**
  - "You curate working memory; you do not word a request."
- "A skill changes what the model knows; MCP changes what it can reach"; "the harness is the container — it decides what reaches the model".
- Comparison table:

| | MCP | Skills | Harness |
|---|---|---|---|
| Question it answers | What can the agent reach? | How should the agent do it? | What happens on every turn? |
| Who writes it | Whoever owns the system | Whoever has the expertise | The team building the agent |
| When it enters the context | Tool definitions up front, once connected | Name and description only until the task matches | It decides what is in the context at all |
| How it fails | Untrusted output; inherited credentials | A vague description never triggers; a long body crowds the context | No evaluation, no stopping rule, self-grading |

- Quote on p.69: "If you're explaining how to do something, that's a skill. If you need the agent to access something, that's MCP."

**Civil engineering (p.70)**
- Plausible today: design checking ("report only the exceptions"); SHM triage ("alarm to drafted inspection request"); driving FE and CFD batches through tools; RFIs, submittals, specification cross-checks.
- Not plausible: "engineering judgement under liability"; "anything you cannot write a test for".
- **"The agent drafts. A licensed engineer is accountable."**

**Takeaways (p.71)**, verbatim:
1. "Still the foundation: transformer and in-context learning."
2. "What changed: post-training, reasoning, context, the harness."
3. "Agentic AI = LLM + tools + a loop + an evaluation."
4. "The loop is easy. The evaluation is the hard part."
5. "MCP standardises the interface — and makes tool output a boundary."
6. "Context is a budget. Spend it deliberately."
7. "Skill = how to do it. MCP = what it can reach. Harness = everything else."

**Tempting FALSE statements (LLM)**
- "In-context learning updates the model weights."
- "Transformers process tokens strictly one after another like RNNs."
- "GPT-3 is an encoder-only model."
- "Pre-training requires humans to label each next word."
- "RLHF's reward model is trained on regression targets typed by labelers." (It is trained on **rankings / comparisons**.)
- "PPO is used in step 1 of RLHF." (Step 3.)
- "MCP decides which tool the model calls." (The model decides.)
- "Tool outputs can be trusted because the server is ours."
- "More context always improves accuracy."
- "Multi-agent systems should be the default."
- "An agent should grade its own output."
- "Highly autonomous = all steps predetermined."
- "Agentic AI is best suited to tasks whose steps are unknown, multimodal and plan-as-you-go." (Those are the *harder* tasks.)
- "LLM-as-judge is an objective eval."
- "An agentic workflow cannot beat a stronger non-agentic model." (HumanEval counter-example.)
- "Agents can take engineering responsibility under liability."
- "A skill's whole body is loaded at startup."
- "Changing the model always moves performance more than changing the harness."
- "Benchmarks always reflect real-world site performance."

---

## 7. Formulas to use (instructors' form)

**Total reward (p.12) vs discounted return (p.14):**

$$\text{Total reward} = R_t + R_{t+1} + \dots \qquad\text{vs}\qquad G_t = R_t + \gamma R_{t+1} + \gamma^2R_{t+2} + \dots = \sum_{k=0}^{\infty}\gamma^k R_{t+k},\quad \gamma\in[0,1]$$

Here R_{t+k} is the reward k steps after t and γ is the discount factor. With γ < 1 and bounded rewards the sum is finite: a constant reward r gives G = r/(1 − γ).

**Policy:** $a = \pi(s)$ (deterministic); $\pi(a\mid s) = \mathbb{P}[A_t = a \mid S_t = s]$ (stochastic).

**Value functions:**

$$v_\pi(s) = \mathbb{E}_\pi[G_t\mid S_t=s],\qquad q_\pi(s,a) = \mathbb{E}_\pi[G_t\mid S_t=s, A_t=a]$$

**Bellman (p.15):**

$$v_\pi(s) = \mathbb{E}_\pi[R_t + \gamma v_\pi(S_{t+1})\mid S_t=s],\qquad q_\pi(s,a) = \mathbb{E}_\pi[R_t + \gamma q_\pi(S_{t+1},A_{t+1})\mid S_t=s, A_t=a]$$

**Sample form (p.22):** $Q(S_1,a_1) = R_1 + \gamma Q(S_3,a_3)$.

**Estimate (TD) error and update (p.22):**

$$\text{Error} = \big(R_1 + \gamma Q(S_3,a_3)\big) - Q(S_1,a_1),\qquad Q(S_1,a_1) \leftarrow Q(S_1,a_1) + \alpha\cdot \text{Error}$$

**Q-learning update (pp. 23–24, 26):**

$$Q(S_t,A_t) \leftarrow Q(S_t,A_t) + \alpha\big(R_t + \gamma\max_a Q(S_{t+1},a) - Q(S_t,A_t)\big)$$

- Equivalent A6 code form: `new_q = (1-α)·current_q + α·(reward + γ·max_future_q)`.
- With **α = 1**: $Q(S_t,A_t) = R_t + \gamma \max_a Q(S_{t+1},a)$.

**ε-greedy (p.21):**

$$a(t) = \begin{cases}\text{random } a\in\mathcal A & \text{w.p. } \epsilon_t\\ \arg\max_{a'} Q(s(t),a') & \text{w.p. } 1-\epsilon_t\end{cases}$$

This gives P(greedy) = 1 − ε + ε/|𝒜|. ε_t decreases with training. A6: ε ← max(0.05, 0.99995·ε) per episode.

**Normalisation (p.29):** $\hat Q = 100\cdot Q/\max Q$.

**Rooms closed form (derived and verified, not on the slides).** When the goal has a self-loop reward R_g and is non-terminal: $V(\text{goal}) = R_g/(1-\gamma)$. An action leading to a state d moves from the goal has $Q = \gamma^d R_g/(1-\gamma)$ and $\hat Q = 100\gamma^d$. If the goal is terminal: $Q = \gamma^d R_g$.

**DQN** (p.32 lists "Compute Loss" without a formula). The standard form, **not printed on the slides**: target $y = R + \gamma\max_{a'}Q_{\text{target}}(S',a')$, loss $=(y - Q(S,A;\theta))^2$ averaged over a random replay batch. The target network weights are copied from the Q network every T steps.

**Integration counts (p.57):** function calling M × N; MCP M + N.

**Attention** (diagram only on p.19; formula NOT printed): $\text{softmax}(QK^\top/\sqrt{d_k})\,V$.

---

## 8. Student questions asked in class

**None available.** There is no S11 transcript.

The S10 RL transcript (continuity) contains no student questions. Only the lecturer speaks; an "Unknown Speaker" says "it. Yeah." at 28:31.

---

## 9. Exam-style question ideas (38)

Tags: [format | operation]. RL items come first, then LLM/agentic items. Unless stated, Q-learning items use the R matrix of WE1 and the slide convention (F has a self-loop worth 100 and is not terminal).

**1.** [Short calc | apply] On the p.23 diagram, Q(S1,a1) = 4, R1 = 2, and the next-state Q-values are 3, 4, 7. With α = 0.5 and γ = 0.9, what is the new Q(S1,a1)?
A) 4.35 B) 5.8 C) **6.15** D) 7.6
*Answer C.* 4 + 0.5(2 + 0.9·7 − 4) = 6.15. Option A uses the action actually taken (Q = 3), which is SARSA, not Q-learning. *Concept: off-policy max target.*

**2.** [Inverse | find parameter] In the rooms example (α = 1), the converged value is Q(B,F) = 500 and R(B,F) = R(F,F) = 100. What is γ?
*Answer γ = 0.8.* Q(F,F) = 100/(1 − γ) = 500, and Q(B,F) = 100 + γ·500 = 500, both give γ = 0.8. *Concept: geometric series of discounted rewards.*

**3.** [T/F + why | evaluate] "In the converged rooms table, Q(B,F) = 100 because the reward for entering F is 100."
*False.* 100 is the value after the first update (or after normalisation). Converged raw Q(B,F) = 100 + 0.8·max Q(F,·) = 100 + 0.8·500 = 500. *Trap: confusing the first step with convergence.*

**4.** [Select all | analyse] Using the converged table (α = 1, γ = 0.8), which paths from C are greedy-optimal?
A) **C→D→B→F** B) **C→D→E→F** C) C→D→E→A→E→F D) C→D→C→D→B→F
*Answer A and B.* D→B and D→E both equal 400, a tie. *Trap: the slide shows only "e.g. C→D→B→F".*

**5.** [Short calc | apply] Repeat the rooms problem with γ = 0.5 (α = 1, F self-loop 100). Give converged raw Q(B,F), Q(D,B) and Q(D,C), and normalised Q̂(D,C).
*Answer 200, 100, 25; Q̂(D,C) = 12.5.* Q̂ = 100·0.5^d with d = 3 for D→C (C is three moves from F). Verified in Python.

**6.** [Edge case | predict] In the rooms problem with γ = 0, after convergence, which is true?
A) All Q-values are 0.
B) **Only Q(B,F), Q(E,F) and Q(F,F) are non-zero, so an agent starting in C cannot identify a route to F.**
C) Q(C,D) = 100.
D) The table diverges.
*Answer B.* A myopic agent sees only immediate reward; from C and D all options tie at 0. *Concept: role of γ.*

**7.** [T/F + why | edge] "Setting γ = 1 in the rooms problem (F self-loop reward 100, F not terminal) still gives a finite converged Q-table."
*False.* Q(F,F) = 100 + Q(F,F) has no finite solution. In Python Q(F,F) grows by 200 per sweep. A γ < 1 or a terminal goal is needed. *Concept: discounting keeps returns finite.*

**8.** [Short calc | apply, α < 1] Start from an all-zero rooms table with α = 0.5 and γ = 0.8, and apply the transitions B→F, D→B, B→F, D→B in that order. What is Q(D,B) at the end?
A) 20 B) 32 C) **40** D) 80
*Answer C.* Q(B,F): 50 → Q(D,B) = 0.5(0 + 0.8·50) = 20 → Q(B,F) = 50 + 0.5(100 − 50) = 75 → Q(D,B) = 20 + 0.5(0.8·75 − 20) = 40. Verified.

**9.** [Short calc | transfer] The goal is moved to room C: R(D,C) = 100, a self-loop R(C,C) = 100, and every other move is worth 0 (F→F removed). With α = 1 and γ = 0.8, give normalised Q̂(A,E) and the greedy path from A.
*Answer Q̂(A,E) = 64; path A→E→D→C.* E is two moves from C, so Q̂ = 100·0.8² = 64. Verified (raw values 500/400/320/256 again).

**10.** [Short calc | variant reward] Every move gives −1, except a move into F, which gives +100; F is terminal; γ = 0.8. Compute Q(D,B) and Q(D,C).
*Answer Q(D,B) = −1 + 0.8·100 = 79; Q(B,D) = Q(C,D) = −1 + 0.8·79 = 62.2; Q(D,C) = −1 + 0.8·62.2 = 48.76.* Verified.

**11.** [Interpretation | inverse] Every move (including into F) gives −1, γ = 1, F terminal. The converged Q(C,D) = −3. What does this number mean?
*Answer:* minus the number of moves still needed, C→D→B→F = 3 moves. A step penalty makes the agent prefer the shortest path. *Concept: reward design ("Reward function matters", p.19).*

**12.** [Short calc | apply] ε-greedy with ε = 0.2 over 4 actions, where the random branch picks uniformly from all 4 actions. What is the probability of taking the greedy action?
A) 0.80 B) **0.85** C) 0.20 D) 0.95
*Answer B.* 0.8 + 0.2/4 = 0.85. *Trap: forgetting that the random branch can also hit the greedy action.*

**13.** [Diagnose | analyse] A student runs the A6 trainer with 2,000 episodes. The code multiplies ε (starting at 1.0) by 0.99995 after every episode, with a floor of 0.05. Test rewards are poor. What is the most likely cause?
*Answer:* at the end ε = 0.99995^2000 ≈ 0.905, so the agent is still about 90% random. Exploration never decays enough; about 59,900 episodes are needed to reach ε = 0.05. Fixes: a faster decay or more episodes. *Concept: exploration–exploitation schedule.*

**14.** [Short calc | link] With rewards 0, 0, 100 along C→D→B→F and γ = 0.8, compute the discounted return from C. Which entry of the normalised table equals it?
*Answer 64 = Q̂(C,D).* *Concept: return; normalised Q = discounted return to the goal.*

**15.** [T/F + why | understand] "Q-learning is on-policy because the agent chooses its actions with ε-greedy."
*False.* It is off-policy: the behaviour action is ε-greedy, but the update target uses max_a Q(S′,a), the greedy target action (p.23).

**16.** [Spot the error | evaluate] A solution writes the Q-learning update as Q(S1,a1) ← Q(S1,a1) + α(R1 + γQ(S2,a2) − Q(S1,a1)), where a2 is the ε-greedy action actually taken next. What is wrong?
*Answer:* Q-learning must use max_a Q(S2,a), the target action, not the next behaviour action. The written rule is the on-policy (SARSA-style) update. On p.23's numbers the two rules give 6.15 vs 4.35.

**17.** [Order the steps | remember] Put the DQN loop in order:
(a) copy the Q-network weights to the target network every T steps
(b) sample a random batch from replay
(c) interact and store transitions (experience replay)
(d) compute the loss between the Q-network prediction and the target-network prediction
(e) train only the Q network

*Answer c → b → d → e → a* (p.32).

**18.** [Select all | understand] Why does DQN use a separate target network?
A) **It provides a fixed target to chase.**
B) **It makes training more stable.**
C) It doubles the learning rate.
D) It removes the need for exploration.
*Answer A and B* (p.33).

**19.** [Single choice | classify] Which method is model-based in the slides' sense?
A) Q-learning
B) DQN
C) **Dynamic-programming planning with known transition probabilities and rewards**
D) ε-greedy exploration
*Answer C* (p.17). Q-learning and DQN are model-free.

**20.** [Matching | remember] Match each definition to reward, return or value: (i) the mean return over many episodes; (ii) the feedback for a single action; (iii) the total discounted rewards until the end of an episode.
*Answer (i) value, (ii) reward, (iii) return* (p.14). The optimal policy maximises value (expected return).

**21.** [Inverse | apply] A normalised Q-table entry is 64 and the largest raw entry is 500. What is the raw entry?
*Answer 320* (64 × 500/100).

**22.** [Short calc | transfer] A tabular Q-learner for CartPole discretises 4 state variables into 30 bins each, with 2 actions. How many Q-entries? Why does this motivate DQN?
*Answer 30⁴ × 2 = 1,620,000.* The table grows exponentially with state dimensions and cannot generalise between bins. DQN maps the state to Q-values for all actions with a neural network (p.31).

**23.** [T/F + why | evaluate a slide] "The matrix labelled 'Step 1: Initialization Q-table' on the rooms slide, with Q(B,F) = 100, is the initial Q-table."
*False.* Q is initialised to zeros (p.24). The 100 is the result of the first update.

**24.** [Scenario | apply, civil] A bridge-inspection drone must learn by trial and error which route minimises battery use while photographing all piers. Which formulation fits?
A) Supervised regression on labelled routes.
B) **RL: state = position and battery; action = next waypoint; reward = −energy per move, a bonus for completing; episodes = flights.**
C) K-means on waypoint coordinates.
D) PCA of images.
*Answer B.* It is sequential decision-making with no labelled ground truth. *Concept: RL formulation (S10/S11).*

**25.** [Single choice | understand] In few-shot in-context learning:
A) the model is fine-tuned on the examples;
B) **the examples are put in the prompt and no gradient updates are performed;**
C) the reward model is retrained;
D) the context window is cleared.
*Answer B* (p.23).

**26.** [Predict | analyse] A prompt maps sports → "animal", vegetables → "sport" and animals → "plant/vegetable" (deliberately wrong). The query is "dog:". What does an ICL-capable model most likely output, and what does this show?
*Answer "plant/vegetable".* The model follows the mapping given in the prompt, not world knowledge (p.25). The task comes from the prompt.

**27.** [Select all | remember] Which statements about RLHF (InstructGPT) are true?
A) **Step 1 fine-tunes the model on human demonstrations (SFT).**
B) **The reward model is trained from human rankings of several outputs.**
C) **PPO optimises the policy against the reward model.**
D) Step 3 requires a human to rate every output in real time.
*Answer A, B, C* (p.27). In step 3 the reward model supplies the reward.

**28.** [Short calc | apply] A firm has 4 AI clients and 6 engineering tools (solver, sensor DB, design-code library, issue tracker, CAD, scheduler). How many integrations with per-pair function calling vs with MCP?
*Answer 24 vs 10* (M × N vs M + N, p.57).

**29.** [Matching | understand] Match "what can the agent reach?", "how should the agent do it?" and "what happens on every turn?" to MCP, Skill and Harness.
*Answer MCP, Skill, Harness* (p.69).

**30.** [Single choice | apply] Which is true of a Skill at startup?
A) The whole SKILL.md body and all scripts are loaded.
B) **Only the name and description (about tens of tokens) are loaded; the body loads when a task matches.**
C) Nothing is loaded until the user names the skill.
D) The scripts run once.
*Answer B* (p.62, progressive disclosure).

**31.** [Select all | evaluate] Which are risks or good practices for MCP named in the slides?
A) **Tool output is untrusted input.**
B) **The agent inherits the server's credentials.**
C) **Keep a small tool surface and narrow scope, and confirm irreversible actions.**
D) MCP decides which tool to call, so the model cannot misuse tools.
*Answer A, B, C* (p.61). D is false: "the model still decides what to call, and when" (p.59).

**32.** [T/F + why | evaluate] "Filling the context window with every available document always improves an agent's accuracy."
*False.* "Context is a budget, not a container… more context is not better — irrelevant material measurably costs accuracy." Use retrieve / compact / isolate / offload (p.67).

**33.** [Classify | analyse] A system follows fixed steps (OCR → extract 4 invoice fields → write to the DB); the LLM only generates text and all tool calls are hard-coded. What degree of autonomy is this? What changes would make it "highly autonomous"?
*Answer:* less autonomous. Highly autonomous means the agent makes many decisions itself and can create new tools on the fly (p.35). Semi-autonomous means it chooses among predefined tools.

**34.** [Single choice | apply] A customer-email agent sometimes praises the company over competitors by name. The best first evaluation is:
A) an LLM-as-judge quality score from 1 to 5;
B) **a code-based (objective) check that counts competitor names in each response;**
C) retraining the model;
D) adding more context.
*Answer B* (pp. 52–53). Objective errors are checked with code; LLM-as-judge is for subjective qualities.

**35.** [T/F + why | understand] "In the planner–generator–evaluator harness, the generator should grade its own output to save cost."
*False.* "The judge is separate because an agent grading its own work skews positive" (p.66).

**36.** [Choose a method | civil, evaluate] Which tasks do the slides list as plausible for agentic AI in civil practice today? Select all.
A) **Design checking that reports only the exceptions**
B) **SHM triage: turning an alarm into a drafted inspection request**
C) Final sign-off on a bridge rating under professional liability
D) **Driving FE/CFD batches through tools**
*Answer A, B, D.* C is "engineering judgement under liability", which is not plausible. "The agent drafts. A licensed engineer is accountable." (p.70)

**37.** [Compare | understand] Which statement correctly contrasts an RNN with a Transformer?
A) Both relate distant tokens only through a chain of hidden states.
B) **The RNN passes a hidden state step by step; attention lets the Transformer relate any two positions directly, however far apart.**
C) The Transformer uses convolutions over the sequence.
D) GPT-3 is an encoder-only Transformer.
*Answer B* (pp. 16, 19). GPT-3 is a stack of 96 decoders (p.21).

**38.** [Select all | evaluate, "reading the trend"] Which cautions about LLM benchmark claims appear in the lecture?
A) **Cheap benchmarks resemble training environments, so they inflate.**
B) **Results are measured on software and research tasks, not site work.**
C) **Models are worse than an expert where feedback is slow.**
D) Benchmarks remove the need for your own evaluation.
*Answer A, B, C.* D contradicts "Your problem needs your own evaluation" (p.8).

*Optional stretch (beyond the slides, label as such in the app):* the scaled dot-product attention calculation of WE9 (q = [1,0], keys [1,0] and [0,1], d_k = 2 → weights 0.670/0.330).

---

## Appendix A. Slide errata, inconsistencies and transcript errors (the app must not copy them)

1. **Lecture 11 pp. 26, 27, 28 (= SQ pp. 38–40, 43–45).** The label "Step 1: Initialization Q-table" sits above matrices that already contain Q(B,F) = 100 (and Q(D,B) = 80 on p.27). These are tables after one or two updates. The true initialisation is all zeros (p.24: "Initialise Q-Value … with zero value").
2. **Lecture 11 p.28** duplicates p.26 (same update Q(B,F) = 100, different layout). It is not a third step.
3. **Lecture 11 p.29:** the normalised entry 51 is 51.2 rounded (256/500 × 100).
4. **Lecture 11 p.29:** "eg. C → D → B → F". C → D → E → F is equally optimal (Q(D,B) = Q(D,E) = 400). Both must be accepted.
5. **Lecture 11 pp. 26–29:** the converged values (500/400/320/256) silently assume the goal F is **not terminal** and has a self-loop R(F,F) = 100. With a terminal F, the raw values are 100/80/64/51.2. The slides do not state this assumption (verified in Python).
6. **Lecture 11 p.12:** the printed "Σ_t^∞ R_t" reuses the summation index as the lower limit. The handwritten "γⁿRₙ" has inconsistent indexing (the correct form is γ^k R_{t+k}, as on p.14).
7. **Lecture 11 p.22 vs p.23:**
   - The next state is called S3 on p.22 and S2 on p.23–24.
   - p.22's error and update use Q(S3,a3), the next action as drawn, which is a SARSA-style target.
   - Q-learning proper (p.23) uses max_a Q(S′,a).
   - p.22 has a red box around "Q(S3" (an annotation, possibly marking the term that becomes the max).
8. **Lecture 11 pp. 14–15, 23:** the reward is indexed R_t (the same t as the action), not Sutton–Barto's R_{t+1}. This is not an error, but stay consistent.
9. **Lecture 11 p.21:** the ε-greedy formula does not say whether the random branch excludes the greedy action. With the printed form, P(greedy) = 1 − ε + ε/|𝒜|.
10. **Lecture 11 pp. 10–19 Frozen Lake legend "S: Safe":** S is the start cell (Gao in S10: "the starting state is S"). F means "Frozen" here but is the goal room in the rooms example.
11. **Lecture 12 p.15 (CNN recap figure):** output entries (row 1, col 2) and (row 4, col 2) are printed as **220 / −220**. Cross-correlation of the drawn 7×7 input with the drawn Sobel kernel gives **230 / −230**; the other 23 entries match. The operation shown is cross-correlation (no kernel flip).
12. **Lecture 12 p.20:** labelled "Cloze Exercise", but the generated examples are left-to-right **next-word prediction**, not fill-in-the-blank or masked LM. Do not teach "cloze = GPT pre-training objective" as a different technique.
13. **Lecture 12 p.37:** the GPT-3.5 "Non-agentic (48%)" dot is plotted at about 42% on the x-axis. Use the label (48%).
14. **Lecture 12 pp. 3, 4, 6:** dates (20 Nov 2026 METR data; "late November 2026" scores; Nature news 25 Nov 2026, correction 26 Nov 2026) postdate or equal the lecture date. The deck was revised after S11, so these slides may not have been presented as they now appear.
15. **Lecture 12 p.25:** the prompt deliberately uses wrong labels (horse: plant/vegetable, etc.). It is not an error, and the app must not "correct" it.
16. **Lecture 12 p.30:** "Non-agentic workflow (zero-shot)" uses "zero-shot" to mean a single pass with no iteration. In the ICL sense, zero-shot means no examples in the prompt. Keep the senses separate.
17. **S10 transcript (RL part, Gao):**
    - Reward is described as an "error" to minimise ("I will give a like maybe arrow like 10, but if it just drop the mouse, maybe I will give like 1000 as an arrow"). The correct framing is that the agent **maximises (discounted) reward / expected return**.
    - ASR errors:
      - "microsystem" / "MDT clerical decision process" = Markov decision process
      - "linguistic regression" = logistic regression
      - "pose", "jogging its pose" = holes / falling into holes
      - "treble state" = terminal state
      - "brakes" = bricks
      - "Ji Pei" = Qipei
      - "identity distributed" = identically distributed
      - "Richard" = Richard Sutton (Turing Award)
18. **Assignment 6 (not a slide, but relevant):**
    - The "Exploration Decay" slider is passed to `train_agent` but unused (0.99995 is hard-coded).
    - The Q-table is initialised uniformly in [−0.01, 0.01], not zeros as on slide 24.
    - Terminal transitions are not updated (`if not terminated:`).
    - "Marcov" is a typo.

## Appendix B. Errors found in the `estudio/` notes

- **S11 has no `estudio/` folder** (no transcript, so no auto-generated notes). Nothing to audit for S11.
- For the RL continuity material only, the S10 `estudio/` notes, which belong to the S10 report:
  - `resumen.md` calls "Agent / Environment / State / Action / Reward" "los cinco elementos básicos". This conflates the agent–environment loop with the **MDP's five elements ⟨S, A, P, R, γ⟩** that Gao lists in S10.
  - `problemas.md` (problem 5) assigns Frozen Lake rewards of +1 at G and −1 at H. Neither lecture states these values; they are invented for illustration.
