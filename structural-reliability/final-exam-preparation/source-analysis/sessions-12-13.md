# S12 (2026-12-01) and S13 (2026-12-08) — Deep analysis for final-exam preparation

Course: CIV E 779 Structural Reliability (Fall 2026, Prof. Yong Li, U of Alberta)

Sources read in full:
- `transcripts/S12_20261201_Monte_Carlo_Reliability_Analysis_Methods.txt` (whole file, ~2 h 31 min)
- `transcripts/S13_20261208_Structural_Reliability_and_AI_Integration.txt` (whole file, ~2 h 30 min)
- `slides/06_Stochastic_Sampling.pdf` pp. 36–105 (end of deck)
- `slides/07_Statistical_Inference_Parameter_Estimation.pdf` pp. 1–58 (all)
- `slides/08_AI_Reliability_Guest_Lecture.pdf` pp. 1–10 (all)
- `slides/09_Applications_and_Projects.pdf` pp. 1–57 (all)
- Cross-checked (to complete section 0 only): S06, S09, S10 transcripts (targeted search for "exam/final/midterm"), and `estudio/S12`, `estudio/S13` (low trust).

Timestamp note: Otter only stamps the *start of a speaker block*. Several blocks are 20+ minutes long. When a quote is inside a long block I give the block start and an estimated position (marked "≈").

Transcript-noise glossary used for interpretation: "Montalvo/Monotovol/Montauk/moon car" = Monte Carlo; "probability theta / probability field / PF" = P_f (P_failure); "balance/valence/valency" = variance; "Berluti/polluted/Ruly random variable" = Bernoulli; "limitless function" = limit-state function; "form song / four song / four sum" = FORM / FOSM / SORM; "Latkin half cube / large type sampling / black king kind" = Latin hypercube sampling; "important something" = importance sampling; "success simulation / that solution" = subset simulation; "Abdiel" = "update"; "Az" = "as"; "Beijing/patient/vision" = Bayesian; "unit level/uterine/neutral level" = neural network; "fraternity rate" = fatality rate; "alarm" = ALARP; "JSA / CSS" = JCSS or CSA; "mininess / milling states" = ULS context; "10 to the power x4" = 10^-4.

---

## 0. FINAL EXAM INFORMATION (everything gathered)

### 0.1 Summary table

| Item | What we know | Source (verbatim below) | Confidence |
|---|---|---|---|
| Date | **December 18, 2026** (university exam schedule; the professor wanted to merge it with the last lecture but the department refused) | S10 2:01:26–2:04:06; S13 last block (≈2:28) | High |
| Duration | **"maybe ... less than one hour"** | S10 2:04:18 | High (it is his plan) |
| Same day | Followed by ~2 h of what is most likely the **project presentations** ("coordination" = mis-transcribed "presentation"; he first proposed "the final exam and the presentation in the last lecture") | S10 2:01:26 / 2:04:18 | Medium-high |
| Nature | **"more like a quiz"**, **"much, much less intense"** than the midterm; purpose: keep students engaged and "carry some basic concepts with you" | S10 2:04:18 | High |
| Style | **"the exam style will be similar to this one [the midterm]"** | S09 ≈44–46 min | High |
| Weight | **"it's only 10%"**; possible **"weight shifting"** in favour of the final for students who did poorly on the midterm | S09 ≈44–46 min | High (weight shifting = "maybe") |
| Content emphasis | "**maybe a little bit more related to structural reliability and stochastic simulations**"; **no stochastic simulation by hand/with a calculator**, "but the concepts, the thinking will be reflected in the final exam" | S09 ≈44–46 min | High |
| Explicit sample question | Target reliability: for the same reliability level, **which target β is higher — 1-year (annual) or 50-year reference period?** Also **ULS vs SLS** target β | S13 block 1:39:41 (≈1:52) | High |
| Open/closed book | **Not stated for the final.** For the midterm he allowed a **self-written cheat sheet ("one page, two pages, up to you")**, not open book; "exam should not be based on memory" | S06 07:31 | Medium (assume same; confirm) |
| Question source habit | "almost every year, one or two exam questions are coming from the students" (questions asked in class) | S02 | High → see 0.4 for the student questions asked in S12/S13 |
| Homework | **No more homework**; only Homework 4 | S12 last block (≈2:29) | High |
| Project | Most students chose the project he provided; AI may be used but "take full responsibility" | S13 last block; S12 last block | High |
| Previous years | "in the previous year ... we never had a final exam. We had final exam only this year because ... I want you guys to be engaged" | S10 2:04:18 | High |

### 0.2 Verbatim quotes (in chronological order)

**S02 (first lecture, general habit)**
> "some of the middle exam questions every year, almost every year, one or two exam questions are coming from the students. One guy came to ask me a question. I said, 'Oh, this is a great idea. Let me put it in exams.'"

Interpretation: questions students asked in S12–S13 (listed in 0.4) are realistic exam material.

**S06 (2026-10-06), 07:31 — midterm format (the final is "similar in style")**
> "the exam time is about two hours ... Regarding the exam format, I I I used to have like I try many ways like closed book closed nodes, open book open nodes, or doing some like format sheet. Like in the end, what I think about is like an open book, open nose means not good for you, and maybe the best one is I can allow you to bring change it [cheat sheet]. Okay. It can be one page, two pages, up to you, okay. But you have to write like summarize your own like stuff, okay. Don't just like crop the image from my nose [notes] and then taste [paste] it ... you can bring your own your own cheat sheet ... I don't think knowledge like exam should be based on memory."

Also S06 00:29: midterm "will mainly focus on the like the concept and the theories or calculations ... we have maybe we have multiple choice questions, and we may have some big questions".

**S09 (2026-11-03), block starting 43:26 (≈44–46 min) — after returning the midterm**
> "So it's not. So don't think it's your problem. Again, we are talking about final exams like the exam style will be similar to this one, but it's only 10%. Okay, and it will cover. It will do the same thing like this one, maybe a little bit more related to structural reliability and stochastic relations [simulations]. Of course, we are we are not going to ask you to do the stochastic relations [simulations] by end [by hand] or using on the exam table [calculator?]. But like the concepts, the the thinking will be reflected in the final exams. Okay, and if you did not do as well as what you want, okay, and then you can try to do better in the final exam, and I will be able to consider maybe some weight shifting for your (46:00) final exam, okay. Just to help you ..."

Also in the same block: "My exam is that if you understand it ... but if you don't understand something well ... then you may screw it up somewhere" and "it really tells you test your true understanding, and it's very scattered" (midterm: no one got 100; highest ≈98).

**S10 (2026-11-17), 2:01:26 → 2:04:18**
> (2:01:26) "Oh yes, very good. Thank you for bringing this up. I I need to discuss this with you guys ... We can do the final exam and the presentation in the last lecture, right? But a few days later, I received two emails from the department, okay, and saying no, we have to follow the university policy. We cannot rearrange the financials [finals]."
> (2:03:18) "So I don't know what is good news for for you or bad news for you? Okay, so for the final exam on the for the final course, we have to follow the schedule provided by the university ... I think they have the final exam date due. It's on December 18th, right? Then we we have to do on December 18th"
> (2:04:00) "so it will be december 18."
> (2:04:18) "Yes, we have the same. Like I mean, the final exam is going to be. I think final exam. I will try to make it like a short, so maybe one less than one hour. Yes, less than one hour for final exam, and then we spend maybe two hours for the coordination [presentation]. Yeah, and I I want to see more as a celebration, well, of course, not like exam. Like I don't want ... you guys to feel stressed before final exam. Like in the previous year, as I told you, we never had a final exam. We had final exam only this year because I I want you guys to be engaged ... I still want to carry some basic concepts with you at least till the end of the course. Like that's my intention. So it will be that's quite like more like a quiz, not like this way. It's more like a quiz. Yes. so you can relax. It will be much, much less intense in the middle [than the midterm]."

**S12 (2026-12-01), last block 2:22:06 (≈2:29)**
> "Next lecture, I will not try to go through all the slides here [deck 07] ... we only have one last lecture next week ... critical points I want to emphasize. Then I will move on to the practical aspect ... AI plus reliability ... then ... the design code ... how the structure reliability method we learn here can be used for our design and or for the design code calibration ... And as I said, we don't have more homework. We only have homework number four."
> "I also encourage you guys to to use AI ... But ... please make sure you take full responsibility of the AI use ... You understand what you are doing ... The same applies to the project."
> (2:31:28, closing) "you are almost there. Like one more lecture, maybe you are done."

**S13 (2026-12-08), block 1:39:41 → 2:02:46 (≈1:52) — THE explicit final-exam example question**
> "And as I told you, the target reliability, okay, conceptually should be ... specified for a certain period, right? Okay, what time interval? For one year, the reliability next [index] ... is 4.7 for ultimate one. For [serviceability] one, maybe ... 2.9. At least 2.9. Okay, it's from the ... standard, okay, and the 50 years is going to be smaller. Just the target one is going to be smaller. **This concept we need to be clear. For example, in the final exam, I may I may ask you, yes, for for the target reliability, ... we want to achieve like the the same reliability level, and which reliability is going to be higher, one year based on annual one or based on [50-]year one. So we this will test our understanding of the concept, okay. And also you should be able to know [ultimate] one is higher and for [serviceability] one is lower.** Yes, and this is consistent with our risk-based decision, because the failure here, the consequence is not that much ... So we need to have higher reliability [index] for the [ultimate] limit states."

**S13 last block 2:07:29 (≈2:28, end of course)**
> "and for the final project, I think I this year I, as I said, like many of you, like almost, like most of you, choose to work on the project I give to you. So that's not much I will discuss ... Also, that's the end of this course. Obviously, this can't be end. Like now, you won't [will] have like a course project and the final exam on december 18. Yes. So, but like for me, I consider like you guys should relax ... I will not bomb you with the lots of information."

**S13 00:00 (pre-lecture chatter, low confidence)**
> "He, you know, he has lectured like before our exam, and he was saying like ... a quiz you have in the class."
Interpretation: garbled; probably small talk about another course. Do not rely on it.

### 0.3 Interpretation for preparation (what the final will most likely look like)
1. Short (<1 h), quiz-like, conceptual-first, but "style similar to the midterm" (midterm = MC + longer questions, concept + theory + calculation). Expect **short conceptual items + 1–2 small hand calculations** that are calculator-feasible (no simulation).
2. Content weight leans to the **second half**: structural reliability (FOSM/FORM/SORM, β, design point, partial factors / code calibration, targets) and **stochastic simulation concepts** (CMC estimator properties, COV, required N, why IS/subset/LHS help) plus the S13 applications (targets, ISO/JCSS, Bayesian updating ideas).
3. Hand-calculable items from S12–S13 that fit a <1 h quiz: required N for a target COV (N ≈ (1−P_f)/(P_f δ²) ≈ 100/P_f for δ=0.1); COV/CI of a given MC result (K failures out of N); a discrete Bayesian update (coin/steel-grade/pipeline style); a Normal–Normal conjugate update (masonry style); annual vs 50-year target β reasoning; comparing ULS vs SLS targets; reading JCSS/ISO tables; explaining "effect of factored loads vs factored load effects".
4. Bring a self-written cheat sheet if allowed (confirm with the professor) — the midterm policy allowed 1–2 handwritten-summary pages.
5. The final is only 10% (possibly more via "weight shifting" if the midterm went poorly).

### 0.4 Student questions asked in S12–S13 (exam-question candidates per the S02 habit)
| Time | Question (paraphrased) | Professor's answer |
|---|---|---|
| S12 29:08 | "Is more samples always more accuracy?" | Not monotonically — N and N+1 can be worse; the estimate fluctuates but converges overall; variance (scatter) decreases with N. |
| S12 1:04:01 | "Is generating large samples difficult?" | No; memory/computers are fine. The cost is evaluating the **limit-state function** (e.g., FE model), not generating random numbers. |
| S12 ≈1:09–1:12 (break) | Use surrogate models near the limit-state surface with MCS? Only sample near/in failure domain? | If you only sample in the failure domain you get P_f ≈ 1 → "very biased, very wrong"; you must correct with a ratio/weight → importance sampling; surrogate idea → AI-reliability. |
| S12 ≈1:12–1:16 (break) | How do we validate reliability results in practice? | Cannot validate by physical tests (one realization, one life); **MCS is the closest thing to "ground truth"**, provided the input probability model is true. |
| S13 37:23 | In MLE, do we assume statistical independence of x_1..x_n or prove it? | Assumed by the random-sampling setup: each observation is an independent realization from the same parent distribution (i.i.d.); same distribution ≠ dependence. |
| S13 57:40 | Correction: "It should be zero in the third equation" (zero-prior slide) | Yes, slide typo — the prior of θ_3 is 0, not 1/3. |
| S13 ≈1:30–1:31 (break) | How is the Q-Q plot constructed? | Empirical CDF gives each sorted data point a percentile; get the theoretical quantile at that probability; plot pairs; a straight (unity) line means good fit. |
| S13 1:26:38–1:27:15 | PINN: do you need boundary conditions / training data? | The NN itself is just a function (weights and biases); it is trained by the **governing equation + boundary conditions** (residual), with no simulation data. |
| S13 1:31:55–1:32:27 | Is the PINN training data from Monte Carlo simulations? | Typical AI needs data; if you generate it, it must represent reality → use **Latin hypercube / design of experiments** to cover the space (not one corner). |
| S13 ≈1:35 | Bayesian vs. a lot of monitoring data (oil sands)? | With lots of data, data dominate; Bayesian combines data + expert opinion (prior); a strong expert prior needs more data to change. |

---

## 1. ACTUAL topics covered per session (in order)

### S12 — 2026-12-01 — "Monte Carlo Reliability Analysis Methods" (deck 06, pp. 36–103)
1. (00:00) Recap of method families: analytical integration → approximate analytical (β, FOSM/FORM/SORM; "only for some very limited cases ... truly associate P_f with β") → stochastic sampling. Problem statement P_failure = ∫_{g(x)≤0} f_X(x)dx; challenge = irregular/implicit failure domain. (06 p.37–38)
2. Indicator-function trick: P_failure = ∫ I(x) f_X(x) dx = E[I(x)]; distinction **average vs expectation vs sample mean (statistic)**; any function of the sample is a statistic → \hat P_failure is a statistic (random variable). (06 p.39)
3. CMC procedure; K = failure counter; \hat P_failure = K/N. CMC works in the **original space** — no need to transform to standard normal ("don't bother"). Standard normal space only for some advanced methods. (06 p.40–42)
4. Properties of the MC estimator: p_i Bernoulli (E = P_failure, Var = P_failure(1−P_failure)); K Binomial (E[K]=N P_f, Var[K]=N P_f(1−P_f)), Gaussian for large N; E[\hat P_f]=P_f (unbiased), Var = P_f(1−P_f)/N (consistent), δ = √((1−P_f)/(N P_f)) ≈ 1/√(N P_f); **c.o.v. ∝ 1/√N**. "None of you got it correct" thought experiment (12 students, different seeds). "I cheated" — the formulas need the unknown P_f (chicken-and-egg). (06 p.43–46)
5. β ↔ P_f reminders: β≈3.09 → 10⁻³; β=3.5 → 2.33×10⁻⁴; β=4 → 3.17×10⁻⁵. Trap: small absolute error ≠ small relative error. (spoken)
6. Required sample size: N = (1−P_f)/(P_f δ²) ≈ 1/(P_f δ²); example P_f=10⁻⁴, δ=0.1 → N≈10⁶; rule N ≈ 100/P_f; δ=0.01 → 10⁸. (06 p.47). Q&A on generating samples. Break (≈1:07).
7. Break discussion: surrogate models, validation of reliability results; MCS as ground truth; Keynes "2/3 of the average" game; concern about AI use. (no slides)
8. Sample-based (practical) statistics without knowing P_f: \hat μ_P(N), S²_P(N), S²_{\hat P}(N), \hat δ_{\hat P}(N); 95% CI with t → normal. Computer implementation: try N = 10³, 10⁴, 10⁵..., check c.o.v. convergence like FE mesh convergence, stop at accuracy or max budget. Report: history plots of P_f and c.o.v., required N. (06 p.48–51, 55)
9. Examples: X~N(0,1), estimate E[X⁴] (=3) with N=100…10⁴, 50 repetitions; estimate P[X ≤ −4] = 3.167×10⁻⁵ — N=100 gives 0, non-monotonic convergence, needs ~10⁷. (06 p.52–53) Remarks: crude MC suits mid-range P_f; variance reduction needed. (06 p.54)
10. Improved MC (06 p.56–58): unbiased estimator Ω_n with smaller variance. Methods list.
11. Common & antithetic variables (06 p.59–60) — fully explained; motivating example E[X₁ − X₂]; engineering example: mean difference between design-code model and FE model.
12. Control variables (06 p.61) — fully explained; application = bi-fidelity reliability (cheap code model as control variable for expensive FE model).
13. Stratified sampling (06 p.62–63) — idea only ("I'm not going to cover it").
14. Latin hypercube sampling (06 p.64–68) — idea + MATLAB lhsnorm + comparison CMC vs LHS (smaller variance, "a little better", still many samples).
15. CES, DS, line sampling, OPS (06 p.69, 74–77) — **skipped** ("I list them there ... I never try to go through them").
16. Comparison table FOSM / FORM / SORM / CMC (06 p.70 = p.105) — discussed in detail (see §5).
17. Importance sampling (06 p.78–85) — conceptual only (h(u), weighted average, sample around design point found by FORM). CE-based SIS / KL divergence / NAIS (06 p.86–90): "regarding details, I don't think you need to know it".
18. Subset simulation (06 p.91–102) — idea level: nested events, product of conditional probabilities, coin 10-heads example, MCMC; algorithm slides not detailed ("only ideal level"). Remarks p.103 not discussed explicitly.
19. Plan for last lecture; no more homework (only HW4); AI-use responsibility also for project.

### S13 — 2026-12-08 — last class (decks 07, 08, 09)
"Three parts of the course": (1) probability fundamentals, (2) reliability methods (direct integration, FOSM/FORM/SORM, stochastic sampling), (3) today: practical aspects (data, Bayesian, AI, codes).
1. (≈0:05) Statistical inference (07 p.2–5): probability models deduced theoretically (e.g., site-to-source distance R from uniform location on a fault — "this year I do not have this example") or inferred from data; statistics vs probability; random sampling (i.i.d.).
2. Distribution fitting (07 p.6–11): procedure; histogram vs PDF; Q-Q plot (normal fit fails; lognormal via ln x is straight); KS and Anderson–Darling ("I'm not going to touch it ... you don't have to implement it"); AIC/BIC (smaller better), likelihood; **distribution model uncertainty and parameter uncertainty ("important, but often skipped")**.
3. Classical vs Bayesian estimation (07 p.12): point vs interval estimate; method of moments (p.15), properties of estimators (p.14, "skip"), MLE (p.16) — he spent "a few minutes ... because it's quite useful".
4. Bayesian (07 p.17–29): Bayes' rule; earthquake intuition example; prior/likelihood/posterior/normalization; discrete parameter; coin fairness batch and recursive; zero-prior irreversibility ("stubborn" person).
5. Research advocacy: **Bayesian reliability analysis of existing structures** (update f'c, f_y from cores/coupons instead of design priors).
6. Steel-bar grade (07 p.30–31); pipeline defect rate Poisson (07 p.32–34) and corrosion rate (07 p.35) quickly ("I will stop it when you stop it"); discrete multiple parameters batch/recursive (07 p.36–39).
7. Continuous Bayesian (07 p.40–43) — idea only ("I will not cover the mathematics"); importance of the prior (p.47); conjugate priors (p.48–55) — "you will be able to see this formula in that standard, in that design code". Depth-corrosion example (p.44–46) not explicitly discussed.
8. Bayesian FE model updating / digital twin / SHM / oil-sands dams (07 p.56).
9. (≈1:15) AI-enabled reliability (deck 08, all 10 pages): ML classifier of safe/failure domain; ML surrogate (regression) of response; professor's **critique (surrogate error not quantified, risky for low P_f)**; "middle ground" philosophy; PINNs (train with governing equations + BCs, no data); pipeline under ground movement; FE cost (30 s × 10⁵ ≈ 35 days).
10. Break (≈1:28–1:39): Q-Q plot construction; PINN training data; LHS / design of experiments; Bayesian + expert opinion; course survey.
11. (1:39:41) Reliability codes (deck 09 p.2–21): ISO 2394 — risk-informed / reliability-based / semi-probabilistic; benefits maximization (p.7); private vs public ownership (p.8); life-cycle costs (p.9); Risk = Σ P_i C_i (p.10); MLSC, ALARP, LQI (p.11–15); constrained optimization (p.16); LQI target table (p.17); reliability definition (p.18); P_f ≤ P_f^target (p.19); **target β 1-year vs 50-year (p.21) → exam remark**; code calibration methods (p.22) and 7 steps (p.23).
12. JCSS Probabilistic Model Code (09 p.24–33): ULS/SLS targets; "using β=3.5–4 for SLS is absolutely wrong"; load/resistance models; Table 3 statistics ("for those who are doing a project").
13. CSA S408-11 (09 p.34–35): FOSM-based target β ("we have to be careful"); no SLS info → do sensitivity with several β. China GB50068 (p.36–37) skipped.
14. Code development (09 p.39–45): steps (Nowak & Lind), **"effect of factored loads, not factored load effects"**, closeness measure, desirable attributes (simplicity, **reliability consistency**, optimality, adaptability) — "conservative design does not really mean good design".
15. Sources (p.46); **code calibration vs reliability evaluation** (p.47–49: single design vs k×m(×n) designs).
16. Existing systems (p.51–52: ISO 13822, CSA Z662) — "if you are not working this area, you don't need to know".
17. Probabilistic PBEE (p.54–55): PEER IM→EDP→DM→DV, FEMA P-58.
18. Final project (p.57) and closing; final exam Dec 18.

---

## 2. NOMENCLATURE (professor's notation — use exactly)

### 2.1 Stochastic sampling (deck 06)
| Concept | Professor's symbol / name | Notes |
|---|---|---|
| Random vector of basic variables | **X**, realizations **x**, samples **x_i** (or x^{(i)}) | X_i = independent random vectors with PDF identical to X |
| Joint PDF | f_X(x) | |
| Limit-state function | g(x) ("limit-state function or performance function"); in u-space \bar g(u) | Failure g(x) ≤ 0 (slides sometimes g(x) < 0) |
| Failure domain / safe domain | Ω_failure (g<0), safe domain g>0; Ω_safe | "Ω(x): g(x)≤0" |
| Probability of failure | **P_failure** (slides 06); P_f (decks 08–09, spoken "PF") | |
| MC estimator | **\hat P_failure** (hat = statistical estimate) | "\hat P_failure = N^{sampling points}_{Ω failure}/N^{sampling points}_{total}" |
| Zero-one indicator function | **I(x)** = 1 if g(x) ≤ 0; 0 if g(x) > 0 | "zero-one indicator function" |
| Indicator realization / RV | **p_i = I(x_i)** (realization), **P_i = I(X_i)** (random variable) | "Sorry for the notations here... Pi is used to define the indicator function value" |
| Failure counter | **K** = Σ I(x_i) | Binomial |
| Number of samples | **N** (or N_sample); n in Ψ_n, subset slides | |
| Expectation | **E[·]**, estimated expectation **\hat E[·]** | |
| Mean of a function | Ψ(X), estimator **Ψ_n = (1/n) Σ Ψ(X_i)** | |
| Improved MC estimator | **Ω_n**, with E[Ω_n]=E[Ψ(X)], Var[Ω_n] < Var[Ψ_n] | (Ω also used for domains — context!) |
| c.o.v. of estimator | **δ[\hat P_failure]** ("c.o.v.", spoken COV) | |
| Sample mean of P | **\hat μ_P(N)** = (1/N) Σ p_i = \hat P_failure | function of N |
| Sample variance of P | **S²_P(N)** = 1/(N−1) Σ [p_i − \hat μ_P]² | |
| Sample variance of estimator | **S²_{\hat P_failure}(N)** = S²_P(N)/N | |
| Sample c.o.v. | **\hat δ_{\hat P_failure}(N)** = √S²_{\hat P_failure}/\hat μ_{\hat P_failure} | |
| t-quantile | **t_{1−0.5α}(N−1)** | CI with unknown variance |
| Standard normal space | **U = U(X) ~ N(0, I)**, PDF **φ(u)**, **φ_U(u)**, **f_U(u)** | "Sometimes for advanced simulation methods" |
| Common variables | **U₂ = U₁** | inverse CDFs F⁻¹, G⁻¹ (marginal CDFs F₁, F₂ / F, G) |
| Antithetic variables | **U₂ = 1 − U₁** | for E[X₁ + X₂] |
| Control variable | **C**, coefficient **γ**, optimal **γ\***, new estimator **X_C**, correlation **ρ_XC** | |
| Stratified sampling | strata Y = 1..M, prob. mass **p_m** (p_i), N_m samples, x_mn | "m.e.c.e." = mutually exclusive, collectively exhaustive |
| Latin hypercube sampling | **LHS**; MATLAB "lhsnorm" | "one in each row and each column" |
| Conditional expectation sampling | **CES**, X = (Y, Z), p(y), h(y) | reduced-space approach |
| Directional sampling | **DS**, U = R A, χ²_d(r²) (χ²_n) , f_A(a) | |
| Line sampling | **LS** | |
| Orthogonal plane sampling | **OPS** (an example of IS) | |
| Importance sampling | **IS**; sampling density **h(u)**, **h_U(u)**, **h_X(x)** ("auxiliary sampling density", "importance sampling (distribution) density") | |
| IS weight | **W = I(u) φ_U(u)/h(u)** — "not an indicator function"; spoken "weighted average of the indicator function" | |
| Optimal IS density | **h^{opt}(u) = I(u) φ_U(u)/P_failure** | zero variance, impractical |
| Defensive mixture | **h_combined(u) = w φ(u) + (1−w) h(u)** | "always do background MC sampling" |
| Harbitz outside-sphere | h(u) = φ(u)/(1 − χ²_n(β²)) for ‖u‖ > β | |
| Melchers around design point | **h(u) = N(u\*, Σ)**, Σ = σ² I, typically σ = 1 | u\* = design point |
| CE-based SIS | D_KL(f_X, h_X(x, θ)), θ^{opt}, \hat θ_k^{opt}, bounds b₀ = ∞, b₁, …, 0 | "don't need to know details" |
| NAIS | kernel K_G, B_k, I^k | |
| Subset simulation | **SS / SuS**; F = F_L ⊂ F_{L−1} ⊂ … ⊂ F₁; Ω₁ = {x: g(x) < δ₁}; **δ₁ = [g(x₀^{np}) + g(x₀^{np+1})]/2**; **p_s** = 0.1 ("partial probability failure, or probability level"); n per level; **n_Ω(k)** = Σ I_Ω(x_k^{(i)}); stopping **n_Ω(k) ≥ n p_s**; conditional PDF f_X(x | Ω₁) = f_X(x) I_{Ω₁}(x)/P[Ω₁] | Au & Beck (2001) |
| MCMC | **MCMC**, **MMA / MAA** = Modified Metropolis Algorithm; Metropolis–Hastings: proposal **q(y | x_k^{(i)})**, acceptance ratio **ρ(x_k^{(i)}, y)**, "seed" of Markov chain | stationary distribution f_X(x | Ω₁) |
| Method families | **FOSM, FORM, SORM, CMC**; "HL reliability index"; "iso-probability transformation"; NATAF; copula | comparison table |

### 2.2 Statistical inference and Bayesian (deck 07)
| Concept | Symbol / name | Notes |
|---|---|---|
| Population, sample | population X; observations x_i (i = 1..n); X_i i.i.d. | "Outcomes from the same population X" / "individual realizations ... statistically independent but all are the same as X" |
| Point estimate (statistic) | g(x₁, …, x_n) | |
| Sample mean / variance | **\bar x**, **s²** (1/(n−1)) | |
| Sample correlation | **\hat ρ_XY**, s_X s_Y | |
| Estimated parameters | **\hat μ, \hat σ², \hat a, \hat b, \hat θ** | |
| Estimator properties | unbiasedness, consistency, efficiency, sufficiency | |
| Method of moments | "Methods of moments" | |
| Maximum likelihood | **ML**, likelihood **L(θ; x₁, …, x_n)**, f_X(x; θ), **log L** | |
| Quantile function | **Q(p) = F_X⁻¹(p)**; plotting position **p_i ≈ (i − 0.5)/n**; **x_(i) = Q_sample(p_i)**; **q_(i) = Q(p_i)**; "unity line" | Q-Q plot |
| GOF tests | Kolmogorov–Smirnov (KS statistic D, p-value), Anderson–Darling | |
| Model selection | AIC/BIC (smaller is better), likelihood ratio | |
| Bayes' rule | **P[A | E] = P[E | A] P[A]/P[E]** | A = event of interest, E = evidence or data |
| Names | **prior probability**, **likelihood**, **posterior probability/distribution**, **normalization constant** | |
| Unknown parameter as RV | **Θ** (capital theta), value θ; events {Θ = θ}, {θ < Θ ≤ θ + dθ} | |
| Discrete posterior | **P[Θ = θ | E]**; multiple: **P[θ = θ_k | x₁, …, x_n]** | K = number of candidate values |
| Recursive posterior | **P^{(1)}[θ = θ_k | x₁]**, P^{(2)}, …, P^{(n)}; constants **c₁, c₂, c_n** | "batch approach" vs "recursive approach" |
| Continuous prior / posterior | **f_Θ(θ)** (prior), **f''_Θ(θ)** = f_{Θ|E}(θ | E) (posterior, double prime) | |
| Likelihood (continuous) | **L(θ) = P[E | Θ = θ]** | |
| Normalization | **c = 1/∫ P[E | Θ = θ] f_Θ(θ) dθ**; f'' = c L(θ) f_Θ(θ) | |
| Posterior moments | **μ''_Θ, Σ''_ΘΘ, E''(ΘΘᵀ)** | |
| Predictive distribution | **\tilde f_X(x; θ) = ∫ f_X(x; θ) f''_Θ(θ) dθ = E''_Θ[f_X(x; Θ)]** | "Bayesian reliability (updating)" |
| Bayesian estimators | "ML": \hat θ = argmax posterior (strictly the MAP); "Mean estimator": \hat θ = Σ P[θ = θ_k | data] θ_k | Slide calls the posterior mode "ML" |
| Conjugate prior (Normal, σ known) | prior **N(μ'_μ, σ'_μ²)** (single prime = prior), posterior **N(μ''_μ, σ''_μ²)** (double prime = posterior), predictive **\tilde μ, \tilde σ** (tilde) | |
| Normal–Inverse-Gamma | prior parameters **μ'_μ, n', k', ν'**; posterior **μ'', n'', k'', ν''**; IG(k', ν'); n' = "equivalent sample size for the prior"; predictive = Student t with DOF **2k''** | |
| Bayesian FE model updating | **θ ∈ ℝ^{n_θ}**; **y = h(θ, u) + w** (measured = FE predicted + error/noise); **p(θ | u, y) ∝ p(y | u, θ) × p(θ)**; **\hat θ = μ''_θ** (posterior mean) | |
| Earthquake example | moment magnitude **M_w** | |
| Pipeline example | occurrence rate **v** (ν) per km, length **l**; Poisson **P[x = k] = e^{−vl}(vl)^k/k!** | |
| Corrosion | corrosion rate **r**, μ_R; depth **\hat d = r × t + ε**, ε ~ N(0, 0.5²) | |
| Masonry | **μ_{f'_m}**, f'_m | |

### 2.3 AI (deck 08)
| Concept | Symbol / name |
|---|---|
| Reliability components | Random variables X = [X₁,…,X_n]; **system model Y = f(X)**; limit-state function **g(X) = R(X) − S(X)**, failure if g(X) < 0 |
| MCS estimator | **P_f ≈ N_f/N** |
| FORM | **P_f ≈ Φ(−β)**; requires "model evaluations + gradients" |
| PINN | Physics-Informed Neural Networks; differential operator **N_x^i[u(x)] = 0**, u(x) = latent solution; **Residual = MSE(ODE/PDE) + MSE(BCs)**; tolerance ε = 10⁻⁸; collocation points (CPs); automatic differentiation; backpropagation; deep operator networks; hybrid physics-ML |
| Surrogate | "Surrogate Model", PINN-RA, "PINN-based MIMO surrogate model" |

### 2.4 Codes and applications (deck 09)
| Concept | Symbol / name |
|---|---|
| Standards | **ISO 2394** (General principles on reliability for structures), **JCSS Probabilistic Model Code**, **CSA S408-11** (Guidelines for the development of limit states design standards), GB50068-2001 (China), ISO 22111, NBS SP 577 (A58), ISO 13822 (existing structures), CSA Z662 (pipelines, Annex O = RBDA) |
| Decision levels | **risk-informed**, **reliability-based**, **semi-probabilistic** (partial safety factors) |
| Risk | **Risk = Σ_{i=1}^{n_E} P_i C_i** ("expected value of all undesirable consequences") |
| Life safety | **MLSC** (marginal lifesaving cost) principle; **ALARP** ("as low as reasonably possible/practicable"); **LQI** (life quality index); **SWTP** (societal willingness to pay) G_Π (Pi-regime), G_Δ (Delta-regime); **SVSL** (societal value of a statistical life); K₁ constant; p_acc, p\* |
| Reliability requirement | **P_f ≤ P_f^{target}**; **β_target** (β₀) |
| Consequence class (JCSS) | **ρ** = failure-to-construction cost ratio (ρ<1 minor; 1≤ρ≤4 moderate; 4<ρ<9 large; ρ≥9 extreme); relative cost of safety measure Large (A)/Normal (B)/Small (C) |
| Calibration objective | **min Σ w_k(β_k(φ, γ₁, γ₂, …) − β₀)²** subject to β_i ≥ β_target |
| Design equation | **φ R_n ≥ γ₁ S₁ + γ₂ S₂ + γ₃ Q₃ + …** |
| CSA S408 load factors | **α_Gi, α_Qj, α_Cjk, α_CEk**; G (permanent), Q (variable), E (rare) |
| China | γ₀, γ_G, γ_Q, φ_ci, S_Gk, R(γ_R, f_k, a_k…) |
| Evaluation | k design situations, m design alternatives, n limit states → **k × m (× n)** reliability analyses |
| PBEE | **IM, EDP, DM, DV**; P[IM | L, D], P[EDP | IM], P[DM | EDP], P[DV | DM]; PSHA, PSDemHA, PSDamHA, PSLHA; FEMA P-58 |
| Load models (JCSS) | continuous process, point pulse sequence with random intervals, random sequence, rectangular wave process |

---

## 3. EVALUATION SIGNALS (besides section 0)

### 3.1 "You need to know / remember / emphasize" (high value)
| Where | Quote | Meaning |
|---|---|---|
| S12 00:00 (≈18 min) | "the probability failure we have there is actually a statistic ... it's a function of the sample, so it's a statistic" | \hat P_f is a random variable — core concept |
| S12 29:12 (≈32 min) | "The first thing we need to recognize ... the randomness in this formula ... This probability figure estimator there is a statistic estimator, so it's a random variable, and **this is a very important perspective** we need to have when we use Monte Carlo simulation ... Of course, the probability failure is not a random variable." | **Repeated emphasis (≥4 times in S12)** |
| S12 00:00 (≈20 min) | "if you are going to use like a true Montalvo [crude Monte Carlo], don't bother. Don't try to move from the original space to the standard normal space. We can just stay in this one. Okay, we can just stay. **That's something I want to point out.**" | CMC needs no space transformation |
| S12 29:12 (≈51 min) | "this is the tricky part ... When n is large, the coefficient of variation is going to be small, but our probability failure is small ... in the denominator ... this guy will make it large" | COV ≈ 1/√(N P_f) — small P_f inflates COV |
| S12 29:12 (≈52 min) | "Some people ... they propose a method there. So the arrow [error] here is very very small. It's 10⁻⁵ ... **it is not**. If we consider the relative error ... the probability itself is already very small ... **that's something you want to pay attention**." | absolute vs relative error trap |
| S12 29:12 (≈53 min) | "if we look at the coefficient of variation ... it's Proportional to one over square root of n ... this kind of reflects like the convergence rate" | 1/√N |
| S12 1:31:02 (≈2:02) | "we can see when we increase n, the COB goes down in proportion to one over square root of n. Okay, **that's what something we need to remember**" | explicit "remember" |
| S12 29:12 (≈1:02) | "if my students do Monte Carlo ... show me the results with 1000, with 10,000, or 100,000, I can tell him like, please go back ... don't trust this result ... **I have this kind of rule of thumb in my head** ... 100 over probability failure" | N ≈ 100/P_f for δ=0.1 |
| S12 1:31:02 (≈1:37) | "We are also going to calculate ... Not just like one ratio there ... That's most what most people did. They do this one. Then stop there. **No, we are not going to do that.** ... we need to calculate the sample variance and the mean, and then calculate the coefficient of variation" + "**Please do so.**" | Always report COV/convergence |
| S12 1:31:02 (≈1:47) | "Monte Carlo simulation ... is a sampling process. The result got there is uncertain ... **this fact has been like forgotten by many people**" | |
| S12 1:31:02 (≈1:53) | "Nowadays, if you can make a program, you generate samples and you count. That's it ... but we have some issues there" | |
| S12 2:06:06 (≈2:13) | FORM/SORM/MC comparison: "this kind of information will help you in the end to choose which method is better for your case" | method-selection questions likely |
| S12 2:06:06 (≈2:16) | "for Monte Carlo, ideally this is the most accurate method there, as long as you are able to pay the cost ... no matter whether you are using FORM, SORM or ... importance sampling, subset sampling, we have to go back to Monte Carlo to check the accuracy" | |
| S12 2:06:06 (≈2:16) | "for FORM is very easy ... **Probably with a few iterations. I ask you to do it by hand.** ... after two or three iterations, you are already [converged]" | FORM/HL-RF iterations by hand were assigned; still fair game |
| S13 00:00 (≈0:20) | "Don't just like have data there, then just trust your eyes ... looks like normal, then use normal, right? **Don't do it.**" | use Q-Q/GOF tests |
| S13 25:57 | distribution model uncertainty / parameter uncertainty ("**this is important, but for most of our cases, we skip**") | |
| S13 47 min block | "the second method is called maximum likelihood ... **maybe I can try to spend a few minutes here, give you a little bit mathematics because it's quite useful**" | MLE is examinable concept |
| S13 ≈56 min | zero prior: "If you ... have a zero prior ... no matter how much data you have, you are not going to change" | |
| S13 ≈1:00 | Bayesian reliability of existing bridge: "**That's a big difference.** For design, you don't know ... but not for existing one. You we should not use the prior one" | |
| S13 1:05:48 (≈1:08) | "it's very important to choose the prior ... it's basically like the fight between your previous belief and the data" | |
| S13 1:05:48 (≈1:09) | conjugate: "**you will be able to see this formula in that standard, in that design code** ... this kind of background ... will help you understand the design code" | Normal–Normal update formula |
| S13 ≈1:20 | AI surrogate for reliability: "**the model uncertainty related to AI or the model accuracy there is really a concern, especially when we try to estimate the low probability**" | |
| S13 1:39:41 (≈1:47) | risk vs reliability: "many times like we like mix them or use them in exchange ... **but actually they are different**" | |
| S13 1:39:41 (≈1:52) | **final-exam example: annual vs 50-year target β; ULS higher than SLS** | explicit |
| S13 2:07:22–2:07:29 | SLS with β=3.5–4: "**which is absolutely wrong. We should be aware of it.**" | |
| S13 2:07:29 (≈2:10) | CSA recommends FOSM: "it's fine, but we use it, but **we have to be careful**" | FOSM limitations |
| S13 2:07:29 (≈2:12) | "**the effect of factored loads ... not the factor of load effects** ... If it's linear, it's the same, but it's not linear. It's different ... this aspect is not very clear in the design code" + "**this is what I want to emphasize**" | |
| S13 2:07:29 (≈2:14) | wide range of design situations: "**Yes, this is very important.**" | |
| S13 2:07:29 (≈2:16) | "reliability consistent. **This is what I think is very important** ... 3.5 good, 4.0 good ... 7.9 ... 9.6 ... not economical ... **conservative design does not really mean good design**" | |
| S13 2:07:29 (≈2:22) | calibration vs evaluation: single design → one reliability analysis; code evaluation → k × m × n analyses | |

### 3.2 "You don't need to know / skipped" (de-prioritize)
- S12: stratified sampling ("I'm not going to cover it. Basically, the idea..."); CES, DS, line sampling, OPS ("I list them there ... I never try to go through them"); "regarding details, I don't think you need to know it" (CE / KL divergence / adaptive IS); subset simulation "only ideal level ... mathematically is not as easy as what I said"; sensitivity analysis via MC ("we don't cover them").
- S12: "I'm not going to go through them [variance derivation of Bernoulli]. I can tell you the variance ... is P_f(1−P_f)"; "we can rule it. We can calculate, but I just give you the result" (Binomial variance).
- S13: "you don't have to worry about the text there or the detailed information there" (whole lecture is "more like a fly[-over]"); KS/AD tests ("I'm not going to touch it ... you don't have to implement it"); point-estimate formulas ("forget about the formulas here"); estimator efficiency ("more statistics, so I will try to skip"); continuous Bayesian derivation ("I will not cover the mathematics"); China code ("I will skip it"); existing systems ("If you are not working this area, you don't need to know"); seismology R-distribution example ("this year I do not have this example").
- S13 (rest of course): AI and PBEE presented as research context/advocacy, not as examinable technique (but conceptual critique of AI surrogates is fair game).

### 3.3 Homework / project / grading
- Only Homework 4 left; no more homework (S12 end).
- Project: most students chose the professor's project; JCSS Table 3 statistics recommended "for those who are doing a project" (S13 2:07:29); "if you need some statistics ... maybe in this code"; use AI responsibly for the project (S12 end); "Don't ... just trust your eyes" for distribution choice in projects (S13 ≈0:20).
- Sensitivity trick for unknown targets (Canadian SLS): "consider different values ... 2.5, 3.0, 3.5 ... That's the research trick" (S13 2:07:29).
- Midterm feedback (S09): scattered scores, highest ≈98, "it really tells you test your true understanding".

---

## 4. WORKED PROBLEMS / EXAMPLES (statement, steps, answer, concept, trap)

### S12

**W1. β ↔ P_f reference values (spoken, S12 ≈0:47–0:50)**
- β ≈ 3.09 → P_f ≈ 1.0×10⁻³ ("one out of 1000"); β = 3.5 → P_f = Φ(−3.5) = 2.33×10⁻⁴ ("one out of ~4,300"); β = 4 → P_f = 3.17×10⁻⁵ ("about 32,000"). (He first misspoke "0.266×10⁻³", then corrected to 2.33.)
- ULS targets typically β = 3.5–4 (up to 4.5 for brittle).
- Concept: P_f of interest is tiny → CMC expensive.

**W2. Required sample size (06 p.47; S12 ≈0:58–1:03)**
- Formula: N = (1 − P_f)/(P_f δ²[\hat P_f]) ≈ 1/(P_f δ²).
- P_f = 10⁻⁴, δ = 0.1 → N ≈ 10⁴/0.1² = **10⁶** ("one million").
- General rule (δ = 0.1): **N ≈ 100/P_f**.
- δ = 0.01, P_f = 10⁻⁴ → N ≈ 10⁴ × 10⁴ = **10⁸** ("100 million").
- Extra (computed): P_f = 10⁻³, δ = 0.05 → N ≈ 4×10⁵; P_f = 3.17×10⁻⁵, δ = 0.1 → 3.15×10⁶.
- Trap: the formula needs the unknown P_f ("chicken and egg") — use a rough guess, then check with the sample c.o.v.
- Professor: "δ = 5% engineers good enough"; "δ=0.1 ... very low standard".

**W3. Thought experiment — 12 students, different seeds (S12 ≈0:43)**
- Each runs CMC → different \hat P_f; "None of you got it correct"; averaging all estimates gets closer (unbiasedness); with very large N each single run is close (consistency, variance ∝ 1/N).
- Concept: \hat P_f random, P_f deterministic; unbiased + consistent.

**W4. E[X⁴], X ~ N(0,1) by CMC (06 p.52, 67)**
- N ∈ {100, 1000, 5000, 10000}, 50 repetitions each; true value E[X⁴] = 3 (4th moment of standard normal; dashed line).
- Observation: at N = 100 estimates scatter from ≈1 to ≈6.5; average (red) → 3; scatter shrinks with N. LHS (p.67): much smaller scatter for the same N.
- Trap: slide y-axis is labelled "E[X³]" — typo; it is E[X⁴] = 3 (E[X³] would be 0).
- "Sampling method is not deterministic!"

**W5. Rare probability P[X ≤ −4], X ~ N(0,1) (06 p.53, 68)**
- Exact = Φ(−4) = 3.167×10⁻⁵ ↔ "reliability problem with β = 4" (g = X + 4 ... P[X ≤ −4] = Φ(−β)).
- N = 100 → \hat P_f = 0 (no sample in tail); N = 10³ → 2×10⁻⁵; then lower at ~5×10³ (1.2×10⁻⁵), overshoot ≈3.4×10⁻⁵ at 10⁴, converges ≈10⁷.
- Concept: zero estimate at small N; non-monotonic convergence; need ≈ 100/P_f ≈ 3×10⁶–10⁷ samples. LHS converges slightly faster but still needs many samples.

**W6. 95% confidence interval for a CMC result (06 p.50) — practice-style numbers (not from class)**
- Large N: \hat P_f(1 ± 1.96 √((1 − \hat P_f)/(N \hat P_f))).
- E.g., K = 100 failures in N = 10⁶ → \hat P_f = 10⁻⁴, \hat δ ≈ 0.1 → CI ≈ [0.80, 1.20]×10⁻⁴.
- Note: δ ≈ 1/√K for small P_f (K = expected number of failures) → 100 failures ↔ δ = 0.1.

**W7. Common/antithetic variables: estimate E[Y], Y = X₁ − X₂ (06 p.59–60)**
- Solution 1: U₁, U₂ independent ~ U(0,1) → x₁ = F⁻¹(u₁), x₂ = G⁻¹(u₂); Var[Y] = Var[X₁] + Var[X₂].
- Key insight: E[Y] = E[X₁] − E[X₂] does not require independence; Var[Y] = Var[X₁] + Var[X₂] − 2Cov[X₁, X₂].
- Solution 2 (common variables): U₂ = U₁ → X₁, X₂ positively correlated → smaller Var[Y] (unbiased, lower variance).
- Antithetic: U₂ = 1 − U₁ (negative correlation) when estimating E[X₁ + X₂].
- Professor's application: mean difference between a design-code model and an FE model (e.g., shear resistance of masonry wall) — simulate them correlated.
- Trap: the slide's last line says "antithetical ... if U₂ = 1 − U₁ (estimating the E[X₁ − X₂])" — he said in class antithetic is for the **sum** E[X₁ + X₂] ("the opposite of what you just did"). Use: common → difference, antithetic → sum.

**W8. Control variables (06 p.61)**
- X unbiased for x; C correlated with X, E[C] known. X_C = X − γ(C − E[C]); E[X_C] = E[X] (unbiased); Var[X_C] = Var[X] + γ²Var[C] − 2γCov[X, C]; γ\* = Cov[X, C]/Var[C] → Var[X_C] = (1 − ρ²_XC)Var[X].
- E.g., ρ = 0.9 → variance reduced to 19%.
- Slide typo: "= E[C] + X − C" is only for γ = 1 (professor noticed "I forgot gamma").
- Application: bi-fidelity reliability — cheap design-code model as control variable (its P_f obtainable by cheap MC) for the expensive FE model of a masonry wall; idea from his former student's PhD.

**W9. Subset simulation motivation — 10 heads (06 p.94)**
- F = exactly 10 heads in 10 flips of fair coin: P[F] = 0.5¹⁰ = 0.098% (binomial).
- Decompose F = F₁₀ ⊂ F₉ ⊂ … ⊂ F₁, F_k = k heads in the first k flips; P[F] = P[F₁₀|F₉]…P[F₂|F₁]P[F₁] = 0.5¹⁰.
- Each conditional probability (0.5) is easy to estimate with few samples.
- With p_s = 0.1: P_f ≈ p_s^k × n_Ω(k)/n; e.g., three levels at 0.1 and final fraction 0.1 → 10⁻⁴ (professor: "10⁻¹ ... five of them ... 10⁻⁵").

**W10. Professor's examples of MCS use (S12 ≈1:41–1:43)**: estimating π (circle/square), integration, construction schedule durations — MC is general.

### S13

**W11. Q-Q plot / KS / AIC (07 p.7–10)**
- Normal fit to skewed data: points deviate from the unity line (heavy right tail) → not normal.
- ln(x) vs standard normal quantiles: straight → lognormal.
- KS: Normal D = 0.052, p = 0.000 → reject; Lognormal D = 0.008, p = 1.000 → excellent; Gamma D = 0.023, p = 0.234 → acceptable. (Small D and large p-value = good.)
- AIC/BIC: Lognormal 18051.27/18062.47 (best, smallest), Gamma 18072.54/18083.74, Normal 18240.78/18251.98.
- Plotting position p_i ≈ (i − 0.5)/n.

**W12. Method of moments (07 p.15)**
- Normal: \hat μ = \bar x, \hat σ² = s².
- Uniform U(a, b): solve \bar x = (\hat a + \hat b)/2, s² = (\hat b − \hat a)²/12 → \hat a = \bar x − √3 s, \hat b = \bar x + √3 s.

**W13. MLE (07 p.16)** — L(θ; x₁..x_n) = Π f_X(x_i; θ); maximize log L = Σ log f_X(x_i; θ). Assumption: x_i independent, same parent (i.i.d.). Log because a product is hard to optimize; a sum is easier. (Practice: exponential λ → \hat λ = 1/\bar x; normal → \hat μ = \bar x, \hat σ² = (1/n)Σ(x_i − \bar x)² — the MLE variance uses 1/n, biased; MoM/unbiased uses 1/(n−1).)

**W14. Earthquake intuition (07 p.18–19)**
- M_w ∈ {5, 6}; damage only if M_w = 6. Observed: not damaged (E). P[M_w = 6 | E] = P[E | M_w = 6]P[M_w = 6]/P[E] = 0 × …/P[E] = **0**.
- Professor: his 6–7-year-old son can answer; "we are doing the updating work in our brain".

**W15. Coin fairness — batch (07 p.22–23)**
- θ = P[H] ∈ {0.7, 0.5, 0.3}, prior 1/3 each; E = {H, H, T, H}; likelihood θ³(1 − θ).
- Posterior: **0.5583, 0.3393 (0.3391), 0.1024 (0.1026)** → biased toward heads.
- Note 1: estimating the Bernoulli parameter θ.

**W16. Coin fairness — recursive (07 p.24–28)**
| Step | Obs | P(0.7) | P(0.5) | P(0.3) |
|---|---|---|---|---|
| Prior | | 0.3333 | 0.3333 | 0.3333 |
| 1 | H | 0.4667 (7/15) | 0.3333 | 0.2000 |
| 2 | H | **0.5904** (49/83) | 0.3012 | 0.1084 |
| 3 | T | 0.4388 (147/335) | 0.3731 | 0.1881 |
| 4 | H | 0.5583 (1029/1843) | 0.3391 | 0.1026 |
- Same as batch; order of observations does not matter (HHTH or HHHT).
- Slide typo: p.25 shows 0.5094; correct 49/83 = 0.5904 (table p.28 is right).
- Recursive = online updating (data arriving one at a time; don't wait 1000 days). Classical MLE needs all data.

**W17. Zero prior (07 p.29)**
- Prior P[θ = 0.5] = 1, others 0 → posterior 1 for 0.5 regardless of data ("zero prior is irreversible ... We cannot learn what we have ruled out").
- Slide typo (student caught it at 57:40): third numerator shows ×1/3; should be ×0.
- Professor: be "open-minded" — e.g., 0.9999 / 0.00005 / 0.00005; strong priors need lots of data.

**W18. Steel-bar grade (07 p.30–31)**
- f_y ~ N(θ, 20²) with θ ∈ {300, 350, 400} MPa, prior {0.3, 0.5, 0.2}; tests x₁ = 360, x₂ = 370.
- Unnormalized: exp(−Σ(x_i − θ)²/800) × prior → 300: ≈7.3×10⁻⁶ ≈ 0; 350: 0.2676; 400: 0.0088.
- Posterior: **0, 0.968, 0.032** → θ = 350 MPa (slide says "f_y1 = 350" — typo, it is f_y2).
- "Only after two testing ... you alter your belief completely."
- Trap: the 1/(σ√2π) constant cancels; 2σ² = 800.

**W19. Pipeline defects — Poisson (07 p.32–34)**
- Rate v ∈ {0, 1, 2} per km, prior {0.3, 0.4, 0.3}; observed 1 defect in the first 100 m (l = 0.1 km).
- Likelihood P[x = 1 | v] = e^{−0.1v}(0.1v)¹/1!: v = 0 → 0; v = 1 → 0.0905; v = 2 → 0.1637.
- Posterior: **v=0: 0; v=1: 0.4242; v=2: 0.5758**.
- P[no defect in next 100 m] = e^{−0.1}(0.4242) + e^{−0.2}(0.5758) = **0.8553** (total probability with the posterior). Without updating: v=0: 1, v=1: 0.9048, v=2: 0.8187 (prior-predictive = 0.9076).
- Trap: observing one defect rules out v = 0 entirely (likelihood 0).

**W20. Corrosion rate, Normal with known σ (07 p.35)**
- r ~ N(μ_R, 0.10²); μ_R ∈ {0.2, 0.4, 0.6} mm/yr, prior 3:5:2 → {0.3, 0.5, 0.2}; data 0.52, 0.43, 0.55.
- Posterior: 0.2 → 2.6×10⁻⁶; 0.4 → **0.7143**; 0.6 → **0.2857**.
- Trap: Σ(r_i − 0.4)² = Σ(r_i − 0.6)² = 0.0378 (sample mean 0.5 is midway) → equal likelihoods → posterior ratio = prior ratio 5:2. Slide typo: prior lines say μ_R = 0.1, 0.3 — numbers are consistent with 0.2, 0.4.

**W21. Corrosion depth, indirect observation (07 p.44–46; not discussed orally)**
- r ∈ {0.1, 0.3, 0.6} mm/yr, prior {0.5, 0.3, 0.2}; measured depth \hat d = 2.0 mm after 5 yr; \hat d = 5r + ε, ε ~ N(0, 0.5²).
- Unnormalized: 0.1 → exp(−4.5)×0.5 = 0.00555; 0.3 → exp(−0.5)×0.3 = 0.18196; 0.6 → exp(−2)×0.2 = 0.02707.
- Posterior: **0.0259, 0.8480, 0.1261**; posterior mean r ≈ 0.333 mm/yr.
- Slide typo: third numerator printed 0.00555; should be 0.02707.

**W22. Masonry prism — Normal–Normal conjugate (07 p.52–54)**
- Test 20 MPa; σ = 4 MPa known; estimate μ_{f'_m}.
- (a) Non-informative prior (σ'_μ → ∞): \hat μ = x₁ = **20 MPa**.
- (b) Prior N(18, 5²), n = 1: μ'' = (5²×20 + 4²×18)/(5² + 4²) = 788/41 = **19.22 MPa**; σ''² = 25×16/41 = 9.76 → σ'' = 3.12.
- (c) Two more tests 22, 25 → n = 3, \bar x = 22.33: μ'' = (25×22.33 + (16/3)×18)/(25 + 16/3) = **21.57 MPa**; σ''² = 4.40 → σ'' = 2.10.
- Predictive: \tilde μ = μ'', \tilde σ² = σ² + σ''² (e.g., (b): 16 + 9.76 = 25.76).
- Concept: posterior mean = weighted average weighted by the *other* source's variance; posterior variance smaller than both σ'² and σ²/n; more data → data dominate.

**W23. AI parametric beam (08 p.9)**
- Propped cantilever, L = 10 m, EI = 1000 N·m², q random (triangular on [0, 10]); w(x) = 5q/(24EI)(x⁴/5 − 5x³ + 30x²); max deflection at x = 5.78 m; failure if w_max ≥ w_c = 0.1 m; g(q) = w_c − w_max(q).
- 10⁹ samples with PINN surrogate: P_f analytical 0.09091, predicted 0.09140, relative error 0.54%.
- Questions on slide: "Can we use PINN for FORM? How PINN facilitate the application of FORM?" → automatic differentiation gives gradients cheaply (professor: "opportunity to get the gradient information").
- FE cost argument (08 p.2): 30 s/run × 10⁵ runs = 3×10⁶ s ≈ 35 days.

**W24. Target β annual vs 50-year (09 p.21) — the announced exam concept** (worked check, computed)
- ISO RC2: ULS 4.7 (1 yr) vs 3.8 (50 yr); SLS irreversible 2.9 vs 1.5; fatigue 1.5–3.8 (50 yr).
- Check: Φ(−4.7) = 1.30×10⁻⁶/yr; P_f,50 ≈ 1 − (1 − 1.3×10⁻⁶)⁵⁰ ≈ 6.5×10⁻⁵ → β₅₀ ≈ 3.83 ≈ 3.8. (Assumes independent years; exact equivalence holds only approximately.)
- SLS: Φ(−2.9) = 1.87×10⁻³ → 50 yr 0.089 → β ≈ 1.35 (table 1.5).
- Answer: same reliability level → **annual β higher**; ULS target > SLS target (consequences).

**W25. JCSS / ISO / CSA target tables (09 p.17, 26–28, 34, 36)**
- ISO LQI (Table G.3, 1-yr ULS): large relative lifesaving cost → β = 3.1 (10⁻³); medium → 3.7 (10⁻⁴); small → 4.2 (10⁻⁵).
- JCSS ULS (1 yr): rows = relative cost of safety measure Large(A)/Normal(B)/Small(C); columns = consequences minor (ρ<1) / moderate (1≤ρ≤4) / large (4<ρ<9): A: 3.1, 3.3, 3.7; B: 3.7, **4.2 (10⁻⁵)**, 4.4; C: 4.2, 4.4, 4.7. ρ ≥ 9 → full cost-benefit analysis. Examples: silos/masts/agricultural (minor), office/apartment/industrial (moderate), high-rise/hospitals/main bridges (large).
- JCSS SLS irreversible (1 yr): high cost 1.3 (10⁻¹), normal 1.7 (5×10⁻²), low 2.3 (10⁻²); no values for reversible SLS.
- Large uncertainty (seismic) → lower class "because additional costs to achieve a high reliability are high".
- CSA S408 (FOSM): gradual failure 4 / 3.5 / 2.5; sudden 4.5 / 4 / 3 (very serious / serious (normal) / not serious).
- China GB50068: ductile 3.7/3.2/2.7, brittle 4.2/3.7/3.2 (Class 1/2/3); SLS 0–1.5.
- Nowak & Lind: beams 3–4, connections 6–8, higher for less ductile.

**W26. Code evaluation count (09 p.47–49; S13 ≈2:24)**
- Single given design: one reliability analysis per limit state, compare with target.
- Code evaluation: k design situations × m design alternatives (× n limit states) reliability analyses; compare all with targets and check consistency. E.g., k = 4, m = 3, n = 2 → 24 analyses.

**W27. ALARP numbers (09 p.13)** — UK annual fatality rate: 10⁻⁴ intolerable limit (public), 10⁻⁵ ALARP region, 3×10⁻⁶ land-use planning, 10⁻⁶ broadly acceptable.

**W28. Discounting (09 p.9)** — NPV discount rates: 1–3%/yr developed, 5–8%/yr developing economies.

---

## 5. CONCEPTUAL KEY POINTS & MISCONCEPTIONS

### 5.1 Crude Monte Carlo
1. P_f is deterministic; \hat P_f is a statistic → random variable. A single run gives one realization. (Repeated emphasis.)
2. Indicator trick changes the integration domain to the whole space and turns P_f into E[I(X)] → estimate by the sample mean. This is the "mathematical core of Monte Carlo". Average (of realizations) ≠ expectation (property of the distribution) ≠ sample mean (statistic, random).
3. Each I(X_i) is Bernoulli(P_f); K is Binomial(N, P_f) → Normal for large N. (Slide 06 p.44 shows K ~ N(P_failure, …): typo — mean is N·P_failure.)
4. Unbiased (E[\hat P_f] = P_f), consistent (Var → 0 as N → ∞). Convergence rate: δ ∝ 1/√N, **independent of the number of random variables** (implied by the formula — CMC does not suffer from dimension like numerical integration).
5. Small P_f → large δ for the same N (δ ≈ 1/√(N P_f) = 1/√(expected failures)). Small absolute error can be huge relative error.
6. More samples ≠ monotonically better; fluctuations; convergence "overall".
7. Required N grows as 1/P_f and as 1/δ². "Structural engineering is probably the field most demanding for Monte Carlo" (low P_f); aerospace even more.
8. Bottleneck = limit-state function evaluation (FE), not random-number generation.
9. CMC needs only the full probability distribution, no gradient, no space transformation, no sensitivity by-product; "super robust"; most accurate if affordable; benchmark for all other methods (FORM, IS, subset). Validity depends on the input distribution being "the truth" — MCS is "ground truth" only relative to the model.
10. Practical protocol: try increasing N; compute \hat μ_P, S²_P, \hat δ; stop when \hat δ ≤ threshold or budget reached; report history plots of P_f and c.o.v. and N required. Analogy: FE mesh-convergence study.
11. "Random" must be specified (which distribution) — "random is not purely random".
12. CMC suitable for mid-range P_f (e.g., 10⁻²–10⁻³); for 10⁻⁴–10⁻⁶ use variance reduction.

### 5.2 Variance reduction — when to use what
| Method | Idea | Unbiased? | Good for | Limitations |
|---|---|---|---|---|
| Common variables | U₂ = U₁ → positive covariance | Yes | Differences E[X₁ − X₂] (comparing two models/designs) | Correlation "not easy to determine" |
| Antithetic | U₂ = 1 − U₁ → negative covariance | Yes | Sums E[X₁ + X₂] | Same |
| Control variables | subtract γ(C − E[C]) | Yes | When a cheap correlated model with known/cheap mean exists (bi-fidelity) | Needs E[C]; gain ∝ ρ² |
| Stratified | E[I] = Σ p_m E[I | Y = m] | Yes | Forces samples into tails | Needs easy conditional sampling; still many samples |
| LHS | equal-probability bins per variable, one sample per row/column | Yes (slightly lower variance) | Means/moments; design of experiments; AI training data coverage | "a little better"; still large N for small P_f |
| CES / DS | reduced space; DS: U = RA, analytic χ² along each direction | — | Few variables; DP from FORM as start | Inefficient in high dimension (many directions, root findings) |
| IS | sample from h(u) concentrated near failure; weights φ/h | Yes if h ≠ 0 wherever g ≤ 0 | Small P_f with a known design point (FORM → u\*) | Choosing h is "an ART, NO correct answer"; may underestimate P_f if h misses failure regions; mixture with φ ("background MC"); degrades in high dimension / multiple design points |
| CE-SIS / NAIS | adaptive h via KL divergence / kernels | — | Practical approximations of h^{opt}; NAIS multi-modal | CE: multi-modal hard; NAIS: dimension > 10 inefficient |
| Subset simulation | P_f = product of larger conditional probabilities; MCMC (MMA) per level | Asymptotically | Very small P_f, high dimension, general systems (Au & Beck 2001) | MCMC correlation; implementation complexity |

Key subtleties:
- IS "weighted average of the indicator function"; if you sample only in the failure domain without weights → P_f ≈ 1 (biased) — the professor's answer to the break question.
- h^{opt}(u) = I(u)φ_U(u)/P_f gives zero variance but requires P_f — impractical (same chicken-and-egg).
- IS density must be nonzero in the failure domain ("in order not to underestimate").
- Slide 06 p.103: IS and DS effectiveness drops sharply for small probabilities or high dimension.
- Subset: intermediate thresholds δ_k chosen adaptively as the p_s-quantile (midpoint between the np-th and (np+1)-th sorted g values); np_s seeds; MCMC "Markov chain with stationary distribution f_X(x | Ω_k)"; stopping n_Ω(k) ≥ n p_s.

### 5.3 Method comparison (06 p.70/105 — discussed)
| | Info on RVs | LSF | RV transformation | Result | Sensitivity | Accuracy | Efficiency | Robustness |
|---|---|---|---|---|---|---|---|---|
| FOSM | second-order statistics | gradient | linear (standardization) | HL β, no P_f | yes | generally NOT accurate (accurate for normal space) | very simple | robust |
| FORM | full distribution (or 2nd-order + NATAF/copula) | gradient (if gradient-based DP search) | iso-probability (nonlinear) | FORM β, first-order P_f | yes | depends on LSF nonlinearity and input distribution; error not quantified | efficient for small/moderate number of RVs | DP search may not converge |
| SORM | as FORM | gradient + Hessian (curvature) | iso-probability | second-order P_f, SORM β | yes | better than FORM in general | less efficient (2nd derivatives) | DP may not converge |
| CMC | full distribution | no gradient | NO | P_f | NO | depends on N; can give accurate solutions; can assess other methods; complete distribution of performance function | large number of LSF evaluations, esp. low P_f | super robust |
Professor's remark: FORM converges in 2–3 HL-RF iterations by hand; "I ask you to do it by hand".

### 5.4 Statistical inference and Bayesian
1. Probability (model → data) vs statistics (data → model); simulation generates data from a model; inference goes back.
2. Fitting procedure: choose candidate → estimate parameters → check GOF (graphical: histogram, Q-Q/P-P; tests: KS, AD; selection: AIC/BIC smaller better, likelihood ratio) → consider distribution model uncertainty.
3. "Trusting your eyes" on a histogram is subjective; Q-Q plot gives a linearity check; tests give quantitative evidence.
4. Even the best-fitting model is still a model → distribution-model uncertainty and parameter uncertainty (hierarchical layers — "mean value follows a distribution ... another layer"); "important, but often skipped".
5. Classical: parameter deterministic but unknown → point estimate / interval estimate (the interval is random, the parameter is fixed — a CI either contains the true value or not). Bayesian: parameter treated as random (belief), updated with data; use posterior mean (or mode/median) as point estimate.
6. MLE: "most likely θ that allows us to observe x₁..x_n"; requires independence of observations (random sampling); log-likelihood for computational ease.
7. Bayes: posterior ∝ likelihood × prior; P[E] = normalization (total probability).
8. Batch = recursive (same final posterior); order irrelevant; recursive enables online updating; MLE needs all data at once.
9. Zero prior irreversible; strong prior needs a lot of data; weak/non-informative prior → data dominate; prior especially important when data are scarce (likelihood not sharp), e.g., "medical test for rare virus". Avoid strong priors; sources: historical data, expert opinion (subjective), previous posterior, diffuse/non-informative, conjugate (computational).
10. Bayesian = information fusion (expert knowledge + data).
11. Conjugate pairs: Exponential (λ) – Gamma; Gamma (λ) – Gamma; Normal (μ, σ known) – Normal; Normal (μ, σ unknown) – Normal-Inverse-Gamma. Advantages: closed form updating + predictive distribution.
12. Predictive distribution has larger variance than f_X (σ̃² = σ² + σ''²) — statistical uncertainty in μ adds to inherent variability.
13. Existing structures: the as-built f'c, f_y are fixed (deterministic but unknown) — use posterior (updated) distributions from testing, not design (prior) distributions; may show β higher than required → avoid unnecessary replacement. Design (unknown future material) ≠ assessment (existing).
14. Bayesian FE model updating: measured = FE prediction + Gaussian error → likelihood; update θ (e.g., bearing stiffness) → damage detection; digital twin; learns correlations among θ.

### 5.5 AI and reliability (deck 08 + professor's critique)
- Two uses: (i) classifier of safe/failure domain; (ii) regression surrogate of the response → then MCS cheaply (and gradients for FORM).
- Critique: training still requires many expensive runs; surrogate error usually not quantified; R² = 0.999 is not enough for small P_f; "be critical about what kind of probability levels you are trying to estimate"; OK for higher-probability events (e.g., fragility).
- PINN: physics-based training — residual of governing ODE/PDE + BCs at collocation points, no labelled data; NN = universal function approximator; very fast to evaluate after training (pipeline: ~1.6 h vs 138.9 h FEM).
- Training data must cover the space (LHS/design of experiments) — biased corner sampling → biased conclusions (shear vs flexure failure analogy).
- Professor's philosophy: "middle ground" — mechanics + data; domain knowledge + AI.

### 5.6 Codes, targets, risk (deck 09)
1. Risk ≠ reliability: risk = Σ P_i C_i (probability × consequence); reliability-based decisions apply when consequences are well understood and in normal ranges; semi-probabilistic when failure modes and uncertainty representation can be standardized as well.
2. Risk-informed: maximize expected benefit; feasible vs acceptable decisions; life-safety constraint (MLSC/LQI).
3. Private ownership (one structure, owner bears risk) vs public ownership (codes for a wide range of structures, society) → codes must cover wide ranges.
4. LQI: life expectancy, GDP per capita, work/leisure ratio (0.18–0.20) → SWTP/SVSL → richer countries pay more per life saved → different target reliabilities across countries (why codes differ).
5. ALARP: intolerable / tolerable (ALARP) / broadly acceptable; structural design typically in the tolerable zone.
6. Targets are model dependent ("generally model dependent and need to be set for each case ... based on the models used") and reference-period dependent (1 yr vs 50 yr) and limit-state dependent (ULS > SLS; irreversible SLS only).
7. JCSS: targets from cost-benefit; higher consequence → higher β; higher relative cost of safety → lower β; seismic (large uncertainty) → lower class.
8. Using ULS β (3.5–4) for SLS is "absolutely wrong".
9. CSA S408 targets are FOSM-based — "we have to be careful" (FOSM not invariant, inaccurate for non-normal).
10. Code calibration = determine parameter values (φ, γ) of a given code format; methods: judgement, fitting (to past practice), optimization (min Σ w(β − β_target)², s.t. β ≥ β_target); in practice a combination. Under-design penalized more than over-design.
11. Format: factored resistance ≥ effect of factored loads (not factored load effects) — differs for nonlinear analysis.
12. Wide range of design situations (e.g., live-to-dead ratio 0.5–2, D/L 0.5–3; locations; load levels) — "very important".
13. Desirable attributes: simplicity (few factors), reliability consistency (small scatter of β around target), optimality, adaptability (new knowledge, new statistics — "Bayesian thinking").
14. "Conservative design does not really mean good design" (β = 9.6 is uneconomical; scatter is bad).
15. Code calibration vs code evaluation vs single-design reliability analysis (professor does code evaluation; calibration requires optimization).
16. PBEE (PEER): P[IM] → P[EDP|IM] → P[DM|EDP] → P[DV|DM] — total probability chain; fundamentals from the first weeks suffice; FEMA P-58.

---

## 6. IMPORTANT FORMULAS (to USE)

**Crude Monte Carlo**
1. P_failure = ∫_{g(x)≤0} f_X(x) dx = ∫ I(x) f_X(x) dx = E[I(X)]; I(x) = 1 if g(x) ≤ 0, 0 otherwise.
2. \hat P_failure = (1/N) Σ I(x_i) = (1/N) Σ p_i = K/N.
3. E[\hat P_f] = P_f; Var[\hat P_f] = P_f(1 − P_f)/N ≈ P_f/N (small P_f).
4. δ[\hat P_f] = √((1 − P_f)/(N P_f)) ≈ 1/√(N P_f) ∝ 1/√N.
5. N = (1 − P_f)/(P_f δ²) ≈ 1/(P_f δ²); δ = 0.1 → N ≈ 100/P_f.
6. Sample-based: \hat μ_P(N) = \hat P_f; S²_P(N) = 1/(N−1) Σ (p_i − \hat μ_P)²; S²_{\hat P}(N) = S²_P/N; \hat δ = √S²_{\hat P}/\hat μ_P. (For 0/1 data: S²_P ≈ \hat P_f(1 − \hat P_f) for large N.)
7. 95% CI (large N): \hat P_f(1 ± 1.96 √((1 − \hat P_f)/(N \hat P_f))); general: \hat P_f ± t_{1−0.5α}(N − 1)√Var[\hat P_f], Var ≈ \hat P_f(1 − \hat P_f)/N.
8. Binomial: E[K] = N P_f, Var[K] = N P_f(1 − P_f).
9. Generic: Ψ_n = (1/n) Σ Ψ(X_i), E[Ψ_n] = E[Ψ(X)], Var[Ψ_n] = Var[Ψ(X)]/n.

**Variance reduction**
10. Var[X₁ ± X₂] = Var[X₁] + Var[X₂] ± 2Cov[X₁, X₂] (common for difference, antithetic for sum).
11. X_C = X − γ(C − E[C]); γ\* = Cov[X, C]/Var[C]; Var[X_C] = (1 − ρ²_XC)Var[X].
12. Stratified: \hat P_f = Σ_m p_m (1/N_m) Σ_n I(x_mn).
13. IS: \hat P_f = (1/N) Σ I(u_i) φ_U(u_i)/h(u_i), u_i ~ h; Var[\hat P_f] ≈ (1/N)(1/(N−1)) Σ (I φ/h − P_f)²; h^{opt} = Iφ/P_f; h around design point N(u\*, I).
14. Subset: P_f = P[F_L | F_{L−1}]…P[F₂ | F₁]P[F₁] ≈ (n_Ω(k)/n) p_s^k; stop when n_Ω(k) ≥ n p_s.

**Inference / Bayesian**
15. \bar x = (1/n)Σx_i; s² = 1/(n−1) Σ(x_i − \bar x)²; \hat ρ_XY = Σ(x_i − \bar x)(y_i − \bar y)/((n−1)s_X s_Y).
16. MoM: Normal \hat μ = \bar x, \hat σ² = s²; Uniform: (\hat a + \hat b)/2 = \bar x, (\hat b − \hat a)²/12 = s².
17. MLE: max L(θ) = Π f_X(x_i; θ) ⇔ max Σ log f_X(x_i; θ).
18. Bayes (discrete): P[Θ = θ_k | E] = P[E | θ_k]P[θ_k]/Σ_k P[E | θ_k]P[θ_k]; likelihood for i.i.d. data = Π P[x_i | θ_k]; recursive: posterior after x₁ becomes prior for x₂.
19. Bayes (continuous): f''_Θ(θ) = c L(θ) f_Θ(θ), c = 1/∫ L(θ) f_Θ(θ) dθ; posterior mean μ''_Θ = ∫ θ f''_Θ dθ.
20. Predictive: \tilde f_X(x) = ∫ f_X(x | θ) f''_Θ(θ) dθ (discrete: Σ P[E | θ_k] P''[θ_k] — pipeline example).
21. Normal–Normal (σ known): μ'' = (\bar x σ'²_μ + μ'_μ σ²/n)/(σ'²_μ + σ²/n); σ''²_μ = (σ'²_μ σ²/n)/(σ'²_μ + σ²/n) = 1/(1/σ'²_μ + n/σ²); predictive \tilde μ = μ'', \tilde σ² = σ² + σ''²_μ. Non-informative prior → μ'' = \bar x.
22. Normal-Inverse-Gamma posterior (know they exist, use if given): μ'' = (\bar x n + μ' n')/(n + n'); n'' = n + n'; k'' = k' + n/2; ν'' = ν' + ½[Σ(x_i − \bar x)² + (n n'/(n + n'))(\bar x − μ')²]; predictive t with DOF 2k'', σ''²_X = ν''(n'' + 1)/((k'' − 1)n''). (Lower priority — not discussed orally.)
23. Poisson: P[X = k] = e^{−vl}(vl)^k/k!.
24. Q-Q plotting position p_i ≈ (i − 0.5)/n; q_(i) = F⁻¹(p_i).

**Codes / risk**
25. Risk = Σ P_i C_i.
26. P_f ≤ P_f^{target}; β = −Φ⁻¹(P_f); P_f = Φ(−β).
27. Calibration: min_{φ, γ} Σ_k w_k(β_k(φ, γ) − β₀)², s.t. β_k ≥ β_target; design equation φR_n ≥ Σ γ_i S_i.
28. Reference period (independent years approximation): P_f,T ≈ 1 − (1 − P_f,1)^T ≈ T·P_f,1 → β_T < β_1.
29. Number of analyses for code evaluation: k × m (× n).
30. MC cost: T = N × t_run (e.g., 10⁵ × 30 s ≈ 35 days).

**Derivations NOT important to memorize** (professor skipped or said "don't need"): proof of E[I(X)] via conditional expectation; Var of Bernoulli/Binomial derivation; CI derivation with t-distribution; CES/DS integrals (χ² forms); Harbitz h(u); KL divergence/Fisher information; CE-SIS and NAIS update formulas; Metropolis–Hastings acceptance ratio details; subset threshold algebra; continuous Bayes derivation from discrete (dθ argument); NIG posterior/predictive formulas; posterior covariance matrix; KS/AD statistics; PINN residual details; LQI derivation; China design equations.

---

## 7. EXAM-STYLE QUESTION IDEAS (with answers)

1. **(Announced concept)** For a structural member, the target reliability for the ULS is given as β = 4.7 for a 1-year reference period. For a 50-year reference period with the *same* reliability level, is the target β higher or lower? Why? Which is higher, the ULS or the irreversible SLS target?
   *Answer:* Lower (ISO: 3.8). Over 50 years there are more opportunities to fail; P_f,50 ≈ 1 − (1 − P_f,1)⁵⁰ ≈ 50 P_f,1 = 50 × 1.3×10⁻⁶ ≈ 6.5×10⁻⁵ → β ≈ 3.8. ULS > SLS (2.9 annual / 1.5 for 50 yr) because failure consequences of ULS are much larger (risk-based reasoning); using ULS targets for SLS is wrong.

2. True/False: "P_f obtained from one CMC run with N = 10⁶ is a deterministic number; running again with a different seed should give exactly the same value."
   *Answer:* False. \hat P_f is a statistic (random variable): K/N with K ~ Binomial(N, P_f). Only P_f is deterministic. Different seeds give different values; spread δ ≈ 1/√(N P_f).

3. A student reports \hat P_f = 2×10⁻⁴ using N = 10⁴ samples. Compute the c.o.v. and the 95% CI. Would the professor accept it?
   *Answer:* K = 2 failures; δ ≈ √((1 − 2×10⁻⁴)/(10⁴ × 2×10⁻⁴)) ≈ 0.707; CI ≈ 2×10⁻⁴(1 ± 1.96×0.707) → lower bound negative (≈ −0.8×10⁻⁴, truncate at 0) to 4.8×10⁻⁴. Not acceptable: rule of thumb N ≈ 100/P_f = 5×10⁵ for δ = 0.1 ("please go back").

4. How many CMC samples are needed to estimate P_f ≈ 10⁻³ with δ = 5%? With δ = 1%? Which factor drives cost in practice?
   *Answer:* N ≈ (1 − P_f)/(P_f δ²) ≈ 0.999/(10⁻³ × 0.0025) ≈ 4×10⁵; δ = 1% → ≈10⁷. Cost is driven by limit-state function evaluations (e.g., FE runs), not by random-number generation.

5. Why can an absolute error of 10⁻⁵ be unacceptable in a reliability study?
   *Answer:* If P_f ≈ 3×10⁻⁵ (β = 4), an absolute error of 10⁻⁵ is a ~33% relative error; reliability results must be judged by relative error / c.o.v., which grows as P_f decreases (δ ≈ 1/√(N P_f)).

6. Increasing N from 10⁴ to 10⁶ reduces the c.o.v. of \hat P_f by what factor? Is the estimate guaranteed to be closer to the truth?
   *Answer:* √100 = 10. Not guaranteed for a single run — convergence is in the statistical sense; estimates fluctuate (non-monotonic), but the variance decreases.

7. Do you need to transform the random variables to standard normal space to run crude MCS? To run FORM? To run IS around the design point?
   *Answer:* CMC: no (sample directly from f_X — "don't bother"). FORM: yes (iso-probability transformation; FOSM only linear standardization). IS around u\*: typically in U-space because u\* comes from FORM (h(u) = N(u\*, I)).

8. In importance sampling, why must the estimator use weights φ_U(u)/h(u)? What happens if h(u) = 0 in part of the failure domain? What is h^{opt} and why is it impractical?
   *Answer:* Samples come from h, not φ; weights correct the bias (otherwise sampling only in the failure domain gives \hat P_f ≈ 1). If h = 0 where g ≤ 0, that part is never counted → underestimation (use a mixture wφ + (1 − w)h "background MC"). h^{opt} = Iφ/P_f gives zero variance but requires the unknown P_f.

9. Explain subset simulation for P_f = 10⁻⁵ with p_s = 0.1. How many conditional levels, and why is it cheaper than CMC?
   *Answer:* P_f = product of conditional probabilities of nested, progressively rarer events; each level ≈ 0.1 → about 5 levels (0.1⁵). Each conditional probability of 0.1 needs only ~10²–10³ samples (generated by MCMC from f_X(x | Ω_k)), versus N ≈ 100/P_f = 10⁷ for CMC at δ = 0.1.

10. When estimating E[X₁ − X₂] by sampling, should you use common or antithetic random numbers? Prove the variance reduction. When estimating E[X₁ + X₂]?
    *Answer:* Common (U₂ = U₁) → Cov > 0 → Var[X₁ − X₂] = Var₁ + Var₂ − 2Cov < Var₁ + Var₂; the mean is unaffected (E[Y] = E[X₁] − E[X₂] does not require independence). For the sum use antithetic (U₂ = 1 − U₁, Cov < 0).

11. A control variable C has ρ_XC = 0.9 with the target estimator X. What is the minimum achievable Var[X_C]/Var[X]? What two conditions must C satisfy? Give a structural example.
    *Answer:* 1 − 0.81 = 0.19. C correlated with X and E[C] known (or cheaply computable). Example: design-code (cheap) model P_f as control for an FE-model P_f (bi-fidelity).

12. Coin with θ = P[H] ∈ {0.7, 0.5, 0.3}, equal priors, observations H, H, T, H. Compute the posterior. Does the order matter? What if the prior on 0.5 were 1?
    *Answer:* 0.558, 0.339, 0.103; order does not matter (batch = recursive). With prior 1 on 0.5 the posterior stays 1 — zero prior is irreversible.

13. Pipeline defect rate v ∈ {0, 1, 2}/km with prior {0.3, 0.4, 0.3}; 1 defect found in 100 m. Posterior of v? Probability of no defect in the next 100 m?
    *Answer:* {0, 0.424, 0.576}; P = 0.424e^{−0.1} + 0.576e^{−0.2} = 0.855 (vs 0.908 with the prior alone).

14. Masonry test x = 20 MPa, σ = 4 MPa known, prior μ ~ N(18, 5²). Posterior mean and st. dev.? With 3 tests (20, 22, 25)? Predictive st. dev. of a new prism (1 test case)?
    *Answer:* μ'' = 19.22 MPa, σ'' = 3.12 MPa; with 3 tests μ'' = 21.57 MPa, σ'' = 2.10 MPa; predictive \tilde σ = √(16 + 9.76) = 5.08 MPa (> 4: parameter uncertainty adds variance).

15. An existing bridge assessed with design (nominal) distributions of f'c and f_y gives β = 2.8 < 3.0 target. The professor argues this may not justify replacement. Why, and what should be done?
    *Answer:* For an existing structure the as-built strengths are fixed (unknown but deterministic); the design (prior) distributions reflect uncertainty at the design stage. Test cores/coupons and update the distributions (Bayesian); reassess β with posterior/predictive models — the uncertainty is reduced and β may exceed the target.

16. A calibrated code yields β = 3.5, 4.0, 7.9, 9.6 for four design situations (target 3.5). Is the code good? Which attribute is violated? How would calibration penalize this?
    *Answer:* No: targets met but reliability is inconsistent and uneconomical for 7.9/9.6 ("conservative design does not mean good design"). Violates reliability consistency (and optimality). Minimize Σ w_k(β_k − β_target)² over φ, γ (under-design penalized more) across the full scope of design situations.

17. Why should the code format be "factored resistance ≥ effect of factored loads" rather than "≥ factored load effects"?
    *Answer:* For linear analysis they coincide; for nonlinear response S(γQ) ≠ γS(Q) — factors should be applied to loads before computing the effect.

18. Why does the professor distrust an ML surrogate with R² = 0.999 for reliability analysis? When is it acceptable? How do PINNs differ?
    *Answer:* Training needs many expensive runs anyway; surrogate model error is not quantified and small errors near the limit state dominate small P_f (low-probability tails); acceptable for higher-probability quantities (e.g., fragility) if accuracy is checked. PINNs are trained on governing equations + BCs (no data), are fast to evaluate (MCS with 10⁹ samples) and provide gradients (automatic differentiation) for FORM.

19. Q-Q plot: how is it built and what indicates a good fit? What do a KS p-value of 0.000 and an AIC difference tell you?
    *Answer:* Sort data x_(i), assign p_i ≈ (i − 0.5)/n, compute theoretical q_(i) = F⁻¹(p_i), plot (q_(i), x_(i)); straight unity line = good fit. KS p ≈ 0 → reject the distribution; smaller AIC/BIC → preferred model.

20. Risk-informed vs reliability-based vs semi-probabilistic decision making — when is each appropriate (ISO 2394)?
    *Answer:* Risk-informed: general case — decisions based on implied risks (Σ P_i C_i), expected-benefit maximization with life-safety (LQI/MLSC) constraints. Reliability-based: when consequences are well understood and within normal ranges → P_f ≤ P_f^target. Semi-probabilistic (partial factors): when additionally failure modes and uncertainty representation can be categorized and standardized (typical design codes).

---

### Appendix — slide errata worth flagging in the app
| Deck/page | Printed | Correct |
|---|---|---|
| 06 p.44 | K ~ N(P_failure, N P_failure(1 − P_failure)) | mean N·P_failure |
| 06 p.52, 67 | y-axis "Estimated E[X³]" | E[X⁴] (true value 3) |
| 06 p.60 | antithetic U₂ = 1 − U₁ "(estimating the E[X₁ − X₂])" | antithetic is for sums; common variables for differences (as said in class) |
| 06 p.61 | X_C = E[C] + X − C | only for γ = 1 |
| 07 p.25 | P[Θ = θ₁ | E₁, E₂] = 0.5094 | 49/83 = 0.5904 (table p.28 correct) |
| 07 p.29 | third numerator × 1/3 | × 0 (caught in class, S13 57:40) |
| 07 p.31 | "supports f_y1 = 350 MPa" | f_y2 = 350 MPa |
| 07 p.35 | prior labels μ_R1 = 0.1, μ_R2 = 0.3 | 0.2, 0.4 (posterior numbers consistent with 0.2/0.4/0.6) |
| 07 p.38 | "ML" Bayesian estimator = argmax posterior; E[θ | x₁] | that is the MAP (posterior mode); conditioning on all x₁..x_n |
| 07 p.46 | third numerator 0.00555 | 0.02707 (result 0.1261 correct) |
