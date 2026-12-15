# S06 (2026-10-06) and S07 (2026-10-13) — Deep analysis for final-exam preparation

Course: CIV E 779 Structural Reliability (Fall 2026), Prof. Yong Li.
Sources read in full: transcripts `S06_20261006Random_Vectors_and_Statistical_Moments.txt` and `S07_20261013_a_Fundamentals_of_Probability_and_Reliability.txt`; slides `03_Random_Vector.pdf` pp. 13–100 (assigned 20–100; pp. 13–19 checked because the S06 opening recaps them) and `04_Structural_Reliability_Basics.pdf` pp. 1–30 (assigned 1–28; 29–30 checked to see where S07 stopped). Third-party notes in `estudio/S06`, `estudio/S07` used only as cross-check (one error found, see §S06-3).

Timestamp convention: Otter.ai only stamps speaker changes, and some segments run for 30–60 min. A quote is cited as "[S06 07:31]" = the segment starting at 07:31; where the segment is long, an approximate position is added ("≈").

---

# SESSION 06 — 2026-10-06 — "Random Vectors and Statistical Moments"

## S06-1. Topics actually taught (in order)

| # | Topic | Slides (03_Random_Vector.pdf) | Notes |
|---|---|---|---|
| 0 | Admin: midterm date (Oct 27), format, cheat-sheet policy; "optimal stopping rule" story (37 % rule) as decision-making under uncertainty | — | [S06 00:29–09:48] |
| 1 | Recap of end of S05: same marginals, different correlation structure (circular vs inclined contours); random vector as mapping; joint PMF/CDF; marginal PMF/CDF (discrete) | pp. 13–23 (recap) | Session's new material starts at conditional PMF |
| 2 | Discrete conditional PMF; joint = conditional × marginal; statistical independence (discrete) | p. 24 | |
| 3 | Continuous random vector: joint PDF (surface; "hypersurface" in n-D), probability content f·dx·dy, joint CDF and properties (f = ∂²F/∂x∂y) | pp. 25–27 | |
| 4 | Marginal PDF (integrate out the other variable — "look along one direction"), derivation of why dx cancels (student question) | p. 28 | Student Q at [S06 28:45] |
| 5 | Marginal CDF = F_XY(x,+∞) (shaded half-plane) | pp. 29–30 | |
| 6 | Conditional PDF: definition + derivation by limit dy→0 (cannot condition on a zero-probability event); graphical "normalized slice"; independence (continuous) | pp. 31–32 | Student Q at [S06 34:52] |
| 7 | Total probability theorem (TPT) with densities; Bayes theorem with densities (prior / posterior density) | pp. 33–34 | |
| 8 | Statistical moments: E[g(X,Y)]; consistency with single-variable definition (E[g(X)] via joint or marginal); E[X], Var[X] | pp. 35–36 | |
| 9 | Joint moments of order m1+m2, joint central moments; derivation on board of E[(X−μX)(Y−μY)] = E[XY] − E[X]E[Y] | p. 37 | [S06 55:17] |
| 10 | Covariance: definition, Cov[X,X] = Var[X], properties | p. 38 | |
| 11 | Correlation coefficient ρ_XY, bound −1 ≤ ρ ≤ 1 (Schwarz inequality — proof not required), interpretation as **linear** relationship; plots ρ = 0.99, 0.5, −0.5, 0; model-vs-test example; ρ vs R²; ρ = ±1 ⇔ Y = aX + b | pp. 39–46 | Long applied digression on model validation and feature selection |
| 12 | Example: perfect nonlinear dependency with ρ = 0 (X ~ U(0,1), Y = X² − X) | p. 47 | After the break [S06 1:17:33] |
| 13 | Un-correlation vs statistical independence (one-way implication) + proof; reason for the common confusion (Gaussian) | p. 48 | |
| 14 | Mean vector and covariance matrix (2-D), C = D_X R_X D_X, real/symmetric/positive definite | p. 49 | |
| 15 | Bivariate normal (5 parameters); ρ = 0 ⇒ factorization ⇒ independence for normals | p. 50 (and 51) | |
| 16 | Bivariate lognormal; relation ρ_lnX1lnX2 ↔ ρ12; "you can keep these formulas in your cheat sheet" | p. 52 | |
| 17 | High-dimensional random vector: discrete/continuous joint, marginal, lower-order joint, conditional, s.i. of sub-vectors X_u, X_l | pp. 53–58 | Quick |
| 18 | Mean vector / covariance matrix (n-D); joint normal N(μ, C); conditional normal (μ_1|2, C_1|2) — Bayesian updating motivation | pp. 59–61 | |
| 19 | Joint probability distribution models: s.i. product, chain of conditionals, copula, NATAF/Rosenblatt, fitting to data, sampling | pp. 62–63 | Student Q&A on independence assumption [S06 2:03:11] and higher-order dependence [S06 2:06:11] |
| 20 | Functions of multiple RVs — distribution: one-to-one/onto/continuously differentiable Y = g(X); cases m = n, m < n, m > n (not concerned); probability conservation f_X dV_x = f_Y dV_y; Jacobian | pp. 64–68 (p. 69–70 started) | Ended ≈10–15 min early (projector problem); m < n trick mentioned verbally |
| 21 | Admin: Homework 2 to be released "later today or tomorrow" | — | end of S06 |

The syllabus label "Random Vectors and Statistical Moments" matches well; the session actually reached the Jacobian (functions of random vectors), which the folder label does not mention.

## S06-2. Nomenclature (professor's notation — use exactly)

| Concept | Professor's symbol / name | Notes |
|---|---|---|
| Random vector | **X** (bold), X = {X_1,…,X_n}ᵀ; bivariate (X, Y) or (X_1, X_2) | "mapping each dimension of the sample space into the real line"; X: S → ℝⁿ |
| Sub-vectors (partition) | **X** = {**X**_u, **X**_l} | u = "upper", l = "lower"; used for marginal/conditional of sub-vectors |
| Joint PMF | p_XY(x, y) = P[X = x, Y = y] = P[(X = x) ∩ (Y = y)]; n-D: p_**X**(**x**) | "probability mass" |
| Joint CDF | F_XY(x, y) = P[(X ≤ x) ∩ (Y ≤ y)]; F_**X**(**x**) | "probability content in the bottom-left corner" |
| Marginal PMF / CDF | p_X(x_i) = Σ_j p_XY(x_i, y_j); F_X(x) = F_XY(x, +∞) | |
| Lower-order joint PMF | p_**X**u(**x**_u) = Σ_**x**l p_**X**u,**X**l(**x**_u, **x**_l) | |
| Conditional PMF | p_X\|Y(x\|y) = p_XY(x,y)/p_Y(y) | |
| Joint PDF | f_XY(x, y); f_**X**(**x**) with Δ**x** = dx_1 dx_2 ⋯ dx_n | "surface" (2-D), "hypersurface" (n-D), "hypercube" Δx |
| Marginal PDF | f_X(x) = ∫ f_XY(x,y) dy; f_Xk(x_k) = ∫ f_**X**(**x**) d**x**_≠k | "integrate out" the others |
| Conditional PDF | f_X\|Y(x\|y) = f_XY(x,y)/f_Y(y); f_**X**u\|**X**l(**x**_u\|**x**_l) | "slice of the joint PDF, normalized" by f_Y(y_0) |
| Conditional CDF | F_**X**u\|**X**l(**x**_u\|**x**_l) | |
| Statistically independent | "s.i." (abbreviation on slides); "S.I. RVs" | Definition: f_XY = f_X f_Y (or conditional = marginal for all values) |
| Total probability theorem | "TPT" | f_Y(y) = ∫ f_Y\|X(y\|x) f_X(x) dx |
| Prior / posterior | "prior probability density" f_X(x); "posterior probability density" f_X\|Y(x\|y) | Bayes with densities |
| Expectation | E[g(X, Y)] | "weighted average with weight = joint PDF" |
| Joint moment of order m1+m2 | E[X^{m1} Y^{m2}] | |
| Joint central moment | E[(X − μ_X)^{m1}(Y − μ_Y)^{m2}] | |
| Mean | μ_X, μ_Y (μ_1, μ_2 for X_1, X_2) | |
| Variance / standard deviation | Var[X], σ_X² ; σ_X | Transcript says "balance" = variance |
| Covariance | Cov[X, Y] | Var[X] = Cov[X, X] |
| Correlation coefficient | ρ_XY ("correlation coefficient (normalized covariance)") | Transcript "low x y" / "rho x y" = ρ_XY; ρ_ij in n-D |
| Un-correlation | "un-correlation" / "uncorrelated" (ρ_XY = 0) | He insists: "linearly uncorrelated" |
| Mean vector | μ = E[**X**] = {μ_X1,…,μ_Xn}ᵀ | |
| Covariance matrix | **C** (bold) ; **C**_**X** | Diagonal: σ_i²; off-diagonal: ρ_ij σ_i σ_j |
| Std-dev diagonal matrix | **D**_X ("diagonal matrix of standard deviation") | |
| Correlation matrix | **R**_X ("matrix of correlation coefficients") | **C** = **D**_X **R**_X **D**_X |
| Joint normal | **X** ~ N(μ, **C**); f(**x**; μ, **C**) = (2π)^{-n/2} det(**C**)^{-1/2} exp[−½(**x**−μ)ᵀ**C**⁻¹(**x**−μ)] | "bivariate normal" in 2-D |
| Joint lognormal parameters | λ = (λ_1, λ_2) = (μ_lnX1, μ_lnX2); **C**_lnX; σ_lnX (= ζ); ρ_lnX1lnX2; ρ_12; δ_X = σ_X/μ_X | λ, ζ = lognormal parameters; δ = coefficient of variation |
| Conditional normal | μ_1\|2, **C**_1\|2 ; partition **C**_11, **C**_12, **C**_21, **C**_22 | |
| Iso-probabilistic transform | NATAF, Rosenblatt; Z_i = Φ⁻¹(F_Xi(X_i)); φ_n(**z**, **R**_0) | Slide typo: writes f_Xi(X_i) inside Φ⁻¹ — should be the CDF F_Xi |
| Copula | "dependence modeling using copula" | |
| Function of random vector | **Y** = **g**(**X**), ∃ **X** = **g**⁻¹(**Y**) | one-to-one, onto (invertible), continuously differentiable |
| Volume elements | dV_x = dx_1dx_2dx_3, dV̄_y = \|det(**J**_y,x)\| dV_x | "probability conservation" |
| Jacobian matrix | **J**_y,x = (∂g_i/∂x_j)_ij = ∂**Y**/∂**X**; **J**_x,y = (∂g_i⁻¹/∂y_j) = **J**_y,x⁻¹ | He warns textbooks sometimes define the transpose; determinant is the same |
| Cases | Case (i) m = n; Case (ii) m < n; Case (iii) m > n (not concerned) | m = dim Y, n = dim X |

## S06-3. Evaluation signals (verbatim, Otter text kept as-is; [ ] = my clarification)

**Midterm date / duration / format**
- [S06 00:29] "How about we have our written exam on october 27? Do you have any conflict with other exams? … we can try to have our medium [midterm] exam on October 27, and because in the exam format, right, is I plan to … have it for for two hours. It's a two-hour exam, okay, and it will mainly focus on the like the concept and the theories or calculations, and more or less like the form of problem."
- [S06 00:29] "So we have maybe we have multiple choice questions, and we may have some big questions like what we have almost [in homework/examples]."
- [S06 00:29] Scope: "regarding the exam scores [scope], we will of course cover the basic basis of probability events and like a probability model of different like [random variables] and the statistical moment and so on until the reliability analysis concept, which will be covered with next week."
- [S06 07:18–07:31] Student: "When is the midterm?" — "October 26, right? … 27, 27." "the exam time is about two hours … in previous years … sometimes [the exam] won't finish with two hours."
- **Previous years' exams** [S06 00:29]: "I know some of you have taken [midterm exams] from the previous years. Okay. I cannot stop you like checking them, but I don't like encourage you to check them … maybe we're going to have some overlap … or maybe … some similar problems there", but "I don't feel comfortable going back to bank and just grab the 15 ones. I prefer … to come up with … new question[s]." / "I emphasize maybe this year … I realize some students have problems this time. Then I will try to have problems like to do this" → **he writes new questions targeting what students struggled with this year**.
- Asking questions helps: "Sometimes you ask me questions. Like if you really help me prepare one question, then you actually benefit from from questions."

**Open/closed book — cheat sheet** [S06 07:31]
- "I used to have like I try many ways like closed book closed notes, open book open notes, or doing some like [formula] sheet. Like in the end, what I think about is like an open book, open nose [notes] means not good for you, and maybe the best one is I can allow you to bring [a cheat sheet]. It can be one page, two pages, up to you, okay. But you have to write like summarize your own like stuff, okay. Don't just like crop the image from my nose [notes] and then [paste] it and then you print up, okay. I I don't buy that."
- "You can bring your own your own cheat sheet. I don't even give you any like a [formula sheet]."
- "I don't think knowledge like exam should be based on memory … the exam should not be on memory."
- **Cross-check error**: the third-party note `estudio/S06/resumen.md` says the exam is "formato abierto (open book/open notes)". This is WRONG: he explicitly rejected open book/open notes and allowed a self-written cheat sheet (1–2 pages).

**What not to memorize / derivations not required**
- Correlation bound proof: "we can prove it, but … prove it is not that easy … in classical probability … we are asked to prove this kind of stuff very often, but to me, I think in this course it's not that [important]. I just let let you know" [S06 1:10–1:17 segment, ≈1:05]. Slide p. 46: "Proof (skipped)" for ρ = ±1 ⇔ Y = aX + b.
- Lognormal ↔ normal parameter/correlation formulas [S06 ≈1:55]: "these formulas, like again, like you can you can keep these formulas in your [cheat sheet] if you want. If you cannot memorize them … It's not needed. … what we need to remember … when you have five parameters in a [bi]normal distribution … for the [lognormal] one again we have five and this five and this five they are related … regarding their relationship they are formula[s] and you just need to know what it means, then don't make mistakes." + warning: "some documents on the internet is wrong. Okay, so just be careful."
- Higher-dimensional marginal formulas: "the formula here is very difficult to memorize. But I think if you understand what it is, you can write [it] very easily".
- Conditional normal formulas: "I skip all the mathematics here … you just need to know what we are [what they are]".
- Covariance properties: "I don't think I need to do it, but we have to memorize the math" (i.e., know the properties).

**Skills he says the exam tests**
- [S06 55:17] "**again in the exam you see this kind of thinking** … you should be able to recognize. Oh yeah, this is the distribution for normal. Oh, this is distribution for lognormal. Oh, this is basically the mean of something." → recognizing integrals as known quantities (∫∫ y f_XY dx dy = μ_Y; ∫∫ f_XY = 1) — "not everyone is able to think backwards."
- Visual/graphical understanding is stressed repeatedly: "I really don't want you to get lost in the math. We understand oh what it means, then we visualize it" [S06 24:36].

**Repeated emphasis ("important", "misconception")**
- Independence assumption: "it's very important for us to [ask] … are they statistically independent? … if we assume like it's statistically independent and is this rational, you have to think." [S06 20:07]
- ρ measures **linear** relationship: "very important" [S06 ≈1:05]; "ρ_XY = 0 … does not really mean no [dependence]. That's what I want to emphasize." [S06 1:17:33]
- Uncorrelated ≠ independent: "many people are confused about this … Many of us … it is not true" [S06 1:17:33 segment]; reason: "many of us we only know normal distribution".
- Inverse function known: "So here we we assume that we we have x the inverse function is known, right? It's important." [S06 ≈2:14]

**Homework / project**
- End of S06: "you are going to receive your second homework later today or tomorrow."
- Course project hint (S06 ≈2:11): joint distribution of flexural and shear resistance of an RC beam "I can use this as my … project".

## S06-4. Worked problems / examples in class

**E6.1 — Marginal PDF from joint (student question, [S06 28:45])**
- Q: "How is the dx canceled out?" A: f_X(x)dx = probability of the strip [x, x+dx] = (∫ f_XY(x,y) dy) dx ⇒ cancel dx ⇒ f_X(x) = ∫_{−∞}^{+∞} f_XY(x,y) dy.
- Concept: marginal = projection ("I don't look at this direction, I just look at this direction").

**E6.2 — Derivation of conditional PDF (student question, [S06 34:52])**
- f_X|Y(x|y)dx = P[x < X ≤ x+dx | Y = y] = lim_{dy→0} P[x < X ≤ x+dx | y < Y ≤ y+dy] = lim f_XY(x,y)dx dy / (f_Y(y) dy) ⇒ f_X|Y = f_XY/f_Y.
- Trap: P[Y = y] = 0 for continuous Y → must condition on an interval then take the limit ("mathematical shift").

**E6.3 — Covariance derivation on the board ([S06 55:17])**
- Expand E[(X−μX)(Y−μY)] = ∫∫ (xy − μX y − μY x + μXμY) f_XY dx dy = E[XY] − μXμY − μYμX + μXμY·1 = E[XY] − E[X]E[Y].
- Questions posed: "Do you think this is mean value of one? … What's the mean value of one?" → "One." "Integration of the joint PDF over the whole domain equal to what?" → "One." Also "Do you remember the variance of X can be written as the mean square minus the square of the mean?" → "Yes." (Var[X] = Cov[X,X] = E[X²] − (E[X])²).

**E6.4 — Perfect nonlinear dependency with zero correlation (slide p. 47, [S06 1:17:33])**
- Statement: X ~ U(0,1), Y = aX² + bX with a = 1, b = −1 (i.e., Y = X² − X).
- Steps: E[X^k] = ∫_0^1 x^k·1 dx = 1/(k+1) (question to class: "what's the density function for the uniform distribution [0,1]?" → "One"). Var[X] = E[X²] − (E[X])² = 1/3 − 1/4 = 1/12. Cov[X, X² − X] = Cov[X, X²] − Cov[X, X] = (E[X³] − E[X]E[X²]) − Var[X] = (1/4 − 1/2·1/3) − 1/12 = 1/12 − 1/12 = 0.
- Answer: ρ_XY = 0 → "uncorrelation", yet Y is a deterministic function of X (perfect dependence).
- Concept: ρ measures only linear dependence; un-correlation does not imply statistical independence. (He was momentarily puzzled by the 1/4: "why did I get one over four? I was too smart three years ago" — it is E[X³] = 1/4.)

**E6.5 — Proof: s.i. ⇒ uncorrelated (slide p. 48)**
- Cov = ∫∫ xy f_X f_Y dx dy − (∫x f_X)(∫y f_Y) = 0. The converse fails (E6.4).

**E6.6 — Bivariate normal with ρ = 0 factorizes (slide p. 51)**
- Setting ρ = 0 in f_X1X2 gives f_X1(x1)·f_X2(x2) ⇒ for (jointly) normal RVs, independence ⇔ un-correlation. "We are supposed to be able to [recognize] it" (recognizing the two univariate normal PDFs).

**E6.7 — Applied discussion (no numbers): model prediction vs test data ([S06 ≈1:07–1:17])**
- Positive and strong correlation between model prediction X and test Y does **not** mean the model is correct: if Y = aX + b (a > 0) points lie on a line, ρ = 1, but X ≠ Y (bias). Ideal: points on the unit (1:1) line.
- Feature screening: scatter plot of a candidate input (e.g., cross-sectional area of an RC column) vs capacity — trend ⇒ important variable; no trend ⇒ drop it.
- Correlation coefficient vs R² (coefficient of determination): "they are different concepts. But sometimes students confuse them."

**E6.8 — Student Q&A on independence ([S06 2:03:11])**
- Q: "In day-to-day applications, is it justified to not assume … statistical independence because it's much more difficult to map them out?"
- A: Load vs material strength: "very rational to assume they are statistically independent." But concrete E_c and f'_c "have a relative[ly] high correlation"; practice introduces an empirical formula (E_c = 4500√f'_c in CSA; transcript garbled) ⇒ E_c is treated as **perfectly correlated** with f'_c and removed as a random variable. Two extremes (independent vs perfectly correlated); copula papers study the in-between, but "if you really want to do that … I want you to provide data to show how you get the dependency."
- Q [2:06:11]: do we investigate higher-order (nonlinear) dependence? A: "We don't … for engineers, we don't care" — only linear correlation (ρ); "as long as we get the joint PDF, we know everything."

**E6.9 — Motivation for functions of random vectors ([S06 ≈2:09])**
- Flexural resistance M_r and shear resistance V_r of an RC beam are functions of (f_y, f'_c, b, h, ρ_l, ρ_v…). Even if all inputs are s.i., M_r and V_r are **not** s.i. ("they share something … so they must be [correlated]").

## S06-5. Conceptual key points and misconceptions

1. **Marginals do not determine the joint.** Same marginal X and Y can have very different joint PDFs (circular contours for ρ = 0, inclined ellipses for ρ ≠ 0). Only the correlation structure differs.
2. Joint PDF value is a density, not a probability; probability = f_XY dx dy (volume of a thin prism).
3. Marginal = integrate out ("project"); conditional = slice normalized by f_Y(y_0) so that its area is 1.
4. Conditional on a continuous value: defined through the limit (P[Y = y] = 0).
5. Everything (conditional, TPT, Bayes with densities) follows from axioms and P(A|B) = P(A∩B)/P(B) — "the new definition[s] are actually … derived from what we have".
6. E[g(X)] computed with the joint or with the marginal gives the same result — consistency.
7. Var[X] is a special case of covariance (Cov[X,X]); Var = mean square − square of mean is the special case of Cov = E[XY] − E[X]E[Y].
8. **ρ_XY measures the degree of LINEAR relationship only.** ρ = 0 ⇒ "linearly uncorrelated", not "no relationship".
9. **s.i. ⇒ uncorrelated (one-way). Uncorrelated ⇏ s.i.** Exception: jointly normal RVs, where they are equivalent. The widespread confusion comes from only knowing the normal distribution.
10. ρ = ±1 ⇔ Y = aX + b (a ≠ 0); sign of ρ = sign of a.
11. High ρ between model and test ≠ model correct (bias possible); ρ ≠ R².
12. Covariance matrix: real, symmetric, positive definite **provided the components are linearly independent and all have non-zero variance** (if one component is a linear function of another, C is singular).
13. Bivariate normal needs **5 parameters** (μ1, μ2, σ1, σ2, ρ); bivariate lognormal also 5, and the two sets are related by formulas (ρ_12 = 0 ⇔ ρ_lnX1lnX2 = 0).
14. Independence is a modeling **assumption** that must be justified ("is this rational, you have to think"); in principle tested with data (hypothesis testing).
15. Ways to build a joint PDF: s.i. product of marginals; product of conditionals (basis of Rosenblatt transformation used later for transformation to standard normal space); marginals + copula; NATAF/Rosenblatt; fit to multi-dimensional data (practical only for n ≤ 2); implicit via sampling mechanism.
16. Functions of random vectors: needs one-to-one, onto, continuously differentiable map and a **known inverse**; probability content is conserved between the two spaces; the Jacobian determinant is the volume-scaling factor.
17. Joint normal properties used later: completely defined by μ and C; conditional normal has closed form (Bayesian updating).

## S06-6. Important formulas (to USE)

| Formula | Meaning / validity |
|---|---|
| p_XY(x,y) = p_Y\|X(y\|x) p_X(x) = p_X\|Y(x\|y) p_Y(y) | Joint = conditional × marginal (discrete; same with f for continuous) |
| f_X(x) = ∫ f_XY(x,y) dy ; F_X(x) = F_XY(x, +∞) | Marginal PDF/CDF |
| f_X\|Y(x\|y) = f_XY(x,y)/f_Y(y) | Conditional PDF |
| s.i. ⇔ f_XY = f_X f_Y ⇔ f_X\|Y = f_X ∀y | Definition of statistical independence |
| f_XY(x,y) = ∂²F_XY/∂x∂y ; F_XY(−∞,·) = 0, F_XY(+∞,+∞) = 1 | Joint CDF properties |
| f_Y(y) = ∫ f_Y\|X(y\|x) f_X(x) dx | TPT with densities |
| f_X\|Y(x\|y) = f_Y\|X(y\|x) f_X(x) / ∫ f_Y\|X(y\|x) f_X(x) dx | Bayes with densities (posterior ∝ likelihood × prior) |
| E[g(X,Y)] = ∫∫ g f_XY dx dy | Expectation |
| Cov[X,Y] = E[(X−μX)(Y−μY)] = E[XY] − E[X]E[Y] | Covariance |
| Cov[aX+c, bY+d] = ab Cov[X,Y]; Cov[aX, b] = 0; Cov[X,Y] = Cov[Y,X]; Cov[X+Y, Z] = Cov[X,Z] + Cov[Y,Z] | Covariance properties (bilinear) |
| ρ_XY = Cov[X,Y]/(σ_X σ_Y), −1 ≤ ρ_XY ≤ 1 | Correlation coefficient |
| C = [[σ_X², ρσ_Xσ_Y],[ρσ_Xσ_Y, σ_Y²]] = D_X R_X D_X | Covariance matrix |
| f_X1X2 = 1/(2πσ1σ2√(1−ρ²)) exp{−[z1² − 2ρz1z2 + z2²]/(2(1−ρ²))}, z_i = (x_i − μ_i)/σ_i | Bivariate normal (recognize; ρ = 0 → product) |
| ρ_lnX1lnX2 = ln(1 + ρ12 δ1 δ2)/(ζ1 ζ2) ; λ = ln μ_X − ½ζ² ; ζ² = ln(1 + δ²) | Lognormal ↔ normal (cheat-sheet item; not to memorize) |
| μ_1\|2 = μ_1 + C_12 C_22⁻¹(x_2 − μ_2) ; C_1\|2 = C_11 − C_12 C_22⁻¹ C_21 | Conditional normal (bivariate: μ_1\|2 = μ_1 + ρ(σ_1/σ_2)(x_2 − μ_2), σ²_1\|2 = σ_1²(1 − ρ²)) |
| f_**Y**(**y**) = f_**X**(**x**) / \|det **J**_y,x\| = f_**X**(**x**)\|det **J**_x,y\|, with **x** = **g**⁻¹(**y**) | Case m = n (written in terms of y, with support) |

Not to memorize: Schwarz-inequality proof of \|ρ\| ≤ 1; proof of ρ = ±1 ⇔ linear; the n-D marginal summation formulas (understand instead); the NATAF formula (later topic).

---

# SESSION 07 — 2026-10-13 — "Fundamentals of Probability and Reliability"

## S07-1. Topics actually taught (in order)

| # | Topic | Slides | Notes |
|---|---|---|---|
| 1 | Recap: Y = g(X), case m = n formula; insistence on inverse and **support** | 03: pp. 66–69 | [S07 00:00–03:05] |
| 2 | Case m < n: augment Y to Ỹ with "dummy" components (Y_{m+1} = X_{m+1}, …), square Jacobian, then integrate out the extra variables | 03: pp. 70–71 | [S07 03:05] |
| 3 | **Example: sum of two s.i. exponential moments M1 + M2** (simply supported beam, P and q) | 03: pp. 72–75 | Full worked example [S07 07:09] |
| 4 | Sum / product / ratio of two RVs (general integral formulas); "prove sum of Poisson (Gamma, Normal) is still Poisson (Gamma, Normal)" — possibly homework | 03: pp. 76–77 | |
| 5 | Linear transformation of jointly normal RVs: Y = AX + b ~ N(Aμ_X + b, A C_X Aᵀ) (proof) — "normal closed under linear transformations"; link to linear structural analysis | 03: p. 78 | Asked "Did anyone take CivE 660?" — no |
| 6 | Properties of jointly normal RVs; jointly lognormal RVs; log-linear transformation | 03: pp. 79–81 | |
| 7 | Statistics of functions: **linear** function Y = AX + b (component form and matrix form), bilinear property, contribution of marginal variances vs correlation terms | 03: pp. 82–89 | "Very important. Don't forget about this term." |
| 8 | **Nonlinear** functions: Taylor expansion; **first-order approximation** of mean, variance, covariance (component + matrix form); second-order mean | 03: pp. 90–95 | Foundation of FOSM (used later) |
| 9 | Closed-form special cases: product (exact mean, Frishman 1971 variance, c.o.v. for s.i.), division, square root, quadratic (Haugen 1968) | 03: pp. 96–97 | "for your information"; typo warning re: textbook (Melchers 2002) |
| 10 | Conditional mean and variance: E[R] = E_Y[E_X\|Y[R]]; law of total variance (Cheng & Wen 1990) | 03: pp. 98–100 | End of probability fundamentals; ~10-min break |
| 11 | Course project: start thinking/reading papers, come to discuss | — | After break |
| 12 | Reliability vs probability of failure; success & failure (failure ≠ physical failure) | 04: pp. 2–4 | |
| 13 | Limit state (LS): ULS, SLS, durability; examples (masonry, timber, steel, pipelines) | 04: pp. 5–6 | |
| 14 | Limit-state function / performance function g(X); failure domain/surface/safe domain; P_failure, P_safe | 04: pp. 7–8 | |
| 15 | R-S component reliability: g = R − S; LSF not unique (4 examples) | 04: p. 9 | |
| 16 | System reliability example (beam with P at D: foundation reaction g1 and bending g2); **component vs system defined by number of LSFs** | 04: pp. 10–11 | Strongly emphasized misconception |
| 17 | Classification: component vs system (∩ / ∪); time-invariant X vs time-variant X(t); live load as max over 50 yr | 04: p. 12 | Course focuses on time-invariant |
| 18 | R-S: P_f as integral of joint PDF over failure domain; direct integration (integrate r first / s first) with conditioning; interpretation as TPT; special case s.i. | 04: pp. 13–18 | |
| 19 | **Common misconception: P_f ≠ intersection (overlap) area**; bounds A1A2 < P_f < A1 + A2 − A1A2 (proof skipped); **exam-style question: R and S identically distributed ⇒ P_f = 1/2** | 04: pp. 19–21 | "I may have it in exam as well" |
| 20 | Safety margin Z = R − S; standardized U; **Cornell reliability index β = μ_Z/σ_Z**; σ_Z via a C aᵀ; normal case closed form, P_f = Φ(−β) exact | 04: pp. 22–25 | |
| 21 | Cornell index depends only on 1st/2nd moments → not exact in general; "wrong in most cases"; general definition via P_f | 04: pp. 26–27 | |
| 22 | β–P_f table and plot; targets: β_T ≈ 3.5 flexure (ductile), ≈ 4 shear (brittle), SLS 1.8–2.5; approximation Φ(−β) ≈ 460e^{−4.3β} | 04: p. 28 | Ended ~10 min late. p. 29 ("Reliability Measures", β = −Φ⁻¹(P_f), Cornell index "has some hidden problems") is the start of next lecture (S08) |

The folder label "Fundamentals of Probability and Reliability" matches: the first half finished deck 03 (functions of random vectors), the second half started deck 04.

## S07-2. Nomenclature (professor's notation — use exactly)

| Concept | Professor's symbol / name | Notes |
|---|---|---|
| Augmented vector | **Ỹ** = {**g̃**(**X**)}, ∃ **X** = **g̃**⁻¹(**Ỹ**); **J̃**_x,ỹ | "Dummy relationship" (e.g., Y_2 = M_1 − M_2 or Y_2 = M_1) |
| Moments due to loads | M_1, M_2; parameters α, β (exponential) | Here β is an exponential rate, NOT the reliability index |
| Jacobian in example | **J**_Y,M = ∂**Y**/∂**M**; **J**_M,Y = (**J**_Y,M)⁻¹ | |
| Linear transformation | **Y** = A**X** + **b**, A = [a_ij]_{n×n}, **b** = [b_i]_{n×1} | "Expected vector: E[**Y**] = A E[**X**] + **b**"; "Covariance Matrix: **C**_Y = A **C**_X Aᵀ" |
| Bilinear property | "Bilinear property" of covariance | |
| Approximation orders | "F.O." (first-order), "s.o." (second-order), "h.o.t." (higher-order terms) | Taylor expansion at μ_X; "g_k(**X**) sufficiently differentiable at μ_X" |
| Gradient matrix | ∂**g**/∂**X**\|_{**X**=μ} | Plays the role of A in C_Y ≈ (∂g/∂X) C_X (∂g/∂X)ᵀ |
| Coefficient of variation | δ_X = σ_X/μ_X ("C.o.v.") | |
| Conditional expectation / variance | E_Y[E_X\|Y[R(X,Y)]]; Var_X\|Y[·]; Var_Y[·] | "Total variance = Marginal mean of conditional variance + Marginal variance of conditional mean". **Here R(X,Y) is a generic function, not resistance** |
| Reliability | "probability that a component or system performs its intended/desired function satisfactorily"; P_safe | |
| Probability of failure | P_failure (slides 04 pp. 8–26), P_f (from p. 27 on) | Transcript: "PF", "probability theory/field" = P_f |
| Success / Failure | "Success", "Failure" (event indicating unsatisfactory/undesired performance — "not necessarily 'real' or 'physical' failure") | |
| Limit state | "Limit State (LS)"; "limit-state exceedance (violating a limit state)" | ULS ("ultimate limit states"), SLS ("serviceability limit states"), durability |
| Limit-state function | g(**X**) — "Limit-State Function", "also called performance function" | g(**X**) < 0 failure domain; g(**X**) = 0 failure surface; g(**X**) > 0 safe domain; failure F = {g(**X**) ≤ 0} |
| Domains | Ω_failure = {**x** \| g(**x**) ≤ 0}, Ω_safe = {**x** \| g(**x**) > 0} | |
| Resistance / load effect | R (resistance), S (load effect), realizations r ≥ 0, s ≥ 0; "state (r, s)" | X = (R, S) |
| System example variables | **X** = (P, D); L span; R_permissible; M_permissible | g_1(P,D) = R_permissible − PD/L; g_2(P,D) = M_permissible − PD(L−D)/L |
| Component / system reliability | "Component Reliability" (single LS), "System Reliability" (more than one LS) | Independent of whether object is a "component" (beam) or "system" (building) |
| Time-invariant / time-variant | **X** vs **X**(t) | |
| Joint PDF of R,S | f_RS(r,s) or f(r,s); area element dA | |
| Conditional CDF in P_f | F_R\|S(s\|s), F_S\|R(r\|r) | |
| Overlap-area bounds | A_1 = F_R(x*), A_2 = 1 − F_S(x*), x* = intersection of PDFs | |
| Safety margin | Z = R − S; f_Z(z), F_Z(0) | Note: "safety margin is sometimes defined to denote the limit-state function value in a wide sense (not necessar[il]y R − S)". He uses **Z**, not M |
| Standard variate | U = (Z − μ_Z)/σ_Z, μ_U = 0, σ_U = 1; f_U(u), F_U(·) | "Standardized Safety Margin" |
| Reliability index | β = μ_Z/σ_Z — "Cornell Reliability Index (1969)", "Reliability (safety) index", "Cornell safety index" | In transcript "Professor Kangai" = Cornell |
| Standard normal CDF | Φ(·), Φ_U(·) | P_f = Φ(−β) (normal case); "nominal probability of failure" otherwise; β = −Φ⁻¹(P_failure) |
| Correlation of R and S | ρ_RS | |

## S07-3. Evaluation signals (verbatim)

**Explicit exam statements**
- [S07 2:00:21, ≈2:06] "**let me give you exam question. I can give it to you. I may I may have it in exam as well because I may not choose. I forgot what I said. But so I'll give you an exam question in my class. I think I used to have this example**: is that if we have R and S, they follow exactly the same distribution … If people feel like the area of an overlapping area is the probability [of failure], … what's the probability [of failure] here? One … But how come? … Now with your understanding of probability [of failure], if I give you the PDF of R and S. They have the same distribution. I don't give you the specific form for R and S. Can you tell me what's the probability of failure here?" — Student answer [2:08:04]: 1/2. Prof: "very good. This is going to be one over two."
  → Highest-probability exam item from these two sessions (it was a previous-year exam question).
- [S07 57:00] First-order variance expansion: "**I don't expect you guys to memorize what is the formula** … but I think you should know [how] … YK is a linear function, and now what's the [variance] of a linear function? We can use the [property]."
- [S07 end, ≈2:40] "That was a formula [heavy part]. But actually, on your side, **you don't have to memorize all of them**. So, in terms of workload, I think it's not that bad. But it's more [conceptual]."
- [S07 38:40] Lognormal ↔ normal formulas: "we have two sets of [formulas] to [relate] them, and **we just need to know [of] their existence. Then that's good enough**."
- [S07 ≈1:28] Closed-form special cases (product, ratio, sqrt…): "that's why I summarize the sum of these things out here **for your information**".
- [S07 07:09] Support: "**Very important. Always keep the support for the random variable**" … "This step is very important … we should not forget … we need to replace all … m1 m2 [by] function[s] of y1 y2" … "**I can tell you this part typically is the most challenging part** … in order to determine the range either you can try to prove like the inequality, or graphically you try to see the range" … "This is very important. This is very important." … "otherwise, if you write it [as] minus infinity to plus infinity, you are going to get something wrong".
- [S07 00:00] "it's very important here. In the end, we want to know the PDF of y. It must be a function of y … we need to make sure we know how to get the inverse … Another thing, very important, is we need to provide the support."
- [S07 38:40, end of segment] Linear function variance/covariance: "you are going to see the correlation term. **Very important. Don't forget about this term.**"
- [S07 38:40] Recommends matrix form: "I would recommend you try to understand all the ideas in the [matrix] form" (component form becomes unmanageable in high dimensions).
- [S07 ≈1:23] Product of two variables, c.o.v. shortcut: "sometimes if you [read] paper[s] … they just [say] … we just need to [add the squared c.o.v.s]. But actually, there's a condition here" (s.i. and δ < 0.3). Slide p. 96 boxes this as "Of significant practical importance".
- [S07 ≈1:22] Second-order/product variance: "in one textbook, okay, they have it in a different form … I think there's a [typo] … so you have to be careful" (slide p. 96: "?? Eq.(A.165) in Melchers (2002)").

**Repeated "misconception" / "very important" in reliability part**
- Failure definition [S07 ≈1:35]: "I want to make it very serious. Failure is not really a physical failure … it just means like the failure to perform [the] intended … function … It really depends on your objective." "This is the first concept I want to clarify."
- "very important for us to know what is your intended or desired function" [≈1:34].
- Component vs system [≈1:45]: "**this is something I want you to be careful about the concept** … we are not really referring to whether the object we are [studying] is a component or a system … We are talking about whether we have more than one limit[-state] function … If [only one LSF for a whole building] … this is called [component] reliability problem. It's not system reliability problem. Okay, so **I have seen some like a misconception in the past few years**."
- Overlap-area misconception [2:00:21]: "**I will show you a very common misconception in reliability** for those who work on reliability, but [did not] learn reliability rigorously … this is wrong. It's completely wrong. It's conceptually wrong … even when they are statistically independent … For those who take the course with me … I don't want you to propagate this misconception … Don't have this kind of mistake. Even though you can easily [find] it from a paper published".
- Cornell index misuse [2:09:53, ≈2:25]: "now I want you to remember. This is the [Cornell] reliability [index] … some people … say 'Oh, I know [Cornell] … now I'm done with this course' … **But actually, I can tell you, it's wrong. It's wrong in most cases** … still people are publishing [papers] on this one. Some design code[s] … are doing the reliability code calibration based on this formula … it was not correct … correct only for some special cases … for the normal case."
- "We don't want to memorize this formula like without understanding" — P_f formula must be understood as TPT [≈2:15].
- Pf/β literacy [≈2:35]: "if you read the [paper], some might report … reliability [index] equal to minus 1.5, or … equal to one. Then right away you say this … paper is not [trustworthy] … for structural engineers [ultimate limit states]".

**Project**
- [S07 ≈1:30, after break] "hopefully after today's lecture, maybe you will be able to start thinking about your [course] project … try to define your own … project … start reading some papers … if you want to come to me and discuss with me".

## S07-4. Worked problems / examples in class

**E7.1 — Distribution of M1 + M2 (slides 03 pp. 72–75) — key worked example**
- Statement: simply supported beam with concentrated load P and UDL q (both random) → midspan moments M_1, M_2, s.i., f_M1(m1) = α e^{−αm1}, m1 > 0; f_M2(m2) = β e^{−βm2}, m2 > 0, α ≠ β. Find PDF of M_1 + M_2.
- Steps:
  1. m = 1 < n = 2 → add dummy: Y_1 = M_1 + M_2, Y_2 = M_1 − M_2 (or Y_2 = M_1).
  2. **J**_Y,M = [[1, 1],[1, −1]]; **J**_M,Y = **J**_Y,M⁻¹ = (1/−2)[[−1, −1],[−1, 1]] ⇒ det(**J**_M,Y) = −1/2 ⇒ \|det\| = 1/2. (Class asked: ∂Y1/∂M1 = 1, ∂Y1/∂M2 = 1, ∂Y2/∂M1 = 1, ∂Y2/∂M2 = −1.)
  3. f_M(m) = f_M1 f_M2 = αβ e^{−αm1 − βm2} (s.i.), with m1 > 0, m2 > 0.
  4. f_Y(y) = ½ αβ exp[−α(y1+y2)/2 − β(y1−y2)/2] — **rewrite in y** (m1 = (y1+y2)/2, m2 = (y1−y2)/2).
  5. **Support**: m1 > 0 ⇒ y1 + y2 > 0; m2 > 0 ⇒ y2 < y1 ⇒ y1 > 0 and −y1 < y2 < y1 (wedge between lines y1 = y2 and y1 = −y2).
  6. Marginalize: f_Y1(y1) = ∫_{−y1}^{y1} f_Y(y) dy2 = **αβ/(α − β) · (e^{−βy1} − e^{−αy1}), y1 > 0**.
- Concept: case m < n, Jacobian method, marginalization. Trap: support (integrating y2 over (−∞, ∞) gives a wrong answer); forgetting to express in y; using \|det\| (absolute value). Message: "in order to get the summation of [deterministic] … it sounds so straightforward … [but the PDF] is not that straightforward".
- (For α = β the formula degenerates — not covered; the result is Gamma(2, α): α² y e^{−αy}.)

**E7.2 — Sum, product, ratio formulas (pp. 76–77)**
- Sum Y = X1 + X2 (dummy Y2 = X2): f_Y(y) = ∫ f_X1X2(x1, y − x1) dx (|det J| = 1) [slide prints integration variable as dx_2; conceptually integrate over the other variable].
- Product Y = X1X2: f_Y(y) = ∫ \|1/x2\| f_X1X2(y/x2, x2) dx2.
- Ratio Y = X1/X2: f_Y(y) = ∫ \|x2\| f_X1X2(y x2, x2) dx2.
- Suggested exercise (probably homework): prove sum of Poisson (Gamma, Normal) is still Poisson (Gamma, Normal). "I think … [homework] will give you a problem."

**E7.3 — Linear transformation of jointly normal RVs (p. 78) — proof**
- X ~ N(μ_X, C_X), Y = AX + b ⇒ X = A⁻¹(Y − b), J_X,Y = A⁻¹ ⇒ f_Y ∝ exp[−½(y − b − Aμ_X)ᵀ (A⁻¹)ᵀ C_X⁻¹ A⁻¹ (y − b − Aμ_X)] = exp[−½(y − μ_Y)ᵀ C_Y⁻¹ (y − μ_Y)] ⇒ Y ~ N(Aμ_X + b, A C_X Aᵀ).
- Engineering message: linear structural analysis + normal basic random variables ⇒ every response quantity is normal. "one of the challenges [in stochastic structural analysis is] trying to deal with non-linear system and non-Gaussian … space."

**E7.4 — Linear function statistics, 2-D component form (pp. 82–87)**
- Y1 = a11X1 + a12X2 + b1, Y2 = a21X1 + a22X2 + b2.
- μ_Y1 = a11μ_X1 + a12μ_X2 + b1; σ²_Y1 = a11²σ²_X1 + a12²σ²_X2 + 2a11a12ρ_X1X2σ_X1σ_X2; Cov[Y1,Y2] = a11a21σ²_X1 + (a11a22 + a12a21)ρσ_X1σ_X2 + a12a22σ²_X2; matrix: C_Y = A C_X Aᵀ.

**E7.5 — Cornell β for R − S (04 p. 24), using C_Y = A C_X Aᵀ with A = [1 −1]**
- σ_Z² = [1 −1][[σ_R², ρ_RSσ_Rσ_S],[ρ_RSσ_Rσ_S, σ_S²]][1 −1]ᵀ = σ_R² − 2ρ_RSσ_Rσ_S + σ_S².
- β = (μ_R − μ_S)/√(σ_R² − 2ρ_RSσ_Rσ_S + σ_S²); if R, S jointly normal, P_f = Φ(−β) exactly.

**E7.6 — Limit-state function examples (04 pp. 9–10)**
- Same failure surface, different LSFs: (1) R − S; (2) 100(R − S); (3) ln(R/S); (4) sign(R − S) ∈ {−1, 0, 1}. All valid (only the sign/domains matter).
- System: beam span L, load P at distance D from left support (P, D random; 0 ≤ D ≤ L). g1 = R_permissible − PD/L (right reaction / foundation); g2 = M_permissible − PD(L − D)/L (moment under the load). Failure = {g1 ≤ 0} ∪ {g2 ≤ 0}. g1 = 0 is a hyperbola P = R_perm L/D; g2 = 0 is P = M_perm L/(D(L − D)) (U-shape). (Transcript says "we want to make sure G1 is less than or equal to zero" — slip; failure is g ≤ 0.)

**E7.7 — P_f by direct integration (04 pp. 15–18)**
- Integrate r first: P_f = ∫_0^∞ ∫_0^s f(r,s) dr ds = ∫_0^∞ F_R\|S(s\|s) f_S(s) ds.
- Integrate s first: P_f = ∫_0^∞ ∫_r^∞ f(r,s) ds dr = ∫_0^∞ [1 − F_S\|R(r\|r)] f_R(r) dr.
- s.i.: P_f = ∫_0^∞ F_R(s) f_S(s) ds = ∫_0^∞ [1 − F_S(r)] f_R(r) dr ("convolution").
- Interpretation = TPT: P[R < s] = F_R(s) is P_f "if we knew the load effect"; since S is random, weight by f_S(s)ds and add up. Professor flagged a slide typo: p. 16 upper limit "s" in ∫_0^s P[R<S\|S=s] f_S ds should be ∞ ("should be for all s. That should go to infinity").

**E7.8 — R and S identically distributed (exam question, ≈2:06–2:09)**
- Misconception answer: overlap area = 1 ⇒ P_f = 1 (absurd: R can be larger than S).
- Correct: by symmetry P[R < S] = P[S < R] and they sum to 1 (ties have probability 0 for continuous RVs) ⇒ **P_f = 1/2**. (Implicit assumptions: continuous, independent — or more generally exchangeable. Check: P_f = ∫F(s)f(s)ds = [F²/2] = 1/2.)

**E7.9 — Overlap-area bounds (04 pp. 20–21)**
- x* = intersection of f_R and f_S; A1 = F_R(x*), A2 = 1 − F_S(x*); **A1·A2 < P_f < A1 + A2 − A1·A2** (s.i.). The overlap area A1 + A2 over-estimates P_f; how much depends on A1, A2. Proof "skip".

**E7.10 — Reliability index numbers (04 p. 28)**
- β = 3.5 → P_f ≈ 2.33×10⁻⁴ (target for ductile/flexure); β = 4 → 3.17×10⁻⁵ (shear, brittle — "one magnitude" smaller P_f for 0.5 more β); SLS β ≈ 1.8–2.5 → ~10⁻²–10⁻³ (e.g., β = 2.5 → 6.2×10⁻³, "maybe out of 1,000, [several] … will [not] satisfy the serviceability criterion").
- Transcript slip: "reliability is one corresponding to the failure equal to … 50%". Correct: **β = 0 ↔ P_f = 0.5**; β = 1 ↔ 0.1587. App should use the table, not the slip.

## S07-5. Conceptual key points and misconceptions

1. **PDF of a function of random vectors**: (i) the final PDF must be expressed in terms of y (use the inverse); (ii) use the absolute value of the Jacobian determinant; (iii) **determine the support** — the most error-prone step; (iv) for m < n, add dummy variables, then integrate them out over the **correct support**.
2. Even a "trivial" deterministic operation (M1 + M2) yields a non-trivial PDF.
3. Normal is closed under linear transformations (any A, b); marginals of a joint normal are normal and conditionals are normal; **the converse is false — marginally normal does not imply jointly normal** (slide p. 79 in red).
4. Lognormal is closed under log-linear (power-product) transformations Y = a0 X1^{a1} ⋯ Xn^{an} → take logs → linear in ln X.
5. Linear function statistics are exact (no distribution needed): μ_Y = Aμ_X + b, C_Y = A C_X Aᵀ — any distribution. Variance contains marginal-variance contributions AND correlation contributions — never drop the correlation term.
6. Nonlinear functions: first-order (Taylor at the mean) ⇒ μ_Y ≈ g(μ_X) and C_Y ≈ (∂g/∂X)C_X(∂g/∂X)ᵀ — same structure as linear case with A replaced by the gradient at the mean. Second-order adds a mean correction ½ΣΣ(∂²g/∂Xi∂Xj)ρ_ijσ_iσ_j. Approximation; quality depends on nonlinearity.
7. Product of s.i. RVs: δ_Y² = δ1² + δ2² + δ1²δ2² ≈ δ1² + δ2² only if δ's < 0.3 — "there's a condition here".
8. Law of total expectation/variance useful when only marginal of Y and conditional statistics of X\|Y are available.
9. **Reliability** = P(performs intended/desired function). **Failure** = unsatisfactory/undesired performance relative to the chosen objective (e.g., cracking, yielding, leakage, burst), **not necessarily physical failure**.
10. We work with P_f rather than reliability because reliability numbers like 0.9999… are unwieldy (P_f is small).
11. Limit state = boundary between desired and undesired performance; LSF g(X) defined so that g ≤ 0 is failure. **The LSF is not unique** for a given failure surface.
12. **Component vs system reliability depends on the number of limit-state functions**, not on whether the object is a beam or a building. One LSF for a whole building (e.g., drift under wind) = component reliability problem; two LSFs for one beam (flexure + shear) = system problem. System failure may be union (any mode) or intersection (all), depending on system definition.
13. Time-variant problems (e.g., live/wind load) can often be converted to time-invariant by modeling the load as its maximum over a reference period (e.g., 50-year max); the course focuses on time-invariant problems.
14. P_f = probability content of the joint PDF in the failure domain; viewing g(X) as a **new random variable** Z ⇒ P_f = F_Z(0).
15. **P_f ≠ overlap area of f_R and f_S** — it is the f_S-weighted average of F_R(s) (or f_R-weighted average of 1 − F_S(r)). Overlap area over-estimates (A1A2 < P_f < A1 + A2 − A1A2). Disproof: identical distributions → overlap = 1, true P_f = 1/2.
16. **Cornell β = μ_Z/σ_Z** uses only first two moments; P_f = F_U(−β), and F_U is unknown in general ⇒ P_f = Φ(−β) is exact only if Z is normal (e.g., R, S jointly normal and linear LSF R − S). Otherwise Φ(−β) is a "nominal" P_f. Two distributions with the same β can have different P_f.
17. Generalized definition: β is defined from P_f via β = −Φ⁻¹(P_f) (p. 27/29).
18. β–P_f relation is highly nonlinear (exponential-like): small changes in β at high β → order-of-magnitude changes in P_f. Typical targets: 3.5 (flexure, ductile), ~4 (shear, brittle, more conservative), 1.8–2.5 (SLS). Component targets; system reliability is higher due to redundancy. "do we really have to go that low? That's a debatable question."
19. Positive correlation ρ_RS > 0 reduces σ_Z (term −2ρσ_Rσ_S) ⇒ larger β (for Z = R − S).

## S07-6. Important formulas (to USE)

| Formula | Meaning / validity |
|---|---|
| f_**Y**(**y**) = f_**X**(**x**)·\|det **J**_x,y\| = f_**X**(**x**)/\|det **J**_y,x\|, **x** = **g**⁻¹(**y**), + support | Case m = n; one-to-one, differentiable |
| f_**Y**(**y**) = ∫⋯∫ f_**Ỹ**(**ỹ**) dx_{m+1}⋯dx_n | Case m < n after augmentation |
| f_{X1+X2}(y) = ∫ f_X1X2(x1, y − x1) dx1 | Sum |
| f_{X1X2}(y) = ∫ \|1/x2\| f_X1X2(y/x2, x2) dx2 ; f_{X1/X2}(y) = ∫ \|x2\| f_X1X2(yx2, x2) dx2 | Product, ratio |
| **Y** = A**X** + **b** ⇒ μ_Y = Aμ_X + **b**, **C**_Y = A**C**_XAᵀ | Exact for any distribution; normal ⇒ Y normal |
| σ²_Yi = Σ_j a_ij²σ²_Xj + Σ_j Σ_{k≠j} a_ij a_ik ρ_jk σ_j σ_k | Linear combination variance (don't forget correlation terms) |
| **C**_X = **D**_X **R**_X **D**_X | Covariance from std devs and correlations |
| ln Y = ln a0 + Σ a_j ln X_j ⇒ λ_Y = ln a0 + Σ a_j λ_Xj ; ζ_Y² = ΣΣ a_j a_k ρ_lnXjlnXk ζ_j ζ_k | Log-linear transform of jointly lognormal |
| μ_Y ≈ g(μ_X) ; σ_Y² ≈ ΣΣ (∂g/∂X_i)(∂g/∂X_j) Cov[X_i,X_j] = Σ(∂g/∂X_i)²σ_i² + ΣΣ_{j≠i}(∂g/∂X_i)(∂g/∂X_j)ρ_ijσ_iσ_j ; **C**_Y ≈ (∂**g**/∂**X**)\|_μ **C**_X (∂**g**/∂**X**)ᵀ\|_μ | First-order (F.O.) approximation; derivatives at the mean |
| μ_Y ≈ g(μ) + ½ ΣΣ (∂²g/∂X_i∂X_j)\|_μ ρ_ijσ_iσ_j | Second-order (s.o.) mean |
| Y = X1X2: μ_Y = μ1μ2 + ρσ1σ2 (exact); s.i.: σ_Y² = (μ1σ2)² + (μ2σ1)² + (σ1σ2)², δ_Y² = δ1² + δ2² + δ1²δ2² ≈ δ1² + δ2² (δ < 0.3) | Product (Frishman 1971) |
| Y = aX² + bX + c: μ_Y = a(μ² + σ²) + bμ + c; σ_Y² = σ²(2aμ + b)² + 2a²σ⁴ | Haugen 1968 (mean exact for any X; variance formula assumes normal X) — reference only |
| Y = √X: μ_Y = (μ² − ½σ²)^{0.25}; σ_Y² = μ − (μ² − ½σ²)^{0.5} | Haugen 1968 — reference only |
| E[R(X,Y)] = E_Y[E_X\|Y[R]] ; Var[R] = E_Y[Var_X\|Y[R]] + Var_Y[E_X\|Y[R]] | Total expectation / total variance |
| P_failure = P[g(**X**) ≤ 0] = ∫_{Ω_failure} f_**X**(**x**) d**x** ; P_safe = 1 − P_failure = P[g(**X**) > 0] | Definition |
| P_f = ∫_0^∞ F_R\|S(s\|s) f_S(s) ds = ∫_0^∞ [1 − F_S\|R(r\|r)] f_R(r) dr | R-S, general (dependent) |
| P_f = ∫_0^∞ F_R(s) f_S(s) ds = ∫_0^∞ [1 − F_S(r)] f_R(r) dr | R, S s.i. |
| A1A2 < P_f < A1 + A2 − A1A2, A1 = F_R(x*), A2 = 1 − F_S(x*) | Bounds; overlap area ≠ P_f |
| Z = R − S; P_f = P[Z ≤ 0] = F_Z(0) | Safety margin |
| U = (Z − μ_Z)/σ_Z; P_f = F_U(−μ_Z/σ_Z) = F_U(−β) | Standardized safety margin |
| β = μ_Z/σ_Z ; μ_Z = μ_R − μ_S ; σ_Z² = σ_R² − 2ρ_RSσ_Rσ_S + σ_S² | Cornell reliability index (1969) |
| R, S jointly normal ⇒ P_f = Φ(−β) exact, β = (μ_R − μ_S)/√(σ_R² − 2ρ_RSσ_Rσ_S + σ_S²) | Normal closed form |
| General: P_f ≈ Φ(−β) ("nominal"); β = −Φ⁻¹(P_f); P_f = P[Z ≤ μ_Z − βσ_Z] | Definition via P_f |
| Φ(−β) ≈ 460 e^{−4.3β} for 3 < β < 6 | Rough approximation (plot p. 28) |
| β: 1.0→0.1587; 1.28→0.10; 1.64→0.05; 2.0→0.0228; 2.32→0.01; 2.5→6.2e−3; 3.0→1.35e−3; 3.1→9.67e−4; 3.5→2.33e−4; 4.0→3.17e−5; 4.5→3.40e−6; 5.0→2.87e−7; 7.0→1.28e−12 | Table (p. 28); bring to exam on cheat sheet |

**Derivations NOT important to memorize**: the linear-transformation-of-normal proof (know the result); first-order variance expansions term by term ("I don't expect you to memorize"); Frishman/Haugen formulas ("for your information"); the proof of the overlap bounds ("skip"); the derivation of the law of total variance ("I only give you the results").

## Slide typos / transcript slips to handle in the app
- 03 p. 63: NATAF Z_i = Φ⁻¹(f_Xi(X_i)) — should be F_Xi (CDF).
- 03 p. 89–90: in the second sums the derivative index appears as ∂g/∂X_j (red) — correct form is (∂g_k/∂X_i)(∂g_k/∂X_j).
- 03 p. 96: product variance with (1 + ρ²) form marked "?? Eq. (A.165) in Melchers (2002)" — professor: textbook typo, be careful; use the s.i. form.
- 04 p. 6: "Ultimate limit states" listed twice — second block (deflection, vibration) is **serviceability**.
- 04 p. 16: integrals ∫_0^s should be ∫_0^∞ (professor corrected in class).
- 04 p. 23: failure written as U ≤ −σ_Z/μ_Z — should be U ≤ −μ_Z/σ_Z (= −β). Transcript repeats the slip.
- Transcript S07 ≈2:35: "reliability [index] one ↔ 50%": wrong; β = 0 ↔ 50 %.
- Transcript: "PF" = P_f; "balance" = variance; "low x y" = ρ_XY; "Kangai" = Cornell; "calculator"/"computer" = copula; "Chen Wang" = Cheng & Wen (1990); "theater/theory/field" = failure.

---

# EXAM-STYLE QUESTION IDEAS (with answers) — S06 + S07

**Q1 (previous-year exam question, flagged by professor).** R and S are continuous, statistically independent and have exactly the same PDF (form not given). (a) What P_f would the "overlap-area" interpretation give? (b) What is the true P_f? (c) What is the Cornell β if both are normal?
*Answer*: (a) overlap = 1 ⇒ P_f = 1 (absurd). (b) By symmetry P[R<S] = P[S<R], sum = 1 ⇒ P_f = 0.5 (also ∫F f ds = [F²/2]_0^1 = 1/2). (c) μ_Z = 0 ⇒ β = 0 ⇒ Φ(0) = 0.5, consistent.

**Q2 (overlap bounds).** f_R and f_S (s.i.) intersect at x* with F_R(x*) = 0.10 and F_S(x*) = 0.95. Give bounds on P_f and compare with the overlap area.
*Answer*: A1 = 0.10, A2 = 0.05. 0.005 < P_f < 0.145. Overlap area = A1 + A2 = 0.15 > upper bound ⇒ overlap over-estimates P_f.

**Q3 (uncorrelated ≠ independent).** X ~ U(−1, 1), Y = X². Compute ρ_XY. Are X and Y independent? Justify with a probability.
*Answer*: Cov = E[X³] − E[X]E[X²] = 0 − 0 = 0 ⇒ ρ = 0. Not independent: P[Y > 0.25] = P[\|X\| > 0.5] = 0.5 but P[Y > 0.25 \| X = 0] = 0. (Mirror of slide p. 47.)

**Q4 (true/false, conceptual).** (a) If X and Y are each normal and uncorrelated, they are independent. (b) If (X, Y) is jointly normal and uncorrelated they are independent. (c) If X, Y are s.i. then ρ = 0. (d) ρ_XY = 1 between model predictions and tests means the model is accurate.
*Answer*: (a) False — marginal normality does not imply joint normality. (b) True. (c) True. (d) False — Y = aX + b gives ρ = 1 even with bias (a ≠ 1 or b ≠ 0); accuracy requires points on the 1:1 line.

**Q5 (Cornell β with correlation).** μ_R = 300, σ_R = 30, μ_S = 200, σ_S = 40 (kN), jointly normal. Compute β and P_f for ρ_RS = 0 and ρ_RS = 0.5. Explain the trend.
*Answer*: ρ = 0: σ_Z = 50, β = 2.0, P_f = 0.0228. ρ = 0.5: σ_Z² = 900 − 1200 + 1600 = 1300, σ_Z = 36.06, β = 2.77, P_f ≈ 2.8×10⁻³. Positive correlation makes R and S move together, reducing the scatter of Z = R − S.

**Q6 (Cornell β is not exact / LSF non-uniqueness).** R, S s.i. lognormal: μ_R = 150, δ_R = 0.10; μ_S = 100, δ_S = 0.20. (a) Cornell β with g = R − S and the "nominal" P_f. (b) Exact P_f using g = ln(R/S). (c) Comment.
*Answer*: (a) μ_Z = 50, σ_Z = √(15² + 20²) = 25, β = 2.0, Φ(−2) = 0.0228. (b) ζ_R² = ln1.01 = 0.00995, ζ_S² = ln1.04 = 0.03922; λ_R = ln150 − 0.00498 = 5.00566; λ_S = ln100 − 0.01961 = 4.58556; ln(R/S) normal with mean 0.4201, sd 0.2217 ⇒ β = 1.894, P_f = Φ(−1.894) ≈ 0.029. (c) Same failure event, different LSF ⇒ different Cornell β; R − S is not normal, so Φ(−β_Cornell) is only nominal ("wrong in most cases"). The ln(R/S) result is exact because it is normal.

**Q7 (component vs system).** Classify: (a) a 20-storey building checked only for inter-storey drift under wind with one LSF; (b) a single RC beam checked for flexure and shear; (c) a pipeline segment checked for leak OR burst.
*Answer*: (a) component reliability (one LSF, even though the object is a system); (b) system reliability (two LSFs, even though it is one member) — series system (union); (c) system (union of two failure modes).

**Q8 (linear transformation & independence).** X1, X2 jointly normal, σ1 = σ2 = σ, correlation ρ. Y1 = X1 + X2, Y2 = X1 − X2. Find Cov[Y1, Y2]. Are Y1, Y2 independent?
*Answer*: Cov = σ1² − σ2² + ρσσ − ρσσ = 0. (Y1, Y2) is jointly normal (linear transform of normal) ⇒ uncorrelated ⇒ independent. If X were not jointly normal, only "uncorrelated" could be concluded.

**Q9 (first-order vs exact, product).** Y = X1X2, s.i., μ1 = 10, δ1 = 0.10, μ2 = 5, δ2 = 0.20. Compute exact μ_Y, σ_Y, and the first-order estimates.
*Answer*: σ1 = 1, σ2 = 1. Exact: μ_Y = 50; σ_Y² = (10·1)² + (5·1)² + (1·1)² = 126 ⇒ σ_Y = 11.22, δ_Y = 0.2245. F.O.: μ_Y ≈ 50; σ_Y² ≈ (∂g/∂X1)²σ1² + (∂g/∂X2)²σ2² = 5² + 10² = 125 ⇒ 11.18; δ_Y ≈ √(0.01 + 0.04) = 0.2236 (valid since δ < 0.3).

**Q10 (second-order mean).** X ~ N(μ, σ²), Y = X². Give F.O. and s.o. mean. Which is exact?
*Answer*: F.O.: μ². s.o.: μ² + ½·2·σ² = μ² + σ², which is exact (E[X²] = μ² + σ²) because g is quadratic (h.o.t. vanish). Shows F.O. bias for nonlinear g.

**Q11 (support trap).** M1, M2 s.i. exponential (α ≠ β); Y1 = M1 + M2, Y2 = M1 − M2. State the support of (Y1, Y2), \|det J_M,Y\|, and f_Y1(y1). What goes wrong if y2 is integrated over (−∞, ∞)?
*Answer*: y1 > 0, −y1 < y2 < y1; \|det\| = 1/2; f_Y1 = αβ/(α − β)(e^{−βy1} − e^{−αy1}), y1 > 0. Over (−∞, ∞) the integral diverges / is not a valid PDF (integrand grows as e^{(β−α)y2/2} on one side) — support must come from m1 > 0, m2 > 0.

**Q12 (β ↔ P_f literacy).** (a) Target β = 3.5 for flexure: P_f? (b) Shear target ≈ 4: P_f and why higher? (c) A paper reports β = 1.0 for an ultimate limit state of a code-designed beam — plausible? (d) P_f = 10⁻³ ⇒ β? (e) What does β < 0 mean?
*Answer*: (a) 2.33×10⁻⁴. (b) 3.17×10⁻⁵ — shear is brittle (no warning), so more conservative, about one order smaller P_f. (c) No: P_f ≈ 0.16 is unrealistic for ULS → suspicious. (d) β = −Φ⁻¹(10⁻³) ≈ 3.09. (e) μ_Z < 0 ⇒ P_f > 0.5.

**Q13 (covariance matrix validity).** Is C = [[4, 6],[6, 9]] a valid covariance matrix of two RVs with non-zero variance? What does it imply?
*Answer*: ρ = 6/(2·3) = 1 ⇒ det C = 0: not positive definite (only semi-definite) ⇒ X2 is an exact linear function of X1 (X2 = 1.5X1 + c). Consistent with slide: PD only if components linearly independent with non-zero variance. (Engineering analogue: E_c = 4500√f'_c makes E_c a deterministic function of f'_c — removed as a separate RV.)

**Q14 (conditional normal / Bayes).** (X1, X2) bivariate normal, μ1 = μ2 = 0, σ1 = σ2 = 1, ρ = 0.8. X2 = 1 is observed. Distribution of X1?
*Answer*: μ_1\|2 = 0 + 0.8(1)(1 − 0) = 0.8; σ²_1\|2 = 1 − 0.64 = 0.36 ⇒ X1\|X2=1 ~ N(0.8, 0.6²). Uncertainty reduced from 1 to 0.6.

**Q15 (correlated outputs from independent inputs).** f_y, f'_c, b, d are s.i. Are the flexural resistance M_r and shear resistance V_r of an RC beam s.i.? How would you get their joint PDF / covariance?
*Answer*: No — they share inputs, so they are correlated. Joint PDF via Y = g(X) with m = 2 < n (augment with dummy variables, Jacobian, integrate out); approximate covariance via first-order C_Y ≈ J C_X Jᵀ (J = gradient matrix at mean).

**Q16 (P_f interpretation).** Explain in words why P_f = ∫F_R(s)f_S(s)ds is an application of the total probability theorem, and why the integral is not the overlap area.
*Answer*: F_R(s) = P[failure \| S = s]; S is random, so weight each conditional P_f by P[S ∈ (s, s+ds)] = f_S(s)ds and sum over all s (TPT). It is a weighted average of the left-tail areas of f_R, not the geometric intersection of the two PDFs.

**Q17 (time-variant → time-invariant).** How is a 50-year live load handled in a time-invariant reliability analysis, and what does the resulting P_f mean?
*Answer*: Model the live load by a random variable equal to its maximum over the reference period (e.g., 50-year max); P_f is then the probability of failure over that reference period.
