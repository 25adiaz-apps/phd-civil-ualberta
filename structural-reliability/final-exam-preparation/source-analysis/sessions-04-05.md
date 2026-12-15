# CIV E 779 Structural Reliability (Prof. Yong Li), Fall 2026: analysis of Sessions 04 and 05

Sources read in full:
- `transcripts/S04_Probability_and_Random_Variables.txt` (all 139 lines, about 2 h 25 min of lecture)
- `transcripts/S05_20260929_Probability_and_Seismic_Hazard_Analysis.txt` (all 393 lines, about 2 h 33 min)
- `slides/02b_Fundamentals_Probability_2.pdf`, pp. 1–34 (all pages)
- `slides/02c_Fundamentals_Probability_3.pdf`, pp. 1–70 (S04 covered pp. 1–38; S05 covered pp. 37–70)
- `slides/03_Random_Vector.pdf`, pp. 1–23
- Cross-check only: `estudio/S04/*`, `estudio/S05/*`. These mostly agree with what is below. Where they differ, the transcript and slides take precedence.

Transcript caveat: Otter.ai only puts a timestamp where the speaker changes, and the professor talks for long stretches without interruption. Quotes are therefore cited as `[S0x, block hh:mm–hh:mm]`, the block between two timestamps, with a note on where in the block they fall. All numerical results in this report were re-computed with Python (scipy-free, erf-based Φ).

---

# SESSION 04: continuous RVs, distribution models, CLT, statistical moments, normal distribution

## 1. Topics actually covered, in order

| # | Topic | Source | Notes |
|---|---|---|---|
| 0 | Motivation talk: project freedom, "all models are wrong but each model is useful" | transcript 01:00 block (start) | Project/homework comments; see §3 |
| 1 | Recap of discrete RVs: Bernoulli, binomial, Poisson (number of occurrences in a fixed time/space interval, derivable as a limit of the binomial), Poisson plot of earthquakes per year, geometric PMF, discrete uniform (prior over 4 damage states) | previous deck (02a); summary table 02c p.1 | Poisson plot: P(0)≈57%, P(1)≈32%, P(2)≈10%, P(3)≈1–2%, which implies λ≈0.56 events/yr |
| 2 | Continuous RV: motivation (measured, not counted: temperature, wind speed, f'c, corrosion depth, soil shear strength, load effect, resistance, deflection, cost) | 02b p.1 | |
| 3 | PDF, CDF, complementary CDF (CCDF) | 02b p.2, 4, 5 | CCDF G_X(x)=1−F_X(x), the "probability of exceedance", used in hazard engineering |
| 4 | Analogy between mass and probability measure (lumped vs distributed mass, ρ(x)dx vs f_X(x)dx) | 02b p.3 | Also the "mass of a point on a desk is zero" analogy for P[X=x]=0 |
| 5 | PDF properties (non-negativity, normality, P[X=x]=0); CDF properties (continuous and non-decreasing, bounded, P[a<X≤b]=F(b)−F(a)) | 02b p.4–5 | |
| 6 | PDF–CDF relationship (integral/derivative; the slope of the CDF is the density) | 02b p.6 | |
| 7 | Mixed random variable (PDF + PMF; the CDF has a jump) | 02b p.7 | Only mentioned briefly |
| 8 | Applications of common CRV models: uniform ("ignorance model"), normal (additive effects, CLT), lognormal (multiplicative effects), exponential (memoryless waiting time to failure), Weibull (aging), others | 02b p.8 | |
| 9 | Uniform and normal plots; effect of μ and σ | 02b p.9–12 | |
| 10 | "Why normal?": CLT demonstrated with the sum of dice (n=1,2,5,15,30), the sum of Uniform(0,1), and the sum of Triangular(0,1,0.5) | 02b p.13–32 | |
| 11 | CLT statement: S ~ N(nμ̂, nσ̂²), X̄ ~ N(μ̂, σ̂²/n) | 02b p.33 | Link to the sampling distribution of the mean / hypothesis testing |
| 12 | Comparison of 11 distributions with the same mean=1.0 and std=0.2 | 02b p.34 | |
| 13 | Catalogue of discrete and continuous models (formulas) | 02c p.1–5 | "Don't need to memorize" (see §3) |
| 14 | Full description of a RV (PMF/PDF/CDF/CCDF, characteristic function, log-characteristic function) | 02c p.6–7 | Characteristic function NOT covered |
| 15 | Partial description: questions → statistics (mean, variance/std, skewness, kurtosis, 5th/95th percentile) | 02c p.8–9 | Includes a Q1–Q4 journal-quartile anecdote |
| 16 | Expectation E[X]=μ_X (discrete/continuous), centroid analogy | 02c p.10 | |
| 17 | Mean vs median vs mode (grade-distribution analogy) | 02c p.11–12 | |
| 18 | Expectation vs sample mean (table); Law of Large Numbers | 02c p.13–14 | Includes a student question on whether a fixed sample is still random |
| 19 | Expectation of a function g(X); properties of E[·] (linear operator); caution that E[g(X)] ≠ g(E[X]) unless g is linear | 02c p.15–17 | Student question on "mean moment from mean f'c" |
| 20 | Regular moments E[X^k] (k=2 gives the mean square) and central moments E[(X−μ_X)^k] (k=2 gives the variance) | 02c p.18 | |
| 21 | Variance, standard deviation, c.o.v. δ_X; physical meaning; sample variance (n−1 vs n) | 02c p.19–21 | |
| 22 | Variance operator properties (not linear) and Var[X]=E[X²]−(E[X])² | 02c p.22 | |
| 23 | Central moments k=1..4: skewness coefficient γ_X, kurtosis coefficient κ_X; graphs | 02c p.23–25 | |
| 24 | Percentiles (median, Q1, Q3) | 02c p.26 | |
| 25 | Theoretical use of moments (all moments, cumulants; caution that some moments may not exist) | 02c p.27 | |
| 26 | Practical use: moment matching for PDF model fitting (tables of #parameters) | 02c p.28–29 | Also mentions MLE and Bayesian estimation "later" |
| 27 | Normal distribution worked in full: PDF, CDF via erf, mean/variance derivation (not needed), standardization Z=(X−μ)/σ, φ, Φ, the 68/95/99.7 rule, percentile table (1.645, etc.), higher moments, skewness 0, kurtosis 3 | 02c p.30–36 | Truncated-normal remark (midterm signal) |
| 28 | Seismic hazard example: statement, setup, Q1 solved (P=0.197); Q2 onward left for self-study | 02c p.37–39 | Continued in S05 |

Discrepancy with the folder label: the session file name "Probability and Random Variables" fits. The session did not finish the seismic example; that was completed in S05.

## 2. Nomenclature (S04)

| Concept | Professor's symbol / name | Notes |
|---|---|---|
| Random variable / its value | X (capital) / x (lower case) | Slides: "RV", "DRV" (discrete), "CRV" (continuous) |
| Probability | P[·] (square brackets in theory slides); P(·) in the AI-style example slides | e.g. P[a < X ≤ b] |
| PMF | p_X(x) = P[X = x]; also P_X(x_i) on the mass-analogy figure | "probability mass function" |
| PDF | f_X(x) | "probability density function". He stresses that it is *density*, not probability |
| CDF | F_X(x) = P[X ≤ x] = P[{ω \| X(ω) ≤ x}] | "cumulative distribution function" |
| Complementary CDF | G_X(x) = 1 − F_X(x) | Spoken as "CCDF" and "probability of exceedance" |
| Elementary probability | dP = f_X(x)dx | Mass analogy dm = ρ(x)dx |
| Mean / expectation | E[X] = μ_X | Spoken as "expectation", "mean"; E[·] is the "expectation operator" |
| Function of RV | g(X) | E[g(X)] |
| Median | x_m with F_X(x_m) = 0.5 | |
| Mode | x_mod = argmax p_X(x) (DRV) or argmax f_X(x) (CRV) | |
| Sample mean | X̄ = (1/N)ΣX_i | "statistic", "data-based quantity", random |
| Sample variance | S² = (1/(n−1))Σ(X_i − X̄)² and (1/n)Σ(...)² | The slide labels are swapped (see §5) |
| Regular moment | E[X^k], k-th order moment; E[X²] is the "mean square of X" | "regular moment" (his term) |
| Central moment | E[(X − μ_X)^k] | |
| Variance | Var[X] = E[(X−μ_X)²] ≜ σ_X² | ≜ means "defined as" |
| Standard deviation | σ_X | |
| Coefficient of variation | δ_X = σ_X/μ_X; written "c.o.v." on slides; spoken "COV" | δ is his symbol for COV |
| Skewness | E[(X−μ_X)³]; skewness coefficient γ_X | |
| Kurtosis | E[(X−μ_X)⁴]; coefficient of kurtosis κ_X; reference value 3 (Gaussian); "excess kurtosis" = κ−3 | |
| Percentile | x_p with P[X ≤ x_p] = p%; Q1 = 25th, Q3 = 75th, median = 50th | |
| Normal | X ~ N(μ, σ²); f_X(x) = (1/√(2πσ²)) e^{−(x−μ)²/(2σ²)}; also f(x; μ, σ²) | **The second parameter is the variance σ²** |
| Standard normal | Z = (X−μ)/σ, Z ~ N(0,1); PDF φ(z), CDF Φ(z) | Spoken as "standard normal variate" and "standardization" |
| Error function | erf(x) = (2/√π)∫₀ˣ e^{−t²}dt | Φ(z) = ½[1+erf(z/√2)] |
| Percentile of the standard normal | z_p | 5%: −1.645; 95%: +1.645; 97.5%: 1.96; 99%: 2.33 |
| Uniform | X ~ Uniform(a,b); f(x;a,b) = (1/(b−a)) I[a,b] | Called the "ignorance model" |
| Discrete uniform | X_i ~ Discrete Uniform(1,...,6) | |
| Lognormal | f(x; λ, ζ²), x>0 | λ and ζ are formalized in S05 |
| Exponential | f(x; λ) = λe^{−λx} | The table calls λ the "mean waiting rate" |
| Gamma, Beta | (α, β) | |
| Weibull | f(x; α, β) on the formula slide; (k, λ) in the parameter table | Inconsistent between slides |
| Gumbel | f(x; α, β) on the formula slide; (μ, β) in the table; "Gumbel (EV1)" on the plot | |
| GEV | (μ, σ, ξ) | Table only |
| Poisson | p_X(x) = e^{−λ}λ^x/x!; parameter λ ("mean rate of occurrence") | **S04/S05 use λ, not ν.** Return period was not covered in these sessions |
| Binomial / Geometric / Negative binomial | (n,p) / p, with p_X(x) = (1−p)^x p, x = 0,1,2,... / (k,p) | Geometric counts failures before the first success (x starts at 0) |
| Mixture distribution | h(y\|x,Θ) = Σ π_i f_i(y\|x,θ_i), π_i ≥ 0, Σπ_i = 1 | "Gaussian mixture model" |
| Chi-squared / Student-t | χ²_k; t with k−1 d.o.f. | Mentioned for goodness-of-fit testing |
| Characteristic function | C_X(θ) = E[e^{iθX}]; log-characteristic function ln C_X(θ) | Not covered |
| CLT | S = ΣX_i ~ N(nμ̂, nσ̂²); X̄ ~ N(μ̂, σ̂²/n) | μ̂ and σ̂ are the mean and std of each X_i |
| LLN | "Law of Large Numbers" | i.i.d. samples |
| Moment matching | "moment-matching for PDF model fitting" | Also MLE and Bayesian parameter estimation mentioned |
| Construction tolerance, nominal/specified strength, "fifth percentile" | | Characteristic value = μ − 1.645σ for a normal |

## 3. Evaluation signals (S04)

There are no explicit statements about the final exam's format in S04. The signals are:

1. **Truncated normal as an exam question (midterm).** [S04, block 2:04:30–2:24:16, middle]. Context: a normal model for concrete f'c gives negative values. He says you can justify a normal by checking that P(negative) is negligible, "or you can try to use truncated [normal]... that's what we're going to discuss later when we talk about conditional probability." Then: *"last term when I was teaching... one student asking me about this one... Then I said, 'Oh yes, we can [truncate the] distribution'... this can be a very good exam questions I I will include in the medium [midterm] exam, right? And he did not ask me, and again I included that, right? ... It's coming from what we learned here from the class, okay? But it involves a little bit thinking."* He sets exam questions that come from class discussions and that need a little thinking (here: a conditional or truncated distribution for a physically non-negative quantity).
2. **Do not memorize distribution formulas.** [S04, block 51:21–1:00:52, start]: *"there are many different models there. You don't have to memorize them. You don't have to memorize them. But if you familiarize yourself with some of them, that will be helpful."* Also: *"don't try to bury yourself with all these mathematics here to [derive] the CDF and do integration for the gamma function here, don't do that. That's not needed. Okay, you just need to know yes, they are existing like a model."*
3. **But recognize the normal PDF.** [S04, block 1:53:21–2:04:19, middle]: *"if you see this formula, then you can recognize, oh yeah, it's normal... You should be able to recognize. You should be able to recognize. If I gave you this PDF, you'll be able to write. Oh, X is normal, and you should be able to recognize the mean value here is equal to mu... and the variance... sigma square. By [observing] the formula, then you can recognize this."* This is a likely exam skill: given a PDF expression, identify the distribution and its parameters. In S05 he applies the same skill to the lognormal (§S05-3).
4. **Normal CDF: no derivation, no tables.** [same block]: *"Don't try to [derive it] yourself... it involves some advanced techniques for integration... if you want me to do it now, it may take 20 to 30 minutes. So [I'll] skip it."* And: *"Nowadays we don't have to do it. I'm not going to teach you how to use tables. We just use a certain software or Python, whatever, like just Google that."* Expect to evaluate Φ numerically (calculator/software). Knowing the key values (1.645, 1, 2, 3) is still useful.
5. **The mean/variance integrals of the normal are not required.** *"I show it here, but I'm not going to do it."* (change of variable z=(x−μ)/σ).
6. **Proofs skipped.** Poisson as the limit of the binomial: *"for those... interested in theoretical relations, you can try... But I am not going to [prove it] here."* [01:00 block]. Var=E[X²]−(E[X])²: *"for the proof... you can just make use of the definition... I'm going to skip. I know you don't like proof."* [1:53:21 block, start]. CLT: *"mathematically we can even prove it, but that's not our interest here."*
7. **Characteristic / cumulant generating functions are out of scope.** *"in this class, we may not involve this one... we are not going to cover them"* (unless your project uses moment-based reliability methods).
8. **"Very important" P[X=x]=0 does not mean impossible.** [01:00–50:57 block, middle]: *"This means probability equal to zero does not really imply it's impossible... Very important to have this in mind."*
9. **The warning E[g(X)] ≠ g(E[X]).** [1:26:30–2:04:19 block, start]: *"Only when g x is a linear function, then you can... This only works when G X is linear, but unfortunately, in our many cases... they are not [linear], and this creates a challenge for us."* And: *"So this gives you a warning... you cannot just like plug the mean value of the base [random] variable into the function and then evaluate the function... That's the warning I have."* (Repeated in S05.)
10. **Mean square ≠ square of the mean.** *"It's called... the mean square of x... It is not. Let me emphasize one more time. It's not the square of the mean."*
11. **Expectation vs sample mean is a "subtle difference".** *"Actually, this is subtle difference. Like not many, not everyone is aware of this one... sometimes we use them [interchangeably]."* E[X] is deterministic ("fixed but unknown"); X̄ is a random variable (a statistic).
12. **1.645 for the 5th percentile, emphasized.** [2:04:30 block, end]: *"the fifth percentile actually is corresponding to... 1.645 sigma away from the mean value... It's not between one. It's not between two... It's 1.645."* Used for nominal/specified strength (f'c, f_y) and, at the 95th percentile, for nominal loads.
13. **Normal without justification is "not acceptable".** [01:00 block, end]: *"many people... just assume like a normal [distribution] without... some justification, which is not acceptable."*
14. **Self-study at the end of S04.** *"after class you can try to go through this one [the seismic example] yourself."* In S05 he asked whether anyone had finished it.
15. **Projects and homework.** [01:00 block, start]: freedom of topic, *"even for example in the homework assignment, like the last submission project... I try to build your freedom... I know some of you are using AI... You may implement a game by using AI as long as it's related to uncertain[ty] and probability."* He also offers to suggest readings from keywords.
16. **Higher-order moments.** *"I don't really see it's meaningful"* beyond the 4th order. Higher-order moments are hard to estimate, like Taylor series of order 15.

## 4. Worked problems and examples in class (S04)

### 4.1 Poisson earthquakes (recap figure)
- PMF of the number of earthquakes per year (plot). Reported values: P(0)≈57%, P(1)≈32%, P(2)≈10%, P(3)≈1–2%.
- Re-computed: these imply λ = −ln 0.57 ≈ 0.56/yr, giving P = 0.570, 0.320, 0.090, 0.017.
- Concept: Poisson counts occurrences in a fixed interval (time, length, area, volume).

### 4.2 Discrete uniform prior over damage states
- A steel member can show 4 damage types (yielding, buckling, fracture/connection failure, ...). With no information, assign p = 1/4 to each and update later with Bayes.
- Concept: the uniform (discrete or continuous) as an "ignorance" or initial model.

### 4.3 Mass analogy and P[X=x]=0
- The mass of a single point on a 2 kg desk is zero, yet integrating the point masses gives 2 kg.
- Likewise P[X = 5 m/s] = 0 for wind speed, but the event is not impossible.

### 4.4 CDF use cases
- f_y CDF from manufacturer data (range about 230–380 MPa) gives P[f_y ≤ value].
- Roof drift ratio distribution under future earthquakes (50 yrs) gives P[drift > 2.5%], a CCDF/exceedance event.

### 4.5 Uniform for construction tolerance
- A 200 mm beam width with ±2 mm error gives b ~ Uniform(198, 202).

### 4.6 Sum of 30 dice (CLT), 02b p.13–25
- Statement: "The sum of the points of 30 dice is modeled by a random variable S. How does its distribution shape look?" X_i ~ Discrete Uniform(1..6), S = ΣX_i.
- Answer: approximately normal. Range 30–180 (the transcript's "2152, 80" is noise for "30... 180"). Each X_i has μ̂ = 3.5 and σ̂² = 35/12, so S ≈ N(105, 87.5), σ_S ≈ 9.35, matching the plot centered at about 105 on p.18.
- The demo is repeated with Uniform(0,1) (n=30: mean 15) and Triangular(0,1,0.5). The triangular sum converges faster ("already very close at n=2").
- Trap: how large n must be depends on the parent distribution. The CLT applies to *additive* effects; the "multiplicative effects → lognormal" counterpart is on 02b p.8.
- Analogies: the Galton board at the Science Centre, and class grade histograms (many small factors make the total approximately normal).

### 4.7 Mean vs median vs mode (grades)
- If the professor reports that your grade equals the mean, you still don't know your rank. The median tells you that you are at 50%.
- For a right-skewed (lognormal) grade distribution, a score equal to the mean is actually above the median, so you are doing better than half the class.
- Ordering: normal mean = median = mode; lognormal (right-skewed) mode < median < mean; reflected lognormal (left-skewed) mean < median < mode (02c p.12).
- Lesson: *"ask... how the distribution looks like... Otherwise, you got... maybe bias."*

### 4.8 Expectation vs sample mean (student Q&A)
- [1:15:17] Student: "If I have my entire sample space of 30, would that still be fixed?"
- Answer [1:15:23]: for a fixed sample the number is fixed, but another 40-sample test (another lab or paper) gives a different mean.
- Example: pipeline steel X42/X52 "mean yield 50 ksi" in one paper and 51 ksi in another, because each is one realization of X̄.
- ASTM asks only for 3–5 tests, which he calls "very minimum".
- LLN plot (02c p.14): the true mean is 10 and the sample mean converges by about 5000 samples.

### 4.9 Mean moment resistance from mean f'c (student question at 1:26:14)
- Q: "We have the mean yield strength. Why do we have to compute the mean bending moment? Do we use the mean yield strength?"
- Answer: only if M_r is a linear function of f'c, which is true with the rectangular stress-block simplification. In general E[g(X)] ≠ g(E[X]).

### 4.10 E[Xⁿ] vs (E[X])ⁿ (02c p.17)
- X normal with N(1, 0.2), N(1, 0.4), N(2, 0.2), N(2, 0.4) (the second argument appears to be σ).
- Equal only for n = 0 and n = 1. The difference grows with |n| (nonlinearity) and with the dispersion. For n = −1 with N(1, 0.4), E[1/X] ≈ 1.7 vs 1.0.
- The professor misspoke "n = −1" for the linear case. The correct statement is n = 0 (constant) and n = 1 (linear).
- Lesson: the error depends on the nonlinearity of g and on the uncertainty of X. In S05 this reappears quantitatively as the second-order term ½g''σ².

### 4.11 Normal interval probabilities (02c p.34–35, worked on the board)
- P[μ−σ < X ≤ μ+σ] = Φ(1) − Φ(−1) = Φ(1) − (1 − Φ(1)) = 2Φ(1) − 1 = 68.26%.
- 2σ: 95.44% (the professor misspoke "86%"). 3σ: 99.74%.
- Uses the symmetry Φ(−a) = 1 − Φ(a). Interpretation: almost all probability lies within ±3σ.

### 4.12 Seismic hazard example (02c p.37–39): statement and Q1 (solved in S04, recapped in S05)
- Statement:
  - PGA in g. E[ln PGA] = −3.1 + 0.8M − 1.1 ln(R+10), with R = 50 km site-to-fault distance.
  - Y = ln PGA is normal (PGA is lognormal), Var[Y] = 0.36, so σ_Y = 0.6.
- Q1: P(PGA > 0.5g | M = 8).
  - μ_Y(8) = −3.1 + 6.4 − 1.1 ln 60 = −1.204.
  - P(X > 0.5 | M=8) = P(ln X > ln 0.5) = 1 − Φ((ln 0.5 − μ_Y)/σ_Y) = 1 − Φ((−0.693 + 1.204)/0.6) = 1 − Φ(0.851) = **0.197**.
- In class he said "I made a mistake here... it's still the PGA", correcting himself about Y vs X. A student corrected the given variance: 0.36 is the variance, so σ = 0.6.
- Traps: use the natural log; convert variance to σ; work in log space; the median of PGA | M = e^{μ_Y(M)}, not the mean.

## 5. Conceptual key points and misconceptions (S04)

- **The PDF is not a probability.** f_X(x)dx is the probability. A density can exceed 1 (e.g. N(5, 0.5²) peaks at 0.8). It is the analogue of mass density.
- **P[X=x]=0 for a CRV** does not mean impossible.
- **The CDF of a CRV is always continuous**, even if the PDF is discontinuous (e.g. uniform). A mixed RV has a jump in the CDF.
- **CCDF = probability of exceedance.** Hazard and limit-state thinking works with P[X > x] (e.g. drift > 2.5%).
- **A model comes with parameters.** For the normal, the parameters happen to be the mean and variance; for most others they are not (λ, ζ, α, β, ...) but are related to the moments, which is what makes moment matching work.
- **Why the normal is popular:** simple, only 2 parameters, CLT. It is still misused: it allows negative values for strengths. Remedies:
  1. Show that P(X<0) is negligible. For example, f'c with δ = 0.15 gives P(f'c < 0) = Φ(−6.67) ≈ 10⁻¹¹.
  2. Use a lognormal.
  3. Use a truncated normal (conditional on X > 0), an exam favorite.
- **Additive effects lead to normal (CLT); multiplicative effects lead to lognormal.**
- **Distribution choice by application:**

  | Distribution | Typical use |
  |---|---|
  | Uniform | Tolerance, unknown initial defect size, sensor error bounds |
  | Exponential | Memoryless waiting time to failure (projector, bulb) |
  | Weibull | Aging, mechanical reliability |
  | Gumbel / GEV | Extremes |
  | Logistic | Fragility curves |
  | Gaussian mixture | Clustering |
  | χ², t | Goodness-of-fit and statistics |

- **Full vs partial description:** the PDF/CDF (or all moments) is a full description. The mean and variance alone are partial, except for the normal, which is completely characterized by mean and variance.
- **Tails matter in structural reliability.** A heavy tail on the load means a higher P_f, hence kurtosis. Skewness sign: γ>0 means the values on the right of the mean are more widely dispersed (long right tail, mass concentrated on the left). In class he said "more weight is on the left" for γ>0, which is consistent: the peak is on the left. Kurtosis κ>3 means a more peaked distribution (and heavier tails); κ<3 means flatter.
  - Fitting rule: if the data are skewed, choose a model that can produce that skewness. A symmetric model cannot fit skewed data.
- **Expectation is deterministic (fixed but unknown); the sample mean is random.** This is the root of statistical uncertainty: different papers report different means.
- **E[·] is linear; Var[·] is not.** Var[aX+b] = a²Var[X]; Var[c] = 0; Var[aX+bX] = (a+b)²Var[X]. Var[g(X)] ≠ g(Var[X]), which does not hold even for linear g.
- **Var[X] = E[X²] − (E[X])².** If you know two of {variance, mean, mean square}, you know the third.
- **First central moment = 0.**
- **Percentile:** the 5th percentile of a normal is μ − 1.645σ, the basis of nominal/specified strengths. The 95th percentile (μ + 1.645σ) is used for nominal loads.
- **The median is read from the CDF at 0.5.** Only for symmetric distributions does median = mean.
- **Excess kurtosis = κ − 3.** Different literature uses different terms for the same thing.
- **Moments may not exist** for some distributions (e.g. Cauchy, t with low d.o.f.).
- **Slide errors to be aware of** (the app should use the correct forms and may note the discrepancy):
  - 02b p.10 and 02c p.30–31: the highlighted normal PDF f_X(x) = (1/√(2πσ²)) e^{(x−μ)²/(2σ²)} is **missing the minus sign** in the exponent. The right-hand form f(x; μ, σ²) is correct.
  - 02c p.20: "Biased" is labeled on 1/(n−1) and "Unbiased" on 1/n. **This is swapped**: 1/(n−1) is the unbiased one.
  - 02c p.23: γ_X = E[(X−μ_X)³]/**μ_X³** and κ_X = E[(X−μ_X)⁴]/**μ_X⁴**. The standard definitions divide by **σ_X³** and **σ_X⁴**. The professor read it aloud as "normalized by the cubic of the mean", copying the slide. The normal's κ = 3 only holds with σ⁴.
  - 02c p.36: E[(X−μ)^{2k}] = (2k−1)! σ^{2k} should be the **double factorial** (2k−1)!! σ^{2k}. The professor noticed: *"I think this one is not factorial, but something like... five times three times one."*
  - 02c p.35 percentile table: 16% ↔ −1.0 is an approximation (Φ(−1) = 15.87%).
  - 02c p.5 Student-t PDF has "√(απ)"; it should be √(kπ).

## 6. Important formulas to use (S04)

| Formula | Meaning | When valid |
|---|---|---|
| P[a < X ≤ b] = ∫_a^b f_X(x)dx = F_X(b) − F_X(a) | interval probability | CRV |
| F_X(x) = ∫_{−∞}^x f_X(u)du ; f_X(x) = dF_X/dx | PDF–CDF link | CRV |
| G_X(x) = 1 − F_X(x) = P[X > x] | CCDF / exceedance | any RV |
| ∫f_X = 1, f_X ≥ 0 | validity check of a PDF (e.g. find a normalizing constant) | |
| E[X] = Σx_i p_X(x_i) or ∫x f_X(x)dx | mean | |
| E[g(X)] = Σg(x_i)p_X(x_i) or ∫g(x)f_X(x)dx | mean of a function | exact |
| E[aX+b] = aE[X]+b ; E[ag₁+bg₂] = aE[g₁]+bE[g₂] | linearity | always |
| E[g(X)] = g(E[X]) | | **only if g is linear** |
| Var[X] = E[(X−μ)²] = E[X²] − μ² | variance | |
| Var[aX+b] = a²Var[X] | | always |
| δ_X = σ_X/μ_X | c.o.v. | μ_X ≠ 0 |
| F_X(x_m) = 0.5 ; P[X ≤ x_p] = p% | median, percentile | |
| Z = (X−μ)/σ ; P[X ≤ x] = Φ((x−μ)/σ) | standardization | X normal |
| P[Z > a] = 1 − Φ(a) ; P[a<Z≤b] = Φ(b) − Φ(a) ; Φ(−a) = 1 − Φ(a) | | |
| P[μ−kσ < X ≤ μ+kσ] = 2Φ(k) − 1 → 68.26 / 95.44 / 99.74 % | | normal |
| x_5% = μ − 1.645σ ; x_95% = μ + 1.645σ | characteristic values | normal |
| S = ΣX_i ≈ N(nμ̂, nσ̂²); X̄ ≈ N(μ̂, σ̂²/n) | CLT | large n, i.i.d.-type sums |
| Normal: skewness 0, κ = 3 | | |

Not to memorize: the formula catalogue (02c p.1–5), the normal CDF derivation via erf, the integrals for the normal mean/variance, characteristic and cumulant functions, and the proofs of the CLT and the Poisson limit.

---

# SESSION 05 (2026-09-29): seismic hazard example, conditional distributions, functions of a RV, lognormal, FOSM/SOSM moments, start of random vectors

## 1. Topics actually covered, in order

| # | Topic | Source | Notes |
|---|---|---|---|
| 1 | Recap: PDF/CDF, models, moments; normal fully described by μ, σ | transcript 00:00 | |
| 2 | Seismic hazard example, background: GMPE ("ground motion prediction equation/model"), PSHA (Cornell, Jack Baker, USGS), PBEE framework (PEER: hazard → response → damage → loss), extension to wind, fire, and pipelines | 02c p.37–38 | |
| 3 | Q1 recap (0.197); Q2 mean magnitude (5.8); Q3 conditional exceedance for M=7,8,9, then the total probability theorem over {7,8,9} worked on the board; class Q&A | 02c p.39–40 | |
| 4 | Q4 Bayes (inverse problem: infer M from PGA) | 02c p.41 | |
| 5 | Q5 probabilistic seismic hazard curve P(X>x) (mixture); Q&A on sum vs integral | 02c p.41–42 | |
| 6 | Q6 median of PGA (conditional e^{μ_Y(M)} and unconditional 0.046g via CDF=0.5) | 02c p.43 | |
| 7 | Q7 PDF of PGA (conditional lognormal; unconditional mixture); Q8 P(damage) = P(X>1.0g); Q9 Bayes with a density likelihood | 02c p.44–45 | Q9 only mentioned ("Bayes rule"); details on the slide |
| 8 | "Trivial reliability problem involving one RV": steel tie, P_f = 0.0087; introduction of the limit state function g = F_y − S/A as a function of a RV | 02c p.46 | |
| 9 | Conditional distributions and moments (conditional CDF, PDF, mean, moments, variance; "all properties are preserved") | 02c p.47–49 | "We are always living in the conditional space" |
| 10 | Function of a single RV: problem statement; warning that this is generally hard for FE models | 02c p.50–51 | |
| 11 | Discrete case: Z = X³ (one-to-one) and Y = X² (two-to-one) | 02c p.52 | |
| 12 | Continuous one-to-one case: monotonically increasing, decreasing, unified formula; cautions (support!); conservation of elementary probability | 02c p.53–54, 57 | The alternative CDF derivation (p.55–56) was skipped |
| 13 | Not one-to-one case: zones, sum over roots | 02c p.58–59 | |
| 14 | Lognormal distribution: LN(λ, ζ²), definition, proof via the transformation, relations between parameters and statistics | 02c p.60–62 | |
| 15 | Pipeline corrosion example 1 (one lognormal RV r, P_f(T)) | 02c p.63–65 | **The slide results contain a unit error (see §4)** |
| 16 | Pipeline example 2: hoop stress σ_h = C/t with t lognormal, PDF of σ_h, which is again lognormal (class question) | 02c p.66–67 | |
| 17 | Homework and AI discussion | transcript 1:53:07–1:55:02 | |
| 18 | Moments of functions of a RV: first-order approximation (mean and variance), second-order approximation (mean); application to the hoop stress | 02c p.68–70 | |
| 19 | Random vectors: motivation (RC beam, pipeline RVs), statistical dependence, marginals do not determine the joint (2D/3D discrete examples, bivariate normal with ρ = 0, ±0.8) | 03 p.1–12 | |
| 20 | Random vector definition (mapping S → ℝⁿ), two-coin example, discrete random vector, joint PMF and properties, joint CDF, marginal PMF and CDF | 03 p.13–23 | Spoken overview also of continuous joint PDF/CDF, beyond p.23; the remaining pictures were deferred to the next lecture |

The folder label "Probability and Seismic Hazard Analysis" is accurate for the first hour only. The session also covered conditional distributions, functions of a RV, the lognormal, the approximate moment methods (FOSM/SOSM style), and the start of random vectors.

## 2. Nomenclature (S05)

| Concept | Professor's symbol / name | Notes |
|---|---|---|
| PGA | X = PGA (in g); Y = ln X | "peak ground acceleration" |
| Magnitude, distance | M (discrete in the example), R (km), "site-to-fault (source) distance" | |
| GMPE | μ_Y(M) = −3.1 + 0.8M − 1.1 ln(R+10) | Spoken as "ground motion prediction equation" or "earthquake ground motion model"; the slide calls it a "GMPE-style median model" |
| Conditional distribution | Y \| M ~ N(μ_Y(M), σ_Y²); X \| M is lognormal | |
| Conditional exceedance | P(X > x \| M = m) | "conditional probability of exceedance" |
| Seismic hazard curve | P(X > x) = Σ_i P(M=m_i)[1 − Φ((ln x − μ_Y(m_i))/0.6)] | "probabilistic seismic hazard curve"; this is a CCDF |
| Median | median(X\|M) = e^{μ_Y(M)}; unconditional x_{0.5} | |
| Conditional PDF (lognormal) | f_{X\|M}(x \| M) = 1/(x σ_ln √(2π)) exp[−(ln x − μ_Y(M))²/(2σ_ln²)] | |
| Mixture PDF | f_X(x) = Σ P(M=m_i) f_{X\|M}(x \| m_i) | |
| Likelihood (Bayes with a density) | f_{X\|M}(1.0 \| M) | Q9 |
| Total probability theorem | spoken name; "Bayes rule" / "Bayes theorem" | |
| Steel tie | A (net area), S (deterministic force), F_y ~ N(420 MPa, (25.2 MPa)²) | |
| Probability of failure | P[failure], P_f, P_f(T) | |
| Limit state function | g = F_y − S/A; failure g ≤ 0, safe g > 0 | Introduced in the first lecture, reused here |
| Conditional CDF | F_{X\|F}(x \| F) = P[X ≤ x \| F] = P[X ≤ x ∩ F]/P[F] | The slide writes F_{X\|E}, a typo; "conditional event F" |
| Conditional PDF | f_{X\|F}(x \| F) = dF_{X\|F}/dx | |
| Conditional mean / moments / variance | μ_{X\|F} = E[X \| F]; E[X^m \| F]; Var[X \| F] | |
| Function of a RV | Y = g(X); inverse x = g⁻¹(y); derivative g′(x) | "mapping", "one-to-one and onto (invertible)", "monotonically increasing/decreasing" |
| Elementary probability conservation | dP = f_X(x)dx = f_Y(y)dy | "conservation of elementary probability" |
| Support | "support for Y (the range)" | |
| Lognormal | X ~ LN(λ, ζ²); λ = μ_{ln X} (location parameter), ζ = σ_{ln X} (scale parameter) | **Notation switches:** theory slides use λ, ζ; example slides use μ_ln, σ_ln (and μ_{ln t}, σ_{ln t}); the transcript says "mean of the log" and "standard deviation of the log" |
| COV | δ_X on theory slides; "COV" on example slides and in speech | |
| Corrosion | r (mm/yr) corrosion rate; t(T) = t₀ − rT; T in years; t_crit = PD/(2F_y); r_crit(T) | |
| Hoop stress | σ_h = PD/(2t) = C/t, C = PD/2 | |
| Approximate moments | "first-order approximation" (F.O.) and "second-order approximation" (S.O.); "h.o.t." | Slide title "Approximate methods for statistical descriptors". He did not call it FOSM in these sessions |
| Random vector | **X** = (X₁, X₂)ᵀ; X: S → ℝⁿ; X(ω) | |
| Joint PMF | p_XY(x, y) = P[X=x, Y=y] = P[(X=x) ∩ (Y=y)] | "joint (bi-variate) PMF" |
| Joint CDF | F_XY(x, y) = P[(X≤x) ∩ (Y≤y)] | |
| Marginal PMF / CDF | p_X(x_i) = Σ_j p_XY(x_i, y_j); F_X(x) = F_XY(x, +∞) | "marginal" |
| Joint PDF (spoken) | f_XY(x,y): P[x<X≤x+dx, y<Y≤y+dy] = f_XY dx dy; F_XY = ∫∫f_XY | Formal slides come next lecture |
| Correlation coefficient | ρ (e.g. ρ = +0.8, −0.8 in plots) | Defined formally later; here "uncorrelated" vs "positively correlated" |
| Statistical (in)dependence | "statistical independence/dependence" | |

## 3. Evaluation signals (S05), verbatim

1. **SUPPORT of Y: points are lost in the exam.** [S05, block 1:13:00–1:15:15]: *"the [support] here is very important. We need to provide the support for y. Basically, we need to know what value for y it takes... Oh, x is taking value from minus [infinity] to plus infinity, but then y may not be the same. Y may be only taking value like from zero to... plus infinity. So you have to provide the [range] or the support for [y]. This is very important. Don't forget. And the reason I [emphasize] this one is like this. Maybe in the exam that some students you forget about it, and if you forget it, then you you are going to lose points, right? You are going to lose points. That's why I'm emphasizing."* This is the strongest exam signal in these two sessions. The 3 cautions on 02c p.57 are: provide the support for Y; substitute x = g⁻¹(y); the CDF can be calculated from the PDF.
2. **Understand, don't memorize (conservation of probability).** [S05, block 55:30–1:08:24]: *"I want you to understand this one, not just memorizing formally."*
3. **Increasing vs decreasing derivation is not that important.** *"And for for for basic or for positive, I don't think this is really that important."* This is noisy. Most likely he means the separate increasing/decreasing derivations are not critical once you have the unified |1/g′| formula.
4. **Lognormal parameter relations: be careful, no need to memorize.** [S05, block 1:28:23–1:31:49]: *"I even stop memorizing this... memorizing this information is not important. What we need to know is like oh, we have to care more. Number one, is it the statistic for the normal random variable or is for the log of the random variable? Yes, we have to be careful. Number two, we need to know. Yeah, they are related. There's a relationship... then you can just ask the AI tools or search online."* Applying them correctly is examinable (the pipeline example); confusing μ_X with λ is the trap. Also: *"This mean here is not this mean... it's the mean of the log of R... I'm sorry... Sometimes I even speak wrongly, but you have to be careful, or you have to point out my mistake."*
5. **PDF of a function of a RV is usually not feasible for FE models.** [55:30 block]: *"don't believe. Oh yeah... if you have a finite [element] model here... we get the PDF... Then we calculate the [reliability] very easy... But it's likely not that easy... We can only do so for simple... analytical function, and... this path is not really what we are going to do for the [reliability] analysis. Okay, I want to like warn you first."* Requirements: the inverse function and the derivative (sensitivity, DDM). Hence the course moves to approximate and sampling methods.
6. **Homework and AI policy.** [1:53:07–1:55:02]: *"for those who have started working on homework..."*; *"I want to encourage that to use AI and for the questions I gave you, I think AI should be able to do that."* After a student reported that the AI marked correct answers as wrong (it claimed P(A) < P(A∩B)): *"please don't blindly accept the solution [or] answers. That's what I want you to be aware of."* This is a trap he likes: P(A∩B) ≤ P(A) always.
7. **Seismic example as self-study.** [00:00]: *"Did anyone here go through this example and finish all the problems yourself?"*
8. **Discrete conditional reasoning as an in-class question.** [13:58] *"Can I ask you, what kind of theory are we trying to use here?"* Student: "Bayes theory?" Professor: *"Close... Do you recall the total probability theorem?"* He asks students to identify which theorem applies.
9. **Implicit conditioning.** [43:34 block, end]: *"we are always living in the conditional space"*; *"the condition is implicit... sometimes we don't speak out."*
10. **The E[g] ≠ g(E) warning, repeated with lognormal numbers.** [1:33:02 block]: *"I told you the mean... operator is not a linear function, and you cannot just plug the mean value into it... This is the example, right? So these two are not equal... the mean of the log is equal to the log of the mean minus one half standard deviation squared."*
11. **Lognormal closure, flagged for later.** [1:44:21]: *"for normal distribution, if we add normal random variables we get still... normal, but for [lognormal] variables, if we... take the power... the inverse... If we have multiplication of [lognormal] random variables, it will still be [lognormal]. Okay, keep this in mind. We are going to [use it] when we talk about multiple random variable vectors."*
12. **Second-order variance formula not needed.** [2:04:35 block]: *"if you take the variance... is going to be very difficult to calculate. So [we] don't have the very simple formula for the second order... variance."* Third and fourth order: *"we rarely do so."*
13. **Correlation assumptions are "very questionable".** [2:04:35 block, end]: *"we... either we assume they are perfectly uncorrelated... or we assume they are perfectly correlated... this can be very questionable."* Slide 03 p.4 caution: *"Neglecting statistical dependence among random variables may result in either overestimation or underestimation of uncertainty and reliability/risk."*
14. **Marginals are not enough.** *"Sometimes, if we only look at the marginal distribution... you are going to get something wrong."*; *"once we have more than one random variable we cannot just look at the marginal."*
15. **Projects.** Research-connection encouragement: *"try to build connections between what you have in your mind with what we have here."*

## 4. Worked problems and examples (S05)

### 4.1 Seismic hazard and earthquake damage (02c p.37–45): full set
**Data:**
- E[ln PGA] = μ_Y(M) = −3.1 + 0.8M − 1.1 ln(R+10), with R = 50 km, so ln 60 = 4.0943.
- Y = ln X ~ N(μ_Y, 0.36), σ_Y = 0.6.
- M takes the values "<6", 7, 8, 9, "≥10" with probabilities 0.85, 0.10, 0.03, 0.015, 0.005.

**Q1.** P(X>0.5 | M=8) = 1 − Φ((ln 0.5 + 1.204)/0.6) = 1 − Φ(0.851) = **0.197**.

**Q2. Mean magnitude.** E[M] = 0.85(5.5) + 0.10(7) + 0.03(8) + 0.015(9) + 0.005(10) = **5.8**.
- Trap: the open categories "<6" and "≥10" must be represented by a point value. The slide uses 5.5 and 10.
- Student [20:50]: "Why did we multiply 0.85 by 5.5?" Professor: *"I think I should use six... I would recommend use six... if it's less than six, I consider the six."* With 6, E[M] = **6.225**.
- The app should state the assumption explicitly. The slide answer is 5.8 (with 5.5).

**Q3.** P(X>0.5 | M=m) for each m.

| m | μ_Y(m) | z = (ln 0.5 − μ_Y)/0.6 | P(X > 0.5 \| M = m) |
|---|---|---|---|
| 7 | −2.004 | 2.18 | 0.0145 |
| 8 | −1.204 | 0.85 | 0.197 |
| 9 | −0.404 | −0.48 | **0.685** |

- The transcript's "0.655" is a mis-transcription; the slide value is 0.685.
- In class he extended Q3 to "given M is either 7, 8 or 9" via the **total probability theorem** with renormalized weights:
  - P(M=7 | M∈{7,8,9}) = P(M=7 ∩ M∈{7,8,9}) / P(M∈{7,8,9}) = 0.1/(0.1+0.03+0.015) = 0.1/0.145 = 0.690. Similarly 0.207 for M=8 and 0.103 for M=9 (mutually exclusive events).
  - P(X>0.5 | M∈{7,8,9}) = 0.0145(0.690) + 0.197(0.207) + 0.685(0.103) = **0.122**.
- Class Q&A: "what theory?" Student: "Bayes". Correct: total probability.
- His motivation: a designer cares about M=7–9. Lower magnitudes don't matter, and higher ones "we cannot fight against nature".

**Q4. Bayes (inverse inference).** P(M=m | X>0.5) = P(X>0.5 | m)P(m) / Σ_i P(X>0.5 | m_i)P(m_i).
- **Slide answers: 0.0643 (M=7), 0.263 (M=8), 0.457 (M=9).** I verified these are obtained with the **full prior over all 5 categories** (5.5 and 10 included). The denominator is P(X>0.5) = 0.0225, and the posteriors for M=5.5 and M=10 are 0.0005 and 0.215.
- If instead the analysis is restricted to M∈{7,8,9}, as in the class Q3 extension, the posteriors are 0.082, 0.336, 0.583. The third-party notes report 0.335 for M=8, i.e. the restricted version.
- **Trap: the normalizing set.** State which prior is used.
- His motivation: magnitude (energy release) cannot be measured directly, but acceleration can, so you infer M from the PGA.

**Q5. Hazard curve.** P(X>x) = Σ_i P(M=m_i)[1 − Φ((ln x − μ_Y(m_i))/0.6)].
- This is a CCDF, decreasing in x (02c p.42, log x-axis).
- Q&A [30:36]: "Shouldn't the function be an integral, not a sum?" Answer: a sum, because M is discrete. The curve is still continuous in x, since it is a weighted sum of continuous functions of x.
- He read the curve as "P(PGA > 0.5g) ≈ 45%". On the log axis the value 0.45 actually corresponds to x ≈ **0.05g** (re-computed P(X>0.05) = 0.455). The exact P(X>0.5) = 0.0225 and P(X>0.1) = 0.175. Treat the spoken "0.5g → 45%" as a misreading.
- He stressed this is a **toy PSHA**. Real PSHA also integrates over R, over multiple faults/sources, and over occurrence rates: "multiple layers of summation or integration".

**Q6. Median.**
- Conditional: e^{μ_Y(M)} = 0.135g (M=7), 0.300g (M=8), 0.668g (M=9). (M=5.5: 0.041g; M=10: 1.486g.)
- Unconditional: solve P(X ≤ x_{0.5}) = 0.5 (equivalently, CCDF = 0.5) to get **x_{0.5} ≈ 0.046g** (verified).
- Professor: read it from the CDF = 1 − CCDF at 0.5.
- Trap: the unconditional median is NOT the weighted average of the conditional medians.

**Q7. PDF.**
- Conditional: lognormal f_{X|M}(x | M) = 1/(x σ_ln √(2π)) exp[−(ln x − μ_Y(M))²/(2σ_ln²)], x>0.
- Unconditional: the mixture f_X(x) = Σ P(M=m_i) f_{X|M}(x | m_i), or the derivative of the CDF.
- He noted it can also be derived as a function of the RV Y (X = e^Y).

**Q8. Damage if PGA > 1.0g.** P(damage) = P(X>1.0) = Σ P(M=m_i)P(X>1.0 | m_i).
- No number is on the slide. Re-computed with the full prior: **0.0082**. The conditional values are P(X>1 | M) = 0.00042 (7), 0.0224 (8), 0.250 (9), 0.745 (10).
- The damage model is a step function: no damage if X<1.0g, damage if X>1.0g. This is a precursor of the fragility concept.

**Q9. Bayes with a density likelihood.** P(M=m | X=1) = f_{X|M}(1 | m)P(m) / Σ f_{X|M}(1 | m_i)P(m_i).
- Slide: 0.0186 (M=7), 0.1968 (M=8), 0.5872 (M=9), using the full prior (M=10 gets 0.197).
- Trap: given an *observed value* X=1.0 (not an exceedance event), use the PDF as the likelihood, not 1−Φ.

### 4.2 Steel tie, "trivial reliability problem involving one RV" (02c p.46)
- A = 1000 mm², S = 360 kN (deterministic), F_y ~ N(420, 25.2²) MPa. Failure = yielding.
- P_f = P[F_y ≤ S/A] = P[F_y ≤ 360 MPa] = P[Z ≤ (360−420)/25.2] = Φ(−2.381) = **0.0087** (0.87%).
- Concepts: standardization; he verified on the board that Z has mean 0 (by linearity) and variance 1 (Var[aX+b] = a²Var[X]).
- The limit state function g = F_y − S/A ≤ 0 is itself a function of a RV, G = g(F_y). If you know f_G, then P_f = P[G ≤ 0]. This motivates the "function of a RV" section.
- Trap: units (kN, mm², MPa) and the direction of the inequality (resistance *below* demand).

### 4.3 Discrete function of a RV (02c p.52)
- X ∈ {−2, −1, 0, 1, 2} with p_X = {0.1, 0.15, 0.3, 0.2, 0.25}.
- Z = X³ (one-to-one): values {−8, −1, 0, 1, 8} with the same probabilities {0.1, 0.15, 0.3, 0.2, 0.25}.
- Y = X² (two-to-one): Y ∈ {0, 1, 4} with p_Y(0) = 0.3, p_Y(1) = 0.2+0.15 = **0.35**, p_Y(4) = 0.25+0.1 = **0.35**. Sum = 1.
- Trap: add the masses of all x that map to the same y. (The professor said "0.35 and 0.1" for y=4, a slip; the slide is correct.)

### 4.4 PDF of a continuous one-to-one function (02c p.53–57)
- Conservation: f_X(x)dx = f_Y(y)dy.
- Increasing g: f_Y(y) = f_X(g⁻¹(y)) / g′(g⁻¹(y)).
- Decreasing g: dy<0, giving a minus sign. Unified: **f_Y(y) = f_X(x)|1/g′(x)| evaluated at x = g⁻¹(y)**.
- Cautions: (1) give the support of Y; (2) substitute x = g⁻¹(y) so the result is a function of y only ("we do not see x inside"); (3) the CDF follows from the PDF.
- Practical limitation: you need an analytic inverse and the derivative (sensitivity). That is hard for FE codes; DDM, the direct differentiation method, was his PhD work.

### 4.5 Not one-to-one (02c p.58–59)
- Divide the support of Y into zones (I, II, III) by the number of roots.
- In a zone with r roots: f_Y(y) = Σ_{k=1}^r f_X(x_k)|1/g′(x_k)|. In the example, zone II has 3 roots, one on a decreasing branch (x₁) and two on increasing branches (x₂, x₃).
- Classic exercise (not done in class): Y = X², X ~ N(0,1) gives f_Y(y) = [φ(√y) + φ(−√y)]/(2√y), y>0 (chi-square with 1 d.o.f.).

### 4.6 Lognormal derived as a function of a normal (02c p.60–61)
- Given Y ~ N(λ, ζ²) and X = e^Y (monotone increasing, one-to-one): f_X(x) = f_Y(ln x)·|1/e^y| = 1/(xζ√(2π)) exp[−½((ln x − λ)/ζ)²], x>0.
- Proof (2) via the CDF: F_X(x) = Φ((ln x − λ)/ζ). This is the most useful form for probability calculations.

### 4.7 Pipeline example 1: lognormal corrosion rate (02c p.63–65)
**Data:**

| Quantity | Value |
|---|---|
| Initial wall thickness t₀ | 12 mm |
| Diameter D | 0.762 m |
| Internal pressure P | 8.0 MPa |
| Yield strength F_y | 450 MPa |
| Remaining thickness | t(T) = t₀ − rT |
| Failure | σ_h = PD/(2t) > F_y ⇔ t < t_crit = PD/(2F_y) ⇔ r > r_crit(T) = (t₀ − t_crit)/T |
| Corrosion rate r | lognormal, μ_r = 0.20 mm/yr, COV = 0.25 |

**Steps:**
- σ_r = 0.25 × 0.2 = 0.05 (spoken).
- σ_ln = √ln(1 + 0.25²) = √ln 1.0625 = **0.246**.
- μ_ln = ln 0.20 − ½(0.246²) = −1.609 − 0.030 = **−1.639**.
- P_f(T) = P(r > r_crit(T)) = 1 − Φ((ln r_crit(T) − μ_ln)/σ_ln).

**Slide results:** T = 10: 6.9e−14; 20: 2.3e−6; 30: 0.00166; 40: 0.0386; 50: 0.1945. The plot reaches about 0.45 at 60 yrs.

**⚠ Unit error on the slide (verified numerically):**
- These numbers are reproduced exactly only if D is entered in **metres** with P in MPa. That gives t_crit = 8 × 0.762/900 = 0.0068 mm, i.e. failure only when the wall is essentially gone.
- With consistent units (D = 762 mm), **t_crit = 6.773 mm** and r_crit(T) = 5.227/T. The correct P_f is: T = 10: 2.9e−5; 20: **0.113**; 30: **0.669**; 40: 0.946; 50: 0.994.
- The third-party notes give P_f(30) ≈ 0.671, the correct-units value.
- For the app: use t_crit = 6.773 mm, and flag that the slide table is inconsistent. This is a nice "spot the unit trap" question.

**Concepts:**
- Lognormal parameters from mean and COV.
- The mean of the log is not the log of the mean: μ_ln = ln μ − ½σ_ln². The median of r is e^{μ_ln} = 0.194 < μ_r = 0.2.
- P_f grows with time (deterioration).

### 4.8 Pipeline example 2: PDF of the hoop stress (02c p.66–67)
- ln t ~ N(μ_{ln t}, σ²_{ln t}). σ_h = C/t with C = PD/2 deterministic.
- Inverse: t = C/σ. |dt/dσ| = C/σ².
- f_{σh}(σ) = f_t(C/σ)·C/σ² = 1/(σ σ_{ln t}√(2π)) exp[−(ln C − ln σ − μ_{ln t})²/(2σ²_{ln t})], σ>0.
- **In-class question [1:41:25]:** *"Can you tell me what's the distribution type for the hoop stress? Is it normal, or [lognormal], or none of them?"* Answer: **lognormal**, with μ_{ln σ} = ln C − μ_{ln t} and σ_{ln σ} = σ_{ln t}. Method: compare the functional form with the lognormal PDF.
- General rule: products, quotients and powers of lognormals remain lognormal (ln is linear in them). Sums of normals remain normal.

### 4.9 First- and second-order approximations of moments (02c p.69–70) applied to the hoop stress
- Taylor expansion around μ_X:
  - First order: E[g(X)] ≈ g(μ_X); Var[g(X)] ≈ (dg/dX|_{μX})² Var[X].
  - Second order: E[g(X)] ≈ g(μ_X) + ½ (d²g/dX²|_{μX}) Var[X]. (The slide has a typo, "+ +".)
- Board application: Var[σ_h] ≈ (d(C/t)/dt|_{μt})² Var[t] = (C/μ_t²)² Var[t]. The derivative of 1/t is −1/t². He wrote it with P D/2 and mis-spoke "1 − t²".
- 1/t is "far away from linear", so the first order may be poor; use the second-order mean. The added term depends on the curvature g″ and on Var[X]. Accuracy depends on both the nonlinearity and the input uncertainty.
- The second-order variance has no simple formula and is not needed. Higher orders are "rarely" used.
- Numerical illustration (mine, for the app):
  - C = PD/2 = 3048 N/mm, t with μ_t = 8 mm and δ = 0.10.
  - FO: E ≈ 381 MPa, σ ≈ 38.1 MPa.
  - SO: E ≈ 381 + ½(2C/μ_t³)(0.8²) = 384.8 MPa.
  - Exact with lognormal t: 384.8 MPa. So the SO mean is essentially exact here.

### 4.10 Random vector motivation (03 p.3–12)
- RV lists: an RC beam (f'c, f_y, dead load, live load) and a pipeline (yield strength, wall thickness, diameter, corrosion/crack sizes).
- Common engineering assumption: statistical independence and individual modeling. Dependence examples: concrete strength and elastic modulus; dead load and moment resistance for RC beams/slabs; corrosion defect size and inspection error.
- 2D discrete example: the same marginals (0.5/0.5) for (a) independent, joint 0.25 each; (b) perfect positive Y = X, joint 0.5 on the diagonal; (c) perfect negative Y = 1 − X. 3×3 example: independent 1/9 each vs diagonal 1/3.
- Bivariate normal with N(0,1) marginals and ρ = 0, +0.8, −0.8: identical marginals, different joint shapes (circular vs elliptical contours).
- Lesson: the **marginals do not determine the joint**. Concrete test data (f'c, E_c, splitting strength) must be studied jointly.

### 4.11 Two-coin random vector (03 p.14)
- X(T,H) = (0,1)ᵀ, X(H,H) = (1,1)ᵀ, X(T,T) = (0,0)ᵀ, X(H,T) = (1,0)ᵀ.
- For physical tests (f'c and E), the numbers already form a "natural mapping".

### 4.12 Joint PMF, CDF, marginals (03 p.15–23)
- Properties: 0 ≤ p_XY ≤ 1 and Σ p_XY = 1.
- F_XY(x,y) = Σ_{x_i≤x, y_j≤y} p_XY: the probability content in the lower-left quadrant.
- Marginals: p_X(x_i) = Σ_j p_XY(x_i, y_j), F_X(x) = F_XY(x, +∞).
- Joint CDF properties (spoken): F(−∞, −∞) = 0, F(+∞, +∞) = 1, non-decreasing.
- Continuous (spoken): P[x < X ≤ x+dx, y < Y ≤ y+dy] = f_XY(x,y)dx dy and F_XY = ∫_{−∞}^x∫_{−∞}^y f_XY du dv.

## 5. Conceptual key points and misconceptions (S05)

- **Total probability vs Bayes.**
  - Going from causes (M) to effect (PGA), averaging over the unknown cause, is the total probability theorem: P(A) = Σ P(A | B_i)P(B_i).
  - Going from the observed effect back to the cause is Bayes: P(B_i | A).
  - Students confuse the two; the professor asked precisely this.
- **The conditioning set matters.** When conditioning on a subset {7,8,9}, renormalize: P(M=7 | M∈{7,8,9}) = P(M=7)/P(M∈{7,8,9}). The slide's Bayes answers use the full prior, while the in-class extension used the subset. Always state the "big condition", which "is always there".
- **Conditional distributions behave like ordinary ones.** Replace f_X by f_{X|F} in every formula (mean, moments, variance). All properties are preserved.
- **Event vs value in Bayes.** With an exceedance event (X>0.5) the likelihood is a probability (1−Φ). With an observed value (X=1.0) it is a density f_{X|M}(1|m), because P(X=1)=0 for a continuous RV, linking back to the S04 key point.
- **Exceedance curve = CCDF.** Median from CCDF = 0.5. PDF = −d(CCDF)/dx. The unconditional median is not the average of the conditional medians; the mixture PDF is the weighted sum of the conditional PDFs.
- **A sum over a discrete M still gives a curve continuous in x.**
- **Simplifications in the PSHA toy model:** a single R, a single source, the occurrence of the event is assumed, open magnitude bins are replaced by point values. Real PSHA uses multiple layers of integration.
- **PBEE chain:** hazard (IM) → structural response (EDP) → damage → loss. The same logic applies to wind, fire, tsunami and pipelines (e.g. landslide permanent ground displacement).
- **Limit state function:** g ≤ 0 is failure (≤ 0 includes the boundary), g > 0 is safe. P_f = P[g(X) ≤ 0]. With one RV this is just a CDF evaluation.
- **Function-of-RV pitfalls:** forgetting the support (exam points!); forgetting the absolute value (a negative "PDF" for decreasing g); leaving x inside f_Y; for a non-monotonic g, forgetting to sum over all roots; for a discrete many-to-one map, forgetting to add masses.
- **Exact PDF transformation is only feasible for simple analytic g.** It is not the reliability-analysis path for FE models (inverse and derivatives unavailable). This motivates approximate methods (FO/SO moments) and, later, reliability methods and sampling.
- **Lognormal parameters:**
  - λ = μ_ln X and ζ = σ_ln X are the mean and std **of ln X**, not of X.
  - ζ² = ln(1+δ²) and λ = ln μ − ½ζ².
  - For small δ, ζ ≈ δ (e.g. 0.246 vs 0.25).
  - The median of X is e^λ, which is below the mean. Ordering: mode < median < mean (right-skewed).
  - The professor's main warning: first check whether a given statistic refers to X or to ln X.
- **Lognormal closure:** if X is lognormal, then aX^b is lognormal (and 1/X), and products of independent lognormals are lognormal. Sums of normals are normal. In the S04 terms: additive effects give a normal (CLT); multiplicative effects give a lognormal.
- **The second-order mean correction** ½g″(μ)σ² shows the bias of the FO mean. It grows with curvature and with variance. For convex g (e.g. 1/t), E[g] > g(μ) (Jensen).
- **Dependence:** ignoring correlation can over- or underestimate uncertainty and P_f. Common practice assumes either independence or perfect correlation, both "questionable".
- **AI-checking caution:** P(A∩B) ≤ min(P(A), P(B)). An AI claiming otherwise is wrong; don't blindly accept AI answers.

## 6. Important formulas to use (S05)

| Formula | Meaning | Validity / note |
|---|---|---|
| P(A) = Σ_i P(A \| B_i)P(B_i) | total probability | B_i mutually exclusive and collectively exhaustive (within the conditioning set) |
| P(B_i \| A) = P(A \| B_i)P(B_i)/Σ_j P(A \| B_j)P(B_j) | Bayes | Use f(x \| B_i) as the likelihood for an observed continuous value |
| P(B \| A) = P(AB)/P(A) | conditional probability | P(A) ≠ 0 |
| F_{X\|F}(x \| F) = P[X≤x ∩ F]/P[F]; f_{X\|F} = dF_{X\|F}/dx | conditional CDF/PDF | e.g. a truncated distribution |
| μ_{X\|F} = ∫x f_{X\|F}dx; Var[X \| F] = ∫(x−μ_{X\|F})² f_{X\|F}dx | conditional moments | |
| P(X>x) = Σ_i P(M=m_i)[1 − Φ((ln x − μ_Y(m_i))/σ_Y)] | hazard curve (mixture CCDF) | X \| M lognormal |
| f_X(x) = Σ_i P(M=m_i) f_{X\|M}(x \| m_i) | mixture PDF | |
| P_f = P[R ≤ S] = P[g ≤ 0]; for normal R and deterministic S: Φ((S − μ_R)/σ_R) | one-RV reliability | |
| p_Y(y) = Σ_{x: g(x)=y} p_X(x) | discrete function of a RV | |
| f_Y(y) = f_X(x)\|1/g′(x)\| at x = g⁻¹(y), plus the support of Y | continuous monotone g | one-to-one |
| f_Y(y) = Σ_k f_X(x_k)\|1/g′(x_k)\| | non-monotone g | sum over all roots in each zone |
| X ~ LN(λ, ζ²): f_X = 1/(xζ√(2π)) exp[−½((ln x − λ)/ζ)²], x>0 | lognormal PDF | |
| P[X ≤ x] = Φ((ln x − λ)/ζ); P[X > x] = 1 − Φ((ln x − λ)/ζ) | lognormal probabilities | **the workhorse formula** |
| ζ² = ln(1+δ_X²); λ = ln μ_X − ½ζ² | X stats → log stats | δ_X = σ_X/μ_X |
| μ_X = e^{λ + ½ζ²}; σ_X = μ_X√(e^{ζ²} − 1); median = e^λ | log stats → X stats | |
| E[g(X)] ≈ g(μ_X); Var[g(X)] ≈ (g′(μ_X))² Var[X] | first-order approximation | good for nearly linear g and small σ |
| E[g(X)] ≈ g(μ_X) + ½ g″(μ_X) Var[X] | second-order mean | no simple SO variance |
| p_XY(x,y) = P[X=x, Y=y]; F_XY(x,y) = P[X≤x ∩ Y≤y] | joint PMF/CDF | |
| p_X(x_i) = Σ_j p_XY(x_i, y_j); F_X(x) = F_XY(x, +∞) | marginals | |
| P[x<X≤x+dx, y<Y≤y+dy] = f_XY dx dy; F_XY = ∫∫ f_XY | joint PDF (continuous) | |

Not important to memorize, per the professor: the separate increasing/decreasing derivations (use the unified formula); the alternative CDF-based derivation (skipped); both lognormal proofs (understand only); the lognormal relation formulas ("I even stop memorizing", but you must apply them correctly); the SO variance; third- and higher-order expansions.

---

# 7. Exam-style question ideas (S04 + S05), in the professor's style

1. **(Truncation: his stated favorite.)** The yield strength is modeled as F_y ~ N(μ, σ²). A colleague objects that it can be negative.
   - (a) How would you defend the normal model quantitatively?
   - (b) Write the PDF of F_y truncated to F_y > 0.
   - (c) Does truncation change P_f for P[F_y ≤ s]? By how much?
   - *Answer:*
     - (a) Compute P(F_y < 0) = Φ(−μ/σ) = Φ(−1/δ). It is negligible for δ ≲ 0.2.
     - (b) f(x | X>0) = f_X(x)/[1 − Φ(−μ/σ)] for x > 0, and 0 otherwise. This is the conditional PDF definition with F = {X>0}.
     - (c) P[0 < F_y ≤ s]/P[F_y > 0] = [Φ((s−μ)/σ) − Φ(−μ/σ)]/[1 − Φ(−μ/σ)]. The change is practically nil when Φ(−μ/σ) ≈ 0. Alternative fix: a lognormal.
2. **(Recognize the PDF.)** f_X(x) = (1/(x·0.3·√(2π))) exp[−(ln x − 3.4)²/0.18], x>0. Identify the distribution, λ, ζ, the median, the mean and the COV.
   - *Answer:* lognormal LN(3.4, 0.3²) (note 2ζ² = 0.18).
   - Median e^{3.4} = 29.96; mean e^{3.4+0.045} = 31.3; δ = √(e^{0.09} − 1) = 0.307.
3. **(Support trap.)** X ~ Uniform(0, 2), Y = X². Find f_Y(y) with its support.
   - *Answer:* f_Y(y) = (1/2)·1/(2√y) = 1/(4√y) for 0 < y ≤ 4, and 0 elsewhere. Check: ∫₀⁴ (1/(4√y)) dy = 1.
   - Variant: X ~ Uniform(−1, 1), Y = X². This is two-to-one: f_Y = 2·(1/2)·1/(2√y) = 1/(2√y), 0 < y ≤ 1.
4. **(E[g] ≠ g(E).)** The moment capacity is M_r = a f_y − b f_y² (nonlinear). Can you get E[M_r] by plugging μ_fy into the formula? Give E[M_r] exactly and its first-order approximation.
   - *Answer:* No. Exactly, E[M_r] = aμ − b(σ² + μ²) using E[X²] = σ² + μ². The FO approximation aμ − bμ² misses −bσ². The SO approximation is exact here because g is quadratic.
5. **(Mean square vs square of the mean.)** μ_X = 10, E[X²] = 109. Find σ_X and δ_X.
   - *Answer:* Var = 109 − 100 = 9, so σ = 3 and δ = 0.3.
6. **(Characteristic value.)** f'c ~ N(35, 4²) MPa. Find the specified (5th-percentile) strength and P(f'c < specified).
   - *Answer:* 35 − 1.645(4) = 28.4 MPa; the probability is 5% by definition. Trap: the answer is not μ − σ or μ − 2σ.
7. **(Lognormal stats vs log stats.)** A corrosion rate has a mean of 0.3 mm/yr and COV 0.4.
   - (a) Find λ and ζ.
   - (b) P(r > 0.5).
   - (c) A student uses ln(0.3) as the mean of ln r. What error does that cause?
   - *Answer:*
     - (a) ζ = √ln(1.16) = 0.385; λ = ln 0.3 − 0.074 = −1.278.
     - (b) 1 − Φ((ln 0.5 + 1.278)/0.385) = 1 − Φ(1.519) ≈ 0.064.
     - (c) ln μ overestimates λ by ½ζ², which overestimates the exceedance probability (it uses the median = mean).
8. **(Function of a lognormal.)** t ~ LN(λ_t, ζ_t²) and σ_h = PD/(2t). What is the distribution of σ_h? Give its parameters and the P_f for a yield strength F_y.
   - *Answer:* lognormal with λ_σ = ln(PD/2) − λ_t and ζ_σ = ζ_t. P_f = 1 − Φ((ln F_y − λ_σ)/ζ_t).
9. **(Total probability vs Bayes.)** M ∈ {6, 7} with P = 0.8, 0.2. P(damage | M=6) = 0.01 and P(damage | M=7) = 0.10. Find (a) P(damage) and (b) P(M=7 | damage). Name the theorem in each case.
   - *Answer:* (a) total probability: 0.008 + 0.02 = 0.028. (b) Bayes: 0.02/0.028 = 0.714.
10. **(Conditioning set.)** Same seismic data as the lecture. Compute P(M=8 | M∈{7,8,9}) and explain why P(M=8 | PGA>0.5g) differs when the prior includes M≥10.
    - *Answer:* 0.03/0.145 = 0.207. The posterior changes with the normalizing set: 0.263 with the full prior vs 0.336 when restricted to {7,8,9}. M≥10 absorbs about 21% of the posterior.
11. **(Event vs value likelihood.)** A seismometer records PGA = 1.0g exactly. Why can't you use P(PGA = 1.0 | M) in Bayes? What do you use instead?
    - *Answer:* For a continuous RV, P(X=1.0) = 0. Use the density f_{X|M}(1.0 | m) as the likelihood; the dx cancels between numerator and denominator.
12. **(Read a hazard curve.)** Given a CCDF P(PGA>x), how do you get the median, the PDF, and the probability that PGA lies between 0.1g and 0.3g?
    - *Answer:* The median is x where CCDF = 0.5. The PDF is −dG/dx. P(0.1 < X ≤ 0.3) = G(0.1) − G(0.3).
13. **(Unit trap, pipeline.)** t₀ = 12 mm, D = 0.762 m, P = 8 MPa, F_y = 450 MPa. Compute t_crit.
    - *Answer:* t_crit = PD/(2F_y) = 8 × 762/900 = 6.77 mm. Using D in m gives 0.0068 mm, which is meaningless and is exactly the error behind the slide's P_f table (correct P_f(30 yr) ≈ 0.67, not 0.0017).
14. **(Is first order adequate?)** For σ_h = C/t with δ_t = 0.05 vs δ_t = 0.30, compare the FO and SO means. When is FO acceptable?
    - *Answer:* The relative bias of the FO mean is ½g″σ²/g = δ_t² (since g″ = 2C/t³). That is 0.25% at δ = 0.05 and 9% at δ = 0.30. FO is fine for small COV and mild nonlinearity.
15. **(Marginals vs joint.)** X and Y are each Bernoulli(0.5). What is P(X=1, Y=1)? What other information do you need?
    - *Answer:* It cannot be determined from the marginals alone. It ranges from 0 (perfect negative dependence) through 0.25 (independent) to 0.5 (perfect positive). You need the joint PMF (or the dependence/correlation). Neglecting dependence can over- or underestimate the risk.
16. **(CLT.)** The total floor load is the sum of 40 independent item weights, each with mean 0.5 kN and std 0.3 kN (skewed). Approximate P(total > 23 kN).
    - *Answer:* S ≈ N(20, 40 × 0.09 = 3.6), σ_S = 1.897. P = 1 − Φ(3/1.897) = 1 − Φ(1.581) ≈ 0.057. Justification: additive effects.
17. **(Expectation vs sample mean.)** Two labs test X52 pipe steel and report mean f_y = 52.1 and 53.4 ksi. Is the true mean random? Explain the discrepancy and how to reduce it.
    - *Answer:* E[X] is fixed but unknown. Each X̄ is one realization of a random statistic with variance σ²/n. Increase n (LLN), keeping the data quality in mind.
18. **(Mean/median/mode.)** For a right-skewed lognormal load, which is largest: the mean, the median or the mode? If a code uses the median as the "typical" load, is that conservative relative to the mean?
    - *Answer:* mode < median < mean. Using the median is unconservative relative to the mean for loads.
