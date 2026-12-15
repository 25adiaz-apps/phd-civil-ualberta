# Analysis of Sessions S02 and S03 (CIV E 779 Structural Reliability, Prof. Yong Li, Fall 2026)

Sources read in full:
- Transcript `S02_Structural_Reliability_Lecture.txt` (≈ 00:23 to 2:35; export note says "may be incomplete").
- Transcript `S03_Probability_Theory_Lecture.txt` (00:00 to 2:42).
- Slides `01_Introduction.pdf`, all 79 pages (title on the deck: "Probabilistic Methods for Reliability and Risk Analysis", CIV E 779 Structural Reliability, Dr. Yong Li, yong9@ualberta.ca, office DICE 6-259).
- Slides `02a_Fundamentals_Probability_1.pdf`, all 85 pages (pages 1–48 for S02, 48–85 for S03).
- Third-party notes `estudio/S02`, `estudio/S03` used only as a cross-check (consistent with what is below; nothing new found there).

Timestamps: Otter.ai only stamps speaker changes, so a quote is given with the nearest preceding stamp, written "(~hh:mm:ss)". Quotes are cleaned of obvious transcription noise. Words in [brackets] are my reconstruction.

---

## 0. IMPORTANT FINDING ABOUT COURSE LOGISTICS

**`01_Introduction.pdf` does NOT contain any course-logistics slide.** I checked all 79 pages visually and also ran a text search for "exam, midterm, grade, grading, homework, assignment, project, quiz, syllabus, textbook, office hour, due". The only hits were words like "example" or "Grade 40/60 steel". There is no grading scheme, exam format, schedule, policy, textbook, or course outline in this deck. The deck has only: the title slide (instructor, e-mail, office) and technical content (decision making, uncertainty, data analysis, brain teasers, design philosophies, the general reliability problem, applications).

So the **only logistics information** in these sources comes from the S02 and S03 transcripts:

| Item | What was said | Source |
|---|---|---|
| Lecture format | One 3-hour block, "very intensive", with breaks (10 min; students voted for the longer breaks). Class nominally ends at 1:50–1:55 pm. | S02 (~58:20–1:04:57) |
| Homework 1 timing | "Homeworks … maybe not expect your first homework [until] week three [or] week four … the first homework probably will be in week four. So I give the easy start, and then gradually get used to my taste and my style." | S02 (~2:31:21, end) |
| Homework 1 content | "After this lecture, these two lectures, I will give you the first assignment. The first assignment is mainly about the [concepts] we have just talked about … some part is related to the next lecture. So basically, the first four weeks we only have one homework." | S03 (1:52:46) |
| Project | Student: "Are they going to be group projects?" Prof: "No, individual one … But if you have good reason to team up with one guy, then you can have your team project as well … don't try to have a [group] project for a whole class." | S02 (~2:31:21, end) |
| Project topic advice | "I would recommend you guys try to find some papers related to what you are working on … your thesis research … papers related to probability, uncertainty, reliability … then you will benefit your project … and also benefit the course." He then listed his group's projects: model uncertainty of code shear-strength equations, resistance factors for timber, PBEE of bridges with Bayesian updating, multi-fidelity reliability, risk-based pipeline inspection, oil-sands dike risk. | S03 (1:52:46–2:02:20) |
| Exam questions come from student questions | "Some of the [midterm] exam questions every year, almost every year, one or two exam questions are coming from the students. One guy came to ask me a question. I said, 'Oh, this is a great idea. Let me put it in exams.'" … "last year I think one guy had a very pretty question, and then I put that question in the exam, and that guy even cannot [figure] it out." | S02 (~59:41) |
| Notation is graded | "Never write E1 plus E2. If I see this one in your homeworks or in your exams, even though I know you understand the things correctly, I will [take marks off]." | S02 (~45:06–53:58) |
| Exam time pressure / memorize vs derive | Students who believed they could derive everything from the three axioms during the exam failed: "they don't have very much time during exam. So still we have to [know the derived results]." On inclusion–exclusion: "You can derive it if you want, or memorize it. But I recommend remembering." | S02 (~1:41:01 block, ~1:57:28) |
| Not everything must be memorized | "Maybe a lot of what I [say], the examples I give you, the information I give you, you do not memorize. It's just to help [you] understand, and then try to see how we relate the mathematics to the engineering practice … this course is going to be math intensive … but we try to give you more engineering feeling." | S02 (~59:41) |

No statement was found in S02/S03 or in these two decks about: grading percentages, the final exam date or format, open/closed book, formula sheet, calculators, or normal tables. These must come from other sessions or from the syllabus (eClass), not from these sources.

---

# SESSION 02

## S02.1 Topics actually taught (in order)

The first lecture (S01) has no transcript; the intro deck shows it ended at the general reliability problem. S02 starts with a recap of that.

| # | Topic | Slides | Transcript |
|---|---|---|---|
| 1 | Recap of the core problem of the course: P_failure = P[g(X) ≤ 0] = ∫_{g(x)≤0} f_X(x) dx. g = limit-state or performance function; X = random variable or random vector; f_X = (joint) PDF. The course is (a) how to formulate the problem, (b) how to solve the integral (special methods, not calculus tricks), (c) how to apply it. | 01_Intro p.73–76 | 00:23 |
| 2 | Applications: safety assessment of existing structures (P_f now vs code target, e.g., 10⁻⁶ vs 10⁻⁵, giving stakeholders transparency), reliability evaluation and calibration of design codes (NBCC adding new loads such as flood; resistance factors per material), reliability-based retrofit and design optimization, probabilistic performance-based engineering (PBE), risk-informed maintenance (his student's pipeline inspection planning). | 01_Intro p.79 | 00:23 |
| 3 | "Fundamental" has two meanings: basic, and deep understanding ("not just 'I know PDF'"). "Fun problems" in the slides test whether intuition is verified by the concepts. | — | 00:23 |
| 4 | Preface: wide applications of probability (biology, business, data mining, economy, engineering, environment, finance, medicine, physics, sociology, history, AI). Department will add an undergraduate reliability and risk course. | 02a p.2 | 00:23 |
| 5 | Random experiment or phenomenon: well defined, conceptually repeatable, uncertain outcome for a single trial, known possible outcomes → sample space. Examples: die S = {1,…,6}; AADT S = {x ∈ R: x ≥ 0}; Grade 60 steel f_y S = {f_y ∈ R: f_y > 0}; pipe under pressure S = {Not Yield, Yield}; RC beam S = {Safe, Failure}. | 02a p.3–7 | 00:23 |
| 6 | Life and engineering analogies (coin ↔ collapse or not; die ↔ next earthquake magnitude; lottery ↔ Grade 40 yield strength; medical test ↔ in-line pipeline inspection; e-mails per day ↔ AADT; first arrival at a store ↔ crack initiation time; stock price ↔ wind velocity; cake ↔ building design for future loads). Structural reliability analogy with an unfair coin. | 02a p.8–9 | 00:23 |
| 7 | Sample space S, null event Ø, sample point, random event E (simple or compound), occurrence of E. | 02a p.10–11 | 00:23 → 35:22 |
| 8 | Set theory (Cantor 1874) as the language that made probability a mathematical subject. Relation operators ∈, ⊂, ⊃, ⊆, ⊇; Venn diagrams. | 02a p.12–14 | 35:23 → 45:06 |
| 9 | Operations: union (commutative, associative), [break], intersection (abbreviation E1E2, precedence, use parentheses), complement. | 02a p.15–17 | 45:06 → 1:09:24 |
| 10 | Special events: mutually exclusive (m.e.) or disjoint; collectively exhaustive (c.e.); partition of the sample space (m.e.c.e.); examples f_y < 400 vs ≥ 400 MPa and {safe, failure}. | 02a p.18–19 | 1:09:24 → 1:12:46 |
| 11 | "Dictionary" event ↔ set terminology. | 02a p.20 | 1:12:46 |
| 12 | De Morgan's laws (two events and generalization). | 02a p.21 | 1:12:46 |
| 13 | Ex 1 (convince yourself with Venn diagrams). | 02a p.22–23 | 1:12:46 |
| 14 | Ex 2 highway system (B1, B2, T): E1 and E2 solved in class, E3 left as homework-style exercise. | 02a p.24–26 | 1:12:46 → 1:33:57 |
| 15 | Ex 3 truss member (T, R): sample space and events; student question on using the ratio R/T. | 02a p.27–28 | 1:33:57 → 1:41:01 |
| 16 | Ex 4 simply supported beam (P, x, reaction). Section summary. [break] | 02a p.29 | 1:41:01 |
| 17 | Probability definition (naïve vs non-naïve; measure theory "not in this class"), the three axioms, convention P[ ], inclusion–exclusion principle with a proof sketch done with students. | 02a p.30–32 | 1:41:01 → 1:57:28 |
| 18 | Ex 5 derived properties (P[Ø] = 0, P[Ā] = 1 − P[A] → P_f = 1 − P[safe], etc.). | 02a p.33 | 1:57:28 |
| 19 | Matching problem (n cards) → 1 − 1/e ≈ 0.63. | 02a p.34–36 | 1:57:28 → 2:03:34 |
| 20 | Birthday problem. | 02a p.37 | 2:03:34 |
| 21 | Newton–Pepys problem and the modified (pipeline system) version. | 02a p.38–42 | 2:11–2:18:00 |
| 22 | Conditional probability: motivation game (two dice given the sum), RC beam failure and cracks (problem posed, not solved), definition, chain rule (link to subset simulation), common mistakes (prior vs posterior, prosecutor's fallacy, conditional can be larger or smaller). | 02a p.43–47 | 2:18:00 → 2:31:21 |
| 23 | Disease test example posed (solution moved to S03). Brain teaser 1 (marbles, from S01) solved with conditional probability (≈ 0.747); announced as total probability theorem. Logistics (homework, project). | 02a p.48; 01_Intro p.45 | 2:31:21 → end |

## S02.2 Nomenclature (Session 02 plus the intro deck)

| Concept | Professor's symbol or name | Notes |
|---|---|---|
| Probability of failure | **P_failure** (intro deck); later **P_f** ("PF" in transcript); text "probability of failure" | Not necessarily physical failure: "probability of not achieving a desired performance" (00:23). |
| General reliability integral | P_failure = P[g(**X**) ≤ 0] = ∫_{g(**x**)≤0} f_**X**(**x**) d**x** | Bold **X** = random vector (basic random variables). 01_Intro p.75–76. |
| Limit-state function | **g(X)**, "limit-state function" or "performance function" | **g(X) ≤ 0 → failure; g(X) > 0 → survival** (01_Intro p.73). Equal to zero counts as failure. |
| Violation of limit state | "attainment of an undesirable condition"; failure event "in a general sense": physical failure, dissatisfaction of a requirement, limit-state exceedance | 01_Intro p.73 |
| Joint PDF | **f_X(x)** ("the joint probability density function, the joint PDF") | Integrand. "Hardly available, especially for high dimensional random space." |
| Demand / capacity | **D(X₁,…,X_n)** system response (engineering demand); **C(X₁,…,X_n)** system strength (engineering capacity) | 01_Intro p.75 flowchart. |
| Resistance / load effect | **R** (Resistance), **S** (Load Effect) | Pipe example plots; RC beam image shows g = R − S, P(Failure) = P(R < S). |
| Reliability | "probability of attaining the desired purpose"; **1 − P_failure** | 01_Intro p.74 |
| Risk (narrow sense) | **R = Σ_k P_failure\|scenario k · P[scenario k]** | Probability of failure from various causes = probability-weighted average of conditional failure probabilities (this is the TPT). Note **R** is reused for risk and for resistance. |
| Risk (broad sense) | **R = Σ_k P_failure\|scenario k · C[scenario k]** | Probability-weighted consequences (monetary loss). |
| Hoop stress | **σ_h = PD/(2t)**; yield **σ_y** | Pipe example; design target Pr[σ_h > σ_y] ≤ 10⁻⁴. Here the slide writes **Pr[ ]**. |
| Safety factor (ASD) | **R ≥ S/Ω, Ω ≥ 1** | R = allowable working stresses, S = elastically computed stresses. |
| LRFD / NBCC | **φR_n ≥ γ_D S_{D_n} + ψ(γ_L S_{L_n} + γ_{Q_i} Q_{i,n} + …)**; LRFD **φR_n ≥ Σ_{k=1}^{n} γ_k S̄_k** | φ resistance factor, γ load factors, ψ load-combination factor, subscript n = nominal. |
| Old strength design | ACI 318: **0.9R_n ≥ 1.4D_n + 1.7L_n**; AISC: **1.0R_n ≥ 1.7(D_n + L_n)** | Factors chosen "largely based on subjective judgement". |
| Specified minimum yield | **f_{y,min} = μ_{fy} − k σ_{fy}**; k ≈ 1.64 (5th percentile), 2.33 (1st percentile) | "95% of all produced bars have yield strength ≥ specified value." |
| Sample statistics | sample mean **x̄**, median **x_{0.5}**, mode **x̃**, sample variance **S² = (1/(n−1))Σ(x_i − x̄)²**, std **s**, sample COV **V̂_x = δ̂ = s/\|x̄\|** | COV symbol is **δ** (or V). Slide typo: the mean is written x̄ = Σx_i without 1/n. |
| Empirical CDF | **F_empirical(x) = (# observations ≤ x)/n = (1/n)Σ 1_{x_i ≤ x}**; alternative jump 1/(n+1) (McCuen & Snyder 1986; Coles 2001) | Step function. |
| Number of bins | **#bins = round(1 + 3.3 log₁₀ #sample)** (Sturges 1926) | "built-in functions are recommended". |
| Distribution labels | **N(μ, σ²)**, **LN(λ, ζ²)**, **Γ(·,·)** | Table of shear model error: e.g. LN(0.542, 0.235²) for CSA general method. |
| Model error ratio | **V_tested / V_predicted** | Test-to-prediction ratio; > 1 = conservative. |
| Goodness of fit | K–S test, A–D test ("highly recommended") | 01_Intro p.43 |
| Sample space | **S** | Set of all possible outcomes (sample points). |
| Null event | **Ø** (also **φ**) | "An event containing no sample point." |
| Random event | **E**, E₁, E₂ …; A, B, C | Subset of S. Simple (one sample point) or compound. |
| Sample point | **x** (set slides), **s** (dictionary), **ω** (RV slide) | "x ∈ E: x belongs to E; E contains x." |
| Proper subset | **A ⊂ B** or **B ⊃ A** ("A is properly included in B") | Strict, like "<". |
| Subset | **A ⊆ B** or **B ⊇ A** | Like "≤". "A implies B." |
| Union | **E₁ ∪ E₂ = {x \| x ∈ E₁ or x ∈ E₂}** | "Either E₁ or E₂". Never "+". |
| Intersection | **E₁ ∩ E₂ = {x \| x ∈ E₁ and x ∈ E₂}**, abbreviated **E₁E₂** | Never "×". |
| Complement | **Ē** (bar) = {x \| x ∉ E}; slides also use **F^c** | S̄ = Ø; Ø̄ = S. Prof says "E bar". |
| Mutually exclusive | **m.e.**, "disjoint": E₁E₂ = Ø | |
| Collectively exhaustive | **c.e.**: E₁ ∪ E₂ ∪ … = S | |
| Partition | **m.e.c.e.** events | |
| Probability | **P[E]** with square brackets: "convention: P[ ] indicates the probability of the event in [ ]" | He learned it from his supervisor. Slides also use P(F), P(A) occasionally. |
| Conditional probability | **P[B\|A]**, "probability of B given A", "conditional on A" | Defined only for P[A] ≠ 0. |
| Prior / posterior | prior **P[A]**, posterior **P[A\|B]** | |
| Other names | "Venn diagram", "De Morgan's rule/laws", "inclusion–exclusion principle", "chain rule", "divide and conquer", "prosecutor's fallacy", "Sally Clark case", "probabilistic mindset/thinking", "aleatory" vs "epistemic" uncertainty, "frequentist (classical)" vs "Bayesian", "deterministic / semi-probabilistic / full-probabilistic design", "Direct integration", "Stochastic sampling methods", "Approximate analytical methods". | β, U-space, Z, μ_X, σ_X, ρ are **not** used yet in S02/S03. |

## S02.3 Evaluation signals (verbatim, Session 02)

1. **Exam questions come from student questions.** "Some of the [midterm] exam questions every year, almost every year, one or two exam questions are coming from the students … Let me put it in exams." / "if you want to ask me questions … I may [put] something in the exam. I can guarantee you that." (~59:41)
2. **Notation penalty.** "Never write E1 plus E2. If I see this one in your homeworks or in your exams, even though I know you understand the things correctly, I will [take off marks]." (~45:06–53:58) The same applies to "×" for intersection: "maybe sometimes people confuse [intersection] with multiplication. Actually, they are not. So never write [E1 × E2]." (~1:04:57)
3. **Parentheses.** "Usually, intersection and union have the same [precedence]. So in order to avoid confusion, I recommend [parentheses] … let's try to avoid [writing E1 ∪ E2 ∩ E3 without them]." (1:07:46)
4. **Memorize vs derive.** Students who thought they could derive everything from the three axioms "in my exam … it was a failure … they don't have very much time during exam. So still we have to [know the derived rules]." (~1:41:01 block). Inclusion–exclusion: "Remember this one. [You will be using it] in class or in the exam … You can derive it if you want, or memorize it. But I recommend remembering." (~1:57:28)
5. **De Morgan.** "Remember these two rules, and we have to use it later." (~1:12:46 block)
6. **Things not to memorize.** The many examples and anecdotes: "you do not memorize. It's just … to help [you] understand." (~59:41)
7. **Understanding over recall.** "Not just 'oh, I know PDF or I know this rule'. That's not enough. We need to understand it … I will give you some fun problems to think about. If your correct intuition [is] verified by the fundamental concepts, [that] means you have good understanding." (00:23)
8. **"Very important" flags.**
   - Problem formulation: "how to do the mathematical modeling, how to describe it. That's very important." (00:23)
   - Venn diagrams: "we introduce [the] Venn diagram. It's very important." (~1:12:46 block / 45:06 block)
   - Probability axiom 3 condition: "[only] if E1, E2, E3 … are mutually exclusive. Very important." (~1:41:01)
   - Conditional-probability formulation of the RC-beam crack question: "That's very, very important" (2:27:00) and slide p.44 "Important concept here!"
9. **Common mistakes he named.**
   - "Confusing the prior with the posterior." (2:27:06)
   - Confusing P[A|B] with P[B|A], "the prosecutor's fallacy … very common mistakes in our life." (2:27:06)
   - Believing conditional probability is always larger (or smaller) than the unconditional one: "Sometimes it helps you increase probability, sometimes it helps to decrease." (2:31:21)
   - Reasoning with averages: Newton–Pepys/pipeline: "on average they are the same, but actually the chance is [different]." (~2:13:28–2:18:00)
   - "If you are too easy to convince by yourself, then you may make mistakes … try to be rigorous." (~1:57:28)
10. **He sometimes makes deliberate errors.** "If I made a mistake here, please point out. Sometimes I did it on purpose, or at least I will claim it on purpose, just to check whether you are with me." (~1:12:46 block, Ex 2)
11. **Active learning.** "Active learning is more efficient than the passive learning." (~1:41:01) He values conversation and questions.

## S02.4 Worked problems and in-class questions (Session 02)

### P1. Occurrence of a compound event (in-class question, 35:22)
- Question: E = {x₁, x₂}. If "E occurs", must both x₁ and x₂ be observed?
- Student answer: "one of them". Correct.
- Concept: the occurrence of E means the occurrence of **any one** of its sample points (02a p.11: E = {1,3,5} = "odd"; outcome 1 → E occurs; outcome 4 → E does not occur). Analogy: betting "small" (1,2,3) in a dice game.
- Trap: reading a compound event as "all its points happen together".

### P2. "Is 1 ≤ 2?" (trick question, 45:06)
- He asks "Is one less than two?" (yes) then "Is one less than or equal to two?" Students hesitate. Answer: yes, it is true (≤ means "not greater than").
- Purpose: explain ⊂ (proper, like <) vs ⊆ (like ≤). Example: E1 = {1,3,5}, E2 = {1,3}: E2 ⊂ E1 and also E2 ⊆ E1 are both correct. E3 = {1,3}: writing "E3 ∈ E1" is **wrong** (∈ is for sample points, not events); E3 ⊆ E1 is correct.
- Engineering version: E1 = {f_y ≤ 250 or 350 MPa}, E2 = {RC beam fails}; if E1 ⊆ E2, then the occurrence of E1 implies E2.

### P3. Union and intersection examples (multi-hazard)
- E1 = earthquake, E2 = tsunami: "earthquake or tsunami" = E1 ∪ E2. E1 = beam failure, E2 = column failure: "beam or column failure" = E1 ∪ E2.
- Not mutually exclusive: earthquake and tsunami (can occur together). Probably m.e.: tsunami and fire (his joke).

### P4. Partition examples (02a p.19)
- f_y sample space S = {f_y > 0}: E1 = {0 < f_y < 400 MPa}, E2 = {f_y ≥ 400 MPa}: E1E2 = Ø and E1 ∪ E2 = S → partition.
- S = {safe, failure}: partition {safe}, {failure}. "That's why when we talk about the safety … we are calculating the probability of failure … If we know probability of failure, we know the probability of being safe." (~1:12:46)

### P5. De Morgan verification with Venn diagrams (02a p.21)
- \overline{E₁ ∩ E₂} = Ē₁ ∪ Ē₂ ("E1 and E2 do not both occur" = "E1 does not occur or E2 does not occur").
- \overline{E₁ ∪ E₂} = Ē₁ ∩ Ē₂.
- Rule: complement each event and swap ∩ ↔ ∪. Generalizes to n events.

### P6. Ex 1: "convince yourself using Venn diagrams" (02a p.22–23)
- A ⊆ B ⇔ occurrence of A implies occurrence of B.
- A ∪ B occurs ⇔ A or B occurs; A ∩ B ⇔ A and B.
- A, B disjoint ⇔ cannot both occur on the same run (m.e.).
- A ∩ B̄: A occurs and B does not.
- (A ∩ B̄) ∪ (B ∩ Ā): one but not both occurs.
- (A ∩ B) ∪ (Ā ∩ B̄): both or neither occurs.

### P7. Ex 2: Highway system (02a p.24–26) — classic exam-style
- System: downtown ↔ island. Bridge B1 and tunnel T are in parallel (both connect downtown to a junction); bridge B2 is in series after them (junction ↔ island).
- Basic events: B1 = survival of bridge B1, B2 = survival of bridge B2, T = survival of tunnel T.
- (i) Traffic closed: **E1 = B̄₁T̄ ∪ B̄₂** (B2 fails, or both B1 and T fail).
- (ii) Traffic open: **E2 = Ē1 = \overline{B̄₁T̄ ∪ B̄₂} = (B₁ ∪ T) ∩ B₂** (by De Morgan: \overline{B̄₁T̄} ∩ B₂ = (B₁ ∪ T) ∩ B₂). Physical check: "you need to have B2 safe at the same time either B1 or T safe."
- (iii) Only one route open: **E3 = ((B₁T̄) ∩ B₂) ∪ ((B̄₁T) ∩ B₂)**. Left to students ("I will leave it to you", ~1:33:57).
- Points he stressed: define basic events first (step 1), then write the events of interest (step 2); "you have different ways to write it … they may look completely different, but actually they are the same" (check with Venn diagrams or the rules); obtaining E2 as the complement of E1 avoids re-reasoning.

### P8. Ex 3: Truss member under tension (02a p.27–28)
- T = {t | 0 < t} (load), R = {r | 0 < r} (resistance).
- (i) S = {(t, r) | 0 < t, 0 < r}: the first quadrant of the (r, t) plane; each point is a sample point.
- (ii) Load = resistance: **E1 = {(t, r) | t − r = 0}**, the 45° line. The slide writes {(t, s) | t − s = 0}; a student asked "what is s?" (1:40:40). It is a typo for r.
- (iii) Survival: **E2 = {(t, r) | 0 < t < r}** (below the line, r > t).
- (iv) Failure: **E3 = {(t, r) | 0 < r < t}**.
- "That's the structural reliability problem … what's the probability that the event E2 will occur."
- Student question: why not use the ratio γ = R/T (or T − R)? Answer: valid; the sample space becomes γ > 0 with E1 = {γ = 1}, failure {γ < 1}, survival {γ > 1}; it reduces the dimension from 2 to 1, "but nothing is free": you then need the distribution of a **function of random variables** (γ), which is not known even if the distributions of R and T are known. To be covered later. Previews g = R − S.

### P9. Ex 4: Simply supported beam (02a p.29)
- Span 6 units, load 10 ≤ P ≤ 30 at any position x ∈ [0, 6].
- (i) Sample space of load application: rectangle {(x, P) | 0 ≤ x ≤ 6, 10 ≤ P ≤ 30}.
- (ii) Reaction: R = Px/6 (reaction at the support opposite to the origin of x) → R ∈ [0, 30]: R = 0 when x = 0, R = 30·6/6 = 30 at x = 6 with P = 30. The reaction is a new random variable, a function of (x, P).
- (iii) R ≥ 20 ⇔ Px ≥ 120: region of the rectangle above the hyperbola P = 120/x (x from 4 to 6, P from 20 to 30). Interpretation: if the foundation capacity is 20 units, this region is foundation failure.
- Trap: the slide question says "left reaction" while the figure labels "sample space of right reaction", and with x measured from the left support, Px/6 is the right reaction (left = P(6 − x)/6). The sample space [0, 30] is the same either way.

### P10. Proof of inclusion–exclusion with the class (02a p.32; ~1:52–1:57)
- P[A ∪ B] = P[A] + P[B] − P[A ∩ B]. Venn reasoning: A ∩ B is counted twice.
- Proof: A ∪ B = A ∪ (B ∩ Ā), which are m.e. → axiom 3: P[A ∪ B] = P[A] + P[B ∩ Ā]. And B = B ∩ S = (B ∩ Ā) ∪ (B ∩ A), m.e. → P[B ∩ Ā] = P[B] − P[AB].
- Question to class: "How can we go from here to here?" Answer: write B = B ∩ S and S = A ∪ Ā.
- Three events: P[A∪B∪C] = P[A] + P[B] + P[C] − P[AB] − P[BC] − P[CA] + P[ABC] ("take too much away … add it back").

### P11. Ex 5: Derived properties (02a p.33)
(1) P[Ø] = 0; (2) P[Ā] = 1 − P[A] → **P_f = 1 − P[safe] = 1 − reliability** ("even though it's structural reliability … we are talking about failure always"); (3) P[AB] = P[A] + P[B] − P[A ∪ B]; (4) P[A ∪ S] = P[S] = 1; (5) P[A ∩ S] = P[A]; (6) P[A ∪ Ø] = P[A]; (7) P[A ∩ Ø] = P[Ø] = 0; (8) If A ⊆ B, P[A] ≤ P[B].

### P12. Matching (derangement) problem (02a p.34–36)
- n cards labeled 1…n are shuffled and flipped; you win if any card is in its original position. Chance to win?
- In-class question: for very large n, is it high or low? A student: "less than 50%". Prof's own intuition: should approach 1.
- Solution: C_i = i-th card matches. Event = C₁ ∪ … ∪ C_n. Inclusion–exclusion with P[C_i] = 1/n, P[C₁C₂] = (n−2)!/n! = 1/(n(n−1)), P[C₁…C_k] = (n−k)!/n!.
- P[∪C_i] = 1 − 1/2! + 1/3! − 1/4! + … + (−1)^{n+1}/n! → **1 − 1/e ≈ 0.632**.
- Values: n = 1: 1.0; 2: 0.5; 3: 0.667; 4: 0.625; 5: 0.633; 6: 0.632.
- Lesson: "Intuition breaks when n approaches infinity." Can be checked with Python simulation.

### P13. Birthday problem (02a p.37)
- n people, birthdays independent and uniform over 365 days. P(at least two share) = 1 − P(all different).
- n = 10: ≈ 11.7%; 20: ≈ 41%; 23: ≈ 50%; 30: ≈ 70%; 50: ≈ 97%. You do not need 366 people.
- Concept: complement rule; "at least one" → 1 − P(none).

### P14. Newton–Pepys problem (1693) and the modified pipeline version (02a p.38–42) — strong exam candidate
- A: 6 dice, at least one six: 1 − (5/6)⁶ ≈ **0.665**.
- B: 12 dice, at least two sixes: 1 − (5/6)¹² − 12(1/6)(5/6)¹¹ ≈ **0.619**.
- C: 18 dice, at least three sixes: 1 − Σ_{k=0}^{2} C(18,k)(1/6)^k(5/6)^{18−k} ≈ **0.597**.
- The expected number of sixes is 1, 2, 3 respectively, so each game requires "its average". They look "equally fair" but they are not: **A is best**. Pepys guessed C; Newton proved it (the slide says Newton "had a wrong intuition").
- Engineering analogy (p.42): pipeline systems with 6, 12, 18 components, each with the same failure probability; system fails if at least 1, 2, 3 components fail. "Caution: they look the same based on 'average', but they are actually different!" The 6-component system with "at least 1" has the highest P_f; reporting the 18-component criterion "is reducing the probability of failure … you are reporting some value which is misleading." (2:18:00)
- Concept: binomial "at least k" probabilities; averages do not determine probabilities.

### P15. Two dice "given the sum" (02a p.43)
- Unconditional: P(at least one 6) = 1 − (5/6)² = 11/36 ≈ **30.5%**.
- Given the sum (Python simulation, exact values in parentheses): sum = 6 → 0; 7 → 0.333 (2/6); 8 → 0.40 (2/5); 9 → 0.50 (2/4); 10 → 0.667 (2/3); 11 → 1.0 (2/2); 12 → 1.0.
- In class: "if the summation is 12 … 100%; if 11, for sure 100%." Information updates probability; it can lower it (sum = 6 → 0) or raise it.

### P16. RC beam failure and cracks (02a p.44–45, p.50–51) — posed in S02, solved in S03 (see S03 P2).

### P17. Conditional-probability "common mistakes" questions (02a p.47)
- "What's the probability of A given A?" → **P[A|A] = 1** (used to show a prior vs posterior confusion).
- "Is the conditional probability always greater or smaller than the unconditional one?" Student hesitation; answer: **neither**. P[A|B] can be > or < P[A]. Since P[A|B] + P[Ā|B] = 1 and P[A] + P[Ā] = 1, if one goes up the complement goes down.

### P18. Brain teaser 1 (marbles; from S01, solved at end of S02)
- 50 white + 50 black marbles, two bowls, all marbles must be used; blindfolded, pick a bowl at random, then one marble; white = live.
- Best: bowl A = 1 white; bowl B = 49 white + 50 black.
- P[white] = ½·1 + ½·49/99 = **0.747** (≈ 74.7%).
- Concept: conditional probability + partition on the bowl chosen = total probability theorem (formalized in S03). Also used in S03 as an example of **dependent** events (bowl choice affects the marble probability).

### P19. Brain teasers from the intro deck (S01 material, no transcript)
- **Monty Hall** (01_Intro p.46–55; 02a p.54–55): switching gives **2/3**. Six approaches in the deck: (1) grouping doors 2+3 = 2/3; (2) "always switch wins only if initial pick wrong" → 2/3; (3) full probability tree; (4) tree given you chose door 1; (5) Bayes with A = "car behind door 1", B = "host opens door 2 with a goat": P[AB] = P[B|A]P[A] = ½·⅓ = 1/6; P[B] = ½·⅓ + ⅓·0 + ⅓·1 = ½; P[A|B] = ⅓, P[Ā|B] = ⅔; (6) statistical sampling (play many times or simulate in Python). In S03 he said: "after we learn the Bayes rule … we can also prove mathematically it is better to switch … please go through [the solution]" (~42:21). Key subtlety: "The host knows this!"
- **Win or lose (chuck-a-luck)** (01_Intro p.47): bet on a number, roll 3 fair dice; lose $1 if none shows it, win $1/$3/$5 for one/two/three matches. "Is it a fair game?" Not solved in any transcript I read. My computation: P(0) = 125/216, P(1) = 75/216, P(2) = 15/216, P(3) = 1/216; expected gain = (−125 + 75 + 45 + 5)/216 = **0 → fair** (with these payoffs).

### P20. Intro-deck engineering data examples (S01 material; useful for definitions)
- f_{y,min} = μ − 1.64σ (5th percentile, normal). Check with 02a p.5: Grade 60 bars with μ = 68 ksi, σ = 5 ksi → 68 − 8.2 = 59.8 ≈ 60 ksi.
- Golden Gate silicon steel (Freudenthal 1947): tensile μ = 88.7 ksi, σ = 4.9 ksi, minimum required 80 ksi, P₀ ≈ 3%; yield μ = 49.5 ksi, σ = 3.9 ksi, minimum 45 ksi (−1.15σ), P₀ ≈ 14%. (Normal check: 3.8% and 12.4%; the plotted fit is skewed. The "k" values 0.72 and 0.27 in the figure are not explained.)
- Concrete data (Espino 1966, 32 samples): compressive strength mean 26.40 MPa, median 26.1, std 4.7, COV 17.8%; density mean 2236.9 kg/m³, std 108.9, COV 4.9%. Sturges: 1 + 3.3·log₁₀32 = 5.97 → 6 bins.
- Shear model uncertainty for 369 PC girders (Liu, Alexander & Li 2023): V_tested/V_predicted; CSA A23.3:19 simplified: mean 2.831, COV 0.534, Γ(3.787, 0.748); CSA general: mean 1.767, COV 0.242, LN(0.542, 0.235²) → "more accurate" (lower COV). ACI simplified 2.068/0.389; ACI detailed 1.535/0.288; AASHTO 1.754/0.230; fib MC2010 1.995/0.289; GB 50010 1.860/0.385; JTG D60 2.562/0.339.
- US vs Canada steel tables: rebar COV ≈ 4–6% (US), 3–5% (Canada), mean-to-specified 1.05–1.10 / 1.03–1.08; structural steel COV ≈ 6–10% / 5–8%, ratio 1.10–1.30 / 1.11–1.25.
- Room live load (Culver 1976): government offices mean 10.0 psf, std 6.1 (419 obs.); private offices mean 9.0, std 5.5 (625 obs.) vs NBCC 2.4 kPa (≈ 50 psf).
- Pipe internal pressure design: deterministic → σ_h ≤ σ_y → P = 2σ_y t/D. Uncertain → design so Pr[σ_h > σ_y] ≤ 10⁻⁴; moving the R distribution further right is "safer but less economical".

## S02.5 Conceptual key points and misconceptions (Session 02)

- **The course reduces to one integral.** Formulating it (events, g, f_X) is as important as solving it. Solving is hard: the joint PDF is hardly available (uncertainty quantification), the failure domain is nonlinear or implicit, and the integral is analytically intractable with a curse of dimensionality (01_Intro p.76). Three solution families: direct integration (prohibitive except special cases), stochastic sampling (Monte Carlo, advanced simulation), approximate analytical methods (transform to multi-normal space, linearize the boundary) (p.77).
- **Why probability instead of judgment.** Visual inspection or hammer tests depend on the engineer ("If you go to A, everything is safe; B, not safe; C, they don't know"). Quantitative P_f vs the code target gives transparency; the engineer gives information, the decision maker decides; reliability also guides resource allocation (no overkill).
- **Two kinds of uncertainty** (01_Intro p.25–27): to-be-flipped coin = randomness of the process, aleatory, "likelihood of future outcomes", engineering analogy: future loads or true material strength for a new design. Flipped but not observed = outcome fixed, lack of information, epistemic, "degree of belief", analogy: strength of existing but untested concrete. Aleatory is "supposedly irreducible"; epistemic is "supposedly reducible" (statistical uncertainty from incomplete data; model uncertainty from simplification, ignorance, human error). Frequentist = relative frequency; Bayesian = measure of confidence; middle ground (Der Kiureghian & Ditlevsen 2009): the modeler decides whether uncertainty is reducible.
- **Sample space depends on what you are interested in.** RC beam test: S = {safe, failure} if the question is "can it resist 40 kN"; S = moment resistance values if the question is the strength distribution (MacGregor's tests of nominally identical beams). Theoretical vs practical bounds: f_y > 0 is a modeling choice; you may bound it (e.g., ≤ 900 MPa) if justified.
- **"Probabilistic mindset":** always list all possible outcomes and their relative likelihoods.
- **Event occurrence = any one of its sample points.**
- **∈ vs ⊂/⊆:** ∈ is for a point in an event; ⊂/⊆ is for event in event. ⊂ strict, ⊆ non-strict (both can be true at once).
- **Union is not "+", intersection is not "×".** Use parentheses because ∪ and ∩ have equal precedence.
- **m.e. vs c.e. vs partition** (m.e.c.e. = partition). Partition = "divide and conquer": solve small scenarios given each partition event, then combine (basis of TPT, hazard analysis, scenario analysis).
- **Several correct symbolic answers exist** for the same event; check equivalence with Venn diagrams or De Morgan.
- **Axiom 3 requires mutual exclusivity.** Otherwise use inclusion–exclusion.
- **Probability is a function/mapping** from events (subsets of S) to numbers, like a stress–strain law maps strain to stress. "Naïve" definition (relative frequency of equally likely points) vs "non-naïve" axiomatic one; measure theory is "not in this class".
- **Intuition breaks** (matching, birthday, Newton–Pepys). "Average" reasoning is misleading for probabilities of "at least k" events; in systems this leads to unconservative (misleading) P_f reports.
- **Conditional probability = updating with information.** It can increase or decrease the probability. Do not confuse prior with posterior or P[A|B] with P[B|A].
- **Chain rule** P[E₁…E_n] = P[E₁]P[E₂|E₁]…P[E_n|E_{n−1}…E₁]: decompose a compound (rare) event into conditional steps; he said this is the whole idea behind **subset simulation** (a reliability algorithm covered later).
- **Function of random variables** (R/T ratio, reaction Px/6) reduces dimension but requires deriving its distribution — "nothing is free".
- **Design philosophies** (01_Intro p.68–72): ASD (Ω empirical; advantages: simple, serviceability OK before 1950; disadvantages: high-strength materials make serviceability not guaranteed, no constant safety level across structures — safer when loads are less variable such as gravity loads — and unsafe when loads counteract, e.g., Ferrybridge cooling towers). Strength design (ultimate; factors from subjective judgement). Semi-probabilistic limit-state design (partial safety factors on characteristic values, calibrated to a target reliability level through reliability analysis, implemented as deterministic equations; NBCC and LRFD formats). Full-probabilistic design (reliability-based design, model codes for uncommon structures, explicit uncertainty in loads, materials, geometry).

## S02.6 Formulas to USE (Session 02)

| Formula | Meaning | Validity |
|---|---|---|
| P_f = P[g(X) ≤ 0] = ∫_{g(x)≤0} f_X(x)dx | General reliability problem | g ≤ 0 is failure (including = 0). |
| Reliability = 1 − P_f | Complement | Always. |
| Risk R = Σ_k P_{f\|k} P[scenario k] | Narrow-sense risk (TPT) | Scenarios m.e.c.e. |
| Risk R = Σ_k P_{f\|k} C[scenario k] | Broad-sense risk | Weighted consequence. |
| f_{y,min} = μ_{fy} − kσ_{fy}; k = 1.64 (5%), 2.33 (1%) | Characteristic value | Normal assumption. |
| x̄, S² = Σ(x_i − x̄)²/(n−1), s, δ̂ = s/\|x̄\| | Sample statistics | n − 1 in the variance. |
| F_emp(x) = (1/n)·#(x_i ≤ x) | Empirical CDF | Or 1/(n+1) jumps. |
| #bins = round(1 + 3.3 log₁₀ n) | Sturges | Rule of thumb. |
| \overline{E₁∩E₂} = Ē₁ ∪ Ē₂; \overline{E₁∪E₂} = Ē₁ ∩ Ē₂ (and for n events) | De Morgan | Always. |
| Axioms: P[E] ≥ 0; P[S] = 1; P[∪E_i] = ΣP[E_i] | Probability axioms | Axiom 3 only for m.e. events. |
| P[A∪B] = P[A] + P[B] − P[AB] | Inclusion–exclusion | Always (he said: remember it). |
| P[A∪B∪C] = ΣP[·] − P[AB] − P[BC] − P[CA] + P[ABC]; general n-event form with (−1)^{n−1} | Inclusion–exclusion | Always. |
| P[Ā] = 1 − P[A]; P[Ø] = 0; A ⊆ B ⇒ P[A] ≤ P[B] | Derived properties | Always. |
| P[B\|A] = P[AB]/P[A] | Conditional probability (definition) | P[A] ≠ 0. |
| P[ABC] = P[A]P[B\|A]P[C\|AB]; general chain rule | Chain rule | Always. |
| P(at least one) = 1 − P(none) | Complement trick | Birthday, Newton–Pepys, dice. |
| σ_h = PD/(2t) | Hoop stress | Thin-walled pipe (example only). |

Derivations NOT needed: the proof of inclusion–exclusion (he showed it, but said "remember" the result); the matching-problem series (he skipped the combinatorics: "I'm not going to go through the combination rules here"); the 6 Monty Hall approaches (go through them yourself). Measure theory is explicitly out of scope.

---

# SESSION 03

## S03.1 Topics actually taught (in order)

| # | Topic | Slides (02a) | Transcript |
|---|---|---|---|
| 1 | Disease test example: meaning of "95% accurate given disease / given no disease"; Bayes + TPT solution; P[D\|T] ≈ 0.16; redone with prevalence 0.01% → 0.19%. Role of the prior. Earthquake-prediction analogy. Pile defect detection analogy. | p.48–49 | 00:00 → 22:54 |
| 2 | Q&A: repeated tests with the same device give no new information; need independent information (other devices, changed conditions); probability never reaches zero. Probabilistic guidance has statistical meaning, not single-case meaning (Monty Hall). | — | 24:34 → 30:48 |
| 3 | RC beam with cracks: P[F\|C] (he read the expression out; number left for students). | p.50–51 | 30:50 |
| 4 | Load testing of bridges (P[F\|T] < P[F]) and corrosion detection in pipelines by ILI tool (P[R\|D] > P[R], drives risk-based inspection). | p.52 | 30:50 → 36:28 |
| 5 | Bayes' rule: posterior, prior, likelihood, normalization constant (evidence). "We all have a Bayesian mind." | p.53 | 36:28 → 42:21 |
| 6 | Monty Hall approach 5 via Bayes (skipped: "please go through"). | p.54–55 | ~42:21 |
| 7 | Total probability theorem (TPT) as divide-and-conquer, with proof figure. [break] | p.56–57 | 44:14 → ~57:41 |
| 8 | Bayes theorem (general form with TPT in the denominator). | p.58 | 59:00 |
| 9 | Ex 6: storage tank risk (fire F, flood W, earthquake E): (a) P[D] = 0.012 by TPT; damage hazard de-aggregation; (b) P[E\|D] = 0.333 by Bayes; posterior table; question P[N\|D] = 0 (his job-interview question). Fragility and load hazard terminology; CAT models; insurance. | p.59–62 | 59:00 → ~1:30 |
| 10 | Statistical independence (s.i.), equivalent form P[B\|A] = P[B]; complements of s.i. events are s.i.; three events need four conditions. | p.63–64 | ~1:30 |
| 11 | s.i. vs disjointness ("completely different"). | p.65 | ~1:30 |
| 12 | Conditional statistical independence; coin counterexample; neither implies the other. | p.66 | ~1:35 |
| 13 | Random variables: definition as a mapping X: S → R; convention X(ω) = x; types (discrete, continuous, mixed); coin mapping (0/1 or −1/1); natural mapping. | p.67–70 | ~1:38 → 1:47:20 |
| 14 | DRV motivation (counting events, classifying states). PMF p_X(x), CDF F_X(x), properties, graphical and table representations. [break] | p.71–76 | 1:47:25 → 1:52:30 |
| 15 | Assignment and project remarks; his research projects; discussion with a student who worked in oil sands reliability. | — | 1:52:46 → 2:02:20 |
| 16 | Applications of DRV models (list). Bernoulli (anchor bolt p = 0.03); Binomial (16 piles, p = 0.05); Poisson (definition, limit theorem, λ, vehicle impacts on piers). | p.77–82 | 2:02:20 → 2:27:23 |
| 17 | Q&A: meaning of λ (rate per unit interval; time or space, e.g., defects per km of pipeline); binomial vs Poisson for pipelines; model fitting and goodness of fit; statistics vs probability ("chicken and egg"; you cannot get P_f of a beam from failure statistics). | p.81 | 2:27:23 → 2:35:01 |
| 18 | Q&A: fragility curves (two definitions: conditional P[damage \| IM such as PGA or Sa] vs "capacity curve" in terms of EDP such as drift ratio); FEMA fragility database. | — | 2:35:01 → 2:42 |
| — | **Not covered in class:** p.83–85 (geometric, discrete uniform, multinomial plots, summary table). He said: "in the upcoming few slides, I only have graphical representation and some Python code … maybe we can stop here" (~2:26:16). They are only in the slides. | p.83–85 | — |

## S03.2 Nomenclature (Session 03)

| Concept | Professor's symbol or name | Notes |
|---|---|---|
| Disease / test positive | **D**, **T**; D̄ (no disease), T̄ (negative) | P[T\|D] = 0.95, P[T̄\|D̄] = 0.95. |
| Failure / cracking | **F**, **C**; **F^c** (slide) = F̄ | P(F) = 0.00001. |
| Proof load test | **T** = "structure passes a proof load test"; **F** = "structure fails in service" | |
| Pipeline | **R** = rupture; **D** = corrosion detected by **ILI tool** (in-line inspection) | |
| Bayes' rule | **P[B\|A] = P[A\|B]P[B]/P[A]** (highlighted on slide) | "Idea: update probability, belief, or uncertainty based on new information or knowledge learned." |
| Prior | P[B] (before data, e.g. population prevalence) | "This is the prior … this is the fact." |
| Posterior | P[B\|A] ("posteriori probability", "updated probabilities") | |
| Likelihood | P[A\|B] ("probability of observing [the data] given the event of interest") | Named "likelihood" in class. |
| Normalization constant | P[A] in the denominator ("normalization constant, constant for evidence") | Makes posteriors sum to 1. |
| Total probability theorem | **TPT**: **P[A] = Σ_{all i} P[A\|E_i]P[E_i]** | E_i m.e.c.e. "weighted average of conditional probabilities, weights P[E_i]". |
| Bayes theorem (general) | **P[E_k\|A] = P[A\|E_k]P[E_k] / Σ_{all i} P[A\|E_i]P[E_i]** | "Direct consequence of the TPT and the definition of conditional probability." |
| Storage tank events | **F** fire, **W** floods ("W" came from wind, kept after changing to flood), **E** strong earthquakes, **D** damage, **N** nothing happens | |
| Load hazards | P[F], P[W], P[E] | "Hazard information". |
| Fragility | P[D\|F], P[D\|W], P[D\|E] | "If something happens, what's the probability of damage … fragility to me … is conditional probability." |
| Damage hazard | **P[D]** | |
| Damage hazard de-aggregation | P[D\|F]P[F] + P[D\|W]P[W] + P[D\|E]P[E] = 0.005 + 0.003 + 0.004 | Contribution of each hazard. |
| Statistical independence | **s.i.**; "A and B are s.i. iff P[A ∩ B] = P[A]P[B]" | Not "independent" alone; he says "statistically independent". |
| Mutually s.i. | Label on slide p.63 for the set of conditions for A, B, C | Four equations needed. |
| Conditional s.i. | "A and B are s.i. given C iff P[(A ∩ B)\|C] = P[A\|C]P[B\|C]" | |
| Random variable | **X: S → R**; upper case **X** = RV, lower case **x** = specific sample value, **ω** = sample point (dropped): **X(ω) = x** | "Random variable X takes the specific sample value x." |
| Image of S | **Ω = X(S)**; interval event **I = {x_a < X < x_b} = X(E)** | p.68 figure. |
| Discrete RV | **DRV** | Countable. |
| PMF | **p_X(x) = P[X = x] = P[{ω \| X(ω) = x}]** (lower-case p, subscript X) | "Probability mass function". |
| CDF | **F_X(x) = P[X ≤ x] = P[{ω \| X(ω) ≤ x}] = Σ_{x_i ≤ x} p_X(x_i)** (discrete) | "Cumulative distribution function". |
| Countable set of values | **B = {x₁, x₂, x₃, …}** | Note B reused. |
| Bernoulli | **X ~ Bernoulli(p)**; **p** and **q = 1 − p** | "Failure = Bernoulli success = 1". |
| Binomial | **X ~ B(n, p)**; p_X(x) = C(n, x) p^x q^{n−x}, x = 0, 1, …, n | n = number of trials, p = success probability per trial. Slide typo: binomial coefficient written (n over k) with exponent x. |
| Poisson | **X ~ Po(λ)**; p_X(x) = e^{−λ} λ^x / x!, x = 0, 1, 2, … | λ = average number of occurrences in the given interval (= np in the limit; "rate per unit interval"). Slide text calls the count K. |
| Geometric | P(X = x) = (1 − p)^{x−1} p | p.83 (not covered). x = number of inspections until detection (p = 0.25 example). |
| Discrete uniform | P(X = x) = 0.25 for 4 failure modes (yielding, buckling, fracture, connection) | "Ignorance prior"; "unknown governing mode". |
| Multinomial | states [No, Minor, Moderate, Extensive, Collapse], p = [0.55, 0.25, 0.13, 0.06, 0.01], n = 200 buildings | p.84 (not covered). |
| Performance levels | immediate occupancy, life safety, collapse prevention | Example of classifying states with a DRV. |
| Fragility curve | P[damage state \| IM] (PGA, Sa); "collapse fragility"; "capacity curve" in EDP (drift ratio) | From Q&A (2:35:11). |

## S03.3 Evaluation signals (verbatim, Session 03)

1. **Homework.** "After this lecture, these two lectures, I will give you the first assignment … mainly about the [concepts] we have just talked about … some part is related to the next lecture … the first four weeks we only have one homework." (1:52:46)
2. **Project.** "I would recommend you guys try to find some papers related to what you are working on … your thesis research … probability, uncertainty, reliability … then you will benefit your project, the project you're working on, and also benefit the course." (1:52:46)
3. **The prior matters — "very important".** "We need [to] get used to [it], and this is very important. This is the prior … this is the fact." (18:51–22:54)
4. **Do not be fooled by accuracy claims.** "If unfortunately you got tested positive … don't panic … you can use your probability [knowledge] to check what's the true chance." … "For such a rare event, if you claim your accuracy is 99%, it's still not very accurate … please keep this in mind." (18:51)
5. **Independence vs mutual exclusivity.** "Many [times] we confuse these two concepts. Here, since [you] are taking this course with me, I want to clarify." (~1:30) "Pay attention here … it's one-way arrow. It's not two-way." [m.e. ⇒ P[AB] = 0, not s.i.] "So be careful of the two concepts here."
6. **Three-event independence.** "If you have A and B s.i., B and C s.i., A and C s.i., it doesn't [necessarily] mean A, B, C [are] s.i." (~1:30)
7. **Conditional independence.** "Does independence imply conditional independence? No." "Does conditional [independence] imply independence? No … I was not able to find a good example to teach you this one … it's not [easy] for us to prove it … I just want [you] to learn [the definition]." (~1:35)
8. **RV notation.** "Let's familiarize ourselves with my way of writing … If you go to another professor or another textbook, you may see different writing." "X can be equal to zero and X equal to one. And some of you say, 'Oh, you mean zero equal to one?' No, don't do that. Don't do that." (~1:40)
9. **Derivations not required.**
   - TPT: "We don't want you to go through the derivation every time … [so] we introduce the Bayes rule and the total probability theorem." (44:24)
   - Poisson as the limit of binomial: "This is really a mathematical problem. Mathematicians are doing this one, and we don't need to do this … we just need to know it's [there]." Slide: "(Proof skipped)". (2:17:46)
   - Combination formula: "I've learned this before … if you forgot it … maybe you have to go back to learn it yourself." (2:17:46 block)
   - Monty Hall Bayes solution: "Once you know the theory and you just apply it one more time, there's no need for me to go through it … Please go through." (~42:21)
   - Distribution names: "Don't [worry] about the name. If you can remember them, you remember them." (2:02:20) — the point is to know **which model fits which scenario** (p.85 summary).
10. **Using a model is harder than knowing it.** "Some of those models are quite simple, but to use them is not very easy … we are very good at mathematical modeling … but we don't really know how to apply the model to the real engineering field." (2:02:20) And for Bernoulli: "the model is easy. But to quantify the p here is a challenge." (2:02:20)
11. **Binomial assumptions.** "The assumption behind is like the Bernoulli [trials] behind are [statistically] independent and they are the same." (2:02:20 block)
12. **Look beyond the number.** "When you look at a problem … don't just solve the number, but try to see what can we learn." (Ex 6 discussion)

## S03.4 Worked problems and in-class questions (Session 03)

### P1. Disease test (02a p.48–49) — core example
- Data: prevalence P[D] = 0.01; P[T|D] = 0.95; P[T̄|D̄] = 0.95 → P[T|D̄] = 0.05; P[D̄] = 0.99.
- Student question (01:23): "It's 95% either way. So why can't you just say it's 95% accurate?" Answer: that only works if you assume a 50/50 prior; the prevalence changes everything. Check: with P[D] = 0.5, P[D|T] = 0.95.
- Steps (as done in class, deriving Bayes and TPT from the definition):
  1. P[D|T] = P[DT]/P[T].
  2. P[DT] = P[T|D]P[D] = 0.95 × 0.01 = 0.0095.
  3. P[T] = P[T ∩ S] = P[T ∩ (D ∪ D̄)] = P[TD] + P[TD̄] (m.e.) = P[T|D]P[D] + P[T|D̄]P[D̄] = 0.0095 + 0.05 × 0.99 = 0.0095 + 0.0495 = 0.059.
  4. **P[D|T] = 0.0095/0.059 ≈ 0.161 (≈ 16%)**. Slide p.48: P[D|T] = 0.16.
- Variant (rare disease, prevalence 0.01% = 0.0001): P[D|T] = 0.95 × 0.0001/(0.95 × 0.0001 + 0.05 × 0.9999) ≈ **0.0019 (0.19%)**. In class he first said "0.001" but used 0.0001; students corrected numbers several times (13:39–18:51).
- Trap: confusing P[T|D] (accuracy, 95%) with P[D|T] (what the patient needs, 16% or 0.19%) — prosecutor's fallacy. The prior dominates for rare events.
- Engineering analogies he gave: pile integrity testing (defect detection of piles: "is [the defect] common or not? If not common, it's a rare thing, and the accuracy of 95% or even 99% is not trustworthy"); earthquake prediction claimed 99% accurate for M9 events (very rare, so a positive prediction is still unreliable). Prior depends on region (Canada vs China example).
- Follow-up Q&A (24:34–28:02): "Repeat the test on the same machine 100 times?" Answer: same device, same condition → no new information. Other devices of the same type, or changed conditions (e.g., redo medical imaging another day) give new information. The probability can decrease but never becomes exactly zero.

### P2. RC beam with cracks (02a p.44–45, 50–51)
- F = failure, C = cracking. P(F) = 0.00001 (0.001%); P[C|F] = 0.99; P[C|F^c] = 0.1.
- P[C] = 0.99 × 10⁻⁵ + 0.1 × (1 − 10⁻⁵) = 0.0000099 + 0.099999 ≈ 0.100009.
- **P[F|C] = 0.0000099/0.100009 ≈ 9.9 × 10⁻⁵ (≈ 0.0099%)**.
- Slide answer: "Higher than P(F)!" (about 10 times the prior) but still very unlikely: of the two options on p.44, the answer is "very unlikely (< 0.01%)", not "> 90%". He read the formula in class (30:50) and left the number ("then you will know the answer").
- Interpretation: "the information you have for the [crack] will help you get a better estimation of the probability of failure for this beam."

### P3. Proof load test and corrosion detection (02a p.52)
- Proof load test: F = fails in service, T = passes proof load test. **P[F|T] < P[F]**: "Passing a test reduces uncertainty … but does not eliminate risk."
- Pipeline: R = rupture, D = corrosion detected by ILI tool. **P[R|D] > P[R]**: drives risk-based inspection.
- Concept: conditioning can decrease or increase the probability.

### P4. Ex 6: Storage tank risk — TPT and Bayes (02a p.59–62) — strong exam candidate
- Hazards (m.e., "neglecting the probability of joint occurrence of two natural hazards"): P[F] = 0.1, P[W] = 0.3, P[E] = 0.2 (load hazards); N = none, P[N] = 1 − 0.6 = 0.4, P[D|N] = 0 (damage only from these hazards).
- Fragilities: P[D|F] = 0.05, P[D|W] = 0.01, P[D|E] = 0.02.
- (a) TPT: P[D] = 0.05 × 0.1 + 0.01 × 0.3 + 0.02 × 0.2 (+ 0 × 0.4) = 0.005 + 0.003 + 0.004 = **0.012 (1.2%)** = "damage hazard". De-aggregation: fire 0.005 (41.7%), flood 0.003 (25%), earthquake 0.004 (33.3%). Fire contributes most even though its occurrence probability (0.1) is the lowest, because its fragility is highest. (In class he misspoke the contributions as "0.03%, 0.04, 0.05"; the correct numbers are on p.61.)
- (b) Bayes: **P[E|D] = 0.02 × 0.2/0.012 = 0.333**.
- Posterior table: P[F|D] = 0.417 (prior 0.1, increased), P[W|D] = 0.25 (prior 0.3, decreased), P[E|D] = 0.333 (prior 0.2, increased). Sum = 1. Observing damage decreases the probability of a flood because flood has low fragility.
- Question (his job-interview question): "Can you give the value of P[N|D] without calculation? And verify it using Bayes' rule." Answer: **0**, since damage can only come from F, W, E: P[N|D] = P[D|N]P[N]/P[D] = 0 × 0.4/0.012 = 0.
- Traps: (1) "D ∩ F" means damage and fire occur together, **not** "damage caused by fire" ("Please be careful"); in this idealized problem they coincide only because the hazards are m.e. and N causes no damage. (2) Forgetting the "nothing happens" partition event N (P[N] = 0.4) — it contributes 0 to P[D] here, but in general it must be included in the partition. (3) Why the m.e. assumption matters: without it, F, W, E do not form a partition.
- Engineering context: insurance premium pricing, CAT (catastrophe) models, risk companies (AIR); his house insurance argument: low earthquake hazard in Alberta and low fragility of a well-designed wood house → do not buy earthquake insurance (decision uses both hazard and fragility).

### P5. Statistical independence: marbles revisited
- Choosing the bowl and drawing a white marble are statistically **dependent**: the bowl changes the probability of white (that is why we used conditional probabilities).

### P6. Conditional independence counterexample (02a p.66)
- Two fair coins: A = first coin heads, B = second coin heads, C = both coins the same.
- P[A] = P[B] = ½, P[AB] = ¼ = P[A]P[B] → A, B are s.i.
- Given C (outcomes HH or TT, P[C] = ½): P[AB|C] = P[HH]/P[C] = ¼/½ = ½; P[A|C] = ½; P[B|C] = ½; product ¼ ≠ ½ → **not** conditionally s.i.
- Conclusion: independence does not imply conditional independence. Conditional independence does not imply independence either (no example given; standard example: two tosses of a coin whose bias is unknown are independent given the bias, but dependent unconditionally — not from the course).

### P7. Coin as random variable (02a p.70)
- X(T) = 0, X(H) = 1 → P[X = 0] = P[T] = 0.5, P[X = 1] = 0.5. Or X(T) = −1, X(H) = 1. The mapping is arbitrary ("it's up to you"); it does not change the probabilistic interpretation. Natural mappings exist for numerical outcomes (number of earthquakes in 50 years, die face, concrete strength).

### P8. Bernoulli: anchor bolt (02a p.78)
- X = 1: anchor bolt failure with p = 0.03; p_X(1) = 0.03, p_X(0) = 0.97. "Failure = Bernoulli success = 1."
- Trap: "success" means the event of interest (failure), not a good outcome. Estimating p is the hard part.

### P9. Binomial: defective piles (02a p.79–80)
- p = 0.05 per pile, n = 16 piles, X = number of defective piles. P[X = 2] = C(16,2)(0.05)²(0.95)¹⁴ = 120 × 0.0025 × 0.4877 ≈ **0.146**.
- Full PMF: P[X = 0] = 0.95¹⁶ ≈ 0.440; P[X = 1] ≈ 0.371; P[X = 2] ≈ 0.146; P[X = 3] ≈ 0.036; P[X = 4] ≈ 0.006.
- Extension he gave: quality-control rule "if two or more piles are defective the group fails": P[X ≥ 2] = 1 − 0.440 − 0.371 ≈ **0.189**.
- His class example: 12 students, each late with p = 0.1% (he said "p = 0.1%"), X = number late → binomial if all have the same p and are s.i.
- Student question (2:17:22): "What's q?" → q = 1 − p; "we say we have x defective, and the remaining n − x are not defective. That's where the formula comes from."
- Assumptions: fixed n, s.i. trials, same p.

### P10. Poisson: vehicle impacts on bridge piers (02a p.81–82)
- X ~ Po(λ): number of occurrences in a fixed interval of time or space, with a known constant rate, independent of the time since the last occurrence.
- The plotted PMF (P(0) ≈ 0.55, P(1) ≈ 0.33, P(2) ≈ 0.10, P(3) ≈ 0.02) matches **λ ≈ 0.6 impacts/year** (e^{−0.6} = 0.549). The slide does not state λ.
- Intuition he gave: divide the period (e.g., 10 years) into many tiny intervals, each a Bernoulli trial; n → ∞, p → 0, np = λ constant → binomial becomes Poisson; no upper bound on the count.
- Student question (2:27:21): "What's λ?" Answer: "λ is basically like np … per unit interval" — the mean rate; higher λ → more occurrences. Applies to time (customers 9–12 am, bubble-tea queue, earthquakes) and space (defects per km of pipeline).
- Student question (2:32:56): "Could we use the binomial instead of Poisson for the pipeline?" Answer: yes (set a cap on the number of defects); binomial approaches Poisson in the limit. Or fit any candidate distribution to data and choose by goodness-of-fit; theory guides which model is likely.

### P11. Fragility curve question (2:35:07)
- Two definitions in the literature: (1) P[damage state or collapse | IM] with IM = PGA or spectral acceleration ("fragility … is conditional probability"); (2) P[damage | EDP], e.g., drift ratio, which he prefers to call a "capacity curve" (describes the uncertainty in the displacement capacity of, e.g., walls: one fails at 2%, another at 2.1% or 1.5%). Obtained from tests, field observations (FEMA database) or analytical models.

## S03.5 Conceptual key points and misconceptions (Session 03)

- **Bayes = updating.** Posterior ∝ likelihood × prior; P[A] in the denominator is a normalization constant (from TPT). We usually have P[evidence | state] (easier to get), and want P[state | evidence].
- **Base-rate (prior) effect.** A test that is "95% accurate" gives only 16% (1% prevalence) or 0.19% (0.01% prevalence) posterior. For rare events (structural failure, M9 earthquakes, rare defects), even high accuracy is not trustworthy.
- **Conditioning can go either way** (proof load test decreases P_f; corrosion detection increases P[rupture]; damage increases P[F|D], decreases P[W|D]).
- **Repeating the same test gives no new information** unless the source of error changes.
- **Probabilistic guidance has statistical meaning** (many repetitions), not a guarantee for a single case (Monty Hall: switching can still lose once).
- **TPT = divide and conquer**: partition S into m.e.c.e. scenarios E_i, compute P[A|E_i] (easier), weight by P[E_i], add. It is the basis of risk analysis (hazard × fragility), the narrow-sense risk definition of 01_Intro p.74, and PBEE.
- **De-aggregation**: the terms of the TPT sum show which scenario drives the risk (e.g., worry about fire most, even though fire is the least likely hazard).
- **Intersection ≠ causation**: D ∩ F means both occur.
- **Statistical independence vs mutual exclusivity — "completely different".** s.i.: occurrence of A tells nothing about B (P[B|A] = P[B]). m.e.: P[AB] = 0. Two m.e. events with nonzero probabilities are strongly **dependent** (if A occurs, B cannot). The implication m.e. ⇒ P[AB] = 0 is one-way. Do not mix them in system reliability formulas.
- **Complements of s.i. events are s.i.** (Ā, B s.i.; Ā, B̄ s.i.).
- **Three events**: pairwise independence is not enough; P[ABC] = P[A]P[B]P[C] is also required (linear dependence analogy with vectors). With more events, "it's going to be very hard to tell whether they are really s.i."
- **Conditional independence and independence do not imply each other.**
- **Random variable = mapping (coding) of the sample space onto the real line** ("in machine learning language … code or decode"). It turns events into math (P[X = 0] instead of P[tail]). The mapping is a choice. X is random, x is a deterministic value.
- **Types**: discrete (countable, number of defects), continuous (uncountable, measured defect depth), mixed (e.g., earthquake magnitude modeled with a lumped "< 5" part).
- **DRVs are used for counting events** (cracks, yielded rebars, failed components) **and classifying states** (safe/failure, damage states none–minor–moderate–severe, performance levels IO/LS/CP, infrastructure condition ratings).
- **PMF properties** (from the axioms): p_X(x_i) ≥ 0; Σ p_X(x_i) = 1; P[a < X ≤ b] = Σ_{a < x_i ≤ b} p_X(x_i). Graph: spikes (height = probability mass).
- **CDF properties**: non-decreasing; bounded (F_X(−∞) = 0, F_X(+∞) = 1); right-continuous (F_X(x₀⁺) = F_X(x₀); F_X(x₀⁻) = F_X(x₀) − P(X = x₀) = P(X < x₀)); P[a < X ≤ b] = F_X(b) − F_X(a). Graph: staircase; the jump at x_i equals p_X(x_i). Trap: for discrete X, P[X < b] ≠ P[X ≤ b] = F_X(b).
- **Choosing the DRV model** (p.85): fail/survive → Bernoulli; number of failed members → Binomial; number of events per year → Poisson; number of inspections until detection → Geometric; damage states → Multinomial; unknown governing mode → Discrete uniform (ignorance prior, e.g., coin bias before Bayesian updating).
- **Statistics vs probability.** Parameters (p, λ) come from data (statistics). But for structural failure, estimating P_f from failure statistics "is going to be a disaster" (we cannot build the same beam many times) → we derive P_f with probability theory and reliability methods. This is the reason for the course.
- **Fragility = conditional probability of damage given the hazard/demand.**

## S03.6 Formulas to USE (Session 03)

| Formula | Meaning | Validity / notes |
|---|---|---|
| P[B\|A] = P[AB]/P[A] | Conditional probability | P[A] ≠ 0. |
| P[B\|A] = P[A\|B]P[B]/P[A] | Bayes' rule | |
| P[A] = Σ_i P[A\|E_i]P[E_i] | Total probability theorem | E_i m.e.c.e. (partition). Include the "nothing happens" scenario if it exists. |
| P[E_k\|A] = P[A\|E_k]P[E_k] / Σ_i P[A\|E_i]P[E_i] | Bayes theorem (posterior) | E_i partition. |
| P[T\|D̄] = 1 − P[T̄\|D̄]; P[D̄] = 1 − P[D] | Complements inside a condition | Same conditioning event. |
| s.i. ⇔ P[AB] = P[A]P[B] ⇔ P[B\|A] = P[B] | Statistical independence | |
| A, B, C s.i. ⇔ 3 pairwise products + P[ABC] = P[A]P[B]P[C] | Independence of 3 events | All four needed. |
| m.e. ⇒ P[AB] = 0 | Disjointness | Not s.i. |
| P[(A∩B)\|C] = P[A\|C]P[B\|C] | Conditional s.i. | |
| p_X(x) = P[X = x]; F_X(x) = P[X ≤ x] = Σ_{x_i≤x} p_X(x_i) | PMF, CDF | Discrete. |
| P[a < X ≤ b] = F_X(b) − F_X(a) | Interval probability | Watch < vs ≤ for discrete X. |
| Bernoulli: p_X(1) = p, p_X(0) = 1 − p | Single fail/survive | |
| Binomial: p_X(x) = C(n,x) p^x (1−p)^{n−x}, x = 0…n | Number of "successes" in n s.i. identical trials | Mean np (stated as "on average" in Newton–Pepys). |
| Poisson: p_X(x) = e^{−λ}λ^x/x!, x = 0, 1, … | Number of occurrences in an interval | Constant rate, independent occurrences; λ = mean number in the interval; B(n,p) → Po(np) as n → ∞. |
| Geometric: P(X = x) = (1−p)^{x−1}p, x = 1, 2, … | Trials until first detection/failure | Slides only. |

Not to memorize or derive: the Poisson limit proof; the TPT proof (just use it); combinatorics; the Monty Hall derivations.

---

## 7. EXAM-STYLE QUESTIONS (S02 + S03), with answers

**Q1. (Formulation, highway-type system.)** A city connects to an airport by road A, which splits into two parallel bridges B and C, then a single tunnel D. Let A, B, C, D denote survival. Write the event "access closed" and "access open" and show they are complements using De Morgan.
*Answer:* Open = A ∩ (B ∪ C) ∩ D. Closed = Ā ∪ (B̄ ∩ C̄) ∪ D̄. De Morgan: \overline{A(B ∪ C)D} = Ā ∪ \overline{B ∪ C} ∪ D̄ = Ā ∪ B̄C̄ ∪ D̄. (Use ∪/∩, never + or ×, and parentheses.)

**Q2. (Axiom 3 trap.)** P[E₁] = 0.3, P[E₂] = 0.4, P[E₁ ∪ E₂] = 0.6. Are E₁, E₂ mutually exclusive? Statistically independent?
*Answer:* P[E₁E₂] = 0.3 + 0.4 − 0.6 = 0.1 ≠ 0 → not m.e. P[E₁]P[E₂] = 0.12 ≠ 0.1 → not s.i. (P[E₁|E₂] = 0.25 < P[E₁] = 0.3, so E₂ lowers the chance of E₁).

**Q3. (s.i. vs m.e.)** Can two events with P[A] = 0.2 and P[B] = 0.3 be both mutually exclusive and statistically independent?
*Answer:* No. m.e. requires P[AB] = 0; s.i. requires P[AB] = 0.06. Both hold only if one probability is zero. m.e. events with nonzero probability are dependent.

**Q4. (Base rate, engineering.)** An ultrasonic test detects a pile defect with P[T|D] = 0.90 and has false-alarm rate P[T|D̄] = 0.10. Defect prevalence is 2%. A pile tests positive. (a) P[D|T]? (b) What information is missing if the prevalence is unknown?
*Answer:* (a) 0.9·0.02/(0.9·0.02 + 0.1·0.98) = 0.018/0.116 = 0.155. (b) The prior P[D]; without it P[D|T] cannot be computed (assuming 50/50 is an implicit, usually wrong, prior).

**Q5. (Conditioning direction.)** True or false: "Observing evidence related to failure always increases the failure probability." Give one example each way.
*Answer:* False. Crack observed: P[F|C] ≈ 9.9×10⁻⁵ > P[F] = 10⁻⁵ (increase). Passing a proof load test: P[F|T] < P[F] (decrease). Also Ex 6: damage observed lowers P[W|D] = 0.25 below P[W] = 0.3.

**Q6. (TPT + de-aggregation, Ex 6 variant.)** Same tank but P[D|W] = 0.04. Compute P[D], the hazard that contributes most, and P[W|D].
*Answer:* P[D] = 0.005 + 0.012 + 0.004 = 0.021. Flood contributes most (0.012/0.021 = 57%). P[W|D] = 0.571 (> prior 0.3).

**Q7. (Partition check.)** In Ex 6, why is the assumption "the tank will not be damaged simultaneously by F, W, E" needed? What is P[N|D] and why?
*Answer:* It makes F, W, E (and N) m.e., so together they form a partition and the TPT applies as a simple sum. P[N|D] = 0, because P[D|N] = 0 (damage only from the three hazards); Bayes confirms 0 × 0.4/0.012 = 0.

**Q8. (Intersection is not causation.)** In Ex 6, a student says "P[D ∩ E] is the probability that the earthquake caused the damage." Correct this.
*Answer:* D ∩ E means damage and earthquake both occur. It equals "damage caused by the earthquake" here only because hazards are m.e. and nothing else causes damage. In general, damage could co-occur with an earthquake but be caused by something else.

**Q9. (Averages mislead — system reliability.)** Each of n components fails independently with p = 1/6. System A: 6 components, fails if ≥ 1 fail. System C: 18 components, fails if ≥ 3 fail. Which has larger P_f? Why is "each has 1, 3 expected failures, so they're equal" wrong?
*Answer:* A: 1 − (5/6)⁶ = 0.665. C: 0.597. A is larger. Equal means do not imply equal tail probabilities; P(X ≥ k) depends on the full binomial distribution. Reporting C's criterion would understate P_f (misleading, unconservative).

**Q10. (Which DRV model?)** Choose the model: (a) number of vehicle impacts on a pier per year; (b) number of defective piles out of 16; (c) number of annual inspections until a crack is first detected; (d) distribution of 200 buildings among 5 damage states; (e) which of 4 failure modes governs when nothing is known; (f) a single anchor bolt fails or not.
*Answer:* (a) Poisson; (b) Binomial; (c) Geometric; (d) Multinomial; (e) Discrete uniform (ignorance prior); (f) Bernoulli.

**Q11. (Binomial assumptions.)** 16 piles in one group are driven by the same crew into the same soil layer. Is B(16, 0.05) appropriate for the number of defective piles? What assumption may fail?
*Answer:* Binomial needs s.i. trials with the same p. Common crew and soil create dependence (correlated defects), so independence may fail; the binomial would then misestimate P[X ≥ 2] (usually underestimate the tail).

**Q12. (Poisson.)** Vehicle impacts occur at λ = 0.6 per year. P(no impact in a year)? P(at least 2 in a year)? What if the period is 5 years?
*Answer:* P(0) = e^{−0.6} = 0.549. P(≥2) = 1 − 0.549 − 0.329 = 0.122. For 5 years, λ = 3: P(0) = e^{−3} = 0.050. Assumes constant rate and independence from time since last impact.

**Q13. (CDF of a DRV.)** For the pile example, express P[1 < X ≤ 3] and P[1 ≤ X < 3] with F_X.
*Answer:* P[1 < X ≤ 3] = F_X(3) − F_X(1) = p(2) + p(3) ≈ 0.182. P[1 ≤ X < 3] = F_X(2) − F_X(0) = p(1) + p(2) ≈ 0.517 (careful with < vs ≤ for discrete X).

**Q14. (Independence of three events.)** You verified P[AB] = P[A]P[B], P[BC] = P[B]P[C], P[CA] = P[C]P[A]. Can you write P[ABC] = P[A]P[B]P[C]?
*Answer:* Not necessarily; pairwise independence does not imply mutual s.i. The fourth condition must be checked separately.

**Q15. (Conditional independence.)** Two strain gauges read "high" independently given the true load state, i.e., they are conditionally s.i. given the load. Are the two readings independent unconditionally?
*Answer:* Generally no: both depend on the (unknown) load, so a high reading on one raises the probability of a high reading on the other. Conditional s.i. does not imply s.i. (and, by the coin example, s.i. does not imply conditional s.i.).

**Q16. (Sample space / function of RVs.)** A truss member has load T > 0 and resistance R > 0. Define the failure event in the (t, r) plane and in terms of γ = R/T. What do you gain and what do you lose with γ?
*Answer:* Failure E3 = {(t, r) | 0 < r < t} (above the 45° line in his plot); with γ: {γ < 1} (γ = 1 is the limit state). Gain: 1-D problem. Loss: you need the distribution of γ, a function of two RVs, which is not known directly ("nothing is free").

**Q17. (Characteristic value.)** Rebar yield strength is normal with μ = 68 ksi, σ = 5 ksi. What specified minimum (5th percentile) corresponds? What fraction of bars fall below 60 ksi?
*Answer:* 68 − 1.64·5 = 59.8 ≈ 60 ksi; about 5% of bars are below it.

**Q18. (Aleatory vs epistemic.)** Classify: (a) the strength of concrete in an existing, untested slab; (b) next winter's maximum snow load on a new roof; (c) the scatter of V_tested/V_predicted for a code shear model.
*Answer:* (a) Epistemic (fixed but unknown; reducible by testing; "flipped coin not observed"). (b) Aleatory (future randomness; "to-be-flipped coin"). (c) Model uncertainty, a type of epistemic uncertainty (reducible with better models).

---

## 8. Slide typos and inconsistencies to be aware of (so the app does not copy them)

- 01_Intro p.39: sample mean written x̄ = Σx_i (missing 1/n).
- 02a p.21: second Venn label reads \overline{E₁ ∪ E₁} (should be E₁ ∪ E₂).
- 02a p.28: E₁ = {(t, s) | t − s = 0} (should be r); student asked in class.
- 02a p.29: asks for the "left reaction" but the figure labels "right reaction"; R = Px/6 is the reaction at the far support.
- 02a p.63: P[B ∩ C] = P[A]P[C] (should be P[B]P[C]); the bracket labels the pairwise conditions "mutually s.i."
- 02a p.64: "Equivalent statements for statistical independence" left blank.
- 02a p.74, 76: indices of x_i on the PMF/CDF plots are scrambled.
- 02a p.75: uses P_X(X ≤ x₀) notation inside the right-continuity line.
- 02a p.79: binomial coefficient written C(n, k) with exponents x, n − x (should be C(n, x)).
- 02a p.81: "Poisson distribution with as the average number…" (λ missing in the text); the count is called K in the text but X in the formula.
- 02a p.71: "collapse prevision" (prevention).
- 02a p.49 and p.51 ("Solution") are blank: the solutions were done by hand on the iPad in class (S03).
