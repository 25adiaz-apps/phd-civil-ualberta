# S10 (2026-11-17) and S11 (~2026-11-24) — Deep analysis for the final exam

Course: CIV E 779 Structural Reliability (Fall 2026), Prof. Yong Li.
Sources read in full: S10 transcript (all 279 lines, 0:00–2:36:29); slides 05a pp. 48–65; 05b pp. 1–45 (whole deck); 06 pp. 1–35 (plus pp. 36–40 to locate the S11/S12 boundary); first ~20 % of the S12 transcript (recap of S11); estudio/S10 and estudio/S11 (cross-check only).
Numerical answers marked **[verified]** were recomputed by me in Python (HL-RF / FORM / Nataf / SORM-Breitung / 4·10⁶-sample MCS); they are not professor-provided unless stated.

Timestamps: Otter gives a timestamp only at each speaker turn, and the professor talks in very long turns. Quotes are cited as "(block hh:mm:ss)" = the turn in which the sentence appears; the actual moment can be up to ~20 min later in long blocks. Quotes are verbatim from the noisy transcript, with my corrections in [brackets].

---

# PART A — SESSION 10 (2026-11-17) "Structural Reliability and Model Uncertainty"

## A1. Topics actually covered (in order)

| # | Time (block) | Topic | Slides |
|---|---|---|---|
| 0 | 00:29–00:42 | Admin: one student withdrew from the course | — |
| 1 | 01:28–22:58 | **Course project explained**: resistance-model uncertainty, model error θ = R_test/R_model, bias factor, independence of θ from X, model diagnosis by plotting θ vs X_i, danger of replacing code models without reliability re-calibration; student Q&A "why develop new models?"; use of AI/software in the project | none (board) — project description uploaded to eClass ("AU space") |
| 2 | 22:58 (late)–33:21 | **Recap of Hasofer–Lind (HL) index**: why FOSM is inconsistent (expansion point / formulation dependence), HL geometric definition in U-space, design point u*, constrained optimization | (05a, earlier pages; recap) |
| 3 | 33:21 | **HL-RF algorithm**: start at mean (u⁽⁰⁾=0), ḡ, ∇ᵤḡ via Jacobian, α̂, two convergence criteria (on surface; u parallel to α̂ / perpendicular to tangent), update rule, back-transform; one-step convergence for linear LSF; Newton–Raphson analogy; convergence not guaranteed | 05a pp. 48–54 |
| 4 | 33:21 | **Example: g = ½X₂² − X₁** (correlated, second-moment info only) → u*, x*, α*, β_HL=1.314, "ad-hoc" P_F = 0.0945 "not true" | 05a pp. 55–58 |
| 5 | 33:21 (late) | **Example: steel bar** g = 450πR² − P (iHL-RF), converges to β = 2.5061 after ~1 iteration | 05a pp. 59–60 |
| 6 | 33:21 → 46:24 | **Remarks on transformation** (ordering dependence; u*, α̂ change, x*, β_HL, γ invariant; jointly normal ⇒ standard normal; rotational symmetry) | 05a p. 61 |
| 7 | 46:24 | **Remarks on HL index**: invariant to equivalent LSF formulations & linear transformation of X; **lacks completeness**; **lacks comparability** (A/B/C curvature figure); generalized second-moment index β_GSM; higher-order moments (Hermite) — mentioned only "to give you idea" | 05a pp. 62–64 |
| 8 | 46:24 (late)–1:00:57 | **Summary/"historical development" chart** Cornell → FOSM → MVFOSM → HL → FORM/SORM; "great minds think alike" (HL at x* reproduces FOSM formula) | 05a p. 65 = 05b p. 1 |
| 9 | 1:00:57 | Transition: FORM/SORM need **full distribution**; transformation to **standard normal** (not just standardized) | 05b pp. 1–2 |
| — | 1:01:59–1:14:30 | Break (garbled side conversations: student project discussion) | — |
| 10 | 1:14:30 | Aside: new undergrad course CIV E 404 (probability, reliability, risk), TA opportunities | — |
| 11 | 1:14:30 (late) | **Motivation R–S example**, problem statement with f_X(x), P_failure integral, solution strategy | 05b pp. 3–6 |
| 12 | 1:25:51–2:01:26 | **Properties of the standard multinormal space** (5 properties): rotational symmetry/exponential decay; half-space → **FORM**; parabolic set → **SORM** (Tvedt, Hohenbichler–Rackwitz, Breitung); polygonal domain → **series system**; outside hypersphere → χ²; long philosophical digressions; beam example flexure+shear as series system | 05b pp. 7–13 |
| 13 | 2:01:26–2:04:18 | **FINAL EXAM ANNOUNCEMENT** (see A3) | — |
| 14 | 2:04:18–2:28 | **FORM**: definition, procedure, graphics; **error sources of FORM** (2 sources); HL-RF in general (Jacobian per iteration); u* for FORM ≠ u* for HL when X non-normal; probability transformation general case; linearized back-transformation | 05b pp. 14–20 |
| 15 | ~2:28–2:29:43 | **Case I: jointly normal** (linear transform = FOSM transform; same design point & β); FORM example with jointly normal X (same as HL example, β ≈ 1.31) — "**you need to be given the distribution, otherwise you cannot use FORM**" | 05b pp. 21–22 |
| 16 | 2:29:43–2:36:29 | **Case II: statistically independent** U_i = Φ⁻¹(F_Xi(X_i)); proof idea via function-of-RV formula; stopped at "case three" | 05b p. 23 (p. 24 example only listed) |

Note: S10 started mid-deck in 05a (p. 48) and ended at 05b p. 23. The 05b deck's pp. 24–45 therefore belong to S11.

## A2. Nomenclature (S10) — professor's exact notation

| Concept | Professor's symbol / name | Notes |
|---|---|---|
| Basic random vector | **X**, realization **x**; mean vector **μ_X**; covariance **C_X**; correlation matrix **R** (ρ_{X1X2}) | e.g. ρ = 50/(20×5) = 0.5 |
| Std-dev diagonal matrix | **D_X** (= diag σ_Xi) | handwritten "D = diag(σx1, σx2)" |
| Cholesky factor of correlation | **L_X** (R = L Lᵀ) | "Cholesky decomposition" |
| Standardized / transformed space | **U = L⁻¹D_X⁻¹(X − μ_X)**; **X = D_X L_X U + μ_X** | In S10 (second-moment) it is only "standardization", not a probability transformation |
| Jacobian | **J_{X,U}** (= D_X L_X for the linear case), **J_{U,X}** = (D_X L_X)⁻¹ | gradient chain rule: ∇ᵤḡ = ∇ₓg · J_{X,U} |
| LSF in X-space / U-space | **g(x)** ; **ḡ(u)** ("g bar") ; linearized **ḡ_L^{(i)}(u)** = b₀ + bᵀu | ḡ(u⁽ⁱ⁾) = g(x⁽ⁱ⁾) |
| Limit-state surface / domains | limit-state surface ḡ(u)=0; **safe domain g(x) > 0**; **failure domain Ω_failure, g(x) < 0** (failure set written {x: g(x) ≤ 0}) | |
| Linear LSF coefficients | **b₀**, **b** (U-space); **a₀**, **a** (X-space, Cornell) | |
| Unit normal vector | **α̂** = −∇ᵤḡᵀ/‖∇ᵤḡ‖ (alpha hat); at design point **α̂\*** | points from origin toward failure domain; u* = β α̂* |
| Design point | **u\*** (U-space), **x\*** (X-space); "design point", later "most probable point (MPP)" | "point on failure surface closest to origin" |
| Reliability index (iteration i) | **β⁽ⁱ⁾ = α̂⁽ⁱ⁾ᵀ u⁽ⁱ⁾** | |
| HL index | **β_HL** = ‖u*‖ = α̂·u* = min β(u), β(u)=‖u‖=√(uᵀu), u* = argmin_{ḡ(u)=0} β(u) | "Hasofer–Lind" (transcript: "House Supreme", "house plane", "half spring") |
| Algorithm | **HL-RF algorithm** (Hasofer–Lind–Rackwitz–Fiessler); **iHL-RF** (improved HL-RF) named on steel-bar slide only | "Rackwitz-Fiessler" in transcript = "black with physical" |
| Convergence tolerances | **ε₁**: \|ḡ(u⁽ⁱ⁾)/ḡ(u⁽¹⁾)\| ≤ ε₁ ; **ε₂**: ‖u⁽ⁱ⁾ − (u⁽ⁱ⁾·α̂⁽ⁱ⁾)α̂⁽ⁱ⁾‖ ≤ ε₂ | (05b p. 17 writes ε₁ for both — typo) |
| Iteration index | **i**, start i = 0, **x⁽⁰⁾ = μ_X, u⁽⁰⁾ = 0** | |
| "Ad-hoc" failure probability | **P_F^{Ad-hoc} = Φ(−β_HL)** — "not true" | used when only 2nd moments known |
| Std normal CDF / PDF | **Φ(·)**, **φ(·)**; n-dim **φ_n(u)** = (2π)^{−n/2} e^{−‖u‖²/2} | |
| Rotation | **u′ = Γ_rot u**, **C_u′ = Γ_rotᵀ C_u Γ_rot = I** | "rotationally symmetric" |
| Importance vector in X | **γ** (gamma) — invariant to ordering | later "Gamma vector, skipped" |
| Generalized 2nd-moment index | **β_GSM = Φ⁻¹(∫_{0<ḡ(u)} w_n(u) du)**, weight function **w_n(u)** (rotationally symmetric, positive, normalized; e.g. std. jointly normal PDF) | ∫ over safe set; "does not imply basic variables jointly normal" |
| Higher-order moments | Hermite: **Z = (X−μ_X)/σ_X = T(U) = ψ₁(U) + c₂ψ₂(U) + c₃ψ₃(U)+…**, ψ₁=U, ψ₂=U²−1, ψ₃=U³−3U; **β₂ = β_HL, β₃,…** | mentioned "just to give you idea" |
| Index family | **β_Cornell = μ_Z/σ_Z** (Z = g(X)); **β_FOSM**; **β_MVFOSM**; **β_HL**; **β_FORM/SORM** | Cornell transcribed "cone layer", "con layer" |
| Failure probabilities | **P_f**, **P_f^{FORM} = Φ(−β_HL)**, **P_f^{SORM}(β_HL)**, **P_failure** | P_f = P_f^FORM = P_f^SORM only in exact cases |
| R–S problem | **Z = R − S**; standardized **R′, S′**; **U₁ = R′, U₂ = S′**; dist. = (b₀ + bᵀμ_U)/√(bᵀC_U b) = b₀/‖b‖ = (μ_R−μ_S)/√(σ_R²+σ_S²) = β | |
| FORM/SORM | **FORM** "First-order reliability method"; **SORM** "Second-order reliability method"; **ḡ_FO(u)** first-order approx. | transcript: "form and so on" = FORM and SORM, "song/swarm" = SORM |
| SORM functional | **P_SORM = Ψ(−β, κ₁, κ₂, …, κ_{n−1})** | Ψ = generic function |
| Principal curvatures | **κ_i** (i = 1…n−1); "κ_i > 0 when failure domain is convex" | |
| Polygonal (series) | **P = 1 − Φ_m(b, Γ)**, **Γ = [α̂_i·α̂_j]_{m×m}**, planes **b_k − α̂_kᵀu = 0** | basis of "series-system reliability" |
| Sphere | **P = 1 − χ²_n(β²)** | exact |
| Probability transformation (general) | U₁=U₁(X₁), U₂=U₂(X₁,X₂),…; **U ≅ U^linear = U(X⁽ⁱ⁾) + J_{U,X}\|_{X⁽ⁱ⁾}(X − X⁽ⁱ⁾)**; **X^linear**, **μ_{X^linear}**, **C_{X^linear}** | Newton–Raphson for exact inverse |
| Case I | **U = (D_X L_X)⁻¹(X − μ_X)**, J_{U,X} = (D_X L_X)⁻¹, J_{X,U} = D_X L_X | "linear transformation", same as FOSM |
| Case II | **U_i = h_i(X) = Φ⁻¹(F_{Xi}(X_i))**, **X_i = F_{Xi}⁻¹(Φ(U_i))**, **J_{U,X} = diag f_{Xi}(x_i)/φ(u_i)**, J_{X,U} = diag φ(u_i)/f_{Xi}(x_i); X ~ (μ_X, D_X D_X) | condition: marginal CDFs continuous & strictly increasing |
| Model uncertainty (project) | **θ = R_test / R_model** ("theta"); **R = R(X)**; "bias factor"; updated model **R_updated = θ(X)·R_old(X)** | θ assumed independent of X |

Names the app must get right (transcript garbles them): Hasofer–Lind, Rackwitz–Fiessler, Cornell, Breitung (1984), Hohenbichler–Rackwitz (1988), Tvedt (1990), Cholesky, Newton–Raphson, KL divergence (mentioned as a research idea).

## A3. Evaluation signals (S10) — verbatim

### A3.1 FINAL EXAM (the only explicit exam statements in S10)

(block 2:01:26) — triggered by a student question:
> "Oh yes, very good. Thank you for bringing this up. I I need to discuss this with you guys. … since you asked me, like after like last time, I agree. Like if you have any concern, you can email me. … Then I assume we are both fine. We can do the final exam and the presentation in the last lecture, right? But a few days later, I received two emails from the department, okay, and saying no, we have to follow the university policy. We cannot rearrange the financials [finals]."

(block 2:03:18):
> "So I don't know what is good news for for you or bad news for you? Okay, so for the final exam … we have to follow the schedule provided by the university. If you check like the pay tracks [Bear Tracks] … I think they have the final exam date due. **It's on December 18th**, right? Then we we have to do on December 18th because … professors … have very very little power…"

(2:04:00, student) "so it will be december 18." — (2:04:06, prof) "Yeah, **I want to have them together**." [= final exam + project presentations on the same day]

(block 2:04:18):
> "**I will try to make it like a short, so maybe one less than one hour. Yes, less than one hour for final exam, and then we spend maybe two hours for the coordination [presentations].** Yeah, and I I want to see more as a celebration, well, of course, not like exam. … I don't want you guys to feel stressed before final exam. Like in the previous year, as I told you, **we never had a final exam. We had final exam only this year because I I want you guys to be engaged.** … **I still want to carry some basic concepts with you at least till the end of the course.** Like that's my intention. So it will be … **more like a quiz**, not like this way. **It's more like a quiz.** Yes. so you can relax. **It will be much, much less intense** in the middle of that [= than the midterm, most likely]."

Implications for the app:
- Final: **Dec 18, 2026, < 1 h, "quiz-like", "basic concepts"**, then ~2 h of project presentations.
- Expect short conceptual questions and light calculations, not long HL-RF iteration marathons.
- Nothing was said in S10 about open/closed book, formula sheet, calculators or tables.

### A3.2 What matters / what does not (learning-outcome statements)

(block 1:00:57) — the strongest "what to study" signal:
> "Okay, so I again when I teach this one, I I follow details like I I think it's not that important. I know it's important for example, but **as a learning outcome, I don't think it's important [the algorithmic details]. But understanding and what it is, how different they are, and how like where where it comes from, I think is more important.** More important under this kind of story, you will you will remember now."

(block 1:14:30, late):
> "I focus more on the big. I try to give you a big picture first. … **the idea is more important than the technical detail for knowledge itself, in my opinion.**"

(block 33:21) on HL-RF:
> "for the algorithm there, I did not go through the go through it in detail, and I only give you ideas … So I'm going to even though I'm going to derive this algorithm, I will tell you what we are doing in this algorithm." … "**anyway, you just need to know that updating rule there.**"
→ Know the update rule and the two convergence checks. The derivation is not needed.

(block 33:21) on the HL-RF example:
> "I describe it here in a very accurate way and without knowing the detail here. And here I give you example here, like just to give you some solid opinion about what is doable."

(block 1:33:29) on the standard-normal properties:
> "So it's a side thing. Like we just go through it, and then **don't ask me about the mathematical drawing [derivation]. Okay, I I'm not able to prove it right now.**"
→ Properties: know the results and what each is the basis for. The proofs are not needed.

(block 2:16:59, late) on Case II:
> "for this one, I have a deviation [derivation] behind … I'm not going to make sense. It's already close to the end of the lecture, so I will not derive here for you. But what I want you to know is that **I can guarantee you should have the confidence. You can prove. You can prove the PDF of U_i is going to be the same as the PDF for a standard normal**… What's the PDF for the new random variable? Do we learn this before? Yes. … you just plug this something into the formula and then play with the math a little bit… Then you prove it."
→ **Candidate exam item:** show that U = Φ⁻¹(F_X(X)) ~ N(0,1), using the function-of-a-RV formula from earlier lectures. It is short, quiz-sized and he stressed it.

### A3.3 Strongly emphasized conceptual points (likely quiz material)

1. **FORM requires the full probability distribution.** He called this "very important" and "conceptual" (block 2:16:59, ~2:28):
> "Now the problem is like we want to find out the design point [, reliability index] and probability of failure using FORM when … x1 x2 are **jointly normal**. **This is the condition or like something you need to be given. Otherwise, we cannot do it. We cannot use FORM.** As I told you, right? **Very important, right? This is conceptual**, right? … **If I don't give you this one, I say, okay, you do FORM analysis. No, you cannot do it.** Okay, you cannot work on it. **Don't waste your time.**"
   This reads like a trap question he would set: "Given μ_X and C_X only, compute P_f by FORM" → answer: impossible. Only β_HL and the "ad-hoc" Φ(−β_HL) can be computed.

2. **The HL "ad-hoc" P_f is not the true P_f** (block 33:21):
> "I want to let you know this probability of failure is basically the **ad hoc probability, not really the true one because we really don't know the distribution**. … If you only provide me the information about the mean and the covariance, and if you ask me about the probability failure, … I cannot give you any answer. … if all [are] normal … then it will be close to the true probability."

3. **The two sources of FORM error** (block 2:04:18, late). He said "I want you to be aware of this one":
> "this arrow [error] depends on the nonlinearity of the limit state function in the standard normal space. **This nonlinearity depends on two things: … how nonlinear this limit state function is in original space … Number two, it also depends on how Gaussian or how normal the original distribution is**, because the closer this distribution to normal, then the less [non]linear … transformation there is. … Many people use FORM, we don't really know this one, but **I want you to be aware of this one**." (Repeated at 2:16:59: "This error here depends on two things… and that's something to keep in mind.")

4. **There is no analytical error bound for FORM/SORM, so check with simulation** (block 1:33:29):
> "**there's no well-[established] analytical solutions about the error we have in FORM [or] SORM** … whenever we use FORM [or] SORM … I will always try to find a way to quantify the error for our specific problem … I would recommend you at the same time, or even behind the scenes … do some stochastic [simulation] … Monte Carlo …"
   Also (block 1:25:51): "**using FORM and SORM is still approximation. Very important** … it's [an] analytical method there, but it's approximate solution … I don't feel comfortable doing [approxim]ation without knowing how good [the approxim]ation is."

5. **"Which SORM?"** (block 1:33:29). He used the word "exam" here, but most likely meant a thesis examination:
> "if you sit in exam, if I sit in exam, and then some guy claim, oh yeah, I use SORM. You know the question I will ask you, **which SORM do you use?** … So you like … there exist different versions."
   → Know that SORM is a family: Breitung 1984, Hohenbichler–Rackwitz 1988, Tvedt 1990 (exact); curvature-fitting, point-fitting, gradient-based.

6. **Same β does not mean the same reliability** (lacks comparability). He explained the A/B/C figure at length (block 46:24): "Can we confirm they … are equally reliable? We cannot."

7. **Ordering dependence** (block 33:21): u* and α̂ depend on the ordering of X; x*, β_HL and γ do not.

8. **Why the standard normal space?** (block 1:33:29, late):
> "So don't just like oh yeah, you are just come here to learn FORM, and then I will have you do like a standard normal transformation. That's not it. That's not important. What do you think is like? Oh, **why? Why standard normal?**" → because P can be computed easily for half-space, parabolic, polygonal and spherical sets.

9. **u\* for FORM differs from u\* for HL when X is non-normal** (block 2:17:56):
> "even [if] it's the same algorithm, … **the U star point will not be the same as what we have for Hasofer-Lind** … because the transformation is different … we follow the same algorithm, but we are doing the algorithm in a different space."

10. **Independence must be justified** (block 2:29:43): "you can assume they are statistically independent. You just move on, okay? But **you have to make sure it's a realistic assumption** … you have to be aware of this."

11. **HL-RF converges in one step for a linear LSF; convergence is not guaranteed in general** (slides 05a pp. 49–50, 53; transcript block 33:21: "I assume [it] is not always guaranteed to be converged, okay? But that's another story.").

### A3.4 Project signals (S10, block 01:28 → 22:58)

- The project description was uploaded to eClass ("AU space"). Theme: **resistance models and their model uncertainty**.
> "I was trying to ask you to work on the resistance models … I want you to look at is like the model uncertainty. Because … no model is perfect … I want you guys to think critically."
- Definition: **θ = R_test / R_model**. θ ≡ 1 means a perfect model. In structural engineering θ is usually > 1 (conservative models). E.g. mean θ ≈ 1.25 for many shear models ⇒ "**bias factor**". Look at θ "probabilistically" (bias **and** variability), not only the average.
- Key assumption: "**we assume this theta here is independent of x**". Diagnose by plotting θ against each X_i. A trend means the model misses that variable. Optional refinement: R_updated = θ(X)·R_model, with θ(X) learned by regression/ML. **This is optional** ("If it's optional, if you want to go like this one … If you don't want, you just assume").
- Then "see how this model uncertainty would affect the reliability results", and compare alternative models.
- Big conceptual message: **do not replace a code resistance model by a "better" (unbiased, less scatter) model without a reliability re-evaluation** and, if needed, recalibration of the resistance factors. The old biased model carries a hidden safety margin. "**don't do it without [a] reliability analysis.**"
- Student Q (22:45): why develop new models if not implemented? A: scientific understanding; code change takes many years; the 2024 code version adopted recent models.
- Tools (block 22:58): "you can use some of the method we learned here, or use existing reliability software, or **you can try to use AI. I don't mind**, but … **you take full responsibility** … [the project] **focuses more on idea, okay, and the thinking, not on the detail or the implementation process**."
- "don't [reinvent] the wheel … look at something new … it may create an impact."
- (2:36:29, end) "try to see how what we learn here can … benefit your … project". He also gave a project idea: a **series system with flexure + shear limit states** for an RC beam, via FORM and the polygonal-domain formula (block 1:33:29 late).

### A3.5 Midterm / homework

- **No explicit midterm feedback and no homework** were mentioned in S10.
- (00:42) "We lost … one student. He decided to withdraw … It was so unfortunate that even it was not my intention…" The context is unclear; this may be a reaction to the midterm results.
- Break (1:08:58, garbled) has the professor talking to a student about a model/design-code comparison ("I will try to provide my feedback … give you more comments about that"). This is most likely individual project feedback, not midterm feedback.
- "much, much less intense [than the midterm]" (2:04:18) implies the midterm was considerably harder or longer than the final will be.

## A4. Worked problems / examples (S10)

### A4.1 HL-RF example (05a pp. 55–58) — the core numerical example of the session
**Given:** g(X) = ½X₂² − X₁; μ_X = (100, 20)ᵀ; C_X = [[400, 50],[50, 25]]. Only second moments are given (no distributions). **Find:** design point and reliability index.

**Solution (professor's handwritten steps):**
1. D = diag(σ_X1, σ_X2) = diag(20, 5); ρ_X1X2 = 50/(20×5) = 0.5; R = [[1, 0.5],[0.5, 1]] = L Lᵀ ⇒ L = [[1, 0],[0.5, 0.87]], L⁻¹ = [[1, 0],[−0.58, 1.15]].
2. ∇ḡ(u) = ∇g(x)·J_{x,u} = ∇g(x)(DL) = [−1, x₂]·[[20,0],[0,5]]·[[1,0],[0.5,0.87]] = **[2.5x₂ − 20, 4.33x₂]**.
3. Initialize: x⁽⁰⁾ = μ_X = (100, 20) → u⁽⁰⁾ = L⁻¹D⁻¹(x⁽⁰⁾ − μ_X) = 0.
4. Iteration 0: ḡ(u⁽⁰⁾) = g(x⁽⁰⁾) = ½·20² − 100 = **100**; ∇ḡ(u⁽⁰⁾) = [30, 86.6]; ‖∇ḡ‖ = √(30² + 86.6²) = **91.65**; α̂⁽⁰⁾ᵀ = −∇ḡ/‖∇ḡ‖ = **[−0.327, −0.945]**.
5. Update: u⁽¹⁾ = [α̂⁽⁰⁾·u⁽⁰⁾ + ḡ(u⁽⁰⁾)/‖∇ḡ(u⁽⁰⁾)‖] α̂⁽⁰⁾ = 1.091·α̂ = **[−0.357, −1.031]**; x⁽¹⁾ = DLu⁽¹⁾ + μ_X = **[92.86, 14.64]**.
6. "Continue the iteration (4 times)": **u\* = [−0.307, −1.277]**, **x\* = [93.9, 13.7]**, **α\* = (−0.234, −0.972)**, **β_HL = ‖u\*‖ = 1.314**.
7. **P_F^{Ad-hoc} = Φ(−β_HL) = 0.0945 → "not true".** The transcript says "0.0941", which is a mis-transcription; the slide says 0.0945.

[verified] My HL-RF reproduces every number: u⁽¹⁾=(−0.3571, −1.0310), x⁽¹⁾=(92.857, 14.643), u*=(−0.3069, −1.2774), x*=(93.862, 13.701), α*=(−0.2336, −0.9723), β=1.3138, Φ(−β)=0.0945.

**Traps / subtle points:**
- With only (μ, C) known, the true P_f cannot be computed. Φ(−β_HL) is "ad-hoc".
- If X is jointly normal (S10 FORM example, 05b p. 22), the same numbers are the FORM answer: β_FORM = 1.314, P_FORM = 0.0945. Even then this is **not exact**, because g is nonlinear in U. [verified] MCS P_f ≈ 0.0914 and SORM-Breitung ≈ 0.0925 (κ ≈ 0.033 > 0, so the failure domain is slightly convex and FORM overestimates).
- The first HL-RF step from the mean gives β⁽¹⁾-distance = ḡ(0)/‖∇ḡ(0)‖ = 100/91.65 = 1.091 = **β_MVFOSM**. [verified] MVFOSM = 1.0911. The first HL-RF iterate is the MVFOSM result.
- α̂₁ is negative although X₁ enters g as a demand (−X₁). With correlated X, U₁ drives both X₁ and X₂ (X₂ = μ₂ + σ₂(0.5u₁ + 0.87u₂)), so the α̂ signs no longer map one-to-one to X. [verified] With independent normals α* = (+0.265, −0.964), β = 1.129 and the signs make sense (X₁ demand +, X₂ capacity −). This is why the γ vector exists for X-space importance.

### A4.2 Steel bar example (05a pp. 59–60; repeated as a FORM example in 05b p. 33)
**Given:** a steel bar of random radius R under a random axial load P; f_u = 450 MPa (deterministic); μ_R = 12 mm, δ_R = 0.05 (σ_R = 0.6 mm); μ_P = 150 kN, δ_P = 0.1 (σ_P = 15 kN); correlation R = [[1, 0.25],[0.25, 1]].
(1) LSF: **g(R, P) = f_u·πR² − P = 450πR² − P** (units: N with R in mm; the table uses kN, i.e. 0.45πR² − P).
(2) β_HL by the iHL-RF algorithm.

**Professor's iteration table:**

| Iter | u_i | x_i | g_i | "∇g(u_i)" column | β_i |
|---|---|---|---|---|---|
| 1 | (0, 0) | (12.0, 150.0) | 53.6 | (−0.7528, 0.6583) | 2.4280 |
| 2 | (−1.8278, 1.5982) | (10.9, 166.4) | 1.7048 | (−0.7125, 0.7016) | 2.5061 |
| 3 | (−1.7857, 1.7584) | (10.9, 168.8) | 7.95e−4 | (−0.7135, 0.7006) | 2.5061 |
| 4 | (−1.7882, 1.7558) | (10.9, 168.8) | 9.92e−6 | (−0.7135, 0.7007) | 2.5061 |
| 5 | (−1.7881, 1.7560) | (10.9, 168.8) | −3.83e−7 | (−0.7135, 0.7007) | 2.5061 |

**Answer: β_HL = 2.5061**. Prof: "Even after one iteration, like 2.5061, [it's] kind of converge[d]. So the … convergence … performance for this algorithm is quite [good]. That's why it's very popular."

**Subtle points for the app (from my verification):**
- The column labelled "∇g(u_i)" actually contains the **normalized negative gradient α̂⁽ⁱ⁾** (unit length, R entry negative = capacity, P entry positive = demand).
- The β_i column is the **distance to the linearized surface** ḡ(u⁽ⁱ⁾)/‖∇ḡ‖ + α̂·u⁽ⁱ⁾ (= ‖u⁽ⁱ⁺¹⁾‖). It is not α̂⁽ⁱ⁾ᵀu⁽ⁱ⁾, which would be 0 at iteration 1. β₁ = 2.428 = **β_MVFOSM**. [verified] MVFOSM = 2.4284.
- [verified] (a) Jointly normal (05b p. 33a): u* = (−1.788, 1.756), x* = (10.93 mm, 168.8 kN), α* = (−0.713, 0.701), β = 2.506, P_FORM = 0.00610 (SORM ≈ 0.00592, MCS ≈ 0.00586).
- [verified] (b) R lognormal, P normal, ρ = 0.25 (Nataf, ρ₀ ≈ 0.2502): u* = (−1.728, 1.883), x* = (10.99 mm, 170.9 kN), α* = (−0.676, 0.737), β_FORM = 2.556, P_FORM = 5.30×10⁻³ (SORM-Breitung 5.01×10⁻³, MCS ≈ 4.98×10⁻³). If R and P are treated as independent: β = 2.216, P_f = 0.0133. Correlation between capacity and demand matters a lot here.
- [verified] Sensitivities (jointly normal case): ∂β/∂f_u = πR*²·10⁻³/‖∇ᵤḡ(u*)‖ = 0.3751/20.73 = 0.0181 per MPa; ∂β/∂μ_P = α̂ᵀ∂T/∂μ_P = −0.0482 per kN; ∂P_f/∂f_u = −φ(β)·∂β/∂f_u = −3.1×10⁻⁴ per MPa. Numerical finite differences match.

### A4.3 FORM example with jointly normal X (05b p. 22) — "AI-solutions" box
**Given:** same as A4.1, plus "X₁, X₂ are jointly normal". **Find:** design point, β and P_f by FORM.
Prof (block 2:16:59, late): "exactly same … You just repeat the problem, and then you get the [Hasofer-Lind] reliability index there. Here is equal to … 1.3 … and then you [plug] into [Φ] … That's it." He added: "**you can try to use AI to get the solution, and you can check whether AI is able to [do] FORM for this problem**."
**Answer:** β_FORM = β_HL = 1.314; P_FORM = Φ(−1.314) = 0.0945.
**Concept tested:** Case I. For jointly normal X the transformation is linear, so FOSM/HL and FORM coincide (same u*, same β). The only new thing is that Φ(−β) is now a legitimate FORM estimate. It is still not exact because g is nonlinear.

### A4.4 R–S motivation example (05b p. 3) — closed form
Z = R − S = σ_R R′ − σ_S S′ + (μ_R − μ_S) = bᵀu + b₀ with b = (σ_R, −σ_S)ᵀ, b₀ = μ_R − μ_S.
β = μ_Z/σ_Z = b₀/‖b‖ = (μ_R − μ_S)/√(σ_R² + σ_S²). The design point is the point on the line closest to the origin. Intercepts: U₁ = −(μ_R−μ_S)/σ_R, U₂ = (μ_R−μ_S)/σ_S.
Conditions (yellow box): **(1) the joint distribution of R and S is known (e.g. normal); (2) it can be transformed to a standard normal** ⇒ P_failure = Φ(−β) **exactly**.

### A4.5 Comparability figure A/B/C (05a p. 63) — explained orally
Three limit-state surfaces A, B, C, all tangent at the same design point (same β_HL). A curves toward the origin, B is a line, C curves away from the origin. Failure domain is on the far side. Prof: the failure domain of A ⊃ B ⊃ C ⇒ **P_f,A > P_f,B > P_f,C**, although β_HL is identical ⇒ "Can we confirm they … are equally reliable? We cannot."

### A4.6 Series-system illustration (oral, block 1:33:29 late)
RC beam with flexure LSF g₁ and shear LSF g₂. Beam failure = {g₁ ≤ 0} ∪ {g₂ ≤ 0}. With FORM each is linearized into a hyperplane, so the failure domain is polygonal and P = 1 − Φ_m(b, Γ) with Γ_ij = α̂_i·α̂_j. Design practice checks limit states one at a time, and RC is designed for ductile flexural failure. After deterioration ("corrosion"), shear may govern. "What do we care most? I don't care [whether it is] flexure [or] shear. I just want to see whether it has certain resistance."

### A4.7 Questions students asked
- (22:45) "Without implementing the models into the industry, why do we keep generating new models?" → see A3.4.
- (1:53:38) "You mentioned five properties … sorted by accuracy?" → "**Not based on accuracy** … random … second one is for FORM, third one is for SORM, fourth one is for series [system], fifth … special limit-state function or failure surface". He included only properties "closely tied to my course contents".
- (2:01:26) A student asked about the final-exam date → see A3.1.

## A5. Conceptual key points & misconceptions (S10)

1. **Why HL was introduced.** FOSM/MVFOSM β depends on (i) the Taylor expansion point and (ii) the algebraic formulation of g (e.g. R − S vs R/S − 1). HL redefines β geometrically: minimum distance from the origin to the limit-state surface in the standardized U-space. It is invariant to equivalent formulations (same failure domain ⇒ same nearest point) and to linear transformations of X. Evaluating the FOSM formula at x = x* gives exactly β_HL ("great minds think alike"; 05b p. 1: β_HL = ∇g(x*)(μ_x − x*)/√(∇g(x*) C_X ∇g(x*)ᵀ)).
2. **Second moment ≠ probability.** HL uses only (μ, C), which is "lacks completeness". Two problems with the same (μ, C) but different distributions give the same β_HL. Hence Φ(−β_HL) is "ad-hoc".
3. **Lacks comparability.** β_HL ignores the curvature at the design point. Same β does not mean the same P_f (A/B/C).
4. **The two HL-RF convergence conditions are geometric:** (i) the point lies on the surface (ḡ ≈ 0, ε₁); (ii) the vector u is perpendicular to the tangent plane, i.e. parallel to α̂ (u − (u·α̂)α̂ ≈ 0, ε₂).
5. **The HL-RF update = exact solution of the linearized problem** (u* = (b₀/‖b‖)(−b/‖b‖)). Linear LSF ⇒ one-step convergence. Nonlinear ⇒ a sequence of linearized problems, analogous to Newton–Raphson. Convergence is not guaranteed (overshoot/oscillation picture on 05a p. 53).
6. **Ordering dependence.** U = L⁻¹D_X⁻¹(X − μ_X) depends on the ordering of X (Cholesky), so u* and α̂ change. x*, β_HL and γ do not.
7. **Rotational symmetry.** For any rotation Γ_rot, C_u′ = I. This is why only distances matter, and why the standard space is "nice".
8. **Standardized ≠ standard normal.** The S10-early transformation only standardizes (zero mean, identity covariance). It becomes standard normal only if X is jointly normal. FORM needs a true **probability transformation** to N(0, I).
9. **Why standard normal space?** (5 properties)
   (1) rotational symmetry, spherical contours, exponential decay in radial and tangent directions ⇒ probability concentrated near the design point (MPP);
   (2) half-space: P[β − α̂ᵀu ≤ 0] = Φ(−β) → **FORM**;
   (3) parabolic set: P[β − u_n + ½Σκ_iu_i² ≤ 0] known given β and the κ_i → **SORM**;
   (4) polygonal domain → 1 − Φ_m(b, Γ) → **series system**;
   (5) outside a hypersphere → 1 − χ²_n(β²) (exact).
10. **FORM error sources** (prof's "two things"): nonlinearity of the LSF in X-space, and non-normality of X (nonlinear transformation). Slide 05b p. 36 adds poor accuracy in high dimension and the lack of useful theoretical error bounds.
11. **FORM is exact** when the LSF is linear in U-space, e.g. linear g with jointly normal X.
12. **Gradient required.** FORM needs ∇g. For implicit/black-box LSFs the gradient may be hard ("is there any way I can calculate the gradient?").
13. **Inverse transformation U→X is the expensive part** for nonlinear transformations (solving nonlinear equations, Newton–Raphson). The algorithm instead uses a **linearized** back-transformation X^linear. This adds error per iteration and may slow convergence, but it is cheap ("that's for efficiency").
14. **Case I** (jointly normal): linear transform, constant Jacobian, identical to FOSM ⇒ same design point and β for FOSM and FORM.
15. **Case II** (independent): U_i = Φ⁻¹(F_Xi(X_i)). Requires continuous, strictly increasing marginal CDFs. The Jacobian is diagonal, diag(f/φ). The proof uses the function-of-RV formula.
16. **Model uncertainty** (project): θ = R_test/R_model; bias = mean θ; variability = COV of θ; check independence from X. A more accurate model can **lower** reliability if introduced without recalibrating resistance factors (it removes hidden conservatism).

## A6. Formulas to USE (S10)

| Formula | Meaning | Validity / note |
|---|---|---|
| U = L⁻¹D_X⁻¹(X − μ_X), X = D_X L_X U + μ_X | standardization (Case I) | R = L Lᵀ; D_X = diag σ |
| ∇ᵤḡ(u) = ∇ₓg(x) J_{X,U} = ∇ₓg(x) D_X L_X | gradient in U-space | Case I (constant Jacobian) |
| α̂ = −∇ᵤḡᵀ/‖∇ᵤḡ‖ | unit normal toward failure | |
| **u⁽ⁱ⁺¹⁾ = (u⁽ⁱ⁾·α̂⁽ⁱ⁾)α̂⁽ⁱ⁾ + [ḡ(u⁽ⁱ⁾)/‖∇ᵤḡ(u⁽ⁱ⁾)‖] α̂⁽ⁱ⁾** | HL-RF update | **must know** |
| β⁽ⁱ⁾ = α̂⁽ⁱ⁾ᵀu⁽ⁱ⁾; β_HL = ‖u*‖ = α̂*·u* | index | |
| Convergence: \|ḡ(u⁽ⁱ⁾)/ḡ(u⁽¹⁾)\| ≤ ε₁ ; ‖u⁽ⁱ⁾ − (u⁽ⁱ⁾·α̂⁽ⁱ⁾)α̂⁽ⁱ⁾‖ ≤ ε₂ | on surface; u ∥ α̂ | |
| Linear ḡ(u) = b₀ + bᵀu: **u* = (b₀/‖b‖)(−b/‖b‖), β_HL = b₀/‖b‖** | one-step solution | |
| β_Cornell = μ_Z/σ_Z; linear: (a₀ + aᵀμ_x)/√(aᵀC_x a) | Cornell | |
| β_MVFOSM = g(μ_x)/√(∇g(μ_x) C_x ∇g(μ_x)ᵀ) | linearize at mean | slide 05a p. 65 omits the √ (typo); 05b p. 1 is correct |
| β_HL = ∇g(x*)(μ_x − x*)/√(∇g(x*) C_X ∇g(x*)ᵀ) | FOSM at x* | |
| R–S: β = (μ_R − μ_S)/√(σ_R² + σ_S²), P_f = Φ(−β) | exact if R, S jointly normal | with correlation add −2ρσ_Rσ_S |
| **P_FORM = Φ(−β)** | half-space | exact if LSF linear in U |
| **Breitung: P_f ≈ Φ(−β) Π_{i=1}^{n−1}(1 + βκ_i)^{−1/2}** | SORM | κ_i > 0 ⇒ convex failure domain ⇒ P_SORM < P_FORM; valid for βκ_i > −1 |
| Hohenbichler–Rackwitz: Φ(−β) Π(1 + [φ(β)/Φ(−β)]κ_i)^{−1/2} | SORM variant | more accurate for moderate β |
| Tvedt (1990): exact integral formula | SORM exact for paraboloid | do **not** memorize |
| Series (polygon): P = 1 − Φ_m(b, Γ), Γ = [α̂_i·α̂_j] | | |
| Sphere: P = 1 − χ²_n(β²) | | |
| Case I: U = (D_X L_X)⁻¹(X − μ_X) | jointly normal | |
| Case II: **U_i = Φ⁻¹(F_Xi(X_i)), X_i = F_Xi⁻¹(Φ(U_i))**, J_{U,X} = diag f_Xi(x_i)/φ(u_i) | independent, non-normal | CDFs continuous & strictly increasing |

**Do NOT memorize (stated or implied):** the derivation of the HL-RF update; the proofs of the multinormal properties; Tvedt's formula; β_GSM; Hermite higher-moment indices ("just to give you idea"); the general nonlinear-transformation formulas for μ_{X^linear} and C_{X^linear}.

## A7. Slide/transcript inconsistencies to handle in the app (S10)
- 05a p. 58: P_F^{Ad-hoc} = 0.0945 (slide) vs "0.0941" (transcript mis-transcription). Use **0.0945**.
- 05a p. 65: β_MVFOSM and β_FOSM printed **without the square root** in the denominator; corrected in 05b p. 1.
- 05a p. 65 vs 05b p. 1: the u* expression changed. 05b p. 1 writes "u* = ‖u‖ = −∇ᵤḡ(u*)u*/‖∇ᵤḡ(u*)‖", which is a notation slip (it is β = α̂·u*).
- 05b p. 17: both convergence tolerances are written ε₁ (05a uses ε₁, ε₂).
- 05a p. 59 calls the algorithm "iHL-RF" (improved HL-RF with step-size control). It was never explained, so treat it as HL-RF.
- In the 05a p. 60 table, the "∇g(u_i)" column = α̂ (normalized, negated) and the β_i column = ‖u⁽ⁱ⁺¹⁾‖ (see A4.2).

## A8. Exam-style questions (S10) — with answers

1. **You are given μ_X and C_X only (no distributions) and asked for P_f "using FORM". What can you compute?** — Only β_HL (and the design point) via HL-RF. FORM needs the full joint distribution, so P_f cannot be computed. Φ(−β_HL) is only an "ad-hoc" value, true only if X is jointly normal **and** g is linear.
2. **Two engineers solve g = R − S with X = (R, S) and X = (S, R). Which results differ?** — u* and α̂ (ordering-dependent Cholesky). x*, β_HL and γ are the same.
3. **Why does HL-RF converge in one iteration for a linear LSF?** — The update is the exact closed-form solution of the linearized problem. If ḡ is linear, the linearization is exact: u⁽¹⁾ = (b₀/‖b‖)(−b/‖b‖) = u*.
4. **Three LSFs share the same design point and β_HL; one is concave toward the origin, one flat, one convex. Rank P_f.** — Curving toward the origin (larger failure domain) has the largest P_f; flat equals Φ(−β); curving away has the smallest. This is "lacks comparability".
5. **Name the two sources (prof's "two things") of FORM error. When is FORM exact?** — Nonlinearity of g in X-space, and non-normality of X (nonlinear transformation). Both feed the nonlinearity of ḡ in U-space. Exact when ḡ is linear in U (e.g. linear g with jointly normal X).
6. **For jointly normal X, compare u* and β from FOSM-HL and FORM.** — Identical: the transformation is the same linear one, with a constant Jacobian. The only difference is that Φ(−β) is now justified as a FORM estimate.
7. **For non-normal X, is u\*_FORM equal to u\*_HL?** — No. Same algorithm, but in a different U-space (probability transformation vs standardization).
8. **Show that U = Φ⁻¹(F_X(X)) ~ N(0,1).** — F_U(u) = P[Φ⁻¹(F_X(X)) ≤ u] = P[F_X(X) ≤ Φ(u)] = P[X ≤ F_X⁻¹(Φ(u))] = F_X(F_X⁻¹(Φ(u))) = Φ(u). Or with the PDF formula: f_U(u) = f_X(x)|dx/du| = f_X(x)·φ(u)/f_X(x) = φ(u). Requires F_X continuous and strictly increasing.
9. **Why work in the standard normal space at all?** — Rotational symmetry and exponential decay. Probability content of simple sets is known in closed form from β alone (half-space → Φ(−β), FORM), from β and κ_i (paraboloid → SORM), from {b_k, α̂_k} (polygon → series system) and from β (sphere → χ²).
10. **A colleague says "I used SORM". What do you ask?** — "Which SORM?" (Breitung, Hohenbichler–Rackwitz, Tvedt; curvature-fitting vs point-fitting vs gradient-based). And how was the error checked (e.g. against MCS)?
11. **The HL-RF first iteration from the mean gives a distance 1.091 in the g = ½X₂² − X₁ example. What is this number?** — β_MVFOSM (linearization at the mean).
12. **Project concept:** A new shear model has mean θ = 1.00 and COV 0.10, versus the code model's mean θ = 1.25 and COV 0.20. Should the code adopt it as is? — Not without reliability analysis and recalibration of the resistance factor φ. The code model's bias provides hidden safety margin, and swapping models with the same φ can lower β below the target. A better model only gives economic benefit after recalibration.
13. **What does a trend of θ vs X_i mean?** — The model fails to capture the effect of X_i. θ is then not independent of X, which violates the project assumption. The fix is R_updated = θ(X)·R_model.

---

# PART B — SESSION 11 (~2026-11-24) — NO TRANSCRIPT

## B1. Topics actually covered (reconstructed)

Evidence: S10 ended at 05b p. 23 (Case II), with the professor saying "Let me see case three". S12 opens with: "last lecture, we started talking about like Monte Carlo simulation … we talk about like a stochastic sampling because if we want to use Monte Carlo method, we need to be able to like generate random samples … **in the end of our last lecture, and we we stopped here. And basically, what I said is, till this point, you know how to [generate] random samples here, and you know like how to estimate the probability failure?**" S12 then restarts from the crude-MC indicator-function derivation (06 pp. 39–40). So S11 most likely covered **05b pp. 24–45 + 06 pp. 1–35, probably reaching the CMC slides 06 pp. 36–40** (concept of counting failures), which S12 then re-derived in depth.

| # | Topic | Slides |
|---|---|---|
| 1 | (Example) FORM with **X₁ Gumbel, X₂ lognormal, independent** ("AI-solutions") | 05b p. 24 |
| 2 | **Case III: Rosenblatt transformation** (1952; Hohenbichler & Rackwitz 1981) — ordering dependent; triangular Jacobian | 05b p. 25 |
| 3 | Side topic: **conditional CDF** F_{X2\|X1} | 05b p. 26 |
| 4 | **Case IV: Nataf** (marginals + correlation → approximate standard normal); ρ_Z from ρ_X; Liu & Der Kiureghian 1986 | 05b pp. 27–28 |
| 5 | **Linearization of the Nataf transformation**: equivalent mean a′_i, equivalent std b′_i (≡ Rackwitz–Fiessler equivalent normal), D′, μ′ | 05b pp. 29–30 |
| 6 | Examples: FORM with Gumbel/lognormal **correlated (Nataf)**; steel bar (a) jointly normal (b) R lognormal + P normal | 05b pp. 31–32 (labelled "AI-solutions") |
| 7 | **FORM as the most popular method**: efficiency (< 20 iterations), accuracy (low P_f), interpretability; byproducts | 05b p. 33 |
| 8 | **Importance measures**: α̂ (importance vector for U); γ (for X, skipped) | 05b p. 34 |
| 9 | **Parameter sensitivity**: ∂β/∂θ_g, ∂β/∂θ_f, ∂P_f/∂θ | 05b p. 35 |
| 10 | **Accuracy of FORM** + Der Kiureghian 1987 second-order error measure | 05b p. 36 |
| 11 | **SORM**: paraboloid at design point; curvature-fitting (Breitung 1984), point-fitting (Der Kiureghian et al. 1987), gradient-based; rotation P (Gram–Schmidt), A, A′, κ_i = eigenvalues of A′ | 05b pp. 37–44 |
| 12 | **Component reliability analysis: 5-step general procedure (JCSS)** | 05b p. 45 |
| 13 | New deck **06 Stochastic Sampling**: intro to simulation-based reliability; MCS vs FORM/SORM | 06 pp. 1–3 |
| 14 | Deterministic vs stochastic simulation; MCS workflow; real-world vs simulated data; "What is simulation?" | 06 pp. 4–10 |
| 15 | **Random number generation**: physical devices, tables, pseudorandom generators; **linear congruential generator**; MATLAB implementation; "ALWAYS use rand()" | 06 pp. 11–14 |
| 16 | Illustrative examples: dice, **value of π** | 06 p. 15 |
| 17 | Sampling from general distributions: **inverse transform** (definition, graphic, exponential, Weibull), **acceptance–rejection** (two versions) | 06 pp. 16–23 |
| 18 | **Gaussian sampling**: IT with Φ⁻¹, **Abramowitz–Stegun**, Acklam, **Box–Muller**, direct (np.random.normal) | 06 pp. 24–30 |
| 19 | **Random vectors**: multinormal via X = LZ + μ_X; dependent components via conditional PDFs; example f_{X,Y} = 8xy | 06 pp. 31–35 |
| 20 | (Probably, per the S12 recap) MCS-based reliability, MC estimator Ψ_n, crude MC indicator function, P̂_failure = K/N | 06 pp. 36–40 |

## B2. Nomenclature (S11) — professor's exact notation

| Concept | Professor's symbol / name | Notes |
|---|---|---|
| Rosenblatt transformation | **U₁ = Φ⁻¹(F_{X1}(X₁)), U₂ = Φ⁻¹(F_{X2\|X1}(X₂\|X₁)), …, U_n = Φ⁻¹(F_{Xn\|X_{n−1}…X₁}(X_n\|X_{n−1}…X₁))**; inverse X₁ = F_{X1}⁻¹(Φ(U₁)), X₂ = F_{X2\|X1}⁻¹(Φ(U₂), X₁), … | "Case (III) General Rosenblatt Transformation (1952, Hohenbichler and Rackwitz, 1981)"; "the transformation is ordering dependent" |
| Rosenblatt Jacobian | **[J_{U,X}]_ij** = (1/φ(u_i)) ∂F_{Xi\|…}/∂x_j for j < i; (1/φ(u_i)) f_{Xi\|…} for j = i; 0 for j > i | lower triangular |
| Conditional CDF | **F_{X2\|X1}(x₂\|x₁) = [∂F_{X1X2}(x₁,x₂)/∂x₁] / f_{X1}(x₁)**; F_{X1X2}(x₁,x₂) = ∫F_{X2\|X1}(x₂\|x₁)f_{X1}(x₁)dx₁ **≠ F_{X2\|X1}F_{X1}**; general k-dim formula | side topic |
| Nataf | **Case (IV)**, "NATAF"; **Z_i = Φ⁻¹(F_Xi(X_i))**, **R_Z** (correlation of Z), **ρ_{ZiZj}**, **f_X^{NATAF}(x) = φ_n(z; R_Z) Π f_Xi(x_i)/φ(z_i)**; J_{Z,X} = diag f_Xi/φ(z_i) | "(approximate) standard normal space"; "Tedious calculation can be avoided (Liu & Der Kiureghian 1986)" |
| Nataf → U | **U = L₀⁻¹Z**, **R_Z = R₀ = L₀L₀ᵀ**; **Z = L₀U, X_i = F_Xi⁻¹(Φ(Z_i))**; J_{U,X} = J_{U,Z}J_{Z,X} = L₀⁻¹ diag[f_i(x_i)/φ(u_i)]; J_{X,U} = diag[f_i(x_i)/φ(u_i)]⁻¹... printed as diag[f_i(x_i)/φ(u_i)]L₀ | slide writes φ(u_i); strictly φ(z_i) (see B7) |
| Linearized Nataf (equivalent normal) | **Z_i^linear = (X_i − a′_i)/b′_i**; **b′_i = φ(Φ⁻¹(F_Xi(X_i)))/f_Xi(X_i)**; **a′_i = X_i − b′_iΦ⁻¹(F_Xi(X_i))**; **U^linear = L₀⁻¹Z^linear = L₀⁻¹D′⁻¹(X − μ′)**; **D′ = diag(b′_i): "equivalent standard deviation matrix"**; **μ′ = (a′₁…a′_n)ᵀ: "equivalent mean vector"** | = Rackwitz–Fiessler equivalent-normal idea (σ′ = b′, μ′ = a′), but the slides do not use the name "Rackwitz–Fiessler" here; "the linearization [is] dependent on X_i" |
| Distributions in examples | **Gumbel** (= Extreme Type I, "extreme type one" in S10), **lognormal**, normal | |
| FORM byproducts | **design point (MPP)** "most probable combination of variables leading to failure"; measures of relative importance; sensitivities wrt deterministic parameters; sensitivities wrt distribution parameters | |
| Importance vector for U | **α̂** with **β − α̂ᵀU = 0**, **μ_{ḡL(U)} = β**, **σ²_{ḡL(U)} = α̂₁² + … + α̂_n² = 1**; **α̂ = −n = −∇ᵤḡ(u*)/\|∇ᵤḡ(u*)\|** | sign: positive = demand-type, negative = capacity-type |
| Importance vector for X | **"Gamma vector"** γ | "skipped" |
| Approximating tangent hyperplane | **ḡ_L(u) = ḡ(u*) + ∇ᵤḡ(u)\|_{u*}(u − u*)** | |
| Sensitivity parameters | **θ_g** (deterministic LSF parameters), **θ_f** (distribution parameters); **g(X, θ_g; θ_f) = 0, X ~ f_X(x; θ_f)**; transformation **U = T(X; θ_f)**; **J_{T,θf}** | |
| Sensitivity formulas | **∂β/∂θ_i = [1/‖∇ᵤḡ(u*, θ_g; θ_f)‖] ∂g(x*, θ_g; θ_f)/∂θ_i**; **∇_{θf}β = α̂ᵀJ_{T,θf}(x*; θ_f)**; **P_f(θ) = Φ(−β(θ))**, **∇_θ P_f = −φ(−β)∇_θβ** | "Chain rule" |
| FORM accuracy | "Exact for linear LS surface in the standard normal space"; "Lack of useful theoretical bounds" | |
| Second-order error measure | **(P_FORM − P_SORM)/P_SORM ≅ (1 + βκ̄)^{(n−1)/2} e^{−δ_k(n−1)/4} − 1**; **κ̄** = mean of principal curvatures; **δ_k** = c.o.v. of principal curvatures | Der Kiureghian et al. 1987 |
| SORM | **ḡ(u) ≅ g(u*) + ∇ᵤg(u)\|_{u*}(u − u*) + ½(u − u*)ᵀH(u)\|_{u*}(u − u*)**; **H** = Hessian; "paraboloid with the apex at the design point in the U-space" | |
| SORM variants | **Curvature-fitting SORM (Classical) = SORM-CF**; **Gradient-based SORM**; **Point-fitting SORM** | |
| Rotation | **v = Pu, u = Pᵀv = P⁻¹v** (P orthonormal, e.g. **Gram–Schmidt orthogonalization**); last row of P = **α** = (α₁ … α_n); **v\* = Pu\* = (0, …, 0, β)ᵀ**; ∇ḡ(u*)Pᵀ = (0, …, 0, −‖∇ḡ(u*)‖) | |
| Rotated quantities | **g̃(v)**; **v′ = (v₁ … v_{n−1})ᵀ**; **A = PH(u)\|_{u*}Pᵀ/‖∇ᵤg(u)\|_{u*}‖ = [[A′, a′],[a′ᵀ, a_nn]]** | |
| Paraboloid | **v_n = β + ½v′ᵀA′v′ = β + ½ΣΣA′_ij v_i v_j** | |
| Principal curvatures | **κ_i: principal curvatures ≜ eigenvalues of A′** ("eigenvalues of the Hessian of the failure surface") | |
| SORM index | **β_SORM** from P_SORM | slide formula is wrong (see B7) |
| JCSS procedure | "General Procedure: 5 Steps (JCSS)" | step 5 greyed out |
| Simulation | "Simulation-based Reliability Analysis"; "Stochastic sampling: outcomes of random experiments"; "Deterministic Simulation" vs "**Stochastic Simulation**" ("conducting random experiments on a model (rather [than] on the real system)"); "Statistical Data Analysis" | |
| MCS workflow | Probability Models → Random/Stochastic Sampling → (Sample Realizations) → **Numerical LSF Evaluation** → (Observations) → Statistical Data Analysis → Failure Probability | |
| RNG | "Random Number Generation"; physical devices; random number table (outdated); **pseudorandom (random) generator**; "**Linear congruential generator (most common)**" | |
| LCG | **x_{i+1} = mod(a x_i + c, m) = (a x_i + c) − m × floor((a x_i + c)/m)** [slide omits the /m]; **u_{i+1} = x_{i+1}/m**; given integers **a, c, m**; **seed number x₁**; **period p ≤ m**; x ~approx U(0, m), u ~approx U(0, 1) | MATLAB example a = 2⁷+1, c = 1, m = 2³⁵, x(1) = 13642, N = 100000 |
| Inverse transform | "**Inverse Transform (IT) Method**"; **R = F_X(X) ~ U(0,1)**; **X = F_X⁻¹(R)**; samples **r_k → x_k = F_X⁻¹(r_k)** | |
| Acceptance–rejection | "**Acceptance-Rejection Method**"; support **[a, b]**; **f_max = max f_X(x)**; **R_X ~ U(a, b)**, **R_f ~ U(0, f_max)**; accept **x_k = r_{X,k}** if **r_{f,k} ≤ f_X(r_{X,k})**; version 2: target **f(x)**, proposal **g(x)**, envelope constant **M** with f(x) ≤ Mg(x), acceptance probability **f(x)/(Mg(x))** | |
| Other methods listed | Alias method*, Composition method* (greyed), "Indirect approaches: e.g., sampling techniques for Gaussian RVs"; discrete RVs "Approach for general discrete RVs" (greyed) | * = not covered |
| Gaussian sampling | Method 1: IT with **Φ⁻¹(u)** ("very expensive due to inversion by iteration"); Method 2: **Abramowitz–Stegun Inverse Normal Approximation**; Method 3: **Box–Muller approach**; also "**Acklam's Method**"; "Direct Approach" (np.random.normal) | |
| A–S | h(u) = √(−ln(u²)) for 0 < u ≤ 0.5; h(u) = √(−ln((1−u)²)) for 0.5 ≤ u < 1; a₀ = 2.515517, a₁ = 0.802853, a₂ = 0.010328, b₀ = 1.0, b₁ = 1.432788, b₂ = 0.189269, b₃ = 0.001308 | "Preferred when the distribution tails are important as in reliability analysis" |
| Box–Muller | **U₁, U₂ s.i. ~ Unif(0,1)**; **X₁ = √(−2lnU₁) sin(2πU₂)**, **X₂ = √(−2lnU₁) cos(2πU₂)** ⇒ X₁, X₂ s.i. N(0,1); hint **V₁ = −lnU₁, V₂ = U₂**; **\|J_{V,X}\| = 1/(2π)** | "s.i." = statistically independent |
| Multinormal | **X = LZ + μ_X**, **C_X = LLᵀ** ("**LU decomposition**" on slide = Cholesky), **Z ~ N(0, 1)** ("**indirect approach**") | Here L is the Cholesky of the **covariance**, i.e. L = D_X L_X in FORM notation |
| Conditional PDF approach | f_X(x) = f_{X1}(x₁)f_{X2\|X1}(x₂\|x₁)⋯f_{Xn\|X1…X_{n−1}}; "**X₁, X₂\|X₁, …, X_n\|X₁…X_{n−1} are statistically independent**"; **x₁ = F_{X1}⁻¹(r₁), x₂ = F⁻¹_{X2\|X1}(r₂\|x₁), …** | sampling analogue of Rosenblatt |
| MC estimator (p. 37) | **Ψ(X)**, **Ψ_n = (1/n)ΣΨ(X_i)**, E[Ψ_n] = E[Ψ(X)], Var[Ψ_n] = (1/n)Var[Ψ(X)]; X_i "independent random vectors with PDFs identical to the PDF of X" | |
| Crude MC (pp. 39–40) | **CMC**; **I(x)** "zero-one indicator function" (1 if g(x) ≤ 0, 0 if g(x) > 0); **P_failure = ∫I(x)f_X(x)dx = E[I(x)]**; **failure counter K = Σ I(x_i)**; **P̂_failure = Ê[I(x)] = (1/N_sample)Σ I(x_i)**; **p_i = I(x_i)**; P̂_failure = (1/N)Σp_i | Ψ is reused for the MC estimator (different from Ψ in SORM) |

## B3. Evaluation signals (S11)

No transcript exists, so there are no verbal signals. Indirect signals:
- **"AI - solutions" boxes** on 05b pp. 22, 24, 31 (FORM examples: jointly normal; Gumbel + lognormal independent; Gumbel + lognormal with Nataf). In S10 he said: "I don't have a solution here. I said we have AI solution … **you can try to use AI to get the solution, and you can check whether AI is able to [do] FORM for this problem**." → These examples were not solved by hand in class. Solutions were AI-generated and probably posted. A full non-normal/Nataf FORM iteration is unlikely in a < 1 h quiz, but the setup (which transformation, which Jacobian) is fair game.
- "**Importance vector for X (Gamma vector, skipped)**" (05b p. 34) → γ is not examinable.
- Greyed-out items (= not covered): JCSS step 5 "Conduct sensitivity analysis"; Alias method*, Composition method*, discrete-RV approach. Acceptance–rejection carries an asterisk but is **not** greyed and has two full slides, so it was taught.
- "**'ALWAYS' use the built-in function rand()**" (06 p. 13, red caps) — explicit recommendation: never implement your own LCG in practice; "NUMBER THEORY has shown only a few combinations (m, a, c, L) produce satisfactory results."
- "Show:" exercise boxes (06 p. 21 exponential & Weibull, p. 25 Box–Muller) and "Proof:" left blank (06 p. 17) → derivations done or assigned on the board. These are short "show that" derivations, a plausible quiz format.
- Recap signal from S12 (opening): "till this point, you know how to [generate] random samples … and you know like how to estimate the probability failure? Practically, many of us will stop here … since we are here taking this course, we should not be satisfied here. Like we need to know more … what's the advantage? What's the problem?" And: "**if you are going to use like a true Monte Carlo, don't bother. Don't try to move from the original space to the standard normal space.**" and "if you write your work … [you must say] what do you mean by random? Following what kind [of] distribution?"

## B4. Worked problems / examples (S11)

### B4.1 FORM, X₁ Gumbel, X₂ lognormal, independent (05b p. 24, "AI-solutions")
**Given:** g = ½X₂² − X₁; μ_X = (100, 20); C_X = diag(400, 25) (independent). X₁ ~ Gumbel (mean 100, σ 20), X₂ ~ lognormal (mean 20, σ 5). **Find:** design point, β, P_f by FORM.
**Method:** Case II. U_i = Φ⁻¹(F_Xi(X_i)); J_{X,U} = diag φ(u_i)/f_Xi(x_i), recomputed every iteration; HL-RF update in U.
Parameters: Gumbel α_n = π/(σ√6) = 0.06413, u_n (mode) = μ − 0.5772/α_n = 91.00; lognormal ζ = √ln(1 + 0.25²) = 0.2462, λ = ln20 − ζ²/2 = 2.9654.
**[verified] Answer:** x* ≈ (106.0, 14.56), u* ≈ (0.476, −1.166), α̂* ≈ (0.378, −0.926), **β_FORM ≈ 1.259, P_FORM ≈ 0.104**. SORM-Breitung ≈ 0.108 (κ ≈ −0.055, slightly concave failure domain). MCS ≈ 0.109.
**Traps:**
- Starting at x⁽⁰⁾ = μ_X gives **u⁽⁰⁾ ≠ 0** (≈ (0.177, 0.123)), because for skewed marginals the mean ≠ median. Φ⁻¹(F(μ)) ≠ 0.
- Compare with the normal assumption (independent normals): β = 1.129, P_f = 0.129. Distribution type changes the answer even with identical (μ, σ). This is the point of "lacks completeness".
- Here α̂ signs are interpretable (independent): X₁ demand (+0.38), X₂ capacity (−0.93); X₂ dominates (α̂₂² ≈ 0.86).

### B4.2 FORM, Gumbel + lognormal, correlated ρ = 0.5 via Nataf (05b p. 31, "AI-solutions")
**Given:** same marginals; C_X = [[400, 50],[50, 25]] (ρ_X = 0.5). **Find:** design point, β, P_f by FORM using NATAF.
**Method:** find ρ₀ = ρ_{Z1Z2} from ρ_X (integral or Liu–Der Kiureghian formulas); R₀ = L₀L₀ᵀ; U = L₀⁻¹Z, Z_i = Φ⁻¹(F_Xi(X_i)); J_{X,U} = diag(φ(z_i)/f_i(x_i))L₀; HL-RF.
**[verified] Answer:** ρ₀ ≈ 0.512 (slightly > 0.5, as expected for non-normal marginals). x* ≈ (92.08, 13.57), u* ≈ (−0.270, −1.529), **β ≈ 1.553, P_FORM ≈ 0.060** (SORM ≈ 0.0635; MCS ≈ 0.0646).
**Trap:** positive correlation between the demand X₁ and the capacity term X₂ **raises** β (1.259 → 1.553) here. The Nataf correlation ρ₀ ≠ ρ_X.

### B4.3 Steel bar FORM (05b p. 32) — (a) jointly normal, (b) R lognormal and P normal
See A4.2 for the verified numbers: (a) β = 2.506, P_f = 6.10×10⁻³; (b) Nataf ρ₀ ≈ 0.250, β = 2.556, P_FORM = 5.30×10⁻³ (MCS 4.98×10⁻³).
Concept: the lognormal R (bounded at 0, skewed right) has a lighter lower tail than the normal with the same μ, σ, so the capacity is less likely to be very low, giving a slightly higher β.

### B4.4 Inverse transform — exponential (06 pp. 19–21)
F(x) = 1 − e^{−λx}, x ≥ 0 ⇒ x = F⁻¹(u) = −(1/λ)ln(1 − u), **or X = −(1/λ)ln(u)**, because 1 − U ~ U(0,1). Python with λ = 1.5, 10⁵ samples, histogram vs true PDF λe^{−λx}.
"Show: V₁ = −lnU₁ ~ Exp(λ = 1)": P[V₁ ≤ v] = P[U₁ ≥ e^{−v}] = 1 − e^{−v}.

### B4.5 Inverse transform — Weibull (06 p. 21)
CDF F = 1 − e^{−(x/α)^β}. **Correct sampler: X = α(−ln(1 − U))^{1/β}.** The slide prints the exponent as β, which is a typo. Show: P[X ≤ x] = P[−ln(1−U) ≤ (x/α)^β] = 1 − e^{−(x/α)^β}.

### B4.6 Acceptance–rejection (06 pp. 22–23)
Version 1 (bounded support [a, b], f_max): draw r_X ~ U(a, b) and r_f ~ U(0, f_max); accept if r_f ≤ f_X(r_X). Acceptance rate = 1/[f_max(b − a)].
Version 2 (example): target f(x) = 3x² on [0, 1], proposal g(x) = 1 (uniform), envelope M = 3 (max of f). Acceptance probability f/(Mg) = x². Algorithm: propose X ~ U(0,1), U ~ U(0,1), accept if U ≤ X². Overall efficiency 1/M = 1/3.
Intuition (06 p. 22): "for a certain x, the higher f_X(x), the higher probability that is simulated".

### B4.7 Value of π / dice (06 p. 15)
Dice: A = ROUNDUP(6·RAND(), 0). π: (X, Y) = (2·rand() − 1, 2·rand() − 1); π ≈ 4·(#points with X² + Y² ≤ 1)/N. This is the same "count the fraction" logic as P̂_f = K/N.

### B4.8 Box–Muller derivation (06 pp. 25–27)
Hint V₁ = −lnU₁ ~ Exp(1), V₂ = U₂ ~ U(0,1). Then X₁² + X₂² = 2V₁ and X₁/X₂ = tan(2πV₂). |J_{V,X}| = det[[x₁/(…), …]] = 1/(2π).
f_{X1X2} = f_{V1V2}|J_{V,X}| = e^{−v₁}·1·(1/2π) = (1/2π)e^{−(x₁²+x₂²)/2} = φ(x₁)φ(x₂) ⇒ independent N(0,1).
To get N(μ, σ): X = μ + σZ (code example μ = 1, σ = 1.5).

### B4.9 Multinormal vector (06 p. 31)
Simulate Z ~ N(0, I); C_X = LLᵀ; X = LZ + μ_X. Using the 05a example (C_X = [[400, 50],[50, 25]]): L = [[20, 0],[2.5, 4.33]], i.e. D_X L_R with L_R = [[1, 0],[0.5, 0.866]].

### B4.10 Dependent non-normal vector by conditional PDFs (06 pp. 33–35)
f_{X,Y}(x, y) = 8xy, 0 < y < x < 1.
Step 1: f_X(x) = ∫₀ˣ8xy dy = 4x³, F_X = x⁴ ⇒ **X = U₁^{1/4}**.
Step 2: f_{Y|X} = 8xy/4x³ = 2y/x², F_{Y|X} = y²/x² ⇒ **Y = x√U₂**.
Check: f_Y(y) = ∫_y¹8xy dx = 4y(1 − y²). Python with seed 42, n = 20000, scatter below y = x.
Concept: this is the sampling counterpart of the Rosenblatt transformation (sequential conditionals).

### B4.11 Abramowitz–Stegun vs Acklam (06 pp. 24–26)
Rational approximation of Φ⁻¹. The slide claims "error < 10e-5", but its own plot shows an absolute error up to ~4–5×10⁻⁴ (the classical A&S 26.2.23 bound is 4.5×10⁻⁴). Acklam is ~10⁻⁹. Library implementations use the inverse complementary error function.

## B5. Conceptual key points & misconceptions (S11)

1. **The four transformation cases** — know which applies when:

   | Case | Information available | Transformation | Exact? |
   |---|---|---|---|
   | I | X jointly normal (μ_X, C_X) | linear U = (D_X L_X)⁻¹(X − μ_X) | exact; same as FOSM |
   | II | independent, any marginals | U_i = Φ⁻¹(F_Xi(X_i)) | exact (nonlinear) |
   | III | **full joint distribution** (dependent) | **Rosenblatt** via conditional CDFs | exact, but **ordering dependent** |
   | IV | **marginals + correlation matrix only** | **Nataf** (Gaussian copula assumption, ρ_Z from ρ_X) | **approximate** (the joint is assumed Nataf) |

2. **Rosenblatt ordering dependence.** Different orderings give different U-spaces and possibly different FORM answers (unlike the Case I remark for HL, where β was invariant). For a nonlinear transformation the linearization in each U-space differs, so β_FORM can differ with ordering. This is a known practical drawback.
3. **Conditional CDF misconception:** F_{X1X2}(x₁, x₂) ≠ F_{X2|X1}(x₂|x₁)F_{X1}(x₁). The correct relation is F_{X1X2} = ∫F_{X2|X1}f_{X1}dx₁, or F_{X2|X1} = (∂F_{X1X2}/∂x₁)/f_{X1}.
4. **Nataf ρ₀ ≠ ρ_X.** The correlation in Z-space must be solved from an integral equation. "Tedious calculation can be avoided (Liu & Der Kiureghian 1986)" via empirical formulas. Nataf assumes the dependence is Gaussian in Z (i.e. a Gaussian copula). The resulting joint PDF is an approximation of the true joint.
5. **Linearized Nataf = equivalent normal (Rackwitz–Fiessler).** At the current point x_i, replace each non-normal X_i by a normal with the same CDF and PDF there: b′_i = φ(Φ⁻¹(F(x_i)))/f(x_i), a′_i = x_i − b′_iΦ⁻¹(F(x_i)). Then U^linear = L₀⁻¹D′⁻¹(X − μ′) has the same form as the Case I transformation, with μ′ and D′ updated each iteration ("dependent on X_i").
6. **The Jacobian is constant only in Case I.** Otherwise it must be recomputed at each iteration (05b p. 16).
7. **FORM's popularity** rests on three things: efficiency (< 20 iterations), accuracy (especially for low P_f, where probability mass concentrates near the MPP), and interpretability (byproducts). Plus the byproducts themselves: MPP, importance measures, parameter and distribution sensitivities, all obtained without re-running the analysis.
8. **α̂ interpretation:** α̂_i² = fraction of the variance of the linearized LSF due to U_i (Σα̂_i² = 1). Sign: + demand-type, − capacity-type, given α̂ = −∇ḡ/‖∇ḡ‖ points toward failure. Caveat: with correlated variables U_i ≠ X_i (see A4.1), so the X-space importance needs γ (skipped).
9. **Sensitivity.** Deterministic parameters enter only through g at x*. Distribution parameters enter through the transformation T(x*; θ_f). Then chain rule: ∂P_f/∂θ = −φ(β)∂β/∂θ.
10. **FORM accuracy (05b p. 36):** exact for a linear LS surface in U; error from LS nonlinearity in X, from transformation nonlinearity / non-normality of X, and poor accuracy in high dimension; no useful theoretical bounds. Der Kiureghian's measure shows the FORM/SORM relative difference grows with βκ̄ and with n.
11. **SORM:** paraboloid with apex at u*. Rotate so that v_n is along α̂ (v* = (0, …, 0, β)). Drop the higher-order terms (a′, a_nn). κ_i are the eigenvalues of A′ = curvatures of the failure surface at u*. Breitung: P ≈ Φ(−β)Π(1 + βκ_i)^{−1/2}. **SORM corrects only the curvature at the design point.** It needs the Hessian (expensive) and still does not fix multiple design points or far-field behaviour. Curvature-fitting uses the exact κ_i from the Hessian; point-fitting fits the paraboloid to points on the surface near u* (Der Kiureghian et al. 1987).
12. **Sign of κ:** κ_i > 0 when the failure domain is convex (surface curves away from the origin) ⇒ P_SORM < P_FORM; κ_i < 0 ⇒ P_SORM > P_FORM. Breitung breaks down when βκ_i ≤ −1.
13. **JCSS 5 steps:** (1) define the limit-state (performance) function; (2) specify the time reference (one year or design lifetime*); (3) identify basic random variables and develop probabilistic models; (4) compute β and/or P_f with carefully selected methods; (5) sensitivity analysis (greyed). *The time reference matters for (i) the probabilistic models of time-varying variables (wind, snow) and (ii) the comparison with the target reliability level.
14. **Why simulation (06 p. 2):** direct integration is "intimidating multifold integration". MCS: accuracy (no linearization of the LSF, no standard normalization of the RVs, quantification of the error in the estimate) and efficiency ("**the convergence rate is independent of the dimension of the random variable space**"). FORM/SORM: lack of accuracy for non-Gaussian spaces and highly nonlinear LSFs; lack of error quantification.
15. **Simulation definitions:** deterministic simulation = conducting experiments on a model rather than the real system. Stochastic simulation = conducting **random** experiments on a model, giving observations analysed statistically.
16. **RNG trade-offs:**
    - physical devices: truly random, not periodic, not controllable or repeatable, need maintenance, time-consuming;
    - tables: not truly random, space-consuming;
    - pseudorandom: efficient, periodic and correlated, **repeatable → suitable for comparison**.
    The seed controls repeatability. The period is p ≤ m.
17. **IT method requires** F_X continuous and monotonically increasing with an obtainable inverse. If F⁻¹ has no closed form (e.g. Gaussian), use an approximation (A–S, Acklam), a special method (Box–Muller) or acceptance–rejection.
18. **Acceptance–rejection** needs only the PDF (no CDF inverse) and a bounding envelope. Efficiency = 1/M (or 1/(f_max(b − a))), so it is wasteful if the envelope is loose.
19. **A–S is "preferred when the distribution tails are important, as in reliability analysis"** (cheap and accurate, unlike Φ⁻¹ by iteration, which is "very expensive").
20. **Multinormal sampling uses the Cholesky factor of the covariance.** FORM's U = (D_X L_X)⁻¹(X − μ_X) is the inverse of the same map (L_cov = D_X L_corr). Common confusion: the slide calls it "LU decomposition".
21. **Dependent non-normal vectors:** sample sequentially from conditional CDFs (the X₁, X₂|X₁, … are statistically independent). This is the sampling twin of Rosenblatt.
22. **(S12 recap)** For crude MCS, stay in the original X-space. No transformation is needed.

## B6. Formulas to USE (S11)

| Formula | Note |
|---|---|
| Case II: U_i = Φ⁻¹(F_Xi(X_i)); X_i = F_Xi⁻¹(Φ(U_i)); J_{X,U} = diag φ(u_i)/f_Xi(x_i) | recomputed each iteration |
| Rosenblatt: U₁ = Φ⁻¹(F_{X1}(X₁)), U_k = Φ⁻¹(F_{Xk\|X1…X_{k−1}}) | know the structure, not the Jacobian |
| F_{X2\|X1}(x₂\|x₁) = [∂F_{X1X2}/∂x₁]/f_{X1}(x₁) | side topic |
| Nataf: Z_i = Φ⁻¹(F_Xi(X_i)), R_Z = L₀L₀ᵀ, U = L₀⁻¹Z; X_i = F_Xi⁻¹(Φ(Z_i)), Z = L₀U | ρ_Z from ρ_X (integral or Liu–DK table) — do not memorize the integral |
| Equivalent normal: b′ = φ(Φ⁻¹(F(x)))/f(x), a′ = x − b′Φ⁻¹(F(x)); U^lin = L₀⁻¹D′⁻¹(X − μ′) | useful for hand FORM with non-normal X |
| Linearized LSF: ḡ(u) ≈ ‖∇ᵤḡ(u*)‖(β − α̂ᵀu); P_FORM = Φ(−β) | |
| Importance: Σα̂_i² = 1; sign + demand / − capacity | |
| ∂β/∂θ_g = (∂g(x*)/∂θ_g)/‖∇ᵤḡ(u*)‖; ∂β/∂θ_f = α̂ᵀ∂T(x*; θ_f)/∂θ_f; ∂P_f/∂θ = −φ(β)∂β/∂θ | |
| Breitung: P_SORM ≈ Φ(−β)Π(1 + βκ_i)^{−1/2}, κ_i = eig(A′), A = PHPᵀ/‖∇ᵤḡ(u*)‖ | |
| β_SORM = −Φ⁻¹(P_SORM) = Φ⁻¹(1 − P_SORM) | slide typo, see B7 |
| LCG: x_{i+1} = mod(a x_i + c, m), u = x/m, period ≤ m | |
| IT: x_k = F_X⁻¹(r_k); exponential x = −ln(1 − u)/λ (or −ln(u)/λ); Weibull x = α(−ln(1 − u))^{1/β} | |
| A–R: accept if r_f ≤ f_X(r_X) (or U ≤ f(x)/(Mg(x))) | |
| Box–Muller: X₁ = √(−2lnU₁)sin(2πU₂), X₂ = √(−2lnU₁)cos(2πU₂); N(μ, σ): μ + σZ | |
| Multinormal: X = LZ + μ_X, C_X = LLᵀ | |
| Conditional sampling: x₁ = F_{X1}⁻¹(r₁), x₂ = F⁻¹_{X2\|X1}(r₂\|x₁), … | |
| CMC: P̂_failure = (1/N)ΣI(x_i) = K/N | details belong to S12 |

**Not to memorize:** Rosenblatt Jacobian entries; the Nataf ρ_Z integral; Tvedt's formula; the full SORM rotation algebra (P, A, a′, a_nn); Der Kiureghian's error-measure formula (know only the trend); the A–S constants; the Box–Muller Jacobian determinant algebra (know the idea and the result).

## B7. Slide errors / inconsistencies (S11) — the app must not copy these
1. **05b p. 38 (SORM):** "β_SORM = Φ(1 − P_SORM)" ✗ → correct: **β_SORM = Φ⁻¹(1 − P_SORM) = −Φ⁻¹(P_SORM)**.
2. **06 p. 21 (Weibull):** "X = α(−ln(1−U))^β" ✗ → correct: **X = α(−ln(1−U))^{1/β}** for CDF 1 − e^{−(x/α)^β}.
3. **06 p. 12 (LCG):** "(ax_i + c) − m × floor(ax_i + c)" ✗ → **m × floor((ax_i + c)/m)**.
4. **06 p. 24:** A–S "error < 10e-5" vs. its own plot showing ~4–5×10⁻⁴ max abs error (the classical bound is 4.5×10⁻⁴).
5. **06 p. 31:** "LU decomposition of C_X, i.e. C_X = LLᵀ" → this is the **Cholesky** decomposition.
6. **05b p. 28:** J_{U,X} = L₀⁻¹ diag[f_i(x_i)/φ(u_i)] — strictly the φ should be evaluated at z_i (= Φ⁻¹(F_i(x_i))), not u_i, when R₀ ≠ I.
7. **05b p. 9:** "prabolic set" (typo).
8. **estudio/S11** errors: it says the example g is "½X₂ − X₁ (linear)", but it is **½X₂² − X₁**. Its claims that "the professor emphasizes …" for S11 are fabricated (no transcript exists). estudio/S10 also calls Φ(−β_HL) "FORM", whereas for that example (second moments only) the professor calls it "ad-hoc".

## B8. Exam-style questions (S11) — with answers

1. **You know the marginals of X₁ (Gumbel) and X₂ (lognormal) and their correlation coefficient, but not the joint PDF. Which transformation do you use, and is it exact?** — Nataf (Case IV). Approximate: it assumes a Gaussian dependence structure (Z jointly normal with ρ_Z ≠ ρ_X). Rosenblatt would need the full joint/conditional CDFs.
2. **Name the condition under which Case II (U_i = Φ⁻¹(F_Xi(X_i))) is valid.** — Statistically independent X_i with continuous, strictly increasing marginal CDFs.
3. **True/False: the Rosenblatt transformation gives the same FORM β for any ordering of the variables.** — False. It is ordering dependent, so the U-space and the FORM linearization differ.
4. **In FORM with non-normal X, why must the Jacobian be recomputed every iteration, while in Case I it is constant?** — The transformation is nonlinear for non-normal X, so its derivative depends on the current point. Case I is linear, with J = (D_X L_X)⁻¹.
5. **FORM gives α̂* = (−0.71, +0.70) for X = (R, P). Interpret.** — R is capacity-type (negative) and P is demand-type (positive). They contribute ≈ 51 % and ≈ 49 % of the variance of the linearized LSF (0.71², 0.70²). Caveat: with correlated variables the U–X mapping is mixed, so use γ.
6. **β_FORM = 2.5 and the principal curvatures are all positive. Is P_SORM larger or smaller than Φ(−2.5)? Which SORM formula would you quote?** — Smaller: a convex failure domain has less probability content than the half-space. Breitung: Φ(−β)Π(1 + βκ_i)^{−1/2}. Say which SORM (Breitung / Hohenbichler–Rackwitz / Tvedt).
7. **Give two reasons FORM is the "most popular" reliability method, and one fundamental weakness.** — Efficient (< 20 iterations), accurate for small P_f, interpretable byproducts (MPP, importance, sensitivities). Weakness: no useful error bound; error from nonlinearity, non-normality and high dimension.
8. **∂β/∂μ_P = −0.048 per kN and ∂β/∂f_u = 0.018 per MPa. How does P_f change if f_u increases by 10 MPa (β = 2.506)?** — Δβ ≈ 0.18 ⇒ P_f goes from Φ(−2.506) = 6.1×10⁻³ to Φ(−2.687) ≈ 3.6×10⁻³. Linear estimate: ΔP_f ≈ −φ(2.506)(0.18) ≈ −3.1×10⁻³; exact ≈ −2.5×10⁻³.
9. **Derive a sampler for Exp(λ) by the inverse transform, and explain why −ln(U)/λ also works.** — u = 1 − e^{−λx} ⇒ x = −ln(1 − u)/λ. Since 1 − U ~ U(0,1), −ln(U)/λ has the same distribution.
10. **Correct the Weibull sampler on the slide.** — X = α(−ln(1 − U))^{1/β}.
11. **For f(x) = 3x² on [0, 1] with a uniform proposal, what is the acceptance probability per candidate and the overall acceptance rate?** — f/(Mg) = x² with M = 3. Overall rate = 1/M = 1/3.
12. **Why is a pseudorandom generator preferred over a physical one for engineering MCS, despite not being truly random?** — It is efficient and repeatable (same seed gives the same stream), so results can be compared and debugged. Physical RNGs are not repeatable and need maintenance. Drawback: periodic (p ≤ m) and correlated.
13. **How do you generate X ~ N(μ_X, C_X) from independent N(0,1) samples? Relate to the FORM transformation.** — Cholesky C_X = LLᵀ, X = LZ + μ_X. In FORM notation L = D_X L_X, so U = (D_X L_X)⁻¹(X − μ_X) is the inverse map.
14. **f_{X,Y} = 8xy on 0 < y < x < 1: give the sampling algorithm.** — X = U₁^{1/4} (F_X = x⁴), then Y = X√U₂ (F_{Y|X} = y²/x²).
15. **Why does the MCS convergence rate being "independent of the dimension" matter versus FORM/SORM?** — In high dimension FORM loses accuracy (and SORM needs n − 1 curvatures and the Hessian), whereas the MCS estimator's variance depends only on N and P_f. MCS also needs no linearization, no transformation and quantifies its own error.
16. **Why is Abramowitz–Stegun preferred over Φ⁻¹ by iteration in reliability sampling?** — Much cheaper, with small error, and it stays accurate in the tails, which control small P_f.

---

# PART C — Cross-session summary for the app

- **Exam logistics (only source: S10, 2:01:26–2:04:18):** final on **Dec 18, 2026** (university schedule; the department refused to move it to the last lecture). **< 1 hour**, "**more like a quiz**", "much, much less intense", aim: "carry some basic concepts with you". Followed by ~2 h of **project presentations** the same day ("I want to have them together"). First year with a final exam. Nothing said about formula sheet, calculator, tables or open/closed book.
- **His stated priority:** ideas and differences between methods and "where they come from" over algorithmic details ("as a learning outcome, I don't think [the details are] important").
- **Highest-probability quiz items from S10–S11:**
  1. can/cannot use FORM given only moments (→ only β_HL; Φ(−β_HL) is "ad-hoc");
  2. the two error sources of FORM and when FORM is exact;
  3. what HL fixes and its two limitations (completeness, comparability);
  4. ordering dependence (u*, α̂ vs x*, β, γ);
  5. which transformation for which information (Cases I–IV; Rosenblatt vs Nataf);
  6. HL-RF update rule, the two convergence conditions, one-step convergence for a linear LSF;
  7. proof that Φ⁻¹(F_X(X)) ~ N(0,1) (and its inverse, the IT method);
  8. α̂ sign/magnitude interpretation;
  9. SORM idea (curvature; Breitung) and "which SORM?";
  10. why the standard normal space (5 properties ↔ FORM, SORM, series system);
  11. IT / A–R / Box–Muller / Cholesky sampling;
  12. pseudorandom properties (seed, period, repeatability);
  13. MCS vs FORM/SORM pros and cons;
  14. the project concept: model uncertainty θ, bias, and not swapping code models without recalibration.
