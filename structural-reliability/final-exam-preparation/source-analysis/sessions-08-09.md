# CIV E 779 Structural Reliability (Prof. Yong Li, Fall 2026): analysis of Sessions 08 and 09

Sources read in full:
- `transcripts/S08_20261020_Structural_Reliability_and_Design_Formats.txt` (whole file, 0:43 to 2:38:47)
- `transcripts/S09_20261103_Reliability_Index_and_Design_Points.txt` (whole file, 0:00 to 2:34:10)
- `slides/04_Structural_Reliability_Basics.pdf`, pages 28 to 73 (the deck ends at p. 73)
- `slides/05a_Component_Reliability_Part1.pdf`, pages 1 to 65 (the whole deck)
- `slides/05b_Component_Reliability_Part2.pdf`: checked only by title. It covers FORM and SORM. Neither S08 nor S09 uses it; S09 ends by announcing it ("next lecture we are going to focus on FORM and SORM").
- `estudio/S08`, `estudio/S09`: used only as a cross-check. They do not capture the midterm discussion in S09.

Timestamps are the `(hh:mm:ss)` header of the transcript block where the quote appears. Otter blocks are long, so a quote can come several minutes after its header. Quotes are verbatim apart from obvious Otter mis-hearings, which are fixed in [brackets]. Common ones: "cone layer/corner/Connell/Kona" = Cornell; "house plane/Hausburn/half-spring/house flame/Haas" = Hasofer-Lind; "meeting exam/middle exam" = midterm exam; "limit speed/limitless/lipstick function" = limit-state function; "PF/proper field/probability theory" = P_f / probability of failure; "relative/rabbit/revenue next" = reliability index; "theta n/theta zero" = θ_n / β₀; "Az Lane/Professor Min/Lin" = Lind; "Tim Larson" = Ditlevsen; "Blackwaz Fisher" = Rackwitz-Fiessler; "Chilovski/Choloski" = Cholesky.

---

# SESSION 08 (2026-10-20): "Structural Reliability and Design Formats"

Context: this was the **last lecture before the midterm**, which was held the following week (Oct 27, exam only, no lecture).

## S08.1 Topics actually covered, in order

| # | Topic | Slides | Transcript |
|---|---|---|---|
| 0 | Admin: homework 2 extension, Homework 3 handed out to help prepare for the midterm (not due before it), HW1/HW2 marked on effort, solutions to be sent, HW1 mini-projects (apps) to be shared | none | 01:07 |
| 1 | Recap: P_f ↔ β relationship, β-P_f table, β = 3.5-4.0 typical for components; Cornell index β = μ_Z/σ_Z "convenient but has hidden problems" | 04 p.28-29 | 01:07 |
| 2 | **Safety-factor (logarithmic) formulation** Z = ln(R/S) = ln R − ln S; failure {R ≤ S} ⇔ {Z ≤ 0}; standardized U = (Z − μ_Z)/σ_Z; P_f = F_U(−β), with F_U unknown in general (U is NOT Gaussian even if R, S are) | 04 p.30-32 | 01:07 (2nd paragraph) |
| 3 | **Closed-form solution for jointly lognormal R, S**: Z ~ N; β exact in terms of λ, ζ, ρ_lnR lnS, or in terms of μ, δ, ρ_RS | 04 p.33-34 | 01:07 |
| 4 | **First-order approximation** of μ_Z, σ_Z, giving the "approximate" β ≈ ln(μ_R/μ_S)/√(δ_R²+δ_S²−2ρδ_Rδ_S); warning about papers that use it blindly | 04 p.35-36 | 01:07 to 23:36 |
| 5 | Exact vs approximate β as a function of the central safety factor r = μ_R/μ_S for δ = 0.3 and 0.6 (2D and 3D with ρ_RS) | 04 p.37-39 | 23:36 |
| 6 | **Tail effects on Cornell index**: Normal-Normal vs Lognormal-Lognormal with the same moments give very different β and P_f | 04 p.40-42 | 23:36 to 29:53 |
| 7 | **Example: steel cantilever deflection** (Q, L, E, I lognormal); exact β = 3.35 vs approximate β = 3.24; the discussion on how to "tell the story" (β vs P_f difference) | 04 p.43-46 | 29:53 to 37:42 |
| 8 | **From R-S reliability to reliability-based design codes (normal R, S)**: design formats (central, nominal, split on means, split on nominal values); safety check figure; design objective P_f ≤ P_f^target or β ≥ β₀ | 04 p.47-50 | 37:42 |
| 9 | **Central safety factor θ**: derivation, upper bound β₀ ≤ 1/δ_R, θ depends only on the COVs; inverse formula β(θ); quick example θ = 2; **code calibration (inverse problem) vs reliability evaluation (forward problem)** | 04 p.51-53 | 37:42, 59:18, 1:02:28 |
| 10 | **Steel bar example** (k = 1.809, A = 2584 mm², d = 57.4 mm, Monte Carlo verification with 9,000,000 samples for μ_S = 200, 500, 800, 1200 kN) | 04 p.54-62 | 1:02:28 to 1:14:56 |
| 11 | Break (12:17 to 12:57) | none | 1:14:56 |
| 12 | **Nominal safety factor θ_n** (θ_n < θ) | 04 p.63 | 1:14:56 to 1:23:29 |
| 13 | **Split format** φ̄_R μ_R ≥ γ̄_S μ_S with **Lind's (1969) α = 0.75 approximation**; α(t) plot | 04 p.64-65 | 1:23:29 to 1:27:00 |
| 14 | Nominal split format φ_R R_n ≥ γ_S S_n | 04 p.66 | 1:27:00 (brief) |
| 15 | **Split load factor format** S = S_D + S_L (dead/live) and student Q&A: "why split?" | 04 p.67 | 1:27:00 to 1:43:21 |
| 16 | **Lognormal R and S**: θ = exp(β₀√(δ_R²+δ_S²)); nominal (with ln(1−kδ) ≈ −kδ), split, nominal split (covered quickly: "the math here is not that important") | 04 p.68-73 | 1:43:21 to 1:54:55 |
| 17 | **General component reliability problem**: X, g(X), limit-state surface, Ω_failure, P_f = ∫_{g≤0} f(x)dx; complex LSF examples (von Mises, P-M interaction, interstory drift via FE, buckling, slope, pipeline) | 05a p.2-3 | 1:54:55 |
| 18 | **Reliability methods**: direct integration, stochastic simulation (crude Monte Carlo), approximate analytical (FOSM with incomplete information; FORM & SORM with complete information) | 05a p.4 | 1:54:55 |
| 19 | Motivation for approximate methods; second-moment reliability index; alternative geometric interpretation in standardized U | 05a p.5-8 | 1:54:55 to 2:09:59 |
| 20 | Cornell index (Rzhanitzyn 1949; Cornell 1969; Ang & Cornell 1974) | 05a p.9, 11 | 2:09:59 |
| 21 | **FOSM**: linear LSF (exact moments), nonlinear LSF via Taylor at arbitrary x₀; tangent hyperplane picture; problems (formulation dependence, arbitrary linearization point) | 05a p.10-16 | 2:09:59 to 2:23:32 |
| 22 | **MVFOSM** defined (x₀ = μ_X), stopped here; "I want you to remember this name" | 05a p.17 (p.18-20 picked up in S09) | 2:23:32 |
| 23 | Midterm logistics and format | none | 2:35:13 to 2:38:47 |

Personal digressions, not exam material: the anecdote about the "potato chip" rock (fear of risk after studying reliability), the comment on statisticians as "liars", the grocery-store supply-demand analogy, and the transportation-safety paper with a former student.

## S08.2 Nomenclature (professor's notation, exactly as on slides)

| Concept | Professor's symbol / name | Notes |
|---|---|---|
| Resistance (capacity) | R | |
| Load effect (demand) | S | In the slides "S = P" (axial load) for the steel bar |
| Safety margin formulation | Z = R − S | Also g = R − S |
| Safety factor (logarithmic) formulation | Z = ln(R/S) = ln R − ln S | He calls it "safety factor formulation"; failure {R ≤ S} ⇔ {Z ≤ 0} |
| Probability of failure | P_failure (slides), P_f, p_failure | P_failure = P[Z ≤ 0] = ∫_{-∞}^0 f(z)dz = F_Z(0) |
| Standard variate | U = (Z − μ_Z)/σ_Z, with μ_U = 0, σ_U = 1 | "standardized", NOT standard normal; F_U is unknown in general |
| Standard normal CDF | Φ(·), Φ⁻¹(·) | P_f = Φ(−β) ⇒ β = −Φ⁻¹(P_f) |
| Reliability index | β (dimensionless) | "Regardless of the distribution type of the safety margin, P_f is assigned to a reference problem with normally distributed safety margin" (04 p.29) |
| Cornell reliability index | β_Cornell = μ_Z/σ_Z | "mean safety margin in number of standard deviations away from the limit state" |
| Nominal probability of failure | P_failure ≃ Φ(−β) | For non-Gaussian cases ("associate a nominal P_f with β", 04 p.28) |
| Lognormal parameters | λ = μ_lnX, ζ = σ_lnX | λ_R, λ_S, ζ_R, ζ_S, ρ_lnR lnS |
| COV | δ_X = σ_X/μ_X | In the steel bar slides he switches to V_S, V_R |
| Correlation | ρ_RS | |
| Central safety factor | θ (design format μ_R ≥ θμ_S) | Also **k** = μ_R/μ_S in the steel bar example and **r** = μ_R/μ_S on the plot axes |
| Nominal values | R_n = μ_R(1 − k_Rδ_R), S_n = μ_S(1 + k_Sδ_S) | R_n is a low percentile, S_n a high percentile ("k = 1.6 for 5%/95%") |
| Nominal safety factor | θ_n (R_n ≥ θ_n S_n) | |
| Split factors on means | φ̄_R (resistance factor), γ̄_S (load factor), with overbar | φ̄_R μ_R ≥ γ̄_S μ_S |
| Split factors on nominal values | φ_R, γ_S (no overbar) | φ_R R_n ≥ γ_S S_n; slide p.49 writes φR_n ≥ γS_n |
| Split load factors | γ̄_SD, γ̄_SL (dead, live) | S = S_D + S_L |
| Lind's constant | **α = 0.75** (Lind 1969), α(t) = √(1+t²)/(1+t), t = σ_R/σ_S | **Notation clash**: this α is NOT the α̂ direction vector of the Hasofer-Lind index |
| Approximate implied central factor | θ_approx, θ_n,approx | "side" result on slides 64, 66, 72, 73 |
| Target reliability | β₀ = β^target; p_failure^target | |
| "Partial safety factor" | φ, γ | "safety factor is a special case, while partial safety factor is a general case" (04 p.49) |
| Code calibration / code development | Inverse problem: given β₀, find θ (or φ, γ) | Term used in the lecture (1:02:28) |
| Reliability evaluation | Forward problem: given θ (code), find the β implied | Term used in the lecture (1:02:28) |
| Basic random variables | **X** (vector), x | |
| Limit-state function | g(X), LSF; Z = g(X) | Also "performance function" |
| Limit-state surface | g(x) = 0 ("hypersurface" in n dimensions) | |
| Failure domain | Ω_failure = {x : g(x) ≤ 0}; safe domain g(x) > 0 | |
| Incomplete probability information | X ~ (μ_X, C_X) | Only mean vector and covariance matrix are known |
| Covariance matrix | C_X (also C_x) | |
| Linearized LSF | g_L(x) = g(x₀) + ∇_x g(x)\|_{x₀}(x − x₀) | Tangent hyperplane at the tangent point (x₀, g(x₀)) |
| Linear LSF | g(x) = a₀ + aᵀx | |
| Methods | FOSM (First-Order Second-Moment), MVFOSM (Mean-Value FOSM), FORM, SORM, crude Monte Carlo, direct integration | MVFOSM: "I want you to remember this name" |
| Ad-hoc probability of failure | P_failure = F_U(−β_MVFOSM) ≅ Φ(−β_MVFOSM) | "Unknown distribution" (05a p.18) |

Not yet introduced in S08/S09: Rosenblatt or Nataf transformations, LRFD by name, sensitivity/importance vectors (γ appears once, undefined, on 05a p.61), FORM/SORM details. The professor's design-code vocabulary is "central / nominal / split / split load factor format". He mentions NBCC and the material standards (steel, timber, masonry, concrete) and their resistance factors.

## S08.3 Evaluation signals (verbatim)

**Midterm and homework (start of class, 01:07):**
> "we are going to have our [midterm] exam next week right and so today is our last lecture before [midterm] exam and I will give you another homework number three if you don't mind and just to help you maybe prepare for the [midterm] exam, and you don't have to submit before the [midterm] exam."

> "first homework and second home[work], I will even though I said I will [mark] based on the practice, I will mark them based on like the effort, right? But still, I will provide you the kind of solution for you to check whether you like got your question correct. Okay. Again, as I said, from the questions you can get the correct answer from AI, but I just want to make sure you really got the correct answer."

> "I also learned quite a lot from like the open end[ed], like mini projects from home[work] number one. And some of you did very good job. I really like ... the web app you created ... I will try to compile a list"

**Signals marked as important in S08:**
- (01:07) on P_f = Φ(−β): "it's related to probability of failure using this formula. **This is very important.**"
- (01:07, closed-form lognormal formula in μ, δ, ρ): "It's very complex here, and **you don't have to remember them**."
- (1:43:21, lognormal central factor θ = e^{β₀√(δ_R²+δ_S²)}): "is this the theta yes that's the theta **very important** so then you found your theta". Later: "regarding the math here, **I think it's not that important**" (the nominal/split lognormal derivations with ln(1 − kδ) ≈ −kδ).
- (59:18) on the upper bound: "β₀ has to be less than or equal to one over δ_R ... if you want to achieve a target [reliability] index of 12 or more, it's impossible. No matter what kind of safety factor ... **that's what I remember**."
- (1:23:29) on the Lind α approximation: "I know it's a very big jump here, but **this is not from me** ... Professor [Lind] in 1969". He presented it as a borrowed trick, not something to derive.
- (2:23:32, MVFOSM): "We call it mean value, first order, second moment reliability index. **I want you to remember this name here.** Then you know what reliability index we are talking about ... MV[FOSM] ... **if for example in the exam I say oh yeah, can you calculate the mean value, first order, second moment [reliability index]? Then you should get the same value**". All students must obtain the same number because the expansion point is fixed at the mean.
- (1:54:55) on the purpose of the methods part: "for this problem, if we use this method ... we should have to be careful ... for this problem, we should not use this method. **We should have this kind of judgment.** Okay, that's basically the main purpose of this part."
- (1:54:55) on algorithms: "**in previous years, I even go through the algorithm like in detail. But after last year, I changed. I will not go through the detailed algorithm** because nowadays, as long as you know the method, you know when this is applicable ... you can just ask someone else to implement the algorithm for you ... I will share with you the ideas."
- (21:34 to 23:36) critical thinking about assumptions: "we need to be aware what's the assumption ... and then is the assumption [really] satisfied or not? That's something we need to check. **That's the [critical] opinion we need to have.**"
- (37:42) reporting errors: β 3.35 vs 3.24 looks close, but P_f 4×10⁻⁴ vs 6×10⁻⁴ is a "**50% difference**". "There are different ways to tell the story ... we need to know how big the difference is."
- (29:53, project hint): "go back to look at your problem ... if you work on a component ... there's a high chance you may have some formula ... like this [product/power form]. ... for most of the variables, they [are] positive ... ask yourself ... do they really follow a lognormal distribution or not?"
- (1:23:29) open invitation, possible homework or project: "I have not evaluated this one yet myself. If you are interested ... you try to evaluate how good these design factors are. If we use these factors, we do many many designs ... what will be our reliability index ...".

**Midterm format and coverage (end of class):**
- (2:35:13) "next week we have exams ... maybe we can just have exam instead of having one hour lecture ... which one do you prefer?" Students: "Only exam." Professor: "so next week we only have [midterm] exams as I said **the exam we will mainly focus on the fundamentals, the probability fundamentals we have covered before and plus something maybe [reliability] point** okay."
- (2:36:32) Student: "Up to which section?" Professor: "Oh, like here. Oh, like maybe like here. ... I usually ... I'm still thinking about it. I don't know yet. Okay, but I think **it will be very similar to what we have. Like we may have a small, maybe a big question with some small questions, like multiple choice, or like you have to fill the blanks there. But okay, like short answers, right? We don't ask you to show the derivation. Then we may have like two or three or four big questions, which will be like homework questions. You have to show the [derivation/procedure], right? ... and we may have some open-ended questions. We may not.**"
- (2:37:50) Student: "Will we have practice [exams]?" Professor: "**We don't have [practice] exams ... some of you have exams from previous years, and but I don't recommend, okay? Because ... this year I ... cover only this point, but maybe in previous years I cover them more, so it's different ... I don't want you to be misled ... But if you take a look at them, it may help.**"

## S08.4 Worked problems and examples

### E8-1 Reading the β-P_f table (04 p.28)
Φ(−β) for Gaussian: β = 1.0 gives 0.1587; 1.28 gives 0.10; 1.64 gives 0.05; 2.0 gives 0.0228; 2.32 gives 0.01; 2.5 gives 6.2×10⁻³; **3.0 gives 1.35×10⁻³**; 3.1 gives 9.67×10⁻⁴; **3.5 gives 2.33×10⁻⁴**; **4.0 gives 3.17×10⁻⁵**; 4.5 gives 3.40×10⁻⁶; 5.0 gives 2.87×10⁻⁷; 7.0 gives 1.28×10⁻¹². Approximation Φ(−β) ≅ 460e^{−4.3β} for 3 < β < 6 (plot). The professor says component codes target β ≈ 3.5-4.0 (P_f ≈ 10⁻⁴-10⁻⁵). "If [the code] gives a reliability index of 2.0, then ... [about] 1% [rough statement, 2.32 gives 1%] ... For some design codes [that] are very conservative ... 7.0".

### E8-2 Closed form for jointly lognormal R, S (04 p.33-34)
- Z = ln R − ln S ~ N(μ_Z, σ_Z²), μ_Z = λ_R − λ_S, σ_Z² = ζ_R² − 2ρ_lnRlnS ζ_Rζ_S + ζ_S²
- **β = (λ_R − λ_S)/√(ζ_R² − 2ρ_lnRlnS ζ_Rζ_S + ζ_S²)**, exact P_f = Φ(−β) ("Cornell Reliability Index (1969)")
- In moments: β = ln[(μ_R/μ_S)√((1+δ_S²)/(1+δ_R²))] / √(ln(1+δ_R²) + ln(1+δ_S²) − 2ln(1+ρ_RSδ_Rδ_S)) ("you don't have to remember")
- Trap: with Z = R − S and lognormal R, S, "we don't know the distribution type" of Z. Switching to the log formulation makes Z exactly normal. **The choice of LSF formulation matters for the exactness of Cornell.**

### E8-3 Approximate (first-order) lognormal β (04 p.35-36)
μ_Z ≈ ln μ_R − ln μ_S; σ_Z² ≈ δ_R² + δ_S² − 2ρ_RSδ_Rδ_S, so **β ≃ ln(μ_R/μ_S)/√(δ_R² + δ_S² − 2ρ_RSδ_Rδ_S)**. Equivalent to λ ≈ ln μ, ζ² ≈ δ². Good when δ is small (about 0.3) and ρ = 0. Poor when δ = 0.6 or under correlation (04 p.37-39). Slide-typo note: on p.35 the cross term is written "−2[∂g/∂S][∂g/∂R]ρσσ". The general formula has "+2 g_R g_S ρσσ", and the sign comes from ∂g/∂S = −1/μ_S. The final result is correct.

### E8-4 Tail effects (04 p.40-42)
Same δ_R = δ_S = 0.3, ρ = 0, Cornell β with Normal-Normal (Z = R − S) vs Lognormal-Lognormal (Z = ln R/S), both exact for their own model. At r = μ_R/μ_S = 5: β_NN = 4/√(0.09·25+0.09) = 2.62 vs β_LL = ln5/√(2ln1.09) = 3.88. Explanation (23:36-29:53): "the probability of failure really depends on the tail ... the lower end tail of the R, and the high end tail of the S ... Different types of probability distributions have different behaviors in the tail". **Same moments do not mean the same P_f.**

### E8-5 Steel cantilever beam deflection (04 p.43-46), full solution
Statement: "A steel cantilever beam subjected to uniformly distributed load Q is designed to have the deflection less or equal to 1/50." δ = (1/8)QL⁴/(EI). Q, L, E, I lognormal, statistically independent: μ_Q = 2 kN/m, δ_Q = 0.2; μ_L = 5.0 m, δ_L = 0.02; μ_E = 2.0×10⁷ kN/m², δ_E = 0.05; μ_I = 8.0×10⁻⁴ m⁴, δ_I = 0.01. "Assess the Cornell reliability index."
- LSF (safety-factor formulation): Z = ln(1/50) − ln δ = ln(1/50) − ln((1/8)QL⁴/(EI)), i.e. Z = −ln 50 + ln 8 − ln Q − 4 ln L + ln E + ln I
- μ_Z = −ln 6.25 − μ_lnQ − 4μ_lnL + μ_lnE + μ_lnI; σ_Z² = σ²_lnQ + **16**σ²_lnL + σ²_lnE + σ²_lnI
- Exact (λ = ln μ − ½ln(1+δ²), ζ² = ln(1+δ²)): λ_Q = 0.6735, ζ_Q² = 0.0392; λ_L = 1.6092, ζ_L² = 3.9992×10⁻⁴; λ_E = 16.81, ζ_E² = 0.0025; λ_I = −7.1309, ζ_I² = 9.9995×10⁻⁵. Result: **μ_Z = 0.7368 (recomputed 0.7360), σ_Z² = 0.0482, β = 3.3517, P_f = 4.0157×10⁻⁴**
- Approximate (λ ≈ ln μ, ζ² ≈ δ²): μ_Z = 0.7169, σ_Z² = 0.0490, **β = 3.2385, P_f = 6.009×10⁻⁴**
- Traps: (i) the factor 4 multiplies ln L, so its variance carries **16**. (ii) The statement slide (p.43) says μ_I = 8.0×10⁻⁵ m⁴, but the solution slides use **8.0×10⁻⁴**; with 10⁻⁵, μ_Z would be −1.57 (unsafe mean). **This is a slide typo; use 8×10⁻⁴.** (iii) The professor's point on reporting: Δβ ≈ 3% but ΔP_f ≈ 50%.

### E8-6 Evaluate β for a given central safety factor (04 p.53; reliability evaluation)
β = (θ − 1)/√(θ²δ_R² + δ_S²). In-class example (1:02:28): θ = 2, δ_R = δ_S = 0.1 gives β = 1/√(0.04 + 0.01) = 1/√0.05 = **4.47** (P_f ≈ 3.9×10⁻⁶). The professor's mental arithmetic in class ("10 over root 5 ... three point something") was garbled; the correct value is 4.47. Slide lesson: "A constant central safety factor used in design does not guarantee the same reliability level, which also depends on the COVs of R and S."

### E8-7 Steel bar, central safety factor format (04 p.54-62; code calibration plus design plus MC check)
- Problem: find a design rule (central safety factor) for β₀ = 3.0 (P_f = 1.35×10⁻³), V_S = 0.20 (load variability), V_R = 0.10 (resistance variability). Then design a steel bar for mean lifetime maximum axial load μ_S = 500 kN, μ_Fy = 350 MPa, deterministic area A. Then check other μ_S values.
- Model: S = P, R = A·F_y, S ~ N(μ_S, σ_S), R ~ N(μ_R, σ_R), independent, constant COVs, g = R − S, β = (μ_R − μ_S)/√(σ_R² + σ_S²), k = μ_R/μ_S.
- k = [1 + √(1 − (1 − β²V_R²)(1 − β²V_S²))]/(1 − β²V_R²) = **1.809**, so the design rule is **μ_R = 1.809 μ_S**
- μ_R = 904.5 kN, so A = μ_R/μ_Fy = 904.5×10³/350 = **2584 mm²**, d = √(4A/π) = **57.4 mm**
- MC verification (n = 9,000,000): μ_S = 200 gives A = 1034 mm², d = 36.3, P_f = 0.001359, β = 2.998; 500 gives 2584, 57.4, 0.001380, 2.993 (another run 0.001366, 2.996); 800 gives 4135, 72.6, 0.001352, 3.000; 1200 gives 6202, 88.9, 0.001352, 3.000.
- Concept: "everything scales with μ_S and cancels out", so β depends only on k, V_R, V_S. The same k works for any load level **as long as the COVs stay the same**. MC values ≠ 3.000 exactly only because of sampling error; "if I increase the [Monte Carlo] samples ... it will be 3.0 ... because [the reliability index] earlier is exact".
- Confusion in class: he said aloud "S follow the lognormal ... I have to add this one", then corrected himself to normal. **The slide model is Normal-Normal.** For β₀ = 4 he guessed "k maybe 2.3"; the actual value is **2.185**.
- Figures: histograms of S and R samples; histogram of g = R − S with g = 0 line (P_f = 0.001366); scatter of (S, R) with limit state R = S; joint PDF image. "Each point here is representing a specific design result."

### E8-8 Derivations shown (know the results, not necessarily the algebra)
- Central (normal): from (μ_R − μ_S)/√(σ_R²+σ_S²) ≥ β₀ we get θ = 1 + β₀√(θ²δ_R² + δ_S²), hence θ = [1 + β₀√(δ_R² + δ_S² − β₀²δ_S²δ_R²)]/(1 − β₀²δ_R²) = [1 + √(1 − (1 − β₀²δ_S²)(1 − β₀²δ_R²))]/(1 − β₀²δ_R²). "Sometimes some papers have this format, some papers have this format. So I give both."
- Meaningful only if 1 ≥ β₀²δ_R², i.e. **β₀ ≤ 1/δ_R**. Otherwise δ_{R−S} > δ_R, so β = 1/δ_{R−S} < 1/δ_R < β₀ cannot be attained. Example: δ_R = 0.1 gives β₀ ≤ 10.
- Nominal (normal): θ_n = [(1 − k_Rδ_R)/(1 + k_Sδ_S)]·θ, so **θ_n < θ**, "because the nominal one will already have some conservati[sm] in the nominal value definition".
- Split (normal, Lind): √(σ_R² + σ_S²) ≈ α(σ_R + σ_S), α = 0.75, gives **φ̄_R = 1 − β₀αδ_R, γ̄_S = 1 + β₀αδ_S**, θ_approx = (1 + β₀αδ_S)/(1 − β₀αδ_R). α(t) = √(1+t²)/(1+t) ∈ [√2/2, 1]; α ≅ 0.75 with 6% error for t ∈ [1/3, 3].
- Nominal split (normal): φ_R = (1 − β₀αδ_R)/(1 − k_Rδ_R), γ_S = (1 + β₀αδ_S)/(1 + k_Sδ_S).
- Split load factor (normal): S = S_D + S_L independent, σ_S = √(σ_SD² + σ_SL²) ≈ α(σ_SD + σ_SL) when σ_SD/σ_SL ∈ [1/3, 3], giving **φ̄_R = 1 − β₀αδ_R, γ̄_SD = 1 + β₀α²δ_SD, γ̄_SL = 1 + β₀α²δ_SL** (note α², since Lind is applied twice). Slide p.67 typos: "μ_SD + μ_SD" should read μ_SD + μ_SL, and "ασ_SD + ασ_SD" should read ασ_SD + ασ_SL.
- Lognormal central: ln(μ_R/μ_S)/√(δ_R² + δ_S²) ≥ β₀ gives **θ = e^{β₀√(δ_R²+δ_S²)}** (uses the approximate lognormal β; "it's even simpler").
- Lognormal nominal (with σ²_lnX ≅ δ_X², ln R_n = ln μ_R − k_Rδ_R): θ_n = (e^{−k_Rδ_R}/e^{k_Sδ_S})·e^{β₀√(δ_R²+δ_S²)}.
- Lognormal split: **φ̄_R = e^{−β₀αδ_R}, γ̄_S = e^{β₀αδ_S}**, θ_approx = e^{β₀αδ_S}/e^{−β₀αδ_R}. Slide p.72 has a typo: the line "μ_R ≥ μ_S e^{β₀(αδ_R + αδ_S)}" is right, but the boxed Lind relation is written with δ in place of σ.
- Lognormal nominal split: φ_R = e^{−β₀αδ_R}/e^{−k_Rδ_R}, γ_S = e^{β₀αδ_S}/e^{k_Sδ_S}. The "side" θ_n,approx on p.73 has a typo in the last factor (should be e^{−k_Rδ_R}/e^{−β₀αδ_R}). Slide p.66 also writes "R_S" where S_n is meant.

Numbers for β₀ = 3, δ_R = 0.1, δ_S = 0.2: θ_normal = 1.809; θ_lognormal = e^{3√0.05} = **1.956**; split-normal φ̄_R = 0.775, γ̄_S = 1.45, θ_approx = 1.871; split-lognormal φ̄_R = 0.799, γ̄_S = 1.568; θ_n (k = 1.645) = 1.137. The professor's point (1:48:05): "even though they have the same coefficient of variation ... for the same [target] index ... the central safety factor θ will be different. **It depends on the distribution type.**"

### E8-9 Student questions in S08
1. (21:30) "Why don't we use the first order approximation if we have [the exact one]?" Answer: ask the authors. Some researchers "just saw a formula ... use it without thinking too much"; or they don't know the distribution is lognormal and still want Cornell. "We need to be aware what's the assumption".
2. (23:30) "[If] unsure about the distribution of R and S, it could be a better idea to use [the approximation]?" Answer: "If ... R and S is not lognormal, this [Cornell] reliability is going to be problematic ... that's why we have some advanced definition".
3. (1:38:56) "Why do we have to split them [load factors]?" Answer (1:43:21 block): (1) **code development flexibility**: one load standard (NBCC) is shared, and each material committee (steel "0.9", masonry "0.65", etc.) calibrates its own resistance factor φ. (2) Multiple loads and load combinations: one factor cannot give uniform reliability ("you don't want ... 3.5 for one design ... seven for the other"). Student: "The more flexibility, the more approximations." Professor: "Of course ... nothing's free."
4. (1:54:49) "We also use normal or lognormal to get the approximation?" Answer: it depends on data for R and S. If load Q is normal and the analysis is linear, M = qL²/8 is normal. Check whether the resistance is normal. If not, "right now, don't know the solution" (FORM later).

## S08.5 Conceptual key points and misconceptions
1. **Cornell β = μ_Z/σ_Z is exact only in two R-S cases**: R, S jointly normal with Z = R − S; R, S jointly lognormal with Z = ln(R/S). More generally: Gaussian variables plus a linear LSF. Otherwise Φ(−β) is only a "nominal" or "ad-hoc" P_f, with **no information about its accuracy** (05a p.9: "Not accurate (without information about its accuracy)"). In S08 he put it this way: "approximation is good, but if we don't know the accuracy, it's bad."
2. **The same limit state can be written with many LSFs** (R − S, ln R/S, R/S − 1, ...). The choice affects (a) whether Z has a known distribution and (b) the value of second-moment indices.
3. Even with R, S Gaussian, U = (ln(R/S) − μ_Z)/σ_Z is **not** Gaussian, so P_f = F_U(−β) ≠ Φ(−β) (04 p.32).
4. **Tail effects**: P_f is governed by the lower tail of R and the upper tail of S. The same μ, σ with a different distribution type gives very different P_f.
5. First-order lognormal approximation: error grows with COV and correlation.
6. **The central safety factor depends only on the COVs** (and β₀), not on the means: "you have μ_R = 10, σ_R = 2 ... another with μ_R = 20, σ_R = 4. They are within the same central safety factor ... to achieve the same reliability." A constant θ across materials with different COVs does **not** give the same β.
7. **Natural upper bound β₀ ≤ 1/δ_R**: resistance uncertainty alone caps the attainable reliability whatever θ is.
8. **Code calibration (inverse: β₀ → θ, φ, γ) vs reliability evaluation (forward: code factors → β)**. "Sometimes like even in literature, some people confuse these two."
9. Nominal values: R_n is a **low** percentile (e.g. specified minimum yield strength, specified f'_c), S_n a **high** percentile. Hence θ_n < θ.
10. Split or partial factors exist for (i) code-development modularity and (ii) more uniform reliability across designs and load combinations. They rely on the Lind approximation (α = 0.75, 6% error for t ∈ [1/3, 3]), so they are approximate.
11. **"Is 5% error acceptable?"** depends on the objective: "sometimes like 5% error can be a very problematic. Sometimes like 10% error is not ... important".
12. Monte Carlo is the brute-force reference ("we repeat the design maybe 10 million times. Then we just count how many fail"), but it is expensive for small P_f, especially with FE models ("you spend your whole life").
13. FOSM uses **incomplete information** X ~ (μ_X, C_X). FORM/SORM use **complete information** (the full distribution). All approximate methods are "relatively simple, have apparent physical interpretations, computationally efficient, generally no exact solutions for P_f" (05a p.4).
14. **FOSM β depends on (a) the formulation of g and (b) the arbitrary linearization point x₀**: "if you choose x₀ at a certain point, and then another guy chooses another point ... we get different [reliability index]". MVFOSM fixes x₀ = μ_X so the answer is unique for a given g, but not across formulations of g.
15. Geometric meaning of the second-moment index: the distance, in units of σ_Z, from the mean of Z to the limit state Z = 0. Equivalently, in standardized U, the distance from the mean of U (the origin) to U = −μ_Z/σ_Z. The professor previewed this: "later on ... we are going to define the [reliability] index from a standardized space."

## S08.6 Important formulas (to USE)

| Formula | Meaning / validity |
|---|---|
| P_f = Φ(−β), β = −Φ⁻¹(P_f) | Exact if Z normal; otherwise "nominal/ad-hoc" P_f. **"This is very important"** |
| β_Cornell = μ_Z/σ_Z | Need only the mean and std of Z |
| Normal R, S: β = (μ_R − μ_S)/√(σ_R² − 2ρ_RSσ_Rσ_S + σ_S²) (= 1/δ_{R−S}) | Exact for jointly normal R, S |
| Lognormal R, S: β = (λ_R − λ_S)/√(ζ_R² − 2ρ_lnRlnSζ_Rζ_S + ζ_S²) | Exact for jointly lognormal (Z = ln R/S) |
| λ = ln μ − ½ln(1+δ²), ζ² = ln(1+δ²) | Lognormal parameter conversion (the "four equations", tested on the midterm) |
| Approx.: β ≃ ln(μ_R/μ_S)/√(δ_R² + δ_S² − 2ρδ_Rδ_S) | λ ≈ ln μ, ζ² ≈ δ²; OK for small δ (about 0.3 or less) |
| Product/power form: g = ln(c) + Σ ±n_i ln X_i, so μ_Z = ln c + Σ ±n_iλ_i, σ_Z² = Σ n_i²ζ_i² | Independent lognormals (cantilever, pipeline) |
| θ = [1 + β₀√(δ_R² + δ_S² − β₀²δ_R²δ_S²)]/(1 − β₀²δ_R²) | Normal, independent; requires β₀ ≤ 1/δ_R |
| β = (θ − 1)/√(θ²δ_R² + δ_S²) | Reliability evaluation of a central-factor design (normal) |
| θ = e^{β₀√(δ_R²+δ_S²)} | Lognormal (approximate β); **"very important"** |
| R_n = μ_R(1 − k_Rδ_R), S_n = μ_S(1 + k_Sδ_S); θ_n = θ(1 − k_Rδ_R)/(1 + k_Sδ_S) | Normal |
| φ̄_R = 1 − β₀αδ_R, γ̄_S = 1 + β₀αδ_S (α = 0.75) | Split, normal (Lind approximation) |
| γ̄_SD = 1 + β₀α²δ_SD, γ̄_SL = 1 + β₀α²δ_SL | Split load, normal |
| φ̄_R = e^{−β₀αδ_R}, γ̄_S = e^{β₀αδ_S} | Split, lognormal |
| Linear LSF g = a₀ + aᵀx: μ_Z = a₀ + aᵀμ_x, σ_Z² = aᵀC_x a, β = (a₀ + aᵀμ_x)/√(aᵀC_x a) | Exact moments for any distribution. Slides p.12/p.65 omit the √ in the denominator (typo) |
| FOSM at x₀: β = [g(x₀) + ∇g\|_{x₀}(μ_x − x₀)]/√(∇g\|_{x₀} C_x ∇g\|_{x₀}ᵀ) | Depends on x₀ and on the formulation of g |
| MVFOSM: β_MVFOSM = g(μ_x)/√(∇g(μ_x) C_x ∇g(μ_x)ᵀ) | x₀ = μ_x |

Not to memorize: the closed-form lognormal β in μ, δ, ρ; the algebra of the nominal/split derivations, especially for the lognormal case; the proof of α(t) bounds.

---

# SESSION 09 (2026-11-03): "Reliability Index and Design Points"

Context: first lecture **after the midterm** (held about Oct 27). The first about 45 minutes are the **midterm review**, followed by a gambling/Kelly-criterion digression during the break, then MVFOSM (recap), Hasofer-Lind, design point, and the HL-RF idea.

## S09.1 Topics actually covered, in order

| # | Topic | Slides | Transcript |
|---|---|---|---|
| 1 | **Midterm review**: Part 1 short questions (Q1 to Q4), Q2 joint PDF, Q3 pipeline burst pressure, the last first-order-approximation question, grades, final exam remarks | none | 00:00 to 46:34 |
| 2 | Take-home vs in-class exam remarks; break; **Kelly criterion** digression (f* = (bp − q)/b; p = 0.6, q = 0.4: b = 1 gives 20%, b = 10 gives 56%) and blackjack card counting. **Not course content.** | none | 46:34 to 1:01:44 |
| 3 | Recap: Cornell index, first-order approximation, MVFOSM definition and ad-hoc P_f | 05a p.17-19 | 1:02:14 |
| 4 | MVFOSM advantages/disadvantages: **lack of invariance** and lack of comparativeness | 05a p.20 | 1:02:14 |
| 5 | Lack of invariance: Ditlevsen 1973, resolved by Hasofer & Lind 1974; R − S vs R² − S²; steel bar with two formulations (2.6 vs 3.5 per slides); the pipeline midterm LSF written four ways (g1 to g4 on the board) | 05a p.21-25 | 1:02:14 to 1:11:46 |
| 6 | Student Q&A: are there criteria or rules of thumb for choosing an LSF? | none | 1:11:46 to 1:12:20 |
| 7 | **Corrections for MVFOSM**: linearize at a point ON the failure surface (removes formulation dependence); choose the point closest to the mean (removes arbitrariness); tangent hyperplane at (x₀, 0) | 05a p.26-27 | 1:12:20 to 1:20:38 |
| 8 | **Hasofer-Lind (1974) index; design point** u* (x*) = point on the limit-state surface nearest to the origin in standardized (uncorrelated) U-space; constrained optimization u* = argmin_{ḡ(u)=0} ‖u‖ | 05a p.28-29 | 1:20:38 |
| 9 | Linearized LSF in X and U (a₀, a, b₀, b), independent of LSF formulation | 05a p.30 | 1:20:38 |
| 10 | **Standardization U = L_X⁻¹D_X⁻¹(X − μ_X)**, E[U] = 0, C_U = I, Cholesky R_X = L_X L_Xᵀ (proof skipped: "you can trust me") | 05a p.31-32 | 1:20:38 to 1:36:25 |
| 11 | Student Q: why is it independent of the LSF? Graphical explanation (only information ON the surface is used) | 05a p.30, 27 | 1:36:36 |
| 12 | β_HL = b₀/‖b‖, u* = β_HL α̂, α̂ = −b/‖b‖; geometry review: distance from origin to a line, a₀/√(a₁² + a₂²) | 05a p.33-34 | 1:39:23 to 1:47:33 |
| 13 | **β_HL = μ_Z/σ_Z of the linearized LSF**, i.e. HL is a FOSM index linearized at the design point; consistency with Cornell; still only an ad-hoc P_f | 05a p.33-34, 38-39 | 1:47:33 to 1:57:24 |
| 14 | Student Q&A on accuracy, Monte Carlo as ground truth, use of Cornell in research | none | 1:53:49 to 1:57:24 |
| 15 | Graphical recap: nonlinear g in X, then U, then design point, then back to x* = D_X L u* + μ_X; linear g; geometric interpretation; x-space vector from the mean to x* is not perpendicular | 05a p.35-41 | 1:57:24 to 2:06:54 |
| 16 | Origin in the safe domain (b₀ > 0, β > 0) vs failure domain (rare, β < 0); α̂ = normalized negative gradient pointing to the failure domain | 05a p.42-43 (shown) | 1:57:24 |
| 17 | **R-S example: β_HL = β_Cornell for linear g with normal-type standardization** | 05a p.44 | 2:06:54 |
| 18 | Nonlinear HL (u-space formulas) | 05a p.45 | 2:06:54 |
| 19 | **Algorithms for the design point**: HL-RF (Hasofer-Lind 1974, Rackwitz-Fiessler 1978), iHL-RF, others named but not covered (gradient projection, Abdo-Rackwitz, Polak-He, SQP, penalty, Lagrange) | 05a p.46 | 2:06:54 |
| 20 | **HL-RF idea**: sequence of linearized problems, analogous to Newton-Raphson; one-step convergence for a linear LSF; graphical iterations; **convergence not guaranteed** | 05a p.47-54 | 2:06:54 to 2:24:18 |
| 21 | HL-RF examples (quadratic g; steel bar with iHL-RF): **explicitly skipped** ("I will not go through the example either") | 05a p.55-60 (not covered in class) | 2:24:18 |
| 22 | Closing summary (historical development diagram): Cornell → FOSM → MVFOSM → HL → FORM/SORM next lecture | 05a p.65 | 2:24:18 to 2:30:16 |
| 23 | Q&A: standardized U does not keep the distribution of X; higher-order-moment methods (05a p.64) "I don't really think it's advancement" | 05a p.64 (mentioned) | 2:30:25 to 2:34:10 |

Remarks slides 05a p.61 (transformation depends on the ordering of X) and p.62-63 (invariance, completeness, comparability, generalized index β_GSM) were not discussed explicitly. They are in the deck and consistent with what was said; treat them as readable material. The "lack of comparativeness" bullet (p.20) was read but not elaborated.

## S09.2 Nomenclature (S09 additions)

| Concept | Professor's symbol / name | Notes |
|---|---|---|
| MVFOSM index | β_MVFOSM = g(μ_x)/√(∇_x g(μ_x) C_x ∇_x g(μ_x)ᵀ) | "Mean value": expansion at the mean. "First order": Taylor. "Second moment": only up to second moments |
| Ad-hoc probability of failure | P_failure = F_U(−β) ≅ Φ(−β) | "not the true one, but give us some sense" |
| Standardized random variable space | U-space ("standardized (uncorrelated) random variable space") | **Not** necessarily standard normal (only if X is jointly normal) |
| Transformation | U = T(X) = L_X⁻¹D_X⁻¹(X − μ_X); inverse X = D_X L U + μ_X | μ_U = 0, C_U = I |
| Std matrix | D_X = diag(σ_x1, ..., σ_xn) | |
| Correlation matrix | R_X (also **R** on the example slides) | C_X = D_X R_X D_X |
| Cholesky factor | L_X (lower triangular), R_X = L_X L_Xᵀ | Ordering of X matters for L |
| Jacobian | J_{x,u} = D_X L | ∇_u ḡ(u) = ∇_x g(x) J_{x,u} |
| LSF in U-space | ḡ(u) (g-bar), ḡ(u) = g(x(u)) | Professor says "g bar" |
| Linearized LSF in U | ḡ_L(u) = b₀ + bᵀu, with b₀ = −∇_u ḡ(u)\|_{u*} u*, bᵀ = ∇_u ḡ(u)\|_{u*} | |
| Linearized LSF in X | g_L(x) = a₀ + aᵀx, with a₀ = −∇_x g(x)\|_{x₀} x₀, aᵀ = ∇_x g(x)\|_{x₀} | x₀ on the surface, so g(x₀) = 0 |
| Design point | **u*** (U-space), **x*** (X-space) | "the point on the failure surface that is closest to the origin in the standardized U-space". Also known as MPP or most likely failure point, "**(but not recommended)**" (05a p.29) |
| Distance function | β(u) = ‖u‖ = √(uᵀu) | |
| Hasofer-Lind index | **β_HL** = min β(u) = β(u*) = ‖u*‖ | "HL reliability index" |
| Unit direction vector | **α̂** = −∇_u ḡ/‖∇_u ḡ‖ = −b/‖b‖ | "normalized negative gradient vector, or unit normal directed to the failure domain"; called the "descent direction" |
| Normal vector | n = ∇ḡ/‖∇ḡ‖ (pointing to the safe side), α̂ = −n | 05a p.42 |
| Relations | u* = β_HL α̂; β_HL = α̂ᵀu* = α̂·u* | |
| Algorithms | HL-RF, iHL-RF | |
| Iteration quantities | u⁽ⁱ⁾, x⁽ⁱ⁾, ḡ(u⁽ⁱ⁾), α̂⁽ⁱ⁾, β⁽ⁱ⁾ = α̂⁽ⁱ⁾ᵀu⁽ⁱ⁾; ε₁, ε₂ tolerances | |
| Generalized second-moment index | β_GSM = Φ⁻¹(∫_{0<ḡ(u)} w_n(u)du) | Weight w_n rotationally symmetric, positive, normalized (e.g. standard normal); slide only |
| Higher-order moments | ψ₁(U) = U, ψ₂ = U² − 1, ψ₃ = U³ − 3U (Hermite); β₂ = β_HL, β₃, ... | Slide only |
| FORM/SORM | β_FORM/SORM = β_HL with U(X) ~ standard normal; P_f^FORM = Φ(−β_HL); P_f^SORM(β_HL) | Previewed on 05a p.65 |
| γ (on 05a p.61) | "x*, β_HL and γ will be invariant to the transformation" | γ not defined in S08/S09; probably the importance vector of a later lecture. Flag for the app |

## S09.3 Evaluation signals: midterm review (verbatim)

The professor walked through the midterm. Reconstructed structure (from his comments; exact wording of the questions is not in the transcript):

**Part 1, short questions ("30 points", 24:32):**

**Q1(a), inclusion-exclusion and conditional context** (00:00):
> "you need to know what's the testing point of view. We are testing this one inclusion exclusion rule. We are testing the probability of conditional [events] ... the skill we need to have ... we need to know how to do probabilistic modeling, and then we need to define events."

Problem: a bridge subjected to an earthquake can experience fracture damage (F) and shear damage (S). P(F ∪ S) = 0.55 ("either fracture or shear") and P(F ∪ S̄) = 0.8. Find P(F). Solution: (F ∪ S) ∩ (F ∪ S̄) = F and (F ∪ S) ∪ (F ∪ S̄) = Ω, so 1 = 0.55 + 0.8 − P(F), giving **P(F) = 0.35**. "Maybe you overthink ... you screw it up."
- Student issue 1, conditioning: "it said subjected to an earthquake, so I did F ∪ S given an earthquake ...". Professor: "**it's always [given] ... like any problem ... there's always the condition behind ... all the probability rules ... can be equally applied to a conditional one**". If you treat one statement as conditional and the other as unconditional, "there's no solution."
- Student issue 2, "either ... or" = exclusive? Professor: "**When we have A or B here, at least one of them happened**", i.e. union, not exclusive or ("that's how I see it in all the textbooks"). He conceded the English may be ambiguous but stood by the union meaning.

**Q1(b)/Q2, limit state function = X, X normal** (10:32):
> "we calculate the probability of failure ... we already know the limit [state] function is represented by X. What do we mean by failure? Oh, that's the first concept ... failure is like the limit [state] function less than or equal to zero ... X follows a normal distribution ... You need to be able to recognize it."

Answer: P_f = P(X ≤ 0) = Φ((0 − 16)/4) = **Φ(−4)**, so β = 4 (μ = 16, σ = 4). Common mistakes: forgetting the negative sign ("put it normal distribution of four"), or writing Φ((x − 16)/4).
> (12:51) "**I don't need to see the actual number. If you write like Φ(−4), I think it's correct.** ... So if you write Φ((x − 16)/4), I don't see you understand this one ... What you are writing here is like if I try to calculate the probability that X is less than equal to x."

**Exponential CDF question** (12:51):
> "probability of X greater than d is equal to 0.674 ... one minus CDF ... e^{−λx} ... you just solve this equation then you get x ... 50 meters ... The context there ... I only give you context to let you know ... what we learn here can be used to model something we see in the real life ... **what [are we] testing? Only CDF.** Here we are testing normal distribution and [exponential]. Only these two."

Note: long contextual text is decoration; identify the underlying distribution or CDF.

**Q3, extreme value distribution of a maximum** (12:51):
> "this one is a little bit challenging ... it's called extreme value distribution ... wind speed ... **last year I gave this question, nobody maybe got it. So this year I reduced the number from 50 to two.**"

Y = max(X₁, X₂), X₁, X₂ iid with CDF F_X, so F_Y(y) = P(X₁ ≤ y, X₂ ≤ y) = **[F_X(y)]²** (generally [F_X(y)]ⁿ). "You understand what's going on. You're not just memorizing."

**Q4, misconception: P_f as the overlap area of f_R and f_S** (12:51):
> "in many literature, in many presentations ... they will say the probability [of failure] is like this area [overlap of f_S and f_R] ... **I said no, like this is wrong understanding of probability failure** ... if R and S they follow the same distribution ... based on this one, it's basically equal to one, but actually it's not. What's the value here? **0.5**."
> "That's what I emphasized in the last slide." (So it was emphasized in class before the midterm.)

**Question 2 (big): joint PDF on a square** (24:58):
> "what we are testing is about the random vectors and the joint PDFs and the statistically independent definition."

(a) find the constant c with ∫∫ f = 1; (b) statistical independence: check f_XY = f_X f_Y, with marginals by "integrat[ing] the other one out ... By definition". Integration mistakes were tolerated: "**I kind of allow you to make mistakes in math. I still give some points ... As long as you understand ... If you're not good at integration, don't bother**."

(c) P(X + Y > 10): the intended approach is a **direct double integration of f_XY over the region x + y > 10**. Students instead derived the PDF of Z = X + Y via auxiliary variables or the Jacobian:
> "**None of you choose the simple way, and you all chose the complex way** ... In the end of the day, I want you guys to build a knowledge map ... it's just like [the] RS reliability problem ... we want to know the probability content falling in the failure domain ... in structural reliability, most of the time we are not doing this [deriving the distribution of Z] ... Most of the time, what we are going to do is we have to deal with the integration."

Student asked about the limits of integration (40:16): draw x + y = 10 on the square and integrate over the region.

**Question 3 (big): pipeline burst pressure** (24:58 block, 2nd paragraph):
> "I thought my intention in the very beginning was of trying to have a question **similar to the homework number three** ... pipeline ... P_R = 2 t f_y / D ... this does not really require your pipeline knowledge ... t, f_y, D ... are statistically independent lognormal random variable[s]."
- Sub-question 1 asked for the (exact) mean and standard deviation of P_R. Most students wrongly used the first-order approximation because the text said "P_R is a function of random variables": "I'm surprised not many people got this one correct ... because they were misled by my writing." Correct approach: ln P_R = ln 2 + ln t + ln f_y − ln D is a sum of independent normals, so P_R is lognormal with λ_PR = ln 2 + λ_t + λ_fy − λ_D, ζ²_PR = ζ_t² + ζ_fy² + ζ_D², and the mean and std follow from the lognormal relations. "**We are testing the relationship between the statistics of the lognormal variables and the statistics for their log transformation ... only like four equations.**"
- (37:20) "**I have another keyword here ... I bolded 'exact' ... when I formatted, I took it out ... if you see the keyword 'exact', then you cannot do first order approximation or second order approximation.**"
- "If I [had asked] question number two first [what's the distribution of P_R], I think most of you [would get it]" (it is lognormal).
- Sub-questions 3-4: "we even define the limit [state] function for you ... **I don't want you to use a different limit [state] function, which will make your life more complicated** ... the limit [state] function will [follow a normal distribution] ... calculate the probability of failure is also easy". In S09 at 1:02:14 he identifies it as g = log(2 t f_y/(P D)).
- "For questions 3, 4, 5, they are almost the same. I want to change it a little bit. And **the last one is about a first order approximation** ... most of you know this one ... some of you ... just did not have enough time."

**Grades, philosophy, final exam** (40:48 to 46:34):
> "I would recommend you take this back, and then if you reflect a little bit, you will try to see how much you understand ... If you understand the contents well, fine, just move on. And if not, then you make your decision yourself ... whether this course is good for you or not."

> (43:26) "**We almost had one student who got 100 in our class, almost.** ... in my previous years ... no one has got a full score, and the highest maybe 98 ... it's very scattered ... I was awarded [for] the most challenging exam ... **if you understand it ... you know, but if you don't understand something well ... then you may screw it up somewhere.**"

> (43:26) "**Again, we are talking about final exams like the exam style will be similar to this one, but it's only 10%. Okay, and it will cover ... maybe a little bit more related to structural reliability and stochastic [simulations]. Of course, we are not going to ask you to do the stochastic [simulations] by hand or using [a calculator] on the exam table. But like the concepts, the thinking will be reflected in the final exams.** Okay, and if you did not do as well as what you want, okay, and then you can try to do better in the final exam, and **I will be able to consider maybe some weight shifting for your final exam**, okay. Just to help you."

Interpretation: "only 10%" most likely refers to the midterm's weight in the course grade (reassurance), with weight shifting toward the final if the final is better. The final will have the **same style** as the midterm (short-answer, conceptual, plus homework-like problems, possibly open-ended), shifted toward **structural reliability and stochastic (Monte Carlo) simulation concepts**, with **no hand simulation**.

> (46:34) "I used to have a take-home exam ... for take-home exams, I saw the students feel much better ... [now] because of AI, because of all of this, like we have to do it in class ... **That's part of the purpose of exam. Like this will allow me ... to distinguish students with like different letter grades.**"

> (12:51) "**as I said in the beginning of exam, it's for learning** ... don't be too serious or don't be too sad." And (12:14) "**I don't judge student[s] ... based on score. Don't judge yourself.**"

**Other S09 signals (lecture part):**
- (1:02:14) Links the midterm to the lecture: "we have to rely on what we are learning, or what we test[ed] in the end of our [midterm] exam ... first order [approximation] of the limit-state function".
- (1:02:14) On lack of invariance: "within a few years, maybe around six or seven years, nobody realizes this problem ... **so be careful if you see one work for yourself using the mean value first order second moment**."
- (1:12:20) "**I don't think knowledge is important nowadays. Like I think understanding like knowledge history and the way of thinking is more important. That's why I'm teaching like this way.**"
- (1:20:38) "**very important here is the design point. Now you should understand what this point is ... It's a point on [the failure] surface that's closest to [the] origin [in the] standardized space, in the U space.**"
- (1:47:33) On HL = μ_Z/σ_Z of the linearized LSF: "**I really like this one. That's why I spend quite some time here explaining you.** ... We stand on the shoulders of many people. Okay, **that's very important**."
- (2:06:54) "For this algorithm here is very long here, and I am not going to show you. **I used to ask the students to implement this algorithm in my class, but nowadays, if I ask you to do it ... AI ... can write [it] away ... So now learning the algorithm is not really meaningful. So what I'm going to do, I will just show you the idea behind this algorithm.**"
- (2:24:18) "I will skip the proof because nowadays it's not that important for us to understand the detail ... **The whole idea here is that understand how [Hasofer-Lind reliability] index comes from, how it is defined. Then we have an algorithm to calculate the design point and to calculate the [HL index]. That's it. Regarding the details ... the algorithm details ... We don't have to understand it ... But the idea, like what idea behind, I think is very important.**"
- (2:24:18) On the HL-RF worked example: "you start from the mean value, but then you go through algorithm ... **This example is basically a direct application of this algorithm here. Just follow them step by step. It's nothing like a challenge. So I will not go through the example either.**" He did not do it in class but said to follow it step by step, so a hand iteration (1 to 2 steps, 2 variables) is a possible exam item.
- (2:34:10) "I skip the mathematics for you ... **I try to introduce the idea graphically, then you understand what's going on behind.**"

## S09.4 Worked problems and examples

### E9-1 Midterm problems (summary with solutions); see S09.3
1. P(F) = P(F ∪ S) + P(F ∪ S̄) − 1 = 0.35.
2. g = X ~ N(16, 4²): P_f = Φ(−4) ≈ 3.17×10⁻⁵, β = 4.
3. Exponential: e^{−λd} = 0.674, d = −ln(0.674)/λ (gave about 50 m).
4. Y = max(X₁, X₂) iid: F_Y = F_X².
5. Overlap misconception: identical R, S give P_f = P(R ≤ S) = 0.5.
6. Joint PDF on a square: normalization, marginals and independence, P(X + Y > 10) by double integral over the region.
7. Pipeline P_R = 2t f_y/D (independent lognormals): exact moments via logs; P_R lognormal; P_f with the given log LSF (normal), so Φ(−β) is exact; last part uses the first-order approximation.

### E9-2 Lack of invariance, symbolic (05a p.21)
R, S independent. Z = R − S gives β = (μ_R − μ_S)/√(σ_R² + σ_S²). Z = R² − S² gives β ≈ (μ_R² − μ_S²)/(2√(μ_R²σ_R² + μ_S²σ_S²)). These are equivalent failure events with different β.

### E9-3 MVFOSM steel bar, two formulations (05a p.22-25)
Statement: steel bar of radius R, random axial load P, deterministic f_u = 450 MPa. μ_R = 12 mm, δ_R = 0.05; μ_P = 150 kN, δ_P = 0.1; correlation matrix R = [[1, 0.25], [0.25, 1]]. X = (R, P).
- Formulation (1): g = f_u πR² − P = 450πR² − P. ∇g = [900πR, −1]. μ_Z ≈ 450πμ_R² − μ_P = 5.3575e4 (N). σ_Z² = [900πμ_R, −1] C_X [·]ᵀ with C_X = D_X R D_X, D_X = diag(0.6, 15,000 N). **Slide result β = 2.6322**
- Formulation (2): g = f_u − P/(πR²) = 450 − P/(πR²). ∇g = [2P/(πR³), −1/(πR²)]. μ_Z ≈ 118.43 (MPa). **Slide result β = 3.5726**
- Lesson: same failure event, different β, so **MVFOSM lacks invariance**.
- ⚠ **Unit error on the slides (verified numerically)**: both σ_Z² values use σ_P = 15 (the kN value) while μ_P and the gradients are in N. Note the red "000" highlighted in D_X on p.23. With consistent units (kN and mm, f_u = 0.45 kN/mm²):
  - β₁ = 53.575/√486.7 = **2.428**. This equals iteration 1 of the HL-RF table on p.60 (β = 2.4280 at u = 0, i.e. the MVFOSM value for formulation 1).
  - β₂ = **2.916**.
  - HL (both formulations) = **2.506**, x* = (10.93 mm, 168.8 kN).
  - The qualitative lesson is unchanged (2.43 ≠ 2.92 ≠ 2.51). **For the app, use the corrected values, or mention both.** The professor quoted "2.6 ... 3.5" orally from the slides.

### E9-4 Pipeline LSF written four ways (board, 1:02:14)
"g1 = log(2 t f_y/(P D)); g2 = 2 t f_y/(P D) − 1; g3 = 2 t f_y − P D; g4 = 2 t f_y/D − P". MVFOSM gives different β for each; HL gives the same. Since t, f_y, D, P are lognormal, g1 is normal and gives the exact β with Cornell when exact λ, ζ are used. See question Q-7 below for numbers.

### E9-5 R-S example with HL (05a p.44; 2:06:54)
Z = R − S, U₁ = R′ = (R − μ_R)/σ_R, U₂ = S′ = (S − μ_S)/σ_S. Then Z = σ_R R′ − σ_S S′ + (μ_R − μ_S) = bᵀu + b₀ with b = (σ_R, −σ_S), b₀ = μ_R − μ_S. The line crosses the u₁ axis at −(μ_R − μ_S)/σ_R and the u₂ axis at (μ_R − μ_S)/σ_S. β_HL = b₀/‖b‖ = (μ_R − μ_S)/√(σ_R² + σ_S²) = **β_Cornell**. "So the beta [Hasofer-Lind] is equal to the beta Cornell ... for this case."

### E9-6 HL-RF quadratic example (05a p.55-58; NOT done in class, but "just follow them step by step")
g(X) = ½X₂² − X₁, μ_X = (100, 20), C_X = [[400, 50], [50, 25]]. Find the design point and reliability index.
- D = diag(20, 5); ρ = 50/(20·5) = 0.5; R = [[1, 0.5], [0.5, 1]]; L = [[1, 0], [0.5, 0.87]]; L⁻¹ = [[1, 0], [−0.58, 1.15]]
- ∇ḡ(u) = ∇g(x)·D·L = [−1, x₂]·diag(20, 5)·L = [2.5x₂ − 20, 4.33x₂]
- Iteration 0: x⁽⁰⁾ = μ_X, u⁽⁰⁾ = 0; ḡ = ½·20² − 100 = 100; ∇ḡ = [30, 86.6], ‖∇ḡ‖ = 91.65; α̂⁽⁰⁾ = [−0.327, −0.945]; u⁽¹⁾ = (u·α̂)α̂ + ḡ/‖∇ḡ‖·α̂ = [−0.357, −1.031]; x⁽¹⁾ = DLu⁽¹⁾ + μ_X = [92.86, 14.64]
- Converged after 4 iterations: u* = [−0.307, −1.277], x* = [93.9, 13.7], α̂* = (−0.234, −0.972), **β_HL = ‖u*‖ = 1.314**; ad-hoc P_F = Φ(−β_HL) = 0.0945, annotated on the slide as "**not true**"
- Verified numerically: β = 1.3138, u* = (−0.3069, −1.2774), x* = (93.86, 13.70). Note: x₂ < μ_x2 but x₁ < μ_x1 too (correlation).

### E9-7 Steel bar with iHL-RF (05a p.59-60; NOT done in class)
g = 450πR² − P. Table: iteration 1 at u = (0, 0), x = (12.0, 150.0), g = 53.6, α̂ = (−0.7528, 0.6583), β = 2.4280; iteration 2: u = (−1.8278, 1.5982), x = (10.9, 166.4), g = 1.7048, β = 2.5061; iterations 3 to 5 converge to u* = (−1.7881, 1.7560), x* = (10.9, 168.8), **β_HL = 2.5061**. The column labelled "∇g(u_i)" is actually α̂ (the unit vector). I verified that formulation (2) converges to the same β_HL = 2.5063 and x*, which demonstrates invariance.

### E9-8 Student questions in S09
1. (1:11:46) "Is there any criteria [for] limit state functions other than having g ≤ 0?" Answer: no; that is the only requirement (g also called "performance function"). Rule of thumb? "so far no".
2. (1:18:38) "Isn't this tangent to the border or just away from?" He deferred: how to choose the point comes next.
3. (1:36:26) "How is it independent of the LSF?" Answer: all equivalent LSFs share the same surface (the red curve). HL uses only g's information on the surface (value 0 and the tangent plane at the design point), so the tangent hyperplane is unique.
4. (1:53:49) "Which reliability index is usually higher [HL vs MVFOSM]?" "We don't know ... nobody knows." "How did they identify whether it's a more accurate approximation?" "We don't know ... it's too hard to quantify the error ... **Stochastic simulation is the only way we can get kind of the truth** ... Monte Carlo ... takes lots of time. That's why we are trying to take a shortcut. But for shortcut, nothing's free ... The cost is like the error, and sometimes we don't even know how big the error is."
5. (1:55:14) "If I choose to use the Cornell reliability index for my research, no one can argue?" Answer: "I will be able to look at your problem ... I can ask you [to] do Monte Carlo ... compare the probability [of] failure ... Most of the time, either you validated or somebody else has validated the method you use ... **for mean value first order second moment [it] is even worse. They are not even consistent.**"
6. (1:56:54) "Is there any other use for the reliability index other than calculating P_f?" Answer (2:00 block): the index is a measure of P_f; HL is "one type of first order second moment" index.
7. (2:20:36) "So the shortest distance [is] orthogonal to the surface?" "Yes." A student suggested "the derivative at any point passing through the origin". Answer: "No ... the tangent line is not passing ... through origin." (It is the normal from the origin that passes through u*, not the tangent.) "It's a chicken and egg problem" (you need u* to linearize, and the linearization to find u*), hence iteration.
8. (2:30:16) "Do the standardized values always follow the same distribution as the original variable?" "**No, no** ... the distribution of the new random variables ... we don't know whether it follows normal distribution or not ... we never use ... the probability distribution for X ... we only use the information of the mean value and [covariance] for X. So **that's no way we can [calculate] the probability [of] failure**." Linear standardization of a normal gives a normal; that is not true in general.
9. (2:32:18) "Developed in the 70s, is it still the most advanced?" "This is analytical-wise ... very advanced ... some people ... using high order moments ... using [third, fourth] order moment ... in some cases, it helps, but **I don't really think it's advancement** ... [FORM/SORM] in my opinion still most valuable one [among] analytical method[s]."

## S09.5 Conceptual key points and misconceptions
1. **Why MVFOSM fails**: (i) **lack of invariance** with respect to the formulation of g (equivalent LSFs give different β; first recognized by Ditlevsen 1973, resolved by Hasofer & Lind 1974); (ii) **lack of comparativeness** (the order of β may differ from the order of P_f). Advantages: simple; needs only g and ∇g at μ_X and C_X.
2. **Two corrections lead to HL**: (a) linearize at a point **on** the failure surface, because g = 0 and the tangent plane there are formulation-independent; (b) choose the point that is closest "in some sense" to the mean, measured in the standardized uncorrelated U-space, where the mean is the origin.
3. **Design point** = the point on the limit-state surface closest to the origin in U-space (not X-space). It is the solution of a constrained optimization: u* = argmin ‖u‖ s.t. ḡ(u) = 0. The professor discourages calling it MPP or most likely failure point in this second-moment context, since no distribution is assumed.
4. **β_HL is a FOSM index**: β_HL = μ_Z/σ_Z of the LSF linearized at x*. In X-space: β_HL = ∇g(x*)(μ_x − x*)/√(∇g(x*) C_X ∇g(x*)ᵀ). "the same as what we [had for Cornell]". HL "keeps the same kind of formulation" (mean over std) but fixes invariance.
5. **Geometric picture**: β_HL = b₀/‖b‖ = distance from origin to the tangent hyperplane at u*; u* = β α̂; α̂ = −b/‖b‖ (normalized negative gradient pointing to failure). If b₀ > 0 the origin (mean) is safe and β > 0. If b₀ < 0 the origin is in the failure domain (rare) and β < 0.
6. In **X-space**, the segment from μ_X to x* is generally **not** perpendicular to the surface, because "the distance is defined in the U space" (scales and correlation differ).
7. **For a linear g, HL = Cornell = MVFOSM** (no linearization error, and x₀ is irrelevant). HL-RF converges in **one step** from any starting point.
8. **HL still does not give the true P_f**: U is standardized, not standard normal. Φ(−β_HL) is an ad-hoc P_f ("not true"). Exact only if X is jointly normal and g linear. FORM (next) transforms to **standard normal** space using the full distributions. Even FORM/SORM are "still not accurate"; only stochastic simulation gives the "truth".
9. **Invariances** (05a p.61-62): β_HL is invariant to equivalent LSF formulations and to linear transformations of X. u* and α̂ depend on the ordering of X in the Cholesky transformation; x*, β_HL (and γ) do not. If X is jointly normal, U is standard normal. Standard space is rotationally symmetric (C_u′ = Γᵀ C_u Γ = I). β_HL **lacks completeness** (second moments only) and **lacks comparability** (it ignores the curvature of the surface at u*, so the same β does not mean the same reliability; see surfaces A, B, C on p.63). The generalized index β_GSM restores comparability.
10. **HL-RF** = Newton-Raphson-like sequence of linearized problems: u⁽ⁱ⁺¹⁾ = (u⁽ⁱ⁾·α̂⁽ⁱ⁾)α̂⁽ⁱ⁾ + ḡ(u⁽ⁱ⁾)/‖∇ḡ(u⁽ⁱ⁾)‖·α̂⁽ⁱ⁾ (projection of the current point onto the normal direction, plus the correction to reach ḡ_L = 0). **Convergence is not guaranteed** (overshoot sketch on p.53). Start typically at the mean (u = 0). Convergence criteria: |ḡ(u⁽ⁱ⁾)/ḡ(u⁽¹⁾)| ≤ ε₁, or ‖u⁽ⁱ⁾ − (u⁽ⁱ⁾·α̂⁽ⁱ⁾)α̂⁽ⁱ⁾‖ ≤ ε₂ (u parallel to α̂).
11. **Misconception from the midterm**: P_f is NOT the overlap area of f_R and f_S. **P_f = P(g ≤ 0) = an integral of the joint PDF over the failure domain.** "Probability content in the failure domain" is the unifying idea (see the joint PDF question). Deriving the distribution of Z is rarely feasible; integration or approximation is the workhorse.
12. Words matter: "exact" means no first-order approximation. A product or quotient of independent lognormals is lognormal, so take logs. "A or B" means union.
13. Professor's philosophy: history and ideas over algorithms. Know **what each index is, why it was introduced (which flaw it fixes), its assumptions and when it fails**.

## S09.6 Important formulas (to USE)

| Formula | Meaning / validity |
|---|---|
| β_MVFOSM = g(μ_x)/√(∇g(μ_x) C_x ∇g(μ_x)ᵀ) | Linearize at the mean; ad-hoc P_f ≅ Φ(−β) |
| C_X = D_X R_X D_X; R_X = L_X L_Xᵀ (Cholesky) | Build covariance from COVs and correlation |
| U = L_X⁻¹D_X⁻¹(X − μ_X); X = D_X L U + μ_X; J_{x,u} = D_X L | Standardization (uncorrelated, zero mean, unit variance) |
| ∇_u ḡ(u) = ∇_x g(x) D_X L | Chain rule to U-space |
| u* = argmin_{ḡ(u)=0} √(uᵀu); β_HL = ‖u*‖ | Definition |
| Linear (U): ḡ = b₀ + bᵀu gives β = b₀/‖b‖, u* = (b₀/‖b‖)(−b/‖b‖) | One-step exact |
| Linear (X): g = a₀ + aᵀx, b₀ = a₀ + aᵀμ_X, bᵀ = aᵀD_X L | |
| α̂ = −∇_u ḡ/‖∇_u ḡ‖; u* = β_HL α̂; β_HL = α̂ᵀu* | Direction cosines toward failure |
| β_HL = ∇_x g(x*)(μ_x − x*)/√(∇_x g(x*) C_X ∇_x g(x*)ᵀ) | X-space form (FOSM at x*) |
| HL-RF update: u⁽ⁱ⁺¹⁾ = (u⁽ⁱ⁾·α̂⁽ⁱ⁾)α̂⁽ⁱ⁾ + [ḡ(u⁽ⁱ⁾)/‖∇ḡ(u⁽ⁱ⁾)‖]α̂⁽ⁱ⁾; x⁽ⁱ⁺¹⁾ = D_X L u⁽ⁱ⁺¹⁾ + μ_X | Idea level; "the details are not important" |
| Distance from origin to line a₁x + a₂y + a₀ = 0: \|a₀\|/√(a₁² + a₂²) | Geometry review used in class |

Not to memorize: the proof that C_U = I (p.32); the derivation of the HL-RF update for nonlinear g (p.51); iHL-RF modifications; β_GSM; Hermite or higher-moment methods.

---

# 7. Exam-style question ideas (S08 and S09 material), with answers

**Q-1 (concept, the midterm trap revisited).** R and S are independent and have identical distributions (any type). A classmate computes P_f as the area where f_R and f_S overlap. What is the correct P_f, and why is the overlap idea wrong?
*Answer*: P_f = P(R − S ≤ 0) = 0.5 by symmetry, since R − S is symmetric about 0. The overlap area would be 1 here. P_f is the probability content of the joint PDF in {r ≤ s}, i.e. ∫∫_{r≤s} f_R(r)f_S(s) dr ds = ∫ F_R(s)f_S(s) ds, not the area under min(f_R, f_S).

**Q-2 (short answer).** Z = g(X) ~ N(μ_Z = 12, σ_Z = 4). Write P_f and β. *Answer*: P_f = Φ(−3) ≈ 1.35×10⁻³, β = 3. Do not write Φ((z − 12)/4).

**Q-3 (Cornell exactness).** For which (R, S, LSF) combinations is Φ(−β_Cornell) exact? Give an example where Cornell with Z = R − S is not exact even though both variables have the same μ and σ as an exact case.
*Answer*: jointly normal with Z = R − S (more generally, normal X and linear g), and jointly lognormal with Z = ln(R/S). Lognormal R, S with Z = R − S is not exact: Z's distribution is unknown and the tail behaviour differs. With δ = 0.3 and r = 5, β_NN = 2.62 vs β_LL = 3.88.

**Q-4 (lognormal product, "exact" keyword).** P_R = 2t f_y/D with t, f_y, D independent lognormal (μ_t = 10 mm, δ = 0.05; μ_fy = 400 MPa, δ = 0.07; μ_D = 500 mm, δ = 0.02); P lognormal, μ = 10 MPa, δ = 0.15, independent. (a) The exact distribution of P_R? (b) Exact β and P_f using g = ln(P_R/P).
*Answer*: (a) lognormal with λ_PR = ln 2 + λ_t + λ_fy − λ_D, ζ²_PR = ζ_t² + ζ_fy² + ζ_D². (b) μ_Z = λ_PR − λ_P, σ_Z = √(Σζ²) = √0.0299, giving **β = 2.756, P_f = 2.93×10⁻³** (exact). The trap is using first-order (ln μ, δ²) moments, which gives β = 2.700, not exact.

**Q-5 (invariance).** For Q-4, the same event can be written g1 = ln(2tf_y/(PD)), g2 = 2tf_y/(PD) − 1, g3 = 2tf_y − PD, g4 = 2tf_y/D − P. Which index gives the same value for all four: MVFOSM or Hasofer-Lind? Which, if any, gives the exact P_f?
*Answer*: MVFOSM gives 2.700, 2.154, 2.933, 2.912 (not invariant). HL gives 2.971 for all four (invariant, x* = (9.47, 355.8, 504.0, 13.37)). Neither is exact. Only Cornell on g1 with exact lognormal parameters (2.756) is exact, because Z is normal. HL uses only second moments, and U is not standard normal for lognormal X.

**Q-6 (central safety factor, code calibration).** β₀ = 3.5, δ_R = 0.15, δ_S = 0.25, normal independent. Find θ. Can β₀ = 8 be achieved?
*Answer*: θ = [1 + √(1 − (1 − β₀²δ_S²)(1 − β₀²δ_R²))]/(1 − β₀²δ_R²) = **2.638**. β₀ = 8 is impossible, since β₀ ≤ 1/δ_R = 6.67 whatever θ is.

**Q-7 (reliability evaluation, forward problem).** A code uses μ_R ≥ 1.5μ_S. δ_R = 0.1, δ_S = 0.3 (normal). What β does it imply? Is this calibration or evaluation?
*Answer*: β = (θ − 1)/√(θ²δ_R² + δ_S²) = 0.5/√0.1125 = **1.49**. This is reliability evaluation (forward). Calibration is the inverse problem.

**Q-8 (why θ depends only on COVs).** Two designs: (μ_S = 200 kN, V_S = 0.2) and (μ_S = 1200 kN, V_S = 0.2), both with V_R = 0.1 and the rule μ_R = 1.809μ_S. Are their β equal? What if the second had V_S = 0.3?
*Answer*: equal (β = 3.0), since β = (k − 1)/√(k²V_R² + V_S²) and the means cancel. With V_S = 0.3: β = 0.809/√(0.0327 + 0.09) = 2.31, so a constant θ does not guarantee constant reliability.

**Q-9 (normal vs lognormal θ).** Same β₀ = 3, δ_R = 0.1, δ_S = 0.2. Compare θ for normal R, S and for lognormal R, S. Explain.
*Answer*: normal θ = 1.809; lognormal θ = e^{3√0.05} = 1.956. Same COVs and target, different distribution, hence different factor (tail behaviour).

**Q-10 (split factors).** Derive or compute φ̄_R and γ̄_S for β₀ = 3, δ_R = 0.1, δ_S = 0.2 using Lind's α = 0.75. Compare the implied central factor with the exact one. State the assumption.
*Answer*: φ̄_R = 1 − 3(0.75)(0.1) = 0.775; γ̄_S = 1 + 3(0.75)(0.2) = 1.45; θ_approx = 1.45/0.775 = 1.871 vs exact 1.809 (conservative by 3.4%). The assumption is √(σ_R² + σ_S²) ≈ 0.75(σ_R + σ_S), within 6% for σ_R/σ_S ∈ [1/3, 3]. Here σ_R/σ_S = 0.1·1.809/0.2 ≈ 0.9, so it is within range.

**Q-11 (nominal factor).** Explain why θ_n < θ. Compute θ_n for Q-10 with k_R = k_S = 1.645.
*Answer*: R_n is below μ_R and S_n above μ_S, so part of the safety is already in the nominal values. θ_n = θ(1 − k_Rδ_R)/(1 + k_Sδ_S) = 1.809·0.8355/1.329 = **1.137**.

**Q-12 (HL for linear R-S).** R ~ (600, 60), S ~ (300, 90), independent, g = R − S. Find β_HL, α̂, u*, x*. Compare with Cornell.
*Answer*: b = (σ_R, −σ_S) = (60, −90), b₀ = 300, β_HL = 300/108.17 = **2.773** = β_Cornell. α̂ = −b/‖b‖ = (−0.555, 0.832). u* = βα̂ = (−1.538, 2.308). x* = (600 − 60·1.538, 300 + 90·2.308) = (507.7, 507.7), which lies on R = S, as it should.

**Q-13 (one HL-RF iteration by hand).** g = ½X₂² − X₁, μ_X = (100, 20), C_X = [[400, 50], [50, 25]]. Starting at the mean, perform one HL-RF step.
*Answer*: D = diag(20, 5), ρ = 0.5, L = [[1, 0], [0.5, 0.866]], ∇ḡ = [−1, x₂]DL = [2.5x₂ − 20, 4.33x₂] = [30, 86.6], ḡ = 100, ‖∇ḡ‖ = 91.65, α̂ = (−0.327, −0.945), u⁽¹⁾ = (100/91.65)α̂ = (−0.357, −1.031), x⁽¹⁾ = (92.86, 14.64). Converged: β_HL = 1.314, u* = (−0.307, −1.277), x* = (93.9, 13.7). Φ(−1.314) = 0.0945 is not the true P_f.

**Q-14 (concept, true/false with justification).**
(a) β_HL is independent of the ordering of variables in the Cholesky decomposition. TRUE (u* and α̂ change; β_HL and x* do not).
(b) The design point is the point of the limit-state surface closest to the mean in X-space. FALSE (closest to the origin in standardized U-space; in X-space the segment from μ_X to x* is generally not perpendicular to the surface).
(c) For a linear g and normal X, Φ(−β_HL) is the exact P_f. TRUE.
(d) Two components with the same β_HL have the same P_f. FALSE (lack of comparability: curvature at u* and distribution type).
(e) HL-RF always converges. FALSE (Newton-like; may oscillate or diverge for strongly nonlinear g).
(f) MVFOSM gives the same β for g = R − S and g = ln(R/S). FALSE.

**Q-15 (geometry and sign).** In U-space ḡ(0) = b₀ < 0. What does it mean physically, and what is the sign of β?
*Answer*: the mean point lies in the failure domain (rare in practice). β = b₀/‖b‖ < 0 and P_f > 0.5 (ad-hoc).

**Q-16 (reporting results).** Exact β = 3.35 and approximate β = 3.24. Report the error in β and in P_f. Which is more meaningful?
*Answer*: Δβ ≈ 3.4%. P_f: 4.0×10⁻⁴ vs 6.0×10⁻⁴, i.e. 50% relative error. Small differences in β translate to large relative differences in P_f in the tail. Report both, and judge against the objective.

**Q-17 (method choice, open-ended).** An interstory-drift LSF is evaluated by nonlinear FE (implicit g, about 10 min per run), and target P_f ≈ 10⁻⁴. Discuss crude MC vs FOSM (MVFOSM/HL) and what information each needs.
*Answer*: crude MC needs about 10⁶ runs for adequate COV, which is impractical. MVFOSM needs g and ∇g at μ only (cheap) but is not invariant and its accuracy is unknown. HL needs an iterative design-point search with gradients (finite differences) and second moments only; it is invariant, but P_f is ad hoc. FORM (next) uses full distributions. Validate with MC on a simplified model if possible.

---

# Data-quality notes for the app (slide errors found)
1. 04 p.43: μ_I = 8.0×10⁻⁵ m⁴ in the statement vs 8.0×10⁻⁴ in the solution. Use **8.0×10⁻⁴**.
2. 05a p.12 and p.65: β_Cornell = (a₀ + aᵀμ_x)/(aᵀC_x a). The √ is missing in the denominator. p.13 also omits the √; p.14 has it.
3. 05a p.23 and p.25: MVFOSM steel bar σ_P used as 15 while P is in N. Correct values: β₁ = 2.428, β₂ = 2.916 (slides: 2.6322, 3.5726). HL = 2.506.
4. 04 p.67: subscript typos (μ_SD + μ_SD; ασ_SD + ασ_SD).
5. 04 p.72 to 73: δ vs σ in the boxed Lind relation; the "side" θ_n,approx on p.73 has the wrong last factor; p.66 has R_S for S_n.
6. S08 in-class arithmetic: θ = 2, δ_R = δ_S = 0.1 gives β = 4.47 (not "3 point something"). For β₀ = 4, δ_R = 0.1, δ_S = 0.2: k = 2.185 (not "2.3").
7. In the steel-bar example the model is **Normal-Normal**. The spoken "lognormal" was a slip.
