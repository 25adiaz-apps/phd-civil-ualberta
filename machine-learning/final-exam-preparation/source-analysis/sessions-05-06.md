# CIV E 779 – Source analysis of Sessions S05 (2026-10-02) and S06 (2026-10-09)

**Scope.** S05 sits in the folder "05 - 2026-10-02 - Support Vector Machines" but is really the second half of **Lecture 5, "Practical Implementation of Machine Learning Algorithms"**: model selection, train/dev/test, cross-validation, metrics, bias/variance, regularization and learning curves. S06 sits in the folder "06 - 2026-10-09 - Artificial Neural Networks" but is really **Lecture 6, "Support Vector Machine"**.

**Sources read in full:**
- S05: the full Otter transcript (1:49:14 of audio; the break and the student presentation were not recorded) and Lecture 5 slides, pp. 11–44, all viewed as images (pp. 1–10 skimmed; they were covered in S04).
- S06: the full Otter transcript (1:50:32; break and presentation not recorded) and all 47 slides of Lecture 6, viewed as images.
- Also checked: the "Final Exam – Sample Questions" deck (pp. 8–15 belong to these sessions), Assignment 3 (it covers exactly these two sessions), the S01 schedule slide, and the `estudio/` notes of both sessions.
- Every calculation was verified in Python with the repo `.venv` (scripts in the scratchpad: `s0506/verify.py`, `s0506/verify_questions.py`).

**Timestamps.** Otter puts one timestamp per speaker block, and some blocks last 5–10 minutes. A citation like "S05 37:07–43:39" means the quote is inside that block.

---

## 0. Final-exam information found in these sessions

| # | Session / time | Verbatim (ASR-cleaned only where obvious) | Interpretation |
|---|---|---|---|
| 0.1 | S06 00:00–02:54 | "And also for I think I think this department just released the final exam, so you can check it in your very class. Right now, it says December 22, but I'm not sure whether this is the transition or it's final time. So we will know if give you notification if we make sure ... maybe after two or three weeks, they can make sure your time and the content and ... announce them to you. Just remember to check your email and the education [Ed] discussion." | Department schedule showed **Dec 22, 2026**, not confirmed at that time. Time and **content** would be announced later by email or Ed Discussion. |
| 0.2 | S05 09:33–11:25 | Analogy given to explain why tuning on the test set is biased: "We have an exam, so I always tell you you can do some practice for final exam. But always I give you some some questions related to linear regression. So you will tend to think, okay, in final exam we will have lots of example related to linear regression ... Actually, in the final exam, you will have lots of machine learning topics." | A hypothetical, not an announcement. Still, the lecturer frames the final as covering "lots of machine learning topics", so do not overfit to one topic. |
| 0.3 | S06 1:22:46 | "So for each of the course, I'll upload like 24 hours after the course." (the annotated slides) | Annotated slides were posted after every class. The annotated versions of Lecture 6 slides 16, 25, 30, 38 and 46 reappear in the Sample Questions deck (pp. 11–15) with handwritten solutions. |
| 0.4 | S06 00:00 | Final project: "you will use ... some of your engineering problem and use machine learning to solve it ... maximum should be three, or you can do it just yourself." | Not exam content. Logistics only. |

**Direct overlap with the released Sample Questions deck (high value):**
- SQ p.8, p.9, p.10 = Lecture 5 slides 33, 34, 35 (bridge-type classifier, Examples 1–3), with the same text and answers.
- SQ p.11 = L6 slide 16 (C vs λ). The handwritten annotation reads "λC/2 = 1/2 → C = 1/λ".
- SQ p.12 = L6 slide 25 (‖θ‖ from projections). Annotation: "‖θ‖·p = 1, p = 2, ‖θ‖ = 1/2"; for the negative side "‖θ‖·p⁽¹⁾ = −1, p⁽¹⁾ = −2".
- SQ p.13 = L6 slide 30 (3-point hand-solved SVM). Annotations: θ₀ = −11/5, θ₁ = 2/5, "θ₃ = 4/5" (sic, should be θ₂). The lines 2x₁+4x₂−11=0 and 4x₁+8x₂−22=0 are both crossed out, meaning these scalings do not satisfy θᵀx = ±1.
- SQ p.14 = L6 slide 38 (landmark prediction). The handwriting gives the parameters that the slide omits: **θ₀ = −0.5, θ₁ = 1, θ₂ = 1, θ₃ = 0**.
- SQ p.15 = L6 slide 46 (choose kernel/C/σ² → **B: cross-validation data**). The sketch shows an outlier "x" among the "o" class.
- SQ p.6 (regularization with λ = 10¹⁰ → "fails to fit even training data well") is the S04/S05 regularization idea. L5 slide 36 shows the same mechanism with λ = 10000 (θ₁, θ₂, … ≈ 0, h_θ(x) ≈ θ₀).

**Assignment 3 (dated Oct 5, 2026) maps exactly onto these two sessions.** Its Q1.1–1.5 cover bias/variance, the reason for three splits, ≥3 cross-validation types with pros and cons, and why regularization helps. Q1.6 is 5-fold CV. Q2 is hard vs soft margin, a linear SVM in sklearn and the effect of the regularization parameter with an added outlier. Q3 is a 10-question multiple-choice quiz on this content (Section 6.6 has details). That quiz shows the instructors' MCQ style for this material.

---

## 1. Actual topics per session

**Lecturer.** Per the S01 schedule slide (L1 p.2), weeks 4, 5 and 6 (Sept 25, Oct 2, Oct 9) are assigned to **Yuezhen Gao**. The transcripts are consistent with one lecturer ("Hablante 1") both days: same speech pattern, and in S06 1:22:46 "I'll upload [annotated slides] 24 hours after the course". So S05 and S06 were both lectured by **Yuezhen Gao**; identification by voice is not possible from text. The schedule labels ran one topic behind what was actually taught: S05's label says SVM but practical tips were taught; S06's label says ANN but SVM was taught.

### S05 – 2026-10-02 – Lecture 5 (pp. 11–44), "Practical Implementation of ML Algorithms" (continuation from S04)

| Approx. time | Slides | Content |
|---|---|---|
| 00:00–06:08 | 11–14 | Train/test procedure for linear regression (J_test with 1/2m) and logistic regression. Overfitting reminder. Model selection by polynomial degree d = 1…10 using the test set (pick d = 5). **Problem: J_test(θ⁽⁵⁾) is an optimistic estimate because d is fit to the test set.** |
| 06:08–11:25 | 14 | Student questions on why it is "optimistic". Exam analogy (Section 0.2). |
| 11:30–15:32 | 15–16 | Three splits: training / validation (dev, cross-validation) / test, with definitions. Parameter vs hyperparameter. |
| 15:40–20:08 | 17–18 | J_train, J_cv, J_test formulas. Model selection with the CV set: pick the minimum J_cv (d = 4). The test set is not touched until the model is chosen. |
| 20:08–26:15 | 19–20 | Student question (adding features). Hyperparameter vs parameter definitions. Hold-out is good for large datasets but not for small ones. **K-fold CV** introduced. |
| 26:15–37:07 | 21–23 | K-fold procedure (k = 5: 80/20), average performance, k = 5 or 10 common. **Leave-one-out (k = n)**: "very extreme case ... we usually don't use it". Hold-out vs K-fold summary. Student questions. |
| 37:07–49:17 | 24–26 | **Metric ≠ cost function.** Regression metrics: MSE, relative squared error, MAPE. Confusion matrix; precision, recall, accuracy, F1. **"Establish a single-number evaluation metric."** Student questions (low precision; which metric for crack detection). |
| 49:17–55:45 | 27–30 | Compare with the optimal error rate: **set a target error (e.g. human-level) before optimizing.** Bias/variance introduced (high bias = underfit, high variance = overfit) with definitions. |
| 55:45–57:54 | 30 | High-variance definition, then "we can have like 20 minutes break, and after that we will do the presentation". |
| **57:54–58:57** | – | **Break + student presentation, NOT recorded.** At 1:03:44 the lecturer refers back to it: "as the previous team mentioned, …" (in the context of overfitting). The presenter, team and exact topic are not identifiable from the transcript. The lecturer's only comment is that remark. Whether presentations are examinable is unknown. Per L1 p.5 they are individual 6-minute talks on a topic from a Google Sheet. |
| 58:57–1:07:25 | 31–32 | Error vs degree d: J_train decreases monotonically, J_cv is U-shaped. **Quiz to class: J_cv/J_test high → bias or variance?** Diagnostic rule: J_cv ≈ J_train ≫ 0 → bias; J_cv ≫ J_train ≈ 0 → variance. |
| 1:07:25–1:22:07 | 33–35 | **Bridge-type classifier Examples 1–3**, answered by students and the lecturer. Long student discussion of Example 1. Lecturer: "don't need to overthink". |
| 1:22:07–1:29:28 | 35–38 | Example 3: both high bias and high variance can co-exist (unlike over- and underfitting). Regularization vs bias/variance (large λ → high bias, small λ → high variance). Choosing λ: try λ = 0, 0.01, 0.02, …, 10 and pick the minimum J_cv. |
| 1:29:28–1:44:30 | 38–40 | Same procedure for λ; the test set is kept until the end. **J_train and J_cv vs λ** ("like the reverse" of the degree plot). **Learning curves** (error vs m), called "another very important thing". |
| 1:44:36–1:49:14 (end) | 41–44 | High-bias learning curve: more data "will not help much". High-variance learning curve: more data "is likely to help". Slide 43 (fixes for high bias and high variance) **shown only briefly**: "due to the time, we'll just follow here". Slide 44 bulls-eye diagram mentioned in one sentence. |

**Not covered in S05 (state explicitly to the app):** error analysis (manual inspection of misclassified examples), skewed classes as a named topic, satisficing vs optimizing metrics, stratified CV, any formal "avoidable bias" term, human-level performance as a bias proxy beyond slide 27, and Andrew Ng's dev/test distribution rules. The bias/variance definitions on slides 33–35 are quoted from Ng's *Machine Learning Yearning* ("We think of this informally as the algorithm's bias/variance"), and the deck's p.4 (S04) cites MLY. Slides 1–10 (general process, "scale drives ML progress", "how to improve a learning algorithm", "Evaluate your model") belong to S04.

### S06 – 2026-10-09 – Lecture 6 (all 47 pp.), "Support Vector Machine"

| Approx. time | Slides | Content |
|---|---|---|
| 00:00–02:54 | 1–3 | Admin: final project, final exam Dec 22 (tentative). Why SVM: logistic regression (LR) gives *a* boundary; SVM gives the max-margin one. |
| 02:56–09:22 | 3–5 | Margin and **support vectors** (the closest points). Labels **{−1, +1}** instead of {0, 1} "to simplify mathematical calculation". Decision boundary θᵀx = 0. Distance r = y·θᵀx/‖θ‖. |
| 09:22–15:13 | 5–6 | Assume y(θᵀx) ≥ 1, so the closest distance is 1/‖θ‖ per side. **Maximize 2/‖θ‖ ⇔ minimize ½‖θ‖²** s.t. y(θᵀx) ≥ 1. |
| 15:13–22:27 | 6–8 | Student question (where does the 2 come from). Is the hard margin the best way? It overfits to an outlier. **Soft margin**: ½‖θ‖² + C × penalty. Effect of C (very large, intermediate, very small). |
| 22:27–30:18 | 8–10 | Trade-off between margin and the number of mistakes. **Hinge loss**: cost₁ and cost₂ regions (θᵀx >, =, < ±1). |
| 30:18–37:48 | 11–14 | LR vs SVM loss functions for labels {−1,1} and {0,1}. The regularization term is optional in LR but part of the SVM cost. Sigmoid recap. Log loss vs hinge: SVM ignores points beyond the margin, LR keeps pushing all points. |
| 37:48–41:16 | 14–15 | Student question (hinge intercept at −1). SVM hypothesis. **Quiz posed (slide 16), "one minute to think".** |
| 41:49–45:21 | 16 | Quiz explanation: multiplying a cost by a constant does not change the optimal θ, hence **C = 1/λ**. |
| 45:30–49:38 | 17–20 | Large margin intuition I: want θᵀx ≥ 1 (not just ≥ 0). Student question on C = 1/λ. Linearly separable case. Outliers vs C. |
| 49:38–1:00:48 | 21–23 | Large margin intuition II: vector inner product and projection p = uᵀv/‖u‖ (can be negative). Example θ₁ = θ₂ = 1: the θ vector is **perpendicular to the decision boundary**. p·‖θ‖ = θᵀx. |
| 1:00:48–1:10:16 | 24–25 | Larger projections give larger margin and smaller ‖θ‖. **Quiz (slide 25): ‖θ‖ = 1/2**, "two minutes". |
| 1:10:23 | – | "Let's take a break and get back at 3:30, and later we will do the presentation." **Break and presentation NOT recorded** (no topic recoverable). |
| 1:10:23–1:22:41 | 26–30 | Gradient descent (simultaneous update). Multi-class with one-vs-all. **3-point hand-solved SVM example** (explained quickly: "because of time ... you can take a detailed look after class"). |
| 1:22:46–1:31:37 | 31–36 | Annotated slides comment. Kernels for non-linear boundaries. Kernel list (polynomial, Gaussian, sigmoid). Mercer's theorem. Gaussian similarity with landmarks; f ≈ 1 near, ≈ 0 far. |
| 1:31:37–1:39:30 | 37–40 | Effect of σ² (l = (3,5); σ² = 1, 0.5, 3). **Landmark prediction example (P, Q, R)**. Choosing landmarks = training examples. |
| 1:39:30–1:46:23 | 41–46 | SVM with kernels (f ∈ ℝ^{m+1}, predict y = 1 if θᵀf ≥ 0). **SVM parameters: C (=1/λ) and σ² vs bias/variance.** Using an SVM: packages find the support vectors; you choose C, kernel and σ². **Quiz (slide 46).** |
| 1:46:23–1:50:32 | 46–47 | Quiz answer B. LR vs SVM vs NN by n (features) and m (examples). Next lecture: neural networks. |

**Not covered in S06:** feature scaling before the Gaussian kernel (absent from slides and transcript, though Assignment 3 Q3.6 marks "SVM doesn't require feature scaling" as NOT true); the dual problem and Lagrange multipliers; slack variables ξ (the soft margin is written only as "C × some penalty", then the hinge loss); the numeric n/m thresholds from Ng (1–1000 / 10–10,000 / 50,000+), which are not on slide 47; SVM probabilities.

---

## 2. Nomenclature (instructors' exact notation)

### S05 (Lecture 5)
| Symbol | Meaning | Notes / clashes |
|---|---|---|
| m, m_cv, m_test | number of training, CV and test examples | slide 11 writes J_test with 1/2m and Σ to m (should be m_test) |
| (x⁽ⁱ⁾, y⁽ⁱ⁾), (x_cv⁽ⁱ⁾, y_cv⁽ⁱ⁾), (x_test⁽ⁱ⁾, y_test⁽ⁱ⁾) | examples of each split | |
| h_θ(x) = θ₀ + θ₁x + … + θ_d x^d | polynomial hypothesis | slides 18/19 write "θ₀ + θ₁x₁ + … + θ₄x⁴" (x₁ typo) |
| d | degree of polynomial (a **hyperparameter**, the "extra parameter") | |
| θ⁽ᵈ⁾ (e.g. θ⁽⁵⁾, θ⁽⁴⁾) | parameter vector of model number d (or of the 5th λ value) | superscript means model index, **not** example index: clash with x⁽ⁱ⁾ |
| J(θ) | training objective (with regularization if any) | |
| J_train, J_cv, J_test | **un-regularized** half-MSE on each split, 1/(2·m_split) | J_train has no λ term even when J(θ) has one (slide 37) |
| λ | regularization parameter, term (λ/2m)Σθ_j², **j = 1…** (θ₀ not regularized) | slides 36–39 show the upper limit "m" (typo for n) |
| k, n (slide 21) | number of folds, **n = total number of training data points** | clash: elsewhere n = number of features. Slide writes "n/v" (typo for n/k) |
| performance_i | performance on fold i; CV accuracy = (1/k)Σ performance_i | slide 21 says "choose the method with the highest CV accuracy"; elsewhere "lowest J_cv" |
| yᵢ, ŷᵢ, ȳ, n (slide 25) | true value, prediction, mean, number of samples | n is again a sample count here |
| TP, FN, FP, TN | confusion matrix cells; rows = actual, columns = predicted (P, N) | |
| "dev set" = "validation set" = "cross-validation set" = "hold-out cross-validation set" | all synonyms in this course | |

### S06 (Lecture 6)
| Symbol | Meaning | Notes / clashes |
|---|---|---|
| y ∈ {−1, +1} | SVM labels | logistic regression used {0, 1}. Slides 12, 15, 16, 25, 38, 41 still mix in {0,1} forms: slide 25 writes "if y⁽ⁱ⁾ = 0" for the negative constraint |
| f_θ(x) = θᵀx | decision function (slide 5) | **clash:** f later means kernel features f_i |
| h_θ(x) | prediction: 1 if θᵀx ≥ 0, else −1 (or 0) | slide 5 uses "> 0 → 1, ≤ 0 → −1"; slide 15 uses "≥ 0 → 1, < 0 → 0 (−1)" (boundary inconsistency) |
| r = y·θᵀx/‖θ‖ | signed (made positive) distance of a sample to the boundary | |
| ‖θ‖ | Euclidean norm, with θ₀ excluded in ½Σ_{j=1}^n θ_j² | slides 5/6 write ‖θ‖ loosely |
| margin = 2/‖θ‖ | full width between θᵀx = +1 and θᵀx = −1 | one side = 1/‖θ‖ |
| C | SVM penalty weight on the hinge terms; **C = 1/λ** | |
| penalty₁/penalty₂ (slides 9, 12, 15), cost₁/cost₂ (slides 10, 18, 26, 33), cost₁/cost₀ (slides 16, 41) | hinge pieces for the positive and negative class | same functions, three names. cost₁(z) = max(0, 1−z); cost₂(z) = cost₀(z) = max(0, 1+z) |
| (1+y⁽ⁱ⁾)/2, (1−y⁽ⁱ⁾)/2 | class selectors for y ∈ {−1,1} (equal to y and 1−y for {0,1}) | |
| z = θᵀx | argument of the sigmoid or hinge | |
| p⁽ⁱ⁾ | signed projection of x⁽ⁱ⁾ onto the vector θ; θᵀx⁽ⁱ⁾ = p⁽ⁱ⁾·‖θ‖ | "Simplification: θ₀ = 0" (slide 24) |
| u, v, ‖P‖ | vectors and the projection length ‖P‖ = u·v/‖u‖ = ‖v‖cos θ | **clash:** θ here is the angle |
| l⁽¹⁾, l⁽²⁾, … | landmarks; chosen as l⁽ⁱ⁾ = x⁽ⁱ⁾ | |
| f_i = similarity(x, l⁽ⁱ⁾) = exp(−‖x−l⁽ⁱ⁾‖²/(2σ²)) | Gaussian kernel feature | slide 35 drops the 2 (typo). Slide 40 writes f(x,y)₁⁽ⁱ⁾ |
| f ∈ ℝ^{m+1} | kernel feature vector with f₀ = 1 | regularization sum should then run j = 1…m (slide 41 shows n) |
| σ² | Gaussian kernel width parameter | lecturer called σ² "the standard deviation" (σ is the std; σ² is the variance) |
| (xᵀl + 1)^d | polynomial kernel | d clashes with the polynomial degree in S05 (same idea) |
| tanh(αxᵀl + c) | sigmoid kernel | α clashes with the learning rate α in gradient descent (slide 26) |
| K, θ⁽¹⁾…θ⁽ᴷ⁾ | number of classes and per-class parameters in one-vs-all | θ⁽ⁱ⁾ = class index |
| n, m (slide 47) | n = number of features (x ∈ ℝ^{n+1}), m = number of training examples | |

**Conventions:**
- x₀ = 1 (bias) throughout; θ₀ is never regularized (Σ from j = 1).
- log = natural log (logistic cost on L5 slide 12, L6 slides 12 and 14).
- Hinge "kinks" at z = +1 (positive class) and z = −1 (negative class), not at 0.

---

## 3. Evaluation signals (emphasis, "important", "keep in mind", skipped material)

### S05
- 07:22–09:04: "usually you will not want to compare the test error with the training error ... they are like two different processes" (training error = cost being minimized; test error = estimate of generalization).
- 11:30–15:32: "And the third set is a test set. So this one is something we want to **always save** until we identify which model, which parameters we want to use."
- 15:40–20:08: "until this time, we will not touch test set at all. So only when ... we identify which model we want to use, then we will use the test set to estimate the generalization error."
- 26:15–30:14 and 37:07: LOOCV: "This is like very extreme case, and we usually don't use it in our real model. Just let you know we have this" / "kind of rare to use".
- 37:07–43:39: "first, saying the title: **metric doesn't equal to cost function**" (cost = training; metrics = validation and test).
- 43:39–47:09 and 49:17: "**establish a single number evaluation metric**" (red text on slide 26); "you only use that one metric".
- 49:17–55:45: "**You should always set a target error before you do any optimization** ... this is just something you need to keep in mind."
- 1:22:07: About Example 1's 1% gap: "it's just a like intuitively example. It's not like a very rigorous ... don't need to overthink."
- 1:22:07–1:29:28: "this is why we want to talk about bias and variance problem **because they may coexist**" ("we cannot have a model both overfitting and underfitting at the same time ... but we may have a model that have both high bias and high variance").
- 1:29:28–1:37:20: "And **keep in mind, we always save the test set** before we know which model we want to use."
- 1:37:20: "This is the relationship between the regularization parameter λ and the training error and the validation error. **So this is something we need to know**" and "here is **another very important thing is the learning curve**".
- 1:49:14: Repeats that a model "cannot have overfitting and underfitting at the same time, but it could have high variance and high bias problem at the same time".
- **Skipped / rushed:** slide 43 (list of fixes) only shown ("due to the time, we'll just follow here"); slide 44 bulls-eye in one sentence. The λ-curve explanation was muddled verbally (Section 6.2). Still, slide 43 is on the deck and maps to Assignment 3 Q1.2, so treat it as examinable.

### S06
- 09:22–15:13: Reason for the ±1 labels: "it doesn't change anything ... it will help us simplify some mathematical calculation".
- 15:22: "when we are doing optimization still we are trying to find the [value] of θ ... this is just more like a constant ... the θ is the most important thing" (the 2 in 2/‖θ‖ is irrelevant).
- 41:49–45:21: "The value of the function will change when we multiply by a number, but our θ won't change" (the key to the C = 1/λ quiz).
- 48:05: "**Always keep in mind because of this margin, we can get a better decision boundary compared to the logistic regression model.**"
- 49:38: "**So basically, you just need to know this how we can design our C** ... you use your validation set to verify your model ... I need to have a larger C or a smaller one."
- 55:54–59:25: "the θ vector is **always perpendicular** to the decision boundary. **So this is a property of SVM**."
- 1:00:48: "You don't need to think of the larger one. You just need to make sure the smallest one, the closest data point, can have the largest distance, the largest projection."
- 1:10:23: "**always keep in mind we update all of the θ simultaneously**" (gradient descent).
- 1:10:23–1:21:48: 3-point example: "because of time I'll just explain ... you can take a detailed look after class". Despite that, it is in the Sample Questions deck (SQ p.13).
- 1:39:30: "**And keep in mind, largely if we choose too large C, it might have lower bias [and] high variance. And if we choose a small C, it may have higher bias [and] low variance.**"
- 1:39:30–1:46:23: "we don't need to use hands to manually [search] points. All of the packages for SVM, they will automatically choose which is the closest point and where is the best decision boundary. So, what we need to do is we need to choose the hyperparameters": C ("not too large ... it will be a hard margin problem ... don't make it too small ... there will be no penalty"), the kernel and σ².
- 1:46:27: Quiz B: "**So just keep in mind when we are trying to find the largest margin, we are still in a model development phase** ... you still need to go through the cross-validation and the test phase."
- 1:46:27: "Neural network ... complexity ... way higher than all the other models ... it will cost a long time to converge."

---

## 4. In-lecture quiz questions and questions posed to the class

### Q-S05-1 – "J_cv or J_test is high: bias or variance?" (L5 slide 32; S05 1:03:48–1:12:25)
- **Statement (slide):** "Suppose your learning algorithm is performing less well than you were hoping (J_cv(θ) or J_test(θ) is high). Is it a high bias problem or a high variance problem?"
- **Students:** one said "High variance" (1:07:28), another "So high bias" (1:07:33).
- **Answer:** it cannot be decided from J_cv alone; compare J_train with J_cv. Bias (underfit): **J_cv ≈ J_train ≫ 0**. Variance (overfit): **J_cv ≫ J_train ≈ 0**.
- **Lecturer (1:07:54):** "for a high bias problem, it means it's under[fit] ... the training cost is very high, and also the validation error is similar to the training cost ... when J_train is very high, and the cross validation error is similar ... high bias. ... the training error will go lower, lower ... almost close to zero, but the validation error will go up ... high variance."
- **Concept:** diagnosis from the error-vs-d plot. **Trick:** a high J_cv alone is ambiguous.
- **In SQ deck?** Not as such (SQ pp. 8–10 are the numeric versions).

### Q-S05-2 – Bridge Example 1 (L5 slide 33; SQ p.8; S05 1:07:54–1:15:14)
- **Statement:** "Suppose you are building a bridge type classifier. Your target error is 5%. Right now, your training set has an error rate of 15%, and your dev set has an error rate of 16%. What kind of problem is this? Would adding more training data help significantly?"
- **Answer (slide):** "It is a high bias problem. 1. The algorithm's error rate on the training set. In this example, it is 15%. We think of this informally as the algorithm's **bias**. 2. How much worse the algorithm does on the dev (or test) set than the training set ... 1% worse ... informally ... the algorithm's **variance**."
- **More data?** No. The slide does not answer explicitly; slide 41 says that with high bias more data "will not (by itself) help much".
- **Student (1:12:25):** "[errors] are very close. So I would say the model is generalizing ..." Lecturer: "Yeah. So this is a high bias problem ... the training error 15% ... not very close to our target level."
- **Avoidable-bias view (Ng; not on the slide):** train − target = 15 − 5 = **10 points** of avoidable bias vs dev − train = **1 point** of variance, so bias dominates.
- **Trick:** small train–dev gap ≠ "good model" when both are far above target. A student argued exactly this misconception (1:17:18–1:21:45); the lecturer said it's for tuning one model and "don't need to overthink".

### Q-S05-3 – Bridge Example 2 (L5 slide 34; SQ p.9; S05 1:13:11–1:17:18)
- **Statement:** same setup, training error **6%** (red), dev error 16%.
- **Answer:** "It is a high variance problem". Bias (informal) = 6%; variance = **10%** worse on dev.
- **More data?** Likely yes (slide 42: "getting more training data is likely to help"). Also regularization, fewer features, etc. (slide 43).
- **Student (1:15:14):** "the target error is near to the training set error, but [validation] error is high", which is correct.
- **Avoidable bias** = 6 − 5 = 1 point; variance = 10 points.

### Q-S05-4 – Bridge Example 3 (L5 slide 35; SQ p.10; S05 1:22:07)
- **Statement:** training error 15%, dev error **30%** (red), target 5%.
- **Answer:** "The classifier has both high bias and high variance." Bias = 15%; variance = **15%** worse on dev.
- **Lecturer:** "this looks like both high bias and high [variance] problem ... we cannot have a model both overfitting and underfitting at the same time ... But here we may have a model that have both."
- **More data?** It would help the variance part only. The bias part needs a more complex model or features (slide 43). Not stated on the slide.
- **Avoidable bias** = 10; variance = 15.
- **Trick:** over- and underfitting are mutually exclusive descriptions; high bias and high variance are not.

### Q-S05-5 – "Does adding more data always help?" (L5 slide 29, title question; answered by slides 41–42)
- **Answer:** No. With high bias it will not (by itself) help much; with high variance it is likely to help.

### Q-S06-1 – C vs λ (L6 slide 16; SQ p.11; posed S06 38:15–41:16, explained 41:49–45:21)
- **Statement (slide, verbatim):** "Consider the following minimization problems: 1. min_θ (1/m)[Σ_{i=1}^m y⁽ⁱ⁾cost₁(θᵀx⁽ⁱ⁾) + (1−y⁽ⁱ⁾)cost₀(θᵀx⁽ⁱ⁾)] + (λ/2m)Σ_{j=1}^n θ_j²; 2. min_θ C[Σ_{i=1}^m y⁽ⁱ⁾cost₁(θᵀx⁽ⁱ⁾) + (1−y⁽ⁱ⁾)cost₀(θᵀx⁽ⁱ⁾)] + (1/2)Σ_{j=1}^n θ_j². These two optimization problems will give the same value of θ (i.e., the same value of θ gives the optimal solution to both problems) if: a. C = λ; b. C = −λ; c. **C = 1/λ**; d. C = 2/λ."
- **Answer: c.** Multiply problem 1 by m/λ (a positive constant does not change the argmin): (1/λ)·[Σ …] + ½Σθ_j², so C = 1/λ. The SQ annotation does this as "multiply (1) by C: λC/2 = 1/2 → C = 1/λ" (after the 1/m is cancelled).
- **Lecturer:** "the value of the function will change when we multiply by a number, but our θ won't change ... we can multiply by c here ... we let these two terms equal, and then we know λ ... [C = 1/λ]". A student confirmed at 46:28: "we said that c is equal to one over lambda".
- **Python check:** with λ = 4, problem 1 and problem 2 with C = 0.25 give θ₁, θ₂ = (1.22822, 0.80453) in both. C = 4 and C = 0.5 give different θ. (θ₀ differed in the 3rd decimal because the hinge objective is flat in θ₀ there; that is optimizer tolerance.)
- **Tricks:** the 1/m disappears because the whole objective is scaled; d (2/λ) is the trap for those who forget that both problems carry the ½ (or ½m).

### Q-S06-2 – ‖θ‖ from projections (L6 slide 25; SQ p.12; S06 1:00:48–1:10:16, "two minutes")
- **Statement (slide):** "The SVM optimization problem we used is: min_θ ½Σ_{j=1}^n θ_j² s.t. ‖θ‖·p⁽ⁱ⁾ ≥ 1 if y⁽ⁱ⁾ = 1; ‖θ‖·p⁽ⁱ⁾ ≤ −1 if y⁽ⁱ⁾ = 0 [sic; −1 overlaid], where p⁽ⁱ⁾ is the (signed – positive or negative) projection of x⁽ⁱ⁾ onto θ. Consider the training set above. At the optimal value of θ, what is ‖θ‖?" Options: A. 1/4, **B. 1/2**, C. 1, "C." 2 (two options labelled C).
- **Figure:** three O's at about (−3, 1.5), (−2, 0.7), (−3, −0.4); four X's at about (2, 0.6), (3, 1.3), (2, −0.9), (3, −1.1). The axis is marked −3 … 3.
- **Answer: B, ‖θ‖ = 1/2.** The optimal boundary is the vertical axis x₁ = 0 and θ points along +x₁. The closest X's have p = 2 and the closest O has p = −2. The binding constraint is ‖θ‖·2 = 1, so ‖θ‖ = 1/2 (θ = (0.5, 0)).
- **Lecturer (1:00:48–1:10:16):** "they both equal to two ... ‖θ‖ times two [≥] one ... it's actually smaller or equal to one over two [misspoken: the constraint gives ‖θ‖ ≥ 1/2 and minimizing gives = 1/2] ... we just need to find the closest one, the closest data point ... we can find ‖θ‖ equals to one over two, and similar for the other side, p = −2."
- **Python:** with the read-off coordinates and θ₀ = 0, SLSQP gives θ = (0.5, 0), ‖θ‖ = 0.5, projections (−3, −2, −3.1, 2, 3, 2, 3). sklearn with a free intercept gives ‖w‖ = 0.4998.
- **Tricks:** use the **closest** point (smallest |p|), not the farthest; ‖θ‖ = 1/p_min, not p_min. The y = 0 in the slide's second constraint is a typo inherited from the Coursera version.

### Q-S06-3 – Choosing kernel, C, σ² (L6 slide 46; SQ p.15; S06 1:39:30–1:46:27)
- **Statement:** "Suppose you are trying to decide among a few different choices of kernel and are also choosing parameters such as C, σ², etc. How should you make the choice?" A. best on the training data; **B. best on the cross-validation data**; C. best on the test data; D. whatever gives the largest SVM margin.
- **Student (1:46:23):** "I would say [B]" (ASR "e"). Lecturer: "Yeah, that's correct ... some of you may think we want to choose whatever gives the largest SVM margin. So just keep in mind when we are trying to find the largest margin, we are still in a model development phase ... you still need to go through the cross-validation and the test phase. So, when you want to choose model, you still need to decide from the cross-validation result."
- **Tricks:** D is tempting because "SVM = max margin". C violates "always save the test set". A leads to overfitting (e.g. tiny σ², huge C).

### Other questions posed to the class (rhetorical or minor)
- S06 02:56: "So, can you see what's the difference?" (LR vs SVM boundary, slide 3). Answer: SVM's boundary keeps the maximum distance to the closest points.
- S06 15:22–22:27: "is this the best way?" (hard margin). No: it chases outliers, hence the soft margin.
- S05 1:07:25 is the bias/variance quiz above; S05 1:12:25 and 1:15:14 are the students answering the examples.

---

## 5. Worked examples / calculations (all verified in Python)

### W1 – Model selection by polynomial degree (L5 slides 14, 18)
- Ten candidate models h_θ(x) = θ₀ + θ₁x + … + θ_d x^d, d = 1…10. Fit each on the training set to get θ⁽ᵈ⁾.
- **Flawed (slide 14):** pick the d with the smallest J_test (slide: d = 5) and report J_test(θ⁽⁵⁾). This is optimistic because d was fit to the test set.
- **Correct (slide 18):** pick the smallest J_cv(θ⁽ᵈ⁾) (slide: d = 4), then report J_test(θ⁽⁴⁾) once.
- Sanity demo in Python (sin curve, 15 training points, 200 CV points): J_train fell monotonically (0.149 → 0.0036 for d = 1 → 12), while J_cv was U-shaped (min ≈ 0.029 at d = 3–5, then 0.43 at d = 9 and 2.2 at d = 12). This matches slide 32.

### W2 – Choosing λ (L5 slide 38)
- Model: 4th-degree polynomial with J(θ) = (1/2m)Σ(h−y)² + (λ/2m)Σ_{j=1}θ_j².
- Try λ = 0, 0.01, 0.02, 0.04, 0.08, …, 10 (12 values; doubling). Python: 0, 0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1.28, 2.56, 5.12, 10.24 ≈ 10, which is 12 models, matching "12. Try λ = 10".
- For each value, minimize J(θ) (with λ) on the training set to get θ⁽ⁱ⁾, then compute J_cv(θ⁽ⁱ⁾) **without** the λ term. "Pick (say) θ⁽⁵⁾" (λ = 0.08), then report J_test(θ⁽⁵⁾).
- Python demo (d = 9): λ = 0 gave J_train 0.004, J_cv 0.43 (variance); λ = 10⁻⁴ gave J_cv 0.028 (best); λ = 1 gave 0.14 / 0.147; λ = 10⁴ gave 0.264 / 0.303 (bias). So J_train increases with λ and J_cv is U-shaped, the mirror image of the d-plot.

### W3 – λ = 10000 (L5 slide 36)
- θ₁ ≈ 0, θ₂ ≈ 0, …, so h_θ(x) ≈ θ₀ (a flat line): high bias / underfit. Same idea as SQ p.6 (λ = 10¹⁰ → "fails to fit even training data well").

### W4 – K-fold bookkeeping (L5 slides 20–22)
- Validation fold size = n/k; training per round = n − n/k; k models are fitted; CV performance = (1/k)Σ performance_i.
- Python: n = 100, k = 5 gives 20 val / 80 train per round. k = 10 gives 10 val / 90 train. k = n = 100 (LOOCV) gives 1 val / 99 train and 100 fits.
- **Transcript error (S05 26:15–30:14):** the lecturer said "100 data points ... tenfold ... each fold will have 10 data points, and then you use 80% for training and 20% for validation ... your validation data will only have two data points". That is **wrong** for k-fold: with k = 10 every round validates on one whole fold (10 points) and trains on the other 90. The "80/20" on slide 21 is specific to k = 5.

### W5 – Bridge examples (L5 slides 33–35)
Python check (target 5%):

| | train | dev | "bias" (slide = train err.) | avoidable bias = train − target | variance = dev − train | diagnosis |
|---|---|---|---|---|---|---|
| Ex1 | 15 | 16 | 15 | 10 | 1 | high bias |
| Ex2 | 6 | 16 | 6 | 1 | 10 | high variance |
| Ex3 | 15 | 30 | 15 | 10 | 15 | both |

### W6 – C = 1/λ (L6 slide 16)
See Q-S06-1. Verified numerically (identical θ₁, θ₂ for C = 1/λ = 0.25 with λ = 4).

### W7 – Decision boundary vs θ vector (L6 slides 22–23, board; S06 55:54–1:00:30)
- Board example: θ₁ = 1, θ₂ = 1, θ₀ = 0, so the boundary is x₁ + x₂ = 0 ("minus x", i.e. x₂ = −x₁). The θ vector (1, 1) is perpendicular to it.
- Projection of any x onto θ: p = θᵀx/‖θ‖, so θᵀx = p·‖θ‖.
- Projection formula (slide 22): ‖P‖ = (u·v)/‖u‖ = ‖v‖cos θ. "it also works if ... a negative projection".

### W8 – ‖θ‖ = 1/2 (L6 slide 25)
See Q-S06-2. Verified: θ = (0.5, 0), margin width = 2/‖θ‖ = 4 (the closest points are at x₁ = ±2).

### W9 – 3-point hand-solved hard-margin SVM (L6 slides 29–30; SQ p.13; S06 1:10:23–1:22:41)
- **Statement:** "Given three data points P1(1,1), P2(2,0), P3(2,3) where P3 is in one class and the remaining are in the other. Find the SVM model for classification." Take P3 as y = +1 and P1, P2 as y = −1.
- **Step 1 – find the support vectors.** P3 is alone in its class, so it is one. From the other class, P1 is closer to P3: |P1P3| = √5 ≈ 2.236 vs |P2P3| = 3. Lecturer: "this one is closer to the other class". Candidates: P1 and P3.
- **Step 2 – geometry.** The boundary is the perpendicular bisector of P1P3. Midpoint P4 = (1.5, 2). Slope of P1P3 = 2, so the boundary slope is −1/2: (x₂−2)/(x₁−1.5) = −1/2, i.e. **2x₁ + 4x₂ − 11 = 0**.
- **Step 3 – fix the scale with the constraints.** Any multiple of the line is the same boundary. Lecturer: "we can multiply by one over two ... or by two ... but we need to know which one can satisfy our constraints". θ ∝ (1, 2) because it is perpendicular to the boundary, so write θᵀx = b + a x₁ + 2a x₂:
  - P3 at θᵀx = +1: b + 2a + 6a = 1, i.e. b + 8a = 1.
  - P1 at θᵀx = −1: b + a + 2a = −1, i.e. b + 3a = −1.
  - Hence 5a = 2, **a = 2/5, b = −11/5**.
- **Result:** **θᵀx = −11/5 + (2/5)x₁ + (4/5)x₂**, i.e. θ₀ = −2.2, θ₁ = 0.4, θ₂ = 0.8. Prediction: y = +1 if θᵀx ≥ 0.
- **Checks (Python):** θᵀx at P1, P2, P3 = −1, −1.4, +1, so P2 satisfies ≤ −1 and is **not** a support vector. sklearn (linear, C = 10⁸) gives w = (0.4, 0.8), b = −2.2, support vectors = {P1, P3}, identical. ‖θ‖ = 2/√5 = 0.8944; margin width 2/‖θ‖ = √5 = 2.236 = |P1P3|. Distances to the boundary: P1 and P3 1.118, P2 1.565.
- **Wrong scalings:** θ = (−11, 2, 4) gives θᵀx = (−5, −7, 5), so the constraint is satisfied but ‖θ‖ is not minimal. That is why the SQ annotation crosses out 2x₁+4x₂−11 and 4x₁+8x₂−22.
- **Caveat for the app:** the shortcut (perpendicular bisector of the two closest opposite points) is valid only if every other point then satisfies its constraint. Always check (here P2: −1.4 ≤ −1 ✓).

### W10 – Gaussian kernel landmark prediction (L6 slide 38; SQ p.14; S06 1:31:37–1:39:30)
- **Setup:** three landmarks l⁽¹⁾, l⁽²⁾, l⁽³⁾. Predict "1" when θ₀ + θ₁f₁ + θ₂f₂ + θ₃f₃ ≥ 0, with **θ₀ = −0.5, θ₁ = 1, θ₂ = 1, θ₃ = 0**. These values come from the SQ annotation; the lecture slide only implies them.
- **P** (near l⁽¹⁾): f ≈ (0.9, 0, 0) gives −0.5 + 0.9 = **0.4 ≥ 0, predict 1**.
- **Q** (near l⁽²⁾): f ≈ (0, 0.9, 0) gives **0.4, predict 1**.
- **R** (near l⁽³⁾): f ≈ (0, 0, 0.9) gives −0.5 + 0·0.9 = **−0.5 < 0, predict 0**.
- A point far from all landmarks has f ≈ 0 and θᵀf = −0.5, so it predicts 0.
- **Interpretation:** the positive region is the union of neighbourhoods of l⁽¹⁾ and l⁽²⁾. Lecturer: "we use this landmarks to control the region that are in one class, and the rest of the region we say it in another class".
- **Python:** confirmed 0.4, 0.4, −0.5. With only f₁ non-zero, predict 1 iff f₁ ≥ 0.5, i.e. ‖x − l⁽¹⁾‖ ≤ √(2σ² ln 2) = 1.177 (σ² = 1), 1.665 (σ² = 2), 0.833 (σ² = 0.5).
- **Notation slip:** the slide writes "P: y = −0.5 + 0.9 × 1 + 0 + 0" where "y" means θᵀf and "0.9 × 1" means f₁·θ₁.

### W11 – Gaussian similarity limits and the effect of σ² (L6 slides 36–37)
- x ≈ l gives f ≈ exp(0) = 1; x far from l gives f ≈ exp(−large) ≈ 0.
- l⁽¹⁾ = (3, 5). Python (correct 2σ² form):

| x | ‖x−l‖² | σ² = 0.5 | σ² = 1 | σ² = 3 |
|---|---|---|---|---|
| (3,5) | 0 | 1 | 1 | 1 |
| (4,5) | 1 | 0.3679 | 0.6065 | 0.8465 |
| (4,6) | 2 | 0.1353 | 0.3679 | 0.7165 |
| (5,5) | 4 | 0.0183 | 0.1353 | 0.5134 |

- A smaller σ² gives a narrower bump (features vary less smoothly: lower bias, higher variance). A larger σ² gives a wider bump (smoother: higher bias, lower variance), per slide 42.
- With slide 35's typo (no 2) the values would differ, e.g. (4,5), σ² = 1 gives 0.3679 instead of 0.6065.

### W12 – SVM loss bookkeeping (slides 9–10, 18)
- Rules on slide 10. For y = +1: θᵀx > 1 is outside the margin (no loss); = 1 is on the margin (no loss); < 1 violates the margin (loss). For y = −1: θᵀx < −1 or = −1 gives no loss; > −1 gives loss.
- Example of my own, verified: θ = (0, 1, 0), C = 2, data (2, 0) y = +1 (z = 2, loss 0), (0.5, 1) y = +1 (z = 0.5, loss 0.5), (−0.2, 0) y = −1 (z = −0.2, loss 0.8). J = 2·1.3 + ½·1 = **3.1**.

### W13 – Distance formula (L6 slide 5)
- Correct: distance from (x₀, y₀) to ax + by + c = 0 is |ax₀ + by₀ + c|/√(a² + b²). The slide prints √(a² + b² + c²), which is wrong.
- Python: line 2x+4y−11 = 0, point (1,1): correct 1.118 vs slide formula 0.421.

---

## 6. Conceptual key points and misconceptions (T/F / select-all material)

### 6.1 Splits, model selection, cross-validation
- TRUE: Training error J_train is **not** a good predictor of generalization; it is likely lower than the generalization error (slide 13).
- TRUE: If the test set is used to choose d (or λ), J_test of the chosen model is an **optimistic** (too low) estimate, because d is "fit to the test set" (slide 14).
- TRUE: Training set → learn θ. Dev/validation/CV set → tune hyperparameters, select features, "make other decisions". Test set → evaluate the final model only, "not to make any decisions" (slide 16).
- TRUE: Hyperparameters (degree d, λ, learning rate α, model or optimizer choice, C, σ², kernel) are chosen by the designer; parameters (θ) are learned from data (slide 19; S05 11:30, 20:18).
- FALSE (tempting): "Using the test set to choose among models is fine as long as you do not train on it."
- TRUE: Hold-out CV is good for large datasets but not very good for small ones (slide 20).
- TRUE: In k-fold CV the test set is still held out first; folds are made only from the training data (slide 20 figure; S05 30:22–35:30).
- TRUE: K-fold partitions the data into k **disjoint** subsets; each fold is the validation set exactly once; performance is averaged (slides 21–22).
- TRUE: Common k = 5 or 10; LOOCV is k = n. The lecturer called LOOCV "very extreme ... rare to use" and suited only to tiny datasets.
- FALSE: "In 10-fold CV, each round trains on 80% of the data" (that's k = 5; 10-fold trains on 90%). The lecturer misspoke on this (W4).
- FALSE: "K-fold CV removes the need for a test set."
- Not taught but asked in Assignment 3 Q1.4 ("≥ 3 types of CV"): hold-out, k-fold and LOOCV were taught. Stratified k-fold, repeated k-fold and time-series split were not; treat them as outside the lecture, though fair game for the assignment.

### 6.2 Error vs d, vs λ, vs m (learning curves)
- vs degree d: J_train decreases monotonically. J_cv decreases then increases (U-shape). Left side (small d) = high bias, J_cv ≈ J_train ≫ 0. Right side (large d) = high variance, J_cv ≫ J_train ≈ 0.
- vs λ (slide 39): J_train **increases** with λ. J_cv is U-shaped: small λ gives high variance, large λ gives high bias. The plot is the mirror image of the d-plot ("the reverse of this plot", S05 1:37:20). The lecturer's verbal explanation here was muddled ("with the complexity of the model grows, the error will grow as well"); use the slide and this summary.
- vs m (learning curves, slides 40–42):
  - With tiny m, J_train ≈ 0 (easy to fit 1–2 points) and J_cv is large.
  - As m grows, J_train rises and J_cv falls; they converge.
  - High bias: both plateau at a **high** error and are close together, so "getting more training data will not (by itself) help much" (slide 41).
  - High variance: J_train stays low, J_cv is much higher (large **gap**), and the gap narrows as m grows, so "getting more training data is likely to help" (slide 42; model θ₀ + … + θ₁₀₀x¹⁰⁰ "and small λ").
- Python learning-curve demo: d = 1 (bias): m = 200 gave J_train 0.108, J_cv 0.119 (close, high). d = 9 with tiny λ: m = 3 gave 0.000 / 0.932, m = 200 gave 0.020 / 0.017 (gap closes).

### 6.3 Bias/variance definitions and fixes
- Slide 30 (verbatim): "Model with **high bias** pays very little attention to the training data and oversimplifies the model. It always leads to high error on training and dev set data. Model with **high variance** pays a lot of attention to training data and does not generalize on the data which it hasn't seen before ... perform very well on training data but has high error rates on dev set data."
- Informal measures (slides 33–35): bias ≈ training error rate; variance ≈ dev error − training error. The target error (e.g. human-level) decides whether the training error is "high".
- TRUE: A model can have high bias and high variance simultaneously (Ex3). It cannot be both under- and overfitting.
- Fixes (slide 43):
  - **High bias:** increase model complexity (this causes computational issues for very large models, and a complex model may not work well without enough data); different model architectures; change input features.
  - **High variance:** increase the training set size; regularization; early stopping; decrease the number of input features; decrease model size.
  - Trade-off: "Some methods that reduce bias will increase variance, and vice versa."
- FALSE (tempting): "Adding more data fixes any underperforming model." "Regularization fixes high bias." "Decreasing λ helps high variance" (it's the opposite).
- Large λ: high bias. Small λ: high variance. Intermediate λ: "just right" (slide 36).
- Bulls-eye (slide 44): low bias + low variance = tight cluster on centre; high bias = cluster off centre; high variance = scattered.
- Assignment 3 Q1.2 ("fix high variance if the number of training samples stays the same"): regularization, early stopping, fewer features, smaller model.

### 6.4 Metrics
- TRUE: A metric ≠ a cost function. Cost: training (optimization). Metric: validation and test (slide 25 title; S05 37:07).
- Regression metrics: MSE = (1/n)Σ(yᵢ−ŷᵢ)²; relative squared error = Σ(yᵢ−ŷᵢ)²/Σ(yᵢ−ȳ)² (slide prints it without squares, which is an erratum); MAPE = (1/n)Σ|yᵢ−ŷᵢ|/yᵢ.
- Classification metrics:
  - Precision = TP/(TP+FP): of the predicted positives, how many are real.
  - Recall = TP/(TP+FN): of the actual positives, how many are caught. The lecturer misread recall as "TP over TP + FP" at 37:07–43:39; the slide is correct.
  - Accuracy = (TP+TN)/(all).
  - F1 = 2PR/(P+R): combines precision and recall into one number.
- TRUE: "Establish a single-number evaluation metric to optimize." Two metrics can disagree, e.g. (P, R) = (30%, 40%) vs (40%, 30%) is undecidable without a single number. Python: F1 = 0.3429 for both, so F1 cannot break that particular tie.
- Not taught as a topic: skewed classes / accuracy paradox. Derivable: with 1% positives, "always negative" gives 99% accuracy with recall 0 (Python).
- Target error: "The error can never be zero if noise exists ... You should always set a target error before you do any optimization. Let's say the accuracy of a human" (slide 27).

### 6.5 SVM core
- TRUE: LR finds *a* separating boundary, possibly very close to some points. SVM finds the one with the **maximum margin** (distance to the closest points). This gives better generalization to new points near the boundary (S06 02:56–09:22).
- TRUE: Support vectors are the training points closest to the boundary. "The location of this boundary is determined by a subset of the data points, known as support vectors" (slide 4). Removing a non-support vector does not change the boundary; removing a support vector may shift it (Assignment 3 Q3.7).
- TRUE: Labels {−1, +1} are only a convenience; nothing changes conceptually.
- TRUE: Hard margin is min ½‖θ‖² s.t. y⁽ⁱ⁾θᵀx⁽ⁱ⁾ ≥ 1, equivalent to max 2/‖θ‖. Hard margin = "strict rule": it must separate all points, including noise or outliers, which is like overfitting (slides 6–7).
- TRUE: Soft margin = ½‖θ‖² + C × penalty for constraint violations, i.e. a trade-off between margin and the number of training mistakes (slide 8).
- **Effect of C (slides 8, 20, 42; S06 22:27, 49:38, 1:39:30):**
  - **Very large C**: violations are very expensive, so the model tries to classify every training point (≈ hard margin). The margin is narrow, it is sensitive to outliers, and it has low bias / high variance.
  - **Intermediate C**: tolerates some misclassification, giving a good boundary (the "yellow" line, slide 20).
  - **Very small C**: the penalty is negligible, so the model just minimizes ‖θ‖ and "we cannot do any classification" (degenerate). High bias / low variance.
  - C behaves like 1/λ.
- Verbal slip (S06 49:38): "When C is too large, we will not care about the first part. We will not care about the penalty." The second sentence is inverted. With large C the penalty dominates and ½‖θ‖² is what gets neglected.
- TRUE: Hinge loss is zero for points correctly classified beyond (or on) the margin, and linear in the violation otherwise. Log loss is never exactly zero, so LR keeps "pushing" every point. Slide 14 calls the hinge a "close approximation [of the log loss]: gives SVM computational advantage".
- TRUE: The SVM wants θᵀx ≥ 1 for y = 1 and ≤ −1 for y = −1, "not just ≥ 0" (slide 18). The kinks are at ±1.
- TRUE: In LR, regularization is optional; in the SVM cost, ½Σθ_j² is part of the objective (S06 30:18).
- TRUE: θ is perpendicular to the decision boundary (with θ₀ = 0 simplification): "a property of SVM".
- TRUE: θᵀx⁽ⁱ⁾ = p⁽ⁱ⁾‖θ‖. To satisfy p⁽ⁱ⁾‖θ‖ ≥ 1 with small ‖θ‖, the projections p must be large, which means a large margin. Minimizing ‖θ‖ is the same as maximizing the smallest |p|.
- TRUE: SVM training uses the same simultaneous gradient-descent update θ_j := θ_j − α∂J/∂θ_j (slide 26); only the cost differs.
- TRUE: Multi-class: many packages have it built in; otherwise one-vs-all (train K SVMs, pick the class with the largest (θ⁽ⁱ⁾)ᵀx) (slide 27).
- Misconception to flag: a student asked whether C = 1/λ means "small C ↔ larger regularization". The lecturer answered "the c is not in the regularization ... They are not like related to each other, it's just ... a trick to make [the cost functions] the same" (S06 46:58–49:38). That reply is confusing. **The student's reading is consistent with slide 42**: C (= 1/λ), large C gives low bias/high variance (like small λ), small C gives high bias/low variance (like large λ). The app should follow slide 42.

### 6.6 Kernels
- TRUE: A kernel takes the data and transforms it into the required form (a new feature space) where a linear boundary works. It is an alternative to hand-made polynomial features (slides 32–33).
- Slide 33 claims "we can solve any complex problem with kernels", "there are plenty of algorithms to implement kernel efficiently in SVM" and "it is not easy to find a good kernel for your problem". The lecturer added that a bad kernel can make the optimization fail to converge. A T/F with "any problem" is a likely trap.
- Kernels listed: polynomial (xᵀl+1)^d, Gaussian exp(−‖x−l‖²/2σ²), sigmoid tanh(αxᵀl + c); also string, chi-square, histogram-intersection. No kernel = "linear kernel" (predict y = 1 if θᵀx ≥ 0).
- TRUE: **Not all similarity functions make valid kernels.** They must satisfy **Mercer's theorem** "to make sure SVM packages' optimizations run correctly, and do not diverge" (slides 34, 45).
- Gaussian features: f_i ∈ (0, 1]; f_i ≈ 1 near landmark l⁽ⁱ⁾ and ≈ 0 far away.
- TRUE: Landmarks are chosen as the training examples, l⁽ⁱ⁾ = x⁽ⁱ⁾. With m examples there are m features (+ f₀ = 1), so f ∈ ℝ^{m+1}.
- σ² (slide 42): large σ² means features vary more smoothly (higher bias, lower variance); small σ² means less smoothly (lower bias, higher variance).
- Lecturer slips (S06 1:31:37): "when sigma square is smaller, the shape will become larger" (should be narrower) and "this sigma square we call it the standard deviation" (σ is the std).
- Choose C, kernel and σ² by **cross-validation** performance (slide 46); the software finds the support vectors.
- Feature scaling for the Gaussian kernel: **not mentioned in S06**. It is true in general (distances are dominated by large-scale features), and Assignment 3 Q3.6 expects "SVM doesn't require feature scaling" to be NOT true.

### 6.7 LR vs SVM vs NN (slide 47), with n = number of features, m = number of examples
- n large relative to m: logistic regression, or SVM without a kernel ("linear kernel").
- n small, m intermediate: SVM with Gaussian kernel.
- n small, m large: create/add more features, then logistic regression or SVM without a kernel.
- Neural networks are likely to work well for most of these settings but may be slower to train. The lecturer said NN complexity is "way higher ... cost a long time to converge".
- Ng's numeric ranges are **not** on the slide; do not treat them as course content.

### 6.8 Assignment 3 quiz (same material; my answers, not instructor-published)
1. Hyperparameters are tuned on the **validation (dev) set** (B).
2. K = number of splits (C).
3. CV accuracy is a reliable metric for model selection (C).
4. More data does not help → **high bias** (B).
5. NOT true about SVM: "choosing an appropriate kernel function is easy" (D).
6. NOT true: "doesn't require feature scaling" (D).
7. Removing a support vector: the decision boundary may shift (C).
8. Soft margin allows some points within the margin or misclassified (C).
9. The Gaussian kernel measures Euclidean distance and applies a non-linear transformation (B).
10. Very large C: smaller margin, fewer misclassifications allowed (C).

---

## 7. Formulas to USE (instructors' forms)

**Split errors (L5 slides 17, 31, 37):**

$$J_{train}(\theta)=\frac{1}{2m}\sum_{i=1}^{m}\big(h_\theta(x^{(i)})-y^{(i)}\big)^2,\quad J_{cv}(\theta)=\frac{1}{2m_{cv}}\sum_{i=1}^{m_{cv}}\big(h_\theta(x_{cv}^{(i)})-y_{cv}^{(i)}\big)^2,\quad J_{test}(\theta)=\frac{1}{2m_{test}}\sum_{i=1}^{m_{test}}\big(h_\theta(x_{test}^{(i)})-y_{test}^{(i)}\big)^2$$

These use 1/(2m), not 1/m. J_train/J_cv/J_test exclude the λ term.

**Logistic test error (L5 slide 12, corrected):**

$$J_{test}(\theta)=-\frac{1}{m_{test}}\sum_{i=1}^{m_{test}}\Big[y_{test}^{(i)}\log h_\theta(x_{test}^{(i)})+(1-y_{test}^{(i)})\log\big(1-h_\theta(x_{test}^{(i)})\big)\Big]$$

The slide's second log is missing "1 −".

**Regularized objective (L5 slide 36):**

$$J(\theta)=\frac{1}{2m}\sum_{i=1}^{m}(h_\theta(x^{(i)})-y^{(i)})^2+\frac{\lambda}{2m}\sum_{j=1}^{n}\theta_j^2$$

The slide shows the upper limit m, but it should be n (θ₀ is not regularized).

**K-fold CV (slide 21):**

$$\text{CV-Accuracy}=\frac1k\sum_{i=1}^{k}\text{performance}_i$$

Fold size ≈ n/k (n = number of data points here).

**Regression metrics (slide 25, corrected):**
- MSE = (1/n)Σ(yᵢ−ŷᵢ)²
- RSE = Σ(yᵢ−ŷᵢ)²/Σ(yᵢ−ȳ)²
- MAPE = (1/n)Σ|yᵢ−ŷᵢ|/yᵢ (×100%)

**Classification metrics (slide 26):**
- Precision = TP/(TP+FP)
- Recall = TP/(TP+FN)
- Accuracy = (TP+TN)/(TP+FN+FP+TN)
- F1 = 2·P·R/(P+R)

**Bias/variance (informal, slides 32–35):**
- Bias ≈ J_train (training error rate); variance ≈ J_dev − J_train.
- Bias regime: J_cv ≈ J_train ≫ 0. Variance regime: J_cv ≫ J_train ≈ 0.
- (Ng, not on the slides: avoidable bias = J_train − target.)

**SVM geometry (L6 slides 5–6, 22–24):**
- Decision boundary θᵀx = 0.
- r = y·θᵀx/‖θ‖.
- With y⁽ⁱ⁾θᵀx⁽ⁱ⁾ ≥ 1, the margin width is 2/‖θ‖ (1/‖θ‖ per side).
- Hard margin: min_θ ½Σ_{j=1}^n θ_j² = ½‖θ‖² s.t. θᵀx⁽ⁱ⁾ ≥ 1 if y⁽ⁱ⁾ = 1 and θᵀx⁽ⁱ⁾ ≤ −1 if y⁽ⁱ⁾ = −1.
- Projection form: p⁽ⁱ⁾‖θ‖ ≥ 1 / ≤ −1, with p = uᵀv/‖u‖ = ‖v‖cos θ.
- Point-to-line distance: |ax₀+by₀+c|/√(a²+b²).

**Soft-margin SVM (slides 9, 10, 18, 26, 33), labels y ∈ {−1, 1}:**

$$\min_\theta\; C\sum_{i=1}^{m}\Big[\tfrac{1+y^{(i)}}{2}\,\text{cost}_1(\theta^Tx^{(i)})+\tfrac{1-y^{(i)}}{2}\,\text{cost}_2(\theta^Tx^{(i)})\Big]+\tfrac12\sum_{j=1}^{n}\theta_j^2$$

Here cost₁(z) = max(0, 1−z) and cost₂(z) = max(0, 1+z), the shape of slide 18.

For y ∈ {0,1} (slides 12, 16, 41): replace the class selectors with y⁽ⁱ⁾ and (1−y⁽ⁱ⁾), and cost₂ with cost₀.

**Regularized LR for comparison (slide 12):**

$$\min_\theta \frac1m\sum[y(-\log h)+(1-y)(-\log(1-h))]+\frac{\lambda}{2m}\sum_{j=1}^n\theta_j^2$$

The equivalence with the SVM objective holds when **C = 1/λ**.

**Hypothesis:** h_θ(x) = 1 if θᵀx ≥ 0, else −1 (or 0).

**Gradient descent:** repeat θ_j := θ_j − α ∂J/∂θ_j, updating all θ_j simultaneously.

**Kernels (slide 34):**
- Polynomial: (xᵀl+1)^d
- Gaussian: f = exp(−‖x−l‖²/(2σ²)), with ‖x−l‖² = Σ_k (x_k − l_k)²
- Sigmoid: tanh(αxᵀl + c)

**SVM with kernels (slides 40–41):**
- l⁽ⁱ⁾ = x⁽ⁱ⁾ for i = 1…m.
- f_i = similarity(x, l⁽ⁱ⁾), f ∈ ℝ^{m+1} with f₀ = 1.
- Predict y = 1 if θᵀf ≥ 0.
- Training: min_θ C Σ[y⁽ⁱ⁾cost₁(θᵀf⁽ⁱ⁾) + (1−y⁽ⁱ⁾)cost₀(θᵀf⁽ⁱ⁾)] + ½Σ_{j=1}^{m}θ_j².

**One-vs-all:** train θ⁽¹⁾…θ⁽ᴷ⁾ and pick argmax_i (θ⁽ⁱ⁾)ᵀx.

---

## 8. Student questions asked in class and the instructor's answers

### S05
1. **07:12 –** "Wouldn't the error be higher with the test set …?" **A:** don't compare test error with training error. Training error is the cost minimized by gradient descent (comparing points along the optimization). Test error estimates whether the model is good. They are "two different processes".
2. **09:04–09:33 –** "Why is this an optimistic estimate … shouldn't it be realistic since we test on data we haven't trained with?" **A:** the exam analogy (Section 0.2). Repeatedly using the test set to judge models makes the model choice "fit to the test set".
3. **20:08 –** "Is it that you're adding more features and then choosing which model performs better?" **A:** you can change features, complexity or the optimization method. Each change means retraining (new θ) and re-validating, then comparing all CV errors and taking the minimum.
4. **30:14 –** "[LOOCV] How's the performance calculated / how does it split?" **A:** use it only when you have very limited data and cannot get more; otherwise k-fold. The mechanics were not answered explicitly: n fits, each validated on 1 point, then averaged.
5. **35:30 –** "Is the difference that in hold-out the validation set is not included when the model is being trained?" **A:** the difference is how the data is used. With little data, a single small validation set may not show the real performance; k-fold uses all data for validation over the rounds.
6. **36:57 –** "What is leave-one-out?" **A:** a special case of k-fold with k = number of data points, one point per fold; "very rare".
7. **47:09 –** "Getting a precision value of [low] simply means the model is not [good]?" **A:** low values are normal at the beginning. Causes include the wrong model, noisy data or measurement problems. Tune, and use one metric so you can see the trend.
8. **48:47 –** "Crack/uncracked concrete image classifier: accuracy, precision or recall?" **A:** search what similar studies (crack, pothole, other defects) use. It depends on the problem and model, and gets easier with experience.
9. **1:17:18–1:20:22 –** A student argued that the target error can't be known beforehand, and that Example 1 (15/16) "generalizes well" while Example 2 is overfitting. They also mentioned comparing several models (RF, XGBoost, LR). **A:** these examples are for one model being tuned, as hints of bias or variance; they are not a comparison of model types.
10. **1:21:45 –** "Both error rates are very close (1%) … can we really say?" **A:** "it's just a like intuitively example ... don't need to overthink."

### S06
1. **15:13 –** "How do you get to 2/‖θ‖?" **A:** 1/‖θ‖ for one side, two sides for binary classification. The constant is irrelevant to the optimal θ.
2. **37:48–38:15 –** "The x-intercept here … are we using −1 or 0?" **A:** −1 for the negative-class hinge. It represents the margin, which LR's log loss lacks.
3. **46:28 –** "C = 1/λ: does it mean we need a small C to have larger regularization?" **A (misleading, see Section 6.5):** "the C is not in the regularization ... our C is from SVM ... these two cost functions can be related if you choose some of these hyperparameters."
4. **47:46 –** "A large C gives a small λ and vice versa, since they're inversely proportional?" **A:** "They are not like related to each other ... you can use this trick to make them the same. It's not they are like affecting each other. We can talk more after course." Again, slide 42 supports the student.
5. **1:22:41 –** Annotated slides for the previous lecture? **A:** uploaded about 24 h after each lecture, for everyone.

---

## 9. Exam-style question ideas (new; varied format and operation)

All numbers verified in Python (`verify_questions.py`).

**E1 (single choice, diagnose)**
- **Statement:** A pavement-crack classifier has target error 2%, training error 2.5%, dev error 9%. The main problem is:
  - A) high bias
  - B) high variance
  - C) both
  - D) neither
- **Answer: B.**
- **Why:** avoidable bias 0.5 points ≪ variance 6.5 points.
- *Tags: diagnose-numbers, bias/variance.*

**E2 (short calculation)**
- **Statement:** Target 3%, train 10%, dev 12%. Compute the informal bias (slide definition), the avoidable bias relative to target, and the variance. Which dominates?
- **Answer:** bias = 10%; avoidable bias = 7 points; variance = 2 points; bias dominates.
- **Why:** slide definition bias = training error; variance = dev − train.
- *Tags: calculation.*

**E3 (select all)**
- **Statement:** Which actions mainly address high variance?
  - A) larger training set
  - B) increase λ
  - C) add polynomial features
  - D) early stopping
  - E) decrease model size
  - F) more complex architecture
- **Answer: A, B, D, E.**
- **Why:** slide 43; C and F reduce bias.
- *Tags: select-all, fixes.*

**E4 (T/F + why)**
- **Statement:** "If training and dev errors are almost equal, the model generalizes well and needs no change."
- **Answer: False.** If both are far above the target (e.g. 15%/16% vs 5%), it is a high-bias problem (Example 1).
- *Tags: T/F, misconception.*

**E5 (T/F + why)**
- **Statement:** "A model cannot have high bias and high variance at the same time, just as it cannot underfit and overfit simultaneously."
- **Answer: False.** Example 3 (15%/30%) has both. Under- and overfitting are mutually exclusive descriptions; high bias and high variance are not.
- *Tags: T/F.*

**E6 (which plot)**
- **Statement:** Four learning curves (error vs m). Which one shows that collecting more inspection data will help?
  - A) J_train and J_cv converge quickly to a high plateau
  - B) J_train low, J_cv much higher, gap shrinking with m
  - C) J_cv below J_train for all m
  - D) both flat at zero
- **Answer: B** (high variance).
- **Why:** A is high bias. C and D are not normal learning-curve shapes (J_cv is usually ≥ J_train).
- *Tags: figure, learning curves.*

**E7 (predict effect)**
- **Statement:** As λ increases from 0 to very large, J_train (A) increases monotonically, (B) decreases, (C) is U-shaped; J_cv (D) increases, (E) is U-shaped.
- **Answer: A and E.**
- **Why:** large λ forces θ_j → 0 (h ≈ θ₀).
- *Tags: hyperparameter effect.*

**E8 (order the steps)**
- **Statement:** Order: (a) report J_test for the chosen model; (b) fit θ on the training set for each candidate d; (c) split data into train/dev/test; (d) pick the d with the smallest J_cv; (e) compute J_cv for each candidate.
- **Answer:** c → b → e → d → a.
- *Tags: ordering.*

**E9 (spot the error)**
- **Statement:** "With 100 samples and 10-fold CV, each fold holds 10 samples; in each round we train on 8 of them and validate on 2."
- **Answer:** Wrong. Each round trains on the other 9 folds (90 samples) and validates on the held-out fold (10). There are 10 rounds, then the performances are averaged.
- *Tags: spot-error, k-fold.*

**E10 (edge case)**
- **Statement:** With LOOCV on m = 60 training points, how many models are trained and how many points does each validation use?
- **Answer:** 60 models, 1 point each.
- **Why:** k = n.
- *Tags: edge, calculation.*

**E11 (single choice)**
- **Statement:** You choose d by the lowest test error and report that same test error. The reported value is most likely:
  - A) an unbiased estimate
  - B) pessimistic
  - C) optimistic
  - D) equal to J_train
- **Answer: C.**
- **Why:** d is fit to the test set (slide 14).
- *Tags: concept.*

**E12 (metric calculation)**
- **Statement:** A crack detector on 200 images gives TP = 40, FN = 10, FP = 20, TN = 130. Compute precision, recall, accuracy, F1.
- **Answer:** P = 0.667, R = 0.800, Acc = 0.850, F1 = 0.727.
- *Tags: calculation, metrics.*

**E13 (single-number metric)**
- **Statement:** Model A: P = 0.90, R = 0.50. Model B: P = 0.70, R = 0.70. Using F1 as the single metric, which is chosen?
- **Answer: B.**
- **Why:** F1_A = 0.643, F1_B = 0.700.
- *Tags: compare, calculation.*

**E14 (T/F)**
- **Statement:** "The metric used to compare models on the validation set must be the same function as the training cost."
- **Answer: False.** Metric ≠ cost function (slide 25). E.g. train with log loss, select by F1.
- *Tags: T/F.*

**E15 (inverse, C ↔ λ)**
- **Statement:** An SVM is trained with C = 0.01. Which λ makes the regularized-LR-form objective (with cost₁/cost₀) give the same θ?
- **Answer:** λ = 100.
- **Why:** C = 1/λ.
- *Tags: inverse.*

**E16 (predict effect of C)**
- **Statement:** One "x" outlier lies inside the "o" cluster. Increasing C from moderate to very large will most likely:
  - A) widen the margin and ignore the outlier
  - B) narrow the margin and bend/shift the boundary to classify the outlier
  - C) leave the boundary unchanged
  - D) make θ → 0
- **Answer: B** (slide 20).
- *Tags: hyperparameter effect.*

**E17 (edge case)**
- **Statement:** C → 0 in the soft-margin SVM objective. What happens to θ and to the classifier?
- **Answer:** The objective ≈ ½‖θ‖², so θ_j → 0; no useful classification (high bias).
- *Tags: edge.*

**E18 (calculation, hinge)**
- **Statement:** θ = (θ₀, θ₁, θ₂) = (0, 1, 0), C = 2. Examples: x = (2, 0), y = +1; x = (0.5, 1), y = +1; x = (−0.2, 0), y = −1. Compute the SVM objective C·Σhinge + ½Σ_{j≥1}θ_j².
- **Answer:** hinge values 0, 0.5, 0.8, so J = 2·1.3 + 0.5 = **3.1**.
- *Tags: calculation.*

**E19 (calculation, ‖θ‖ from projections, variant)**
- **Statement:** With θ₀ = 0, the closest positive example has projection p = 4 onto the optimal θ and the closest negative one has p = −4. Find ‖θ‖ and the full margin width.
- **Answer:** ‖θ‖ = 1/4; width 2/‖θ‖ = 8.
- *Tags: inverse/calculation.*

**E20 (hand-solved SVM, new numbers)**
- **Statement:** A(0,0) and C(−1,0) have y = −1; B(2,2) has y = +1. Find θ for the hard-margin SVM and identify the support vectors.
- **Answer:** θᵀx = −1 + 0.5x₁ + 0.5x₂; SVs A and B. Check: θᵀx at A, B, C = −1, 1, −1.5. Margin width 2/‖θ‖ = 2.828 = |AB|. (sklearn identical.)
- *Tags: hand calculation.*

**E21 (spot the error)**
- **Statement:** "For P1(1,1), P2(2,0), P3(2,3), the SVM is θᵀx = −11 + 2x₁ + 4x₂ since that line is the perpendicular bisector of P1P3."
- **Answer:** The boundary line is right but the scale is wrong. θᵀx(P1) = −5 ≠ −1, so ‖θ‖ is not minimal. Correct: θ = (−11/5, 2/5, 4/5).
- *Tags: spot-error.*

**E22 (distance)**
- **Statement:** For θ = (−11/5, 2/5, 4/5), compute the distance of P2(2,0) (y = −1) to the boundary using r = y·θᵀx/‖θ‖.
- **Answer:** θᵀx = −1.4, ‖θ‖ = 0.894, r = 1.565.
- *Tags: calculation.*

**E23 (Gaussian similarity)**
- **Statement:** x = (2,1), landmark l = (1,3), σ² = 2.5. Compute f.
- **Answer:** ‖x−l‖² = 5, f = exp(−5/5) = e⁻¹ = **0.368**.
- *Tags: calculation.*

**E24 (kernel prediction, trap)**
- **Statement:** θ₀ = −0.5, θ₁ = 1, θ₂ = 1, θ₃ = 0. A point has f = (0.3, 0.1, 0.95). Predict y.
- **Answer:** θᵀf = −0.1 < 0, so y = 0, even though it is very close to l⁽³⁾ (θ₃ = 0).
- *Tags: calculation, trap.*

**E25 (inverse, kernel)**
- **Statement:** Same θ, only f₁ non-zero, σ² = 1. What is the largest distance from l⁽¹⁾ that is still predicted y = 1?
- **Answer:** Need f₁ ≥ 0.5, so ‖x−l⁽¹⁾‖ ≤ √(2 ln 2) = **1.177**.
- *Tags: inverse.*

**E26 (predict effect of σ²)**
- **Statement:** Increasing σ² of the Gaussian kernel makes the features vary ___ smoothly and moves the model toward ___ bias / ___ variance.
- **Answer:** more; higher; lower (slide 42).
- *Tags: hyperparameter.*

**E27 (single choice)**
- **Statement:** You compare RBF vs polynomial kernels and several (C, σ²). Choose by:
  - A) training accuracy
  - B) largest margin
  - C) validation/CV performance
  - D) test accuracy
- **Answer: C** (slide 46). B is the classic trap.
- *Tags: concept.*

**E28 (choose method, civil scenario)**
- **Statement:**
  - (i) 8,000 text features from inspection reports, 600 reports;
  - (ii) 6 sensor features, 3,000 samples;
  - (iii) 6 features, 2,000,000 samples.
- **Answer:**
  - (i) LR or linear-kernel SVM (n large relative to m);
  - (ii) SVM with Gaussian kernel (n small, m intermediate);
  - (iii) add features, then LR or linear SVM (or NN, slower).
- *Tags: method choice.*

**E29 (T/F)**
- **Statement:** "Every function of two vectors can be used as an SVM kernel."
- **Answer: False.** It must satisfy Mercer's theorem, otherwise the optimization may not run correctly or may diverge.
- *Tags: T/F.*

**E30 (T/F)**
- **Statement:** "Removing a training point that is not a support vector changes the SVM boundary."
- **Answer: False.** Only the support vectors determine the boundary (slide 4).
- *Tags: T/F.*

**E31 (compare LR vs SVM loss)**
- **Statement:** For y = 1 and θᵀx = 3, which loss is exactly zero: log loss, hinge loss, both, neither?
- **Answer:** Hinge only (cost₁(3) = 0). The log loss is −log σ(3) = 0.049 > 0.
- *Tags: compare.*

**E32 (select all, SVM facts)**
- **Statement:** Select all that are true:
  - A) θ is perpendicular to the decision boundary
  - B) hard margin tolerates misclassified training points
  - C) maximizing 2/‖θ‖ is equivalent to minimizing ½‖θ‖²
  - D) labels {−1, +1} change the optimal boundary compared to {0, 1}
  - E) SVM trains with simultaneous gradient-descent updates in the slides
- **Answer: A, C, E.**
- *Tags: select-all.*

E31 check: −log(1/(1+e^{−3})) = log(1 + e^{−3}) = log(1.0498) = 0.0486, computed by hand (consistent with Python's math).

---

## Appendix A. Slide errata and transcript errors (the app must never copy these)

### Lecture 5 slides
1. **p.11:** J_test written as (1/2m)Σ_{i=1}^m on the test set. It should be 1/(2m_test) with Σ to m_test and test examples (slide 17 is correct).
2. **p.12:** the logistic J_test second term reads "(1 − y_test⁽ⁱ⁾) log h_θ(x_test⁽ⁱ⁾)". It should be log(1 − h_θ(x_test⁽ⁱ⁾)).
3. **p.14:** "Choose θ₀ + … θ₅x⁵" (missing h_θ(x) and middle terms; fine as shorthand).
4. **p.18/19:** "Pick θ₀ + θ₁x₁ + … + θ₄x⁴" (x₁ should be x).
5. **p.21:** "each roughly of size n/v" should be n/k. "Cross-Validation-Accuracy = (1/k)Σ₁ᵏ" (fine). "train on 80% … other 20%" is valid only for k = 5.
6. **p.25:** "Relative square error = Σ(yᵢ−ŷᵢ)/Σ(yᵢ−ȳᵢ)" is missing the squares. As printed, the denominator Σ(yᵢ−ȳ) is identically 0 (Python: denominator 0.0). Also "abosolute" (typo); "ȳᵢ" should be ȳ.
7. **p.36–39:** regularization sum Σ_{j=1}^{m}θ_j². The upper limit should be n (number of parameters/features).
8. **p.13:** the overlay of "J(θ)" over the word "training" is a layout glitch only.

### Lecture 6 slides
9. **p.5:** distance formula |ax₀+by₀+c|/√(a²+b²+c²). The c² must not be there (Python: 1.118 vs 0.421 for the example line).
10. **p.5 vs p.15:** boundary tie convention (θᵀx = 0 → −1 on p.5, → +1 on p.15). Minor.
11. **p.15:** objective missing the ½ in front of Σθ_j², and "panelty" (typo). It also uses {0,1}-form selectors while the deck uses {−1,1}.
12. **Hinge names:** penalty₁/₂ (pp. 9, 12, 15), cost₁/₂ (pp. 10, 18, 26, 33), cost₁/₀ (pp. 16, 41). Same functions, inconsistent names.
13. **p.25:** constraint "if y⁽ⁱ⁾ = 0" (should be −1 in this deck; a "−1" box is overlaid). Two options labelled "C." (should be C and D).
14. **p.26:** title "Gradient decent" (typo).
15. **p.35:** f = exp(−‖x−l‖²/σ²) is missing the factor 2 (inconsistent with pp. 34, 36 top, 37, 39, 44). **p.36** bottom lines also use σ² without the 2.
16. **p.38:** writes "y = …" for θᵀf. The θ values are not stated (they come from the SQ annotation: θ₀ = −0.5, θ₁ = 1, θ₂ = 1, θ₃ = 0). "0.9 × 1" means f₁·θ₁ and "0 × 0.9" means θ₃·f₃.
17. **p.39:** "choosen" (typo).
18. **p.41:** Σ_{j=1}^{n}θ_j² with f ∈ ℝ^{m+1}. With landmarks = examples, the sum runs to m.
19. **p.47:** overlapping text (layout). The intended content is in Section 6.7.

### Sample Questions deck
20. **SQ p.13:** handwritten "θ₃ = 4/5" should be θ₂ = 4/5.

### Transcript (lecturer slips / ASR)
21. **S05 26:15–30:14:** 10-fold on 100 points described as "80% training / 20% validation … validation only two data points". Wrong (90/10 per round).
22. **S05 37:07–43:39:** recall read as "TP over TP plus FP". Correct: TP/(TP+FN).
23. **S05 1:29:28–1:37:20:** muddled explanation of the λ curves. Use slide 39: J_train ↑ with λ; J_cv U-shaped.
24. **S05 1:13:11:** "J training is 215" is ASR for "is 15%". "1% … 128 worse" is ASR noise; the slide says 1%.
25. **S06 02:56–09:22:** "in the previous logistic regression model, we use y equals to negative one as the negative class, and we use y equals to zero for the positive class". Misspoken: LR used 0 (negative) and 1 (positive).
26. **S06 49:38:** "When C is too large, we will not care about the first part. We will not care about the penalty." The second sentence is inverted (large C means the penalty dominates).
27. **S06 1:08:13:** "it's actually smaller or equal to one over two". The constraint gives ‖θ‖ ≥ 1/2; the minimum is ‖θ‖ = 1/2.
28. **S06 1:31:37:** "when sigma square is smaller, the shape will become larger" should be narrower. "sigma square we call it the standard deviation": σ² is the variance, σ the std.
29. **S06 1:39:30:** "how we can use kernel to solve multi-classification problem" should be non-linear classification. "lower bias than high variance" means lower bias and higher variance (ASR).
30. **S06 46:58–49:38:** "C and λ are not related to each other" contradicts slide 42 "C (= 1/λ)" (Section 6.5).
31. **ASR names:** "sigma/zeta" = theta; "capable/cable/careful/keyfold/K-4 cross validation" = k-fold; "leap one dot / 1000 method" = leave-one-out; "virus/violence" = variance; "Az/SVR" = SVM; "Denmark" = landmark; "blockchain kernel" = Gaussian kernel; "Mercer/versus server" = Mercer's.

---

## Appendix B. Errors found in the `estudio/` notes

### S05 `estudio/` (resumen.md, flashcards, mapa-de-temas)
1. **Wrong break placement.** It says the fixes and the λ discussion were "set up before the break" and that the λ explanation "is cut off by the break". In fact the break is at 57:54 (after slide 30). The examples, regularization, λ selection, learning curves and fixes were all taught after the break (58:57–1:49:14).
2. **Learning curves are omitted** as a topic, though explicitly called "another very important thing" (slides 40–42). It also says the class closed "with the diagram connecting λ to learning curves"; it closed with the learning curves, slide 43 and the bulls-eye.
3. "Think through the three worked examples before the answers are revealed on the next slides": the answers are on the same slides.
4. It calls the lecturer "the professor". The S05/S06 lecturer per the schedule is Yuezhen Gao (MSc, co-instructor).
5. It reproduces slide-25 regression metrics without flagging the missing squares in RSE.
6. Otherwise the diagnostic rules (J_cv ≈ J_train ≫ 0; J_cv ≫ J_train ≈ 0) and the example answers are correct.

### S06 `estudio/` (resumen.md, problemas.md, flashcards)
7. **problemas.md title** "Problemas — Artificial Neural Networks", but all six problems are SVM (inherited from the misleading folder name).
8. **Problem 5 (C vs λ) contains an algebra error.** It divides m·J₁ by λ/2 and claims the regularization coefficient becomes ½; it actually becomes 1 (Σθ_j²), and the data coefficient is 2/λ. It then abandons its own result and invokes a "convention" to get C = 1/λ. The correct derivation divides m·J₁ by λ, giving (1/λ)[…] + ½Σθ², so C = 1/λ exactly (verified numerically). λ = 4 → C = 0.25 is right; the reasoning is not.
9. **Flashcard / resumen "C ∝ 1/λ", "relate (not equate)", "not a causal/functional relationship":** the slides state C = 1/λ exactly (slides 16, 42), and slide 42 uses it for bias/variance (large C ↔ small λ). This softening echoes the lecturer's confusing answer and should not be copied.
10. **Caption error:** the slide-8 picture is described as the hard-margin boundary "violating some points". The left plot separates all points but with a tiny margin; the right one (vertical line) misclassifies the outlier.
11. **Image mislabel:** the slide-30 figure (3-point example) is attached to the "Large margin intuition via projection" bullet.
12. It refers to the lecturer as "he"; the scheduled lecturer, Yuezhen Gao, is addressed as "Miss" in S01.
13. Problems 1, 2, 3, 4 and 6 are numerically correct (Problem 2: f = e^{−0.5} = 0.6065, and with σ² = 0.5, f = 0.1353; Problem 3: r = 2√2 = 2.83; Problem 6: ‖θ‖ = 0.4).
14. It does not mention that feature scaling was never covered, and it gives no θ values for the landmark example (they exist only in the SQ annotation).
