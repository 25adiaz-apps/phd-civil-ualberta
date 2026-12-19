# CIV E 779 — Source analysis: Sessions S01 (2026-09-04) and S02 (2026-09-11)

Scope of this report

- **S01** (folder "01 - 2026-09-04 - Introduction to Machine Learning, Python"): transcript `Python Programming Lecture_otter_ai_transcript` (2 h 13 min) + slides *CIV E 779 - Lecture 1* (76 p.).
- **S02** (folder "02 - 2026-09-11 - Linear Algebra Review - Linear Regression"): transcript `20260911 Linear Algebra and Linear Regression` (2 h 37 min) + slides *Lecture 2* (36 p., linear algebra) + *Lecture 3* pages 1–53 (univariate linear regression).
- All transcripts read completely; all covered slide pages viewed as images. Lecture 3 pages 54–72 (multivariate LR, normal equation vs gradient descent comparison table, feature scaling, polynomial features) were **not** taught in S02: the lecturer stopped at slide 53 ("we didn't finish this lecture, or continue a bit next lecture", S02 ~2:36). The S03 transcript confirms that Mei taught them at the start of S03 (2026-09-18). They are summarised in §10 below as a cross-reference only.
- Timestamps: Otter blocks are long. Where a quote sits inside a long block, I give the block range from the `.srt` file (for example "S02 01:49:00–01:57:09").
- Numerical checks: scripts in the scratchpad (`.../scratchpad/s0102/py/verify.py`, `verify_lr.py`, `verify_q.py`), run with the repo `.venv` Python.

---

## 0. Final-exam information found in these sessions

| # | Session / time | Verbatim (ASR, lightly cleaned) | Interpretation |
|---|---|---|---|
| 1 | S01 00:14:36–00:25:35 (logistics) | "Okay, final exam. That's 30%. We will talk about those those details later." | Final exam = **30 %** (slide L1-p3: "Final Exam, Synchronous, See Canvas, 30%"). No midterm appears in the marking scheme. |
| 2 | S01 same block | Marking scheme read aloud. ASR says "Six assignments. It accounts for 77% … final project at 7%". | **ASR error.** Slide L1-p3: Assignments **37 %**, Final Project **20 %**, Project Presentation **5 %** (Dec 4, in class), In-class Presentation **5 %**, Class Engagement **3 %**, Final Exam **30 %** (total 100 %). |
| 3 | S01 00:20:05–00:25:35 | "Please do not use AI in this course, even we are talking about AI … many of the fundamental theories, they can now easily be solved by AI. That doesn't mean that we don't need to learn … It can be solved by AI. Doesn't mean it can be solved by you." | AI policy (slide L1-p6). Signals that the exam tests the fundamentals by hand (consistent with the hand-calculation sample questions). |
| 4 | S02 00:36:55–00:40:08 | "All those linear algebra calculation … can be done in Python, but you need to know what exactly are calculating. For example, eigenvalue. There's a function in Python that can do eigenvalue, but you need to know what eigenvalue is, right? How do you calculate?" | Concept and hand-calculation level is what counts. |
| 5 | S02 02:16:40–02:21:00 | (Hand-worked GD example) "I only calculate two iterations … if you keep calculating, you will find out one of them works well, one of them doesn't. Okay, can do that by yourself." and "take a look at the example in the notes" | Hand iteration of gradient descent is expected practice. The Sample Questions deck has a hand normal-equation question (SQ slide 3) and a T/F on local optima (SQ slide 2), both from this lecture. |

Nothing in S01/S02 states the exam date or format. (Date and format statements come from S06/S09, see brief.)

**Sample-question items that come from S02 material** (SQ deck, slides 2–3):

- SQ-2 (T/F + why): "We can get multiple local optimum solutions if we solve a linear regression problem by minimizing the sum of squared errors using gradient descent." Answer **False**. Why: the squared-error cost of linear regression is a convex quadratic bowl in θ. It has one global minimum, no other local minima. Mei said it directly: "We don't have a local minimum in linear regression problem, because it's just quadratic. There's only one global minimum" (S02 02:00:33–02:09:09). Slide L3-p28 shows the left panel "Linear regression" (bowl) versus "Some more complicated ML models" (wavy).
  - Nuance for the "why": if XᵀX is singular (perfectly collinear features, or m < n+1), the minimum is a flat valley of equally good θ's. That is still not *multiple local optima with different costs*: every minimiser has the same J.
- SQ-3 (hand calc): normal equation for 8 points (visitors v, money m). Deck answer m = −467 + 0.74 v. **Verified**: θ₀ = −467.197, θ₁ = 0.73995. A faster hand route: θ₁ = Sxy/Sxx = 31512.5/42587.5 and θ₀ = m̄ − θ₁v̄ with v̄ = 2423.75, m̄ = 1326.25.

---

## 1. Actual topics per session (in order of teaching)

### S01 — Fri 2026-09-04 (lecturer: Dr. Qipei (Gavin) Mei throughout; Yuezhen Gao only introduced herself)

| Time | Topic | Slides (Lecture 1) |
|---|---|---|
| 01:30–03:32 | Instructors' introductions (Gao: PhD student supervised by Mei; co-teaching) | p1 |
| 04:21–14:36 | Round of student introductions (>40 students: structural, transportation, mining, geotechnical, pavements, water, biomedical) | — |
| 14:36–~20:00 | Course number 779 is a structures number, but ~99 % of the content needs no structural background. Weekly schedule; marking scheme | p2–p3 |
| ~20:00–25:35 | Class engagement on Ed Discussion (15 posts = 3 %, prorated); class presentations (Google Sheets for slot and topic, >50 topics, 5–6 min max + 1 min Q&A; rubric Content 30 %, Visualization 25 %, Oral 15 %, Non-verbal 15 %, Punctuality 15 %); AI policy; office hours Fri 12–2 pm | p4–p7 |
| 25:35–36:19 | AI vs ML vs DL (AI timeline; nested circles; rule-based AI is not ML) | p8–p12 |
| 36:19–40:08 | Traditional programming vs ML (Data+Model→Output vs Data+Output→Model); question to class "why do we need this?" | p13 |
| 40:08–47:49 | History of ML (1950s term, early neural networks, AI winter, return with GPUs; LeNet in the 1990s); ChatGPT then and now | p14–p16 |
| 47:49–49:41 | AI-generated movie videos ("Will Smith eating spaghetti" 2023→2026) | p17–p18 |
| 49:41–~53:00 | Claude Code example; why ML is popular now: (1) field matured (methods/tools), (2) abundant data, (3) abundant compute (GPU) | p19–p20 |
| ~53:00–01:01:44 | Supervised learning (annotations; face ID, self-driving labelling, stock prediction, Tesla Cybercab, AlphaFold, deepfakes) | p21–p26 |
| 01:01:44–01:06:57 | Unsupervised learning (fruit grouping without labels; source separation; Google cat videos; anomaly / credit-card fraud detection) | p27–p28 |
| 01:06:57–01:13:56 | Reinforcement learning (agent, environment, state, action, reward; bicycle and dog-training analogies; Richard Sutton, Turing Award, "our university"; AlphaGo, games, robots; Mei's Lunar Lander RL demo) | p29–p31 |
| 01:13:56–01:17:21 | ML in civil and resource engineering (wood shear strength ANN R² = 0.92; bolt loosening; fire resistance ANN; self-driving detection; agentic AI for structural modelling; ergonomic risk with pose estimation; robot task; pavement crack segmentation) | p32–p40 |
| 01:17:21–01:27:49 | Break | — |
| 01:27:49–02:13:08 | Python basics: history, packages, pip / import, Anaconda, Jupyter, Python vs MATLAB sample code, syntax rules, whitespace, comments/docstrings, data types, list/tuple/range, if/else flow chart, functions, NumPy (array, ones, +, element-wise *, `.dot`, `.T`), Matplotlib (plot, bar, `plt.show()`); live Jupyter demo (sine wave with `np.arange`) | p41–p76 |

No student presentations in S01 (sign-up announced by email "during the weekend").

### S02 — Fri 2026-09-11 (lecturer: Mei; computer kept restarting, so he partly used an old-template deck)

| Time | Topic | Slides |
|---|---|---|
| 00:00–11:00 | Pre-class chatter. A student asks to get slides before class; answer "I will upload" | — |
| 11:00–16:50 | Lecture 2: vectors (ℝⁿ, unit vector), matrices (dimension rows × columns), indexing Aᵢⱼ (A₄₄ = ?), diagonal, identity | L2 p1–p7 |
| 16:50–22:42 | Transpose and properties; trace and properties; norms L2 / L1 (Manhattan taxi story) / L∞ | L2 p8–p11 |
| 22:42–30:18 | Linear independence; rank (row = column rank); full rank; inverse (exists only if full rank, unique); orthogonal matrices (both conditions, the scaling-by-3 counterexample) | L2 p12–p17 |
| 30:18–36:55 | Determinant; quadratic forms; definite matrices; eigenvalues/eigenvectors; symmetric matrices; change of basis and diagonalization (mostly skipped) | L2 p18–p29 |
| 36:55–40:08 | Matrix calculus: gradient, Hessian, ∇(bᵀx) = b; "gradient of quadratic function, I will just skip it"; message: know what Python computes | L2 p30–p36 |
| 40:08–51:33 | Computer problems; Jupyter demo of NumPy linear-algebra functions (row/column vectors, `np.diag`, `np.eye`, ones, zeros, `*` vs `.dot`, 0-based indexing, −1 index, slicing `[:,0]`, det, norms, eig). "The first assignment also have something about the linear [algebra] in Python" | notebook |
| 51:33–01:08:16 | Break (computer restarted) | — |
| 01:08:16–01:11:09 | Lecture 3: linear regression as a trend line; supervised vs unsupervised? and classification vs regression? questions to class | L3 p1–p5 |
| 01:11:09–01:19:47 | House-price example; notation m, x, y; hypothesis–learning-algorithm diagram (student Q); h_θ(x) = θ₀ + θ₁x; "what is not decided?"; choosing θ₀, θ₁ (400/0, 0/1, 0/0.25, 0/0.3) | L3 p6–p10 |
| 01:21:35–01:31:57 | Cost function (MSE; why 1/2; objective) | L3 p11–p12 |
| 01:31:57–01:37:15 | **Board calculation** of J(θ₁) for θ₁ = 0, 0.5, 1, 2 on data (1,1),(2,2),(4,4); "how to find the lowest point?" | L3 p13 |
| 01:37:15–01:43:03 | Least squares (θ₀ = 0) derivation; normal equation θ = (XᵀX)⁻¹XᵀY; warning that lowest cost ≠ usable model | L3 p14–p16 |
| 01:43:03–01:46:28 | Two drawbacks of the normal equation (computationally heavy; recompute with every new data point); contour visualisation | L3 p17–p21 |
| 01:46:28–01:57:09 | Gradient descent: mountain analogy; algorithm; **simultaneous update**; intuition (sign of slope) | L3 p22–p25 |
| 01:57:09–02:00:33 | Learning rate too large (diverge) / too small (slow); student questions on α | L3 p26–p27 |
| 02:00:33–02:09:09 | Local minima (none in linear regression; more complex models; initial values matter; why repeated training gives different results) | L3 p28–p30 |
| 02:09:09–02:16:40 | GD for linear regression, derivative of J; contour animation | L3 p31–p43 |
| 02:16:40–02:21:00 | **Worked GD example** (α = 0.01 converges; α = 0.5 diverges); convergence criteria | L3 p44–p48 |
| 02:21:00–02:31:30 | Batch / stochastic / mini-batch GD; long student Q&A (new data, data size, choosing α, learnable α, local minima remedies) | L3 p49 |
| 02:31:34–02:37:00 | Python one-liner (scikit-learn; notebook with own GD, normal equation, sklearn giving the same result); loss functions (squared, absolute, Huber, ε-insensitive); metrics MSE / MAE / R²; "cost is not the metric" | L3 p50–p53 |

No student presentations in S02.

---

## 2. Nomenclature (instructors' notation in these lectures)

**Learning-problem notation (Lecture 3, Andrew-Ng style; acknowledgement on L3-p1)**

| Symbol | Meaning |
|---|---|
| m | number of training examples (L3-p7) |
| n | number of features (multivariate part, L3-p57+). **Clash:** L3-p53 metrics use n for the number of samples (MSE = (1/n)Σ). |
| x | input variable / features; y = output / target variable |
| (x, y) | one training example; (x⁽ⁱ⁾, y⁽ⁱ⁾) = i-th example (superscript in parentheses = example index, not a power) |
| h_θ(x) | hypothesis (model): h_θ(x) = θ₀ + θ₁x (univariate); θ₀ + θ₁x₁ + … + θₙxₙ = θᵀx (multivariate) |
| θ₀, θ₁ (θⱼ) | parameters (Mei: "parameters, or the coefficients"); θ₀ = intercept |
| J(θ₀, θ₁) | cost function = (1/2m) Σᵢ (h_θ(x⁽ⁱ⁾) − y⁽ⁱ⁾)² |
| α | learning rate |
| := | assignment (update) |
| temp0, temp1 | temporaries for the simultaneous update (L3-p23) |
| X, Y (or y) | design matrix with a first column of ones, target vector. Slide 16 writes Y (capital); slide 63 writes y. |
| x₀ = 1 | bias feature (L3-p62: x⁽ⁱ⁾ ∈ ℝⁿ⁺¹ with x₀⁽ⁱ⁾; L3-p63 X has a column of 1s) |
| ŷ, ȳ, RSS, TSS, R² | prediction, mean of y, residual and total sums of squares, coefficient of determination (L3-p53) |
| δ (Huber), ε (Vapnik) | thresholds in the loss-function slide (L3-p52). **Clash** with later δ (backprop error) and ε (SVM / ε-greedy). |

**Linear algebra (Lecture 2)**

- Vectors are column vectors: u = [3, 4]ᵀ ∈ ℝ².
- Aᵢⱼ is the entry in row i, column j; indices start at 1 in maths and at 0 in Python.
- Dimension is rows × columns (A ∈ ℝ^{m×n}).
- D = diag(d₁, …, dₙ); I = identity.
- Other symbols: Aᵀ; trA; ‖x‖₁, ‖x‖₂, ‖x‖∞; rank(A); A⁻¹; |A| = determinant; xᵀAx = quadratic form; λ = eigenvalue (λ ∈ ℂ in general); U = orthogonal matrix of eigenvectors u₁…uₙ; Λ = diag(λ₁…λₙ); x̂ = Uᵀx (coordinates in the new basis); ∇_A f, ∇ₓ f = gradient; ∇ₓ² f = Hessian.

**Python conventions (Lecture 1)**

- `import numpy as np`, `import matplotlib.pyplot as plt`.
- `a*b` is element-wise; `a.dot(b.T)` is the matrix product. This is the opposite of MATLAB, where `*` is the matrix product.
- `range(n)` gives 0…n−1; `range(5,10)` gives 5…9.
- Indexing from 0; `li[-1]` is the last element; slices `li[2:4]` exclude the end index.
- Booleans `True` / `False` (capitalised); complex unit `j`; `#` comments; triple-quote docstrings.
- No output unless `print()` is used (MATLAB echoes without `;`).
- `plt.show()` is needed to display a plot.

**Conventions to remember**

- Cost uses **1/(2m)** (the ½ "cancels the 2 when we take derivative"). Metrics MSE/MAE use 1/n with no ½.
- Gradient of J: (1/m) Σ (h − y)·xⱼ, with x₀ = 1.
- Learning rate α is the same for all θⱼ ("Usually, we use the same").
- Simultaneous update is mandatory.

---

## 3. Evaluation signals (emphasis, "important", "keep in mind", skipped material)

**Emphasised and repeated**

- "Machine learning is actually largely built based on linear algebra" (S02 11:00–16:50).
- ML vs traditional programming: "That's the key difference between machine learning and traditional model. We have data and we have output, but we don't know model. The machinery [machine learning] is to estimate the model" (S01 36:19–39:53).
- AI ⊃ ML ⊃ DL: "Machine learning is one type of way achieving artificial intelligence. That means there are many other ways as well … rule-based" (S01 30:55–36:19). "Machine learning is data driven and improve with more data … that's the main difference" (same block).
- Supervised learning: "This is the key … we need to tell the computer that this is apple" (S01 49:41–55:46).
- Orthogonal matrix: "Another thing you need to keep in mind is that the columns are normalized … even [if] all perpendicular … it's still not a[n] orthogonal matrix … that's what you need to keep in mind" (S02 22:42–30:18).
- **Simultaneous update**: "Just keep in mind, this has to be simultaneous update because once you update the theta zero, your cost will change … So keep in mind, for the gradient descent method, you need to update both" (S02 01:49:00–01:57:09).
- Learning rate: "The gradient decides the direction, but the learning rate decides the step" and "learning rate is very important for the convergence. Too large, it may not converge. Too small, it takes too long" (S02 01:57:09–02:00:33).
- "Gradient descent … a [method] that you are [going to hear] almost every lecture in this course" (S02 01:46:28–01:47:47). It is a cross-course tool and a likely exam staple.
- Local minima: "We don't have a local minimum in linear regression problem, because it's just quadratic. There's only one global minimum. But for more advanced model … neural network … support vector machine … you may get stuck in a local minimum" (S02 02:00:33–02:09:09). Also: "That's one of the reasons that some machine learning models, every time you train, you get different result … Sometimes even just the initial point, it will change the performance" (same block). Slide L3-p30: "Initial values matter! Very sensitive to the initial values!"
- Convergence criterion: "That's actually a very important, very important … If you don't define the convergence criteria well, you may never get converged … If you do the assignment about linear regression later, you will see that if you don't set something right, it may run forever" (S02 02:16:40–02:21:00). This links to Assignment 2 Q1.2 ("Hint: If your algorithm cannot converge, you might want to play with … learning rate, the scale of features…").
- Lowest cost is not the same as a good model: "This will be the best. The best means the lowest cost we can find, but doesn't mean that this model will work in practice … If their [trend] is not even [linear] … no matter how low this cost is, you will not get a model that works" (S02 01:37:15–01:42:38).
- Cost vs metric: "Loss function [/] cost function is not [a] metric … If you use the R square [to] measure the performance of the model, doesn't mean that you have to use R square to train the model … Cost is a mathematical measurement to the error. Performance you can use many different things" (S02 02:31:34–02:37:00).

**"You don't need to remember / skipped"**

- "If you feel some of them you can't remember, you can't follow, it's totally fine. The lecture notes is [uploaded] … try to get a refresh" (S02 11:00–16:50).
- Trace property trAB = trBA: "I will not prove it here" (S02 16:50–22:42). Rank properties "listed here without really prove anything" (22:42–30:18).
- Eigen-decomposition and change of basis: "Not talk about that … I don't think it's necessary to talk about this in the class" (S02 30:18–36:55).
- Gradient of a quadratic function: "I will just skip it. So very quickly go through this, and I don't believe you can follow it, right? … If you can't remember, that's totally fine" (S02 36:55–40:08).
- Python: "There's certainly not enough for you to master Python in just one hour" (S01 01:27:49).

**Assignment links**

- Assignment 1 (dated Sept 4) Q2 (matrix operations in NumPy): transpose, trace, rank, inverse, determinant, A+B, AB, **"is B orthogonal?"**, **"is B positive definite? Hint: a matrix is positive definite if all the eigenvalues are positive."** Q1: Python basics (function with if/elif, matplotlib bar + dashed trendline, statistics without numpy, sin/cos plot).
- Assignment 2 Q1 (dated Sept 21): multivariate LR solved by (2.1) normal equation, (2.2) own gradient descent (feature-scaling hint), (2.3) scikit-learn; report θ, R², a prediction; (2.4) compare accuracy and execution time. This mirrors the S02 notebook: "one is using write gradient descent by ourselves and write normal equation, and also we use the function in Python … all three give you the same result" (S02 02:31:34).

---

## 4. In-lecture quiz questions and questions posed to the class

There are no slides labelled "Quiz" in Lecture 1, Lecture 2 or Lecture 3 pp. 1–53. Below are all content questions the lecturer posed, plus question-type slides.

**Q4.1 — S01 36:19–39:53. "Why do we need something like this [ML]? Can anyone guess? Why can't we just use models to define everything?"**

- Student (39:53): "We don't know how the result happens, but we have the results …"
- Mei (40:08): "Exactly … in the real world, there are many things that are very complicated, and there's no way you can have a analytical model." Examples: how do you define a mouse (round? square? any colour) or an apple (red or green, sweet or not).
- Concept: ML estimates the model from data + output when no analytical model exists.
- Trick: ML is not "faster programming". It is used when the rule is unknown.
- In Sample Questions deck? No (but a T/F on "traditional programming vs ML" is natural).

**Q4.2 — S01 36:19–39:53 (warm-up).** Data 2, 3 → output 5, and 5, 6 → 11: what is the model? Answer: "+".

- Concept: ML learns the mapping from (data, output) pairs.

**Q4.3 — L1-p57/58 sample code (S01 01:33:49–01:46:08), worked by Mei.** Outputs: `print(x)` → 11, `print(y)` → "Hello World!", `print(a)` → 45.

- Mei: "zero plus one plus two until nine … 45" (ASR "minus 49").
- Concept: `range(10)` runs 0…9; `or`; `+` concatenates strings; `x = x + 1` runs because the condition is True.

**Q4.4 — L2-p5 "A₄₄ = ?" (S02 11:00–16:50).** Answer **−5**.

- Mei first misread (ASR "844 … I just mentioned it should be negative five").
- Also on the slide: A₁₂ = 2, A₃₃ = 3, A₄₃ = −9 (verified).
- Trick: row first, then column; 1-based indexing in maths versus `A[3,3]` in Python.

**Q4.5 — L2-p16 "Is A an orthogonal matrix?"** A = (1/3)[[2,−2,1],[1,2,2],[2,1,−2]].

- Answer **Yes**: AᵀA = I (verified), det = −1, ‖Ax‖₂ = ‖x‖₂.
- Mei's twist (22:42–30:18): multiply by 3 (drop the 1/3) and the columns are still mutually perpendicular, but (3A)ᵀ(3A) = 9I ≠ I, so 3A is **not** orthogonal.
- Trick: "orthogonal columns" ≠ "orthogonal matrix"; columns must be unit length (slide typo "l₂ norm is 0" means 1).

**Q4.6 — L2-p18 "|A| = ?"** for A = [[1,1,0],[3,4,4],[1,3,2]]. Not solved in class.

- Answer **−6**: 1·(4·2 − 4·3) − 1·(3·2 − 4·1) + 0 = −4 − 2 = −6.

**Q4.7 — L2-p23 "Why? |λI − A| = 0"** (why trA = Σλᵢ and |A| = Πλᵢ). Not answered in class.

- Answer: the characteristic polynomial det(λI − A) = Π(λ − λᵢ). Compare the λⁿ⁻¹ coefficient (−trA = −Σλᵢ) and the constant term at λ = 0 (det(−A) = (−1)ⁿ|A| = (−1)ⁿΠλᵢ).

**Q4.8 — L2-p26 "How can we use this?" (A = UΛUᵀ).** Skipped. Answer: on the following slides (p27–p29), a change of basis turns Aᵏx into Λᵏx̂ and xᵀAx into Σλᵢx̂ᵢ² (no cross terms). It also gives the definiteness test from the signs of the eigenvalues.

**Q4.9 — S02 01:08:16–01:11:08. "First thing is this: [is linear regression] supervised or unsupervised?"**

- Answer: "Supervised, right? Because every x we have a y. We know the right answer for y."
- Slide L3-p6: "'Right answer' is given for each example in the data."

**Q4.10 — S02 01:11:08. "Classification or regression — which one is this one?"**

- Answer: "Regression … predict a continuous number."
- **Trick foreshadowed**: "next lecture, you will see there's something called a regression, but it's actually doing classifications" (logistic regression).
- Good T/F seed: "Logistic regression is a regression algorithm" → False (it is a classifier).

**Q4.11 — S02 01:11:09–01:15:18. "Assuming we have four data points, what's the number of training examples?"** Answer: "Four … we use m."

**Q4.12 — S02 01:15:26–01:18:43. "We have a model. We know it's a line. Then what's not decided?"** Answer: θ₀ and θ₁ (the parameters). x is the input and y is the (estimated) output.

**Q4.13 — L3-p10, S02 01:15:26–01:19:47. "If we choose θ₀ = 400, θ₁ = 0, what is that? … θ₀ = 0, θ₁ = 1? … 0.25? … Which one is the best?"**

- Students: θ₁ = 0.25 looks closest (θ₁ = 0.3 is also shown on the slide).
- Mei: "what if I tell you there's another line … this is too low … this is too high … You need to have some kind of measures" → motivates the cost function.
- Trick: eyeballing is not a criterion. You need a quantitative cost.

**Q4.14 — S02 01:28:30–01:31:57. "Usually in practice we have a 2 here [1/2m]. Anyone guess why?"**

- Student (inaudible), Mei: "Exactly. So later we will take derivative of this, and you will see you will have two out of it … it will cancel … whether we divide by two or not, it doesn't really change anything … [the minimiser]."
- Trick (T/F): "Using 1/m instead of 1/(2m) changes the optimal θ" → False. It does double the gradient, so with the same α the GD step doubles.

**Q4.15 — S02 01:31:57–01:36:06. Board calculation with class participation** (see §5, Ex. 5.1). For θ₁ = 0, 0.5, 1, 2:

- "Which one is better? Second one because cost is lower."
- "Which is the best model?" Student: "Zero." Mei: "Of course, zero. It can't be lower than zero because it's sum of square."

**Q4.16 — S02 01:36:06–01:37:15. "How do we find the lowest point? Anyone have any idea?"**

- Student: "You can [set] the derivative of the cost function to zero."
- Mei: "Exactly, because it's quadratic function … when the derivative or the gradient is zero."

**Q4.17 — S02 01:43:03–01:46:28 (contour slides L3-p18–21). "Is this a good line model? … Is this the best model?"**

- Point: each line ↔ one point on the J(θ₀,θ₁) contour. The best line is at the centre of the ellipses.
- Trick (figure question): match a line to its contour point. A horizontal line means θ₁ = 0; a negative slope means θ₁ < 0.

**Q4.18 — S02 01:46:28–01:47:51. "You are on a mountain … want to go to the bottom … where do you go?"**

- Student: "direction of the slope." Mei: "the highest slope … because its gradient is the largest."
- Concept: GD moves along the negative gradient (steepest descent).

**Q4.19 — S02 01:49:00–01:57:09 (L3-p24 sketch). "What's the gradient here? Positive or negative?"**

- Left of the minimum the slope is negative → θ := θ − α·(negative) → θ **increases**.
- Right of the minimum the slope is positive → θ decreases.
- Near the minimum the slope → 0 and steps shrink automatically (oscillation "1.01 or 0.99 doesn't really change too much").
- This is the basis of the slide-25 statement: "Gradient descent can converge to a local minimum, even with the learning rate α fixed."

**Q4.20 — S02 01:57:09–02:00:33. "What will happen if your learning rate is too large?"**

- Student: "you get here [overshoot]". Mei: "the step is too large … you directly move too far away … this will diverge, and this may never converge."
- "And what will happen if it's too small?" Student: "Too long." Mei: "it takes you 100 steps … learning rate is very important for the convergence."
- Slide L3-p27 plots: J vs iterations increasing (α too large, divergence) and J going up and down periodically (α too large, overshooting). Text: "For sufficiently small α, J(θ) should decrease on every iteration. But if α is too small, gradient descent can be slow to converge."

**Q4.21 — S02 02:16:40–02:21:00 (implicit).** "Repeat until convergence. But we never say what is convergence, right? What is convergence?" Answer: L3-p48 criteria (cost does not change; parameters do not change; a maximum number of iterations; or a combination).

---

## 5. Worked examples / calculations (all verified in Python)

### Ex. 5.1 — Cost J(θ₁) by hand (board, S02 01:31:57–01:36:06; L3-p13)

- Data (1,1), (2,2), (4,4); h = θ₁x (θ₀ = 0); m = 3; J = (1/6)Σ(θ₁x − y)².

| θ₁ | residuals | J (lecture) | J (verified) |
|---|---|---|---|
| 0 | −1, −2, −4 | (1+4+16)/6 = 3.5 | 3.5 |
| 0.5 | −0.5, −1, −2 | (0.25+1+4)/6 = 0.875 | 0.875 |
| 1 | 0, 0, 0 | 0 | 0 |
| 2 | 1, 2, 4 | 3.5 ("same as zero") | 3.5 |

- J(θ₁) is a parabola symmetric about θ₁ = 1. Extra checks: J(1.5) = 0.875; J(−0.5) = 7.875.
- Closed form θ₁ = Σxy/Σx² = 21/21 = 1.

### Ex. 5.2 — Least squares with θ₀ = 0 (L3-p14)

- dJ/dθ₁ = (1/m)Σ(θ₁x⁽ⁱ⁾ − y⁽ⁱ⁾)x⁽ⁱ⁾ = 0, so θ₁ = Σx⁽ⁱ⁾y⁽ⁱ⁾ / Σx⁽ⁱ⁾x⁽ⁱ⁾.
- Verified on Ex. 5.1 data (θ₁ = 1).

### Ex. 5.3 — Normal equation (L3-p16)

- ∇J(θ) = (1/2m)(2XᵀXθ − 2XᵀY) = 0, so XᵀXθ = XᵀY and **θ = (XᵀX)⁻¹XᵀY**.
- Verified for the slide-44 data (k, k), k = 1…5: θ = (0, 1).
- Housing table L3-p7 (4 points) gives θ₀ = −145.547, θ₁ = 0.34743. This is not on a slide; it can be used as a practice item.

### Ex. 5.4 — Gradient descent by hand (L3-p44–47; read aloud at S02 02:10:04–02:21:00)

Data (1,1), (2,2), (3,3), (4,4), (5,5); h = θ₀ + θ₁x; m = 5.

Updates: θ₀ := θ₀ − α(1/m)Σ(h−y); θ₁ := θ₁ − α(1/m)Σ(h−y)x.

**(a) α = 0.01, start (0, 0)**

| iter | h(x) | J | ∂J/∂θ₀ | ∂J/∂θ₁ | new θ₀ | new θ₁ |
|---|---|---|---|---|---|---|
| 1 (slide 44 ✔) | all 0 | 55/10 = **5.5** | −15/5 = **−3** | −55/5 = **−11** | **0.03** | **0.11** |
| 2 (slide 45 ✘) | 0.14, 0.25, 0.36, 0.47, 0.58 | **4.2769** (slide "≈4.31") | **−2.64** (slide −2.53) | **−9.70** (slide −9.18) | **0.0564** (slide 0.0553) | **0.2070** (slide 0.2018) |
| 3 | 0.2634 … 1.0914 | 3.3261 | −2.3226 | −8.5538 | 0.07963 | 0.29254 |

- Correct iteration-2 working: residuals −0.86, −1.75, −2.64, −3.53, −4.42; Σ = −13.2 → −2.64; Σe·x = −0.86 − 3.50 − 7.92 − 14.12 − 22.10 = −48.5 → −9.70; Σe² = 42.769 → J = 4.2769.
- Convergence check: after 1 000 iterations θ ≈ (0.047, 0.987); after 200 000, θ → (0, 1). "Eventually it will converge" ✔.

**(b) α = 0.5, start (0, 0)** ("this example I showed is a very large learning rate")

| iter | h(x) | J | ∂J/∂θ₀ | ∂J/∂θ₁ | new θ₀ | new θ₁ |
|---|---|---|---|---|---|---|
| 1 (slide 46 ✔) | all 0 | 5.5 | −3 | −11 | **1.5** | **5.5** |
| 2 (slide 47 ✘) | 7, 12.5, 18, 23.5, 29 | **132.75** ✔ | **15** ✔ | **54** (slide 297.5/5 = 59.5 ✘) | **−6** ✔ | **−21.5** (slide −24.25 ✘) |
| 3 | −27.5 … −113.5 | 3207.4 | −73.5 | −265.5 | 30.75 | 111.25 |

- Correct Σe·x for iteration 2: 6·1 + 10.5·2 + 15·3 + 19.5·4 + 24·5 = 6 + 21 + 45 + 78 + 120 = **270**.
- J explodes (5.5 → 132.75 → 3207 → 77 496): **divergence**.
- Slide-47 header says "Start with θ₀ = 1, θ₁ = 0", but the iteration-2 numbers continue from slide 46 (start 0, 0). The header is a typo.
- Why 0.01 works and 0.5 does not: the Hessian of J is (1/m)XᵀX, with eigenvalues 0.169 and 11.83. Plain GD on a quadratic is stable only if α < 2/λ_max = **0.169** (my derivation, not in lecture).
- Mei read the slide values aloud: "1.5, 5.5 … gradient negative six, negative 24, and go higher and higher". These are the slide's (partly wrong) numbers.

### Ex. 5.5 — L2 linear-algebra slide examples

| Slide | Item | Verified value |
|---|---|---|
| p8–p9 | Aᵀ of [[1,4,3,1],[2,5,0,−1],[−1,−2,3,2],[1,2,−9,−5]]; trA = 1+5+3−5 | ✔ 4 (note: this A differs from the p4/p5 A, whose trace is 3) |
| p10 | x = [2,4,1,5]ᵀ: ‖x‖₂ = √46 | 6.78 ✔; ‖x‖₁ = 12 ✔ |
| p11 | ‖x‖∞ | 5 ✔ |
| p12 | z = x + y with x=[1,3,4], y=[2,5,6], z=[3,8,10] | ✔ (dependent) |
| p13 | A = [[1,2,3],[3,5,8],[4,6,10]]: Row2 = Row1 + 0.5·Row3 | ✔; rank 2; det 0 (also col3 = col1 + col2) |
| p16–17 | orthogonal A | AᵀA = I ✔; det −1; ‖Ax‖ = ‖x‖ ✔ |
| p18 | det | −6 |
| p19 | quadratic form | inconsistent slide (see Appendix A) |
| p33 | ∇(bᵀx), b = [3,2,1] | [3,2,1]ᵀ ✔ |
| p36 | ∇ₓxᵀAx = 2Ax (A symmetric) | ✔ by finite differences |

### Ex. 5.6 — Python/NumPy slide outputs (L1-p58, p68, p71–73)

- Sample code: 11 / Hello World! / 45 ✔.
- if/else flow: x = 10 prints "Smaller than 15", "Done" ✔ (the `if x<5` is a separate, sequential `if`).
- a = [[1,2,3],[4,5,6]]: shape (2,3); dtype int32 on the slide (int64 on newer/Linux NumPy, so it depends on the platform).
- With b = ones(2,3): a+b = [[2,3,4],[5,6,7]]; a*b = a; a.dot(b.T) = [[6,6],[15,15]] ✔.

### Ex. 5.7 — sklearn example (L3-p51)

- X = [[1,1],[1,2],[2,2],[2,3]], y = X·[1,2] + 3.
- Results: score 1.0, coef [1, 2], intercept 3.0, predict([[3,5]]) = 16 ✔.

### Ex. 5.8 — Metrics on the Excel trend-line data (L3-p3; my computation, not on slides)

- Fitted line ŷ = 0.2585 + 1.8523x.
- MSE = 0.0762, MAE = 0.2298, R² = 0.9674.

### Ex. 5.9 — Assignment 1 Q2 reference values (for the linear-algebra items)

- A = [[5,2,1],[3,1,2],[0,4,1]]: trA = 7; rank 3; det = **−29**.
- A⁻¹ = (1/−29)·adj(A) ≈ [[0.2414, −0.0690, −0.1034],[0.1034, −0.1724, 0.2414],[−0.4138, 0.6897, 0.0345]].
- A + B = [[6,−3,1],[−2,7,−1],[0,1,3]]; AB = [[−5,−16,−4],[−2,−15,1],[−20,21,−10]].
- B = [[1,−5,0],[−5,6,−3],[0,−3,2]] is symmetric. BᵀB ≠ I, so it is **not orthogonal**.
- Eigenvalues of B: −2.691, 1.758, 9.933, so B is **not positive definite** (indefinite). Note that B has positive diagonal entries but is indefinite, the same trap as Appendix A item L2-p19.

---

## 6. Conceptual key points and misconceptions (T/F and select-all material)

### AI / ML / learning types (S01)

- **True**: AI ⊃ ML ⊃ DL (L1-p12).
  - AI = "a program that can sense, reason, act, and adapt".
  - ML = "algorithms whose performance improve as they are exposed to more data over time".
  - DL = "subset of ML in which multilayered neural networks learn from vast amounts of data".
- **True**: a rule-based expert system (e.g., a symptom→disease decision tree, a fixed design procedure) can be AI but is **not ML** (S01 30:55–36:19). Slide p11: 1980s, Feigenbaum expert systems.
- **True**: ML is now the major way to achieve AI, "but it's not the only way".
- **False**: "AI, ML and DL are synonyms" (media usage, not academic).
- **True**: traditional programming takes Data + Model → Output; ML takes Data + Output → Model (L1-p13).
- **True**: neural networks are among the earliest ML models. Their foundations (neurons, connections) have barely changed; recent progress is due to methods/tools, data and GPUs (L1-p20). Note: slide p14 shows 1970 for backpropagation/CNN, an AI winter between 1970 and 1980, and 2000 "deep learning accelerated by GPU".
- **True**: GPUs suit NN training because of "parallel computing and many small cores".
- **Supervised**: data come with annotations/labels ("right answer" for each example). Examples given: face ID, self-driving perception labelling, stock-price prediction, AlphaFold, deepfakes, house price.
- **Unsupervised**: no labels; the model finds commonalities and differences and groups data. It "may not know [the name] banana", but knows banana differs from the others. Examples given: clustering fruit, audio source separation, Google cat discovery, **anomaly detection** (fraud is rare and unlabeled).
  - Sample-deck select-all (later lecture): clustering is an example of unsupervised learning, **but not the only one**. Anomaly detection and (later) PCA are also unsupervised.
- **Reinforcement**: agent interacts with an environment through state, action and reward; reward can be negative (punishment). Analogies: learning to ride a bicycle, dog training. It works well in games because environments are easy to define and digitise; the real world is harder.
- Regression = continuous output; classification = discrete categories (L3-p5).
- Trap: logistic **regression** is a **classifier** (S02 01:11:09 foreshadow).

### Linear algebra (S02, L2)

- (Aᵀ)ᵀ = A; (AB)ᵀ = BᵀAᵀ (order reverses); (A+B)ᵀ = Aᵀ + Bᵀ.
- trA = trAᵀ; tr(A+B) = trA + trB; tr(tA) = t·trA.
- trAB = trBA; trABC = trBCA = trCAB (cyclic only). **False**: trABC = trACB in general.
- Row rank = column rank for **any** matrix. Full rank means rank = min(m, n).
- rank(Aᵀ) = rank(A); rank(AB) ≤ min(rank A, rank B); rank(A+B) ≤ rank A + rank B.
- Inverse (square A only): unique if it exists; requires full rank.
  - (A⁻¹)⁻¹ = A; (AB)⁻¹ = B⁻¹A⁻¹; (A⁻¹)ᵀ = (Aᵀ)⁻¹.
  - Equivalent singularity flags: det = 0, rank < n, a zero eigenvalue, linearly dependent columns.
- Orthogonal matrix: columns mutually orthogonal **and** unit norm; AᵀA = I, so A⁻¹ = Aᵀ and ‖Ax‖₂ = ‖x‖₂.
  - **False**: "a matrix whose columns are mutually perpendicular is orthogonal" (scaling counterexample).
  - det of an orthogonal matrix = ±1 (slide example: −1).
- Determinant:
  - |I| = 1.
  - Scaling one row/column by t scales |A| by t. (Trap: scaling the whole n×n matrix by t gives tⁿ|A|.)
  - Swapping two rows/columns flips the sign.
  - |A| = Πλᵢ; trA = Σλᵢ; rank = number of non-zero eigenvalues.
  - The rank-equals-non-zero-eigenvalues statement is on slide 24 as given. It is strictly true for diagonalizable (e.g., symmetric) matrices only. Flag this as a nuance; do not test it on defective matrices.
- Eigenvalues of A⁻¹ are 1/λ with the same eigenvectors; eigenvalues of a diagonal matrix are its diagonal entries.
- Symmetric real matrix: real eigenvalues; an orthonormal set of eigenvectors exists; A = UΛUᵀ.
- Definiteness (for symmetric A):
  - PD ⇔ xᵀAx > 0 for all x ≠ 0 ⇔ all λ > 0.
  - PSD ⇔ xᵀAx ≥ 0 ⇔ all λ ≥ 0.
  - PD and ND matrices are always full rank.
  - G = AᵀA is always PSD; it is PD if m ≥ n and A has full (column) rank. This links directly to **when XᵀX is invertible** in the normal equation.
- **Misconception to test**: "If all coefficients of the quadratic form (or all entries/diagonal entries of A) are positive, A is positive definite" is **False**.
  - Mei's own wording (S02 30:18–36:55: "it's really related to coefficients … all the coefficients they are larger than zero") is loose.
  - Counterexamples: [[1,2],[2,1]] has eigenvalues 3 and −1. The slide-19 matrix [[1,1,0],[1,4,3],[0,3,2]] has all positive coefficients and eigenvalues −0.42, 1.13, 6.29. Assignment 1's B has eigenvalues −2.69, 1.76, 9.93.
  - The A1 hint gives the correct test: all eigenvalues positive.
- Norms: L1 ≥ L2 ≥ L∞ for any vector. Manhattan distance = L1 (taxi along the grid); Euclidean = L2; L∞ = max |xᵢ|.
- Unit vector: u/‖u‖.
- Quadratic form xᵀAx: the diagonal gives the xᵢ² coefficients; off-diagonal entries give cross terms with coefficient (aᵢⱼ + aⱼᵢ) = 2aᵢⱼ for symmetric A.
- Matrix calculus: ∇ₓbᵀx = b; ∇ₓ²bᵀx = 0; ∇ₓxᵀAx = 2Ax and ∇ₓ²xᵀAx = 2A (A symmetric). For a general A the gradient is (A + Aᵀ)x (not stated on the slides).

### Linear regression, cost and normal equation (S02, L3 p1–p17)

- Linear regression is supervised (labels y) and regression (real-valued output).
- Even an Excel trend line is an ML model because it is "learned" from data by minimising a cost.
- System view: training set → learning algorithm → hypothesis h; h maps x to the estimated y. The learning algorithm also uses the estimated output to compute the error (student question S02 01:15:18).
- Cost: J = (1/2m)Σ(h − y)². The ½ is for derivative convenience and does not move the minimiser. J ≥ 0, and J = 0 iff a perfect fit.
- The best model minimises J **on the training data**, but low J does not guarantee a usable model (e.g., a non-linear trend fitted by a line).
- J(θ₁) is a parabola; J(θ₀, θ₁) is a convex bowl (contours are ellipses). **One global minimum, no other local minima** (Sample Q: "multiple local optima" → False).
- Normal equation θ = (XᵀX)⁻¹XᵀY:
  - analytical, exact, no α, no iterations;
  - but **computationally heavy** (inverse of a large matrix);
  - and must be **recomputed from scratch when new data arrive** (S02 01:43:03–01:46:18);
  - fails if XᵀX is singular (collinear features, or m < n+1; see L3-p63 erratum).
- GD:
  - needs α and many iterations; works well for large m;
  - can be continued when new data arrive (add the new data to the mini-batch and keep training from the current θ, S02 02:26:27);
  - the derivative is analytical, so each step just plugs in numbers with no matrix inverse (S02 01:48:57 answer).
  - Comparison table (L3-p67, taught in S03): Normal eq: no α, no iteration, needs (XᵀX)⁻¹, slow if training samples are very many. GD: needs α, many iterations, works well with large m.

### Gradient descent behaviour (S02, L3 p22–p49)

- Update θⱼ := θⱼ − α ∂J/∂θⱼ, **simultaneously** for all j (temp variables).
  - Trap: updating θ₀ first and then using the new θ₀ to compute ∂J/∂θ₁ is the "Incorrect" column of L3-p23.
- The gradient gives the direction; α gives the step size.
- With a **fixed α**, GD still converges, because |∂J/∂θ| → 0 near the minimum and steps shrink automatically (L3-p25 "Gradient descent can converge to a local minimum, even with the learning rate α fixed"). Trap: "α must be decreased over time for GD to converge" is False (decay schedules are optional variants).
- α too large: overshoot, oscillation, J increases, **divergence** (L3-p27 plots).
- α too small: J decreases every iteration but slowly.
- Diagnostic: "For sufficiently small α, J(θ) should decrease on every iteration." If J ever increases in batch GD on linear regression, α is too large (or there is a bug).
- Choosing α: empirical, usually < 1 (e.g., 0.01, 0.001). Either start big and decrease until stable, or start small and increase while stable; "there's no … formula" (S02 02:28:42).
- The same α is usually used for all θⱼ (S02 02:00:33).
- Making α learnable turns a hyperparameter into a parameter; that is a "different", more complicated model (S02 02:29:47).
- Local minima: absent in linear regression; present in more complex models (NN, Mei also said SVM). Initial values matter and repeated training can give different results.
  - Remedies mentioned: random restarts (compare final costs) and random perturbations ("random disturbance … chance to jump out") (S02 02:30:48).
  - Accuracy note: Mei listed "support vector machine" among models with local minima. The standard SVM objective is convex. Do not build a T/F on that remark.
- Convergence criteria (L3-p48):
  1. the cost does not change (relative change < tolerance, e.g., 10⁻³–10⁻⁴);
  2. the parameters do not change (sometimes more sensitive than the cost);
  3. a maximum number of iterations;
  4. or a combination.
  - Exact equality never happens. A tolerance that is too tight may never be met (oscillation at the 10⁻⁵ level), so cap the iterations.
- Variants (L3-p49):
  - **Batch** GD uses ALL m examples per step (the true gradient).
  - **Stochastic** GD uses ONE randomly picked example per step (noisy direction; outliers can push it the wrong way; "statistically … eventually" reaches a minimum).
  - **Mini-batch** uses SOME (e.g., 1 000 of 10⁶): cheaper than batch and usually more reliable than SGD.
  - Updates per epoch: batch 1; SGD m; mini-batch m/b.

### Loss functions and metrics (S02 02:31:34–02:37:00; L3-p52–53)

- Losses for regression:
  - Squared loss: "very commonly used … easy-to-solve optimization".
  - Absolute loss: grows more slowly, so it is better with outliers. Mei: "usually not commonly used because the derivative … is not easy to calculate" (not differentiable at 0).
  - Huber loss: squared for |e| ≤ δ, absolute beyond; good with outliers.
  - ε-insensitive (Vapnik) loss: zero for |e| ≤ ε, absolute beyond.
- Custom losses: you can reweight the loss to emphasise under-represented regions (e.g., give more weight to the few 3000 ft²+ houses).
- Metrics: MSE = (1/n)Σ(ŷ − y)²; MAE = (1/n)Σ|ŷ − y|; R² = 1 − RSS/TSS.
  - R² = 1 is a perfect fit; R² ≈ 0 is no better than predicting ȳ; R² can be negative on new data.
  - The transcript's R² sentence is garbled/reversed (Appendix A).
- **Cost ≠ metric**: train with MSE, evaluate with R² or MAE. A low cost does not imply a high R² and vice versa ("may or may not be high").

### Python facts (S01; T/F-able)

- Python was invented in the early 1990s by Guido van Rossum (Netherlands), **named after Monty Python** (slide L1-p43). Mei said "named because it's a snake"; trust the slide.
- It has been open source from the beginning. It is a scripting language that is also object-oriented and functional. Python 2.x vs 3.x: `print` needs brackets in 3.x.
- More than 200 000 packages: numpy (multi-dimensional matrices), scipy (scientific computing), pandas (data analysis), scikit-learn (ML), matplotlib (plots).
- Anaconda ships >1 500 pre-installed packages and Jupyter.
- `=` assigns and `==` compares; logical operators are the words and/or/not; variables need no type declaration; indentation defines blocks (4 spaces or 1 tab); colon before a block.
- Lists are mutable; tuples are immutable (no append/remove/item assignment, but they can be concatenated into a new tuple).
- `range(5)` → 0–4; `range(5,10)` → 5–9.
- `li[2:4]` gives elements 2 and 3; `li[-1]` gives the last element.
- NumPy `*` is element-wise; `.dot` is the matrix product; `.T` is the transpose.
- Matplotlib needs `plt.show()`.

---

## 7. Formulas to USE (instructors' form)

**Linear algebra**

$$\|x\|_2=\sqrt{\textstyle\sum_{i=1}^n x_i^2},\quad \|x\|_1=\textstyle\sum_{i=1}^n|x_i|,\quad \|x\|_\infty=\max_i|x_i|,\quad \hat u=\frac{u}{\|u\|}$$

$$(AB)^T=B^TA^T,\quad (AB)^{-1}=B^{-1}A^{-1},\quad (A^{-1})^T=(A^T)^{-1},\quad \operatorname{tr}A=\textstyle\sum_i A_{ii}$$

$$Ax=\lambda x\ (x\neq 0)\iff |\lambda I-A|=0,\qquad \operatorname{tr}A=\textstyle\sum_i\lambda_i,\quad |A|=\textstyle\prod_i\lambda_i$$

$$A=U\Lambda U^T\ (A\text{ symmetric}),\quad \hat x=U^Tx,\quad x^TAx=\textstyle\sum_i\lambda_i\hat x_i^2$$

- Orthogonal Q: QᵀQ = I, Q⁻¹ = Qᵀ, ‖Qx‖₂ = ‖x‖₂.
- Definiteness of symmetric A: PD ⇔ all λᵢ > 0; PSD ⇔ all λᵢ ≥ 0 (ND/NSD analogous).
- 2×2 determinant: ad − bc. 2×2 inverse: (1/(ad − bc))[[d, −b],[−c, a]]. This is what you need for a hand normal equation with one feature.

$$\nabla_x b^Tx=b,\quad \nabla_x^2 b^Tx=0,\quad \nabla_x x^TAx=2Ax,\quad \nabla_x^2x^TAx=2A\ \ (A=A^T)$$

**Univariate linear regression** (m examples)

$$h_\theta(x)=\theta_0+\theta_1x,\qquad J(\theta_0,\theta_1)=\frac{1}{2m}\sum_{i=1}^m\big(h_\theta(x^{(i)})-y^{(i)}\big)^2,\qquad \min_{\theta_0,\theta_1}J$$

- Least squares with θ₀ = 0:

$$\theta_1=\frac{\sum_i x^{(i)}y^{(i)}}{\sum_i x^{(i)}x^{(i)}}$$

- Normal equation (X has a first column of ones):

$$\nabla J(\theta)=\frac{1}{2m}(2X^TX\theta-2X^TY)=0\ \Rightarrow\ \theta=(X^TX)^{-1}X^TY$$

- Equivalent hand formulas for one feature (not on slides, same result):

$$\theta_1=\frac{\sum_i (x^{(i)}-\bar x)(y^{(i)}-\bar y)}{\sum_i (x^{(i)}-\bar x)^2},\qquad \theta_0=\bar y-\theta_1\bar x$$

**Gradient descent** (repeat until convergence; simultaneous update)

$$\theta_j:=\theta_j-\alpha\frac{\partial}{\partial\theta_j}J(\theta_0,\theta_1)$$

$$\theta_0:=\theta_0-\alpha\frac1m\sum_{i=1}^m\big(h_\theta(x^{(i)})-y^{(i)}\big),\qquad \theta_1:=\theta_1-\alpha\frac1m\sum_{i=1}^m\big(h_\theta(x^{(i)})-y^{(i)}\big)x^{(i)}$$

- Multivariate (L3-p66, taught in S03): θⱼ := θⱼ − α(1/m)Σ(h − y)xⱼ⁽ⁱ⁾ with x₀⁽ⁱ⁾ = 1, for every j = 0…n.

**Metrics** (L3-p53; note the 1/n and no ½)

$$MSE=\frac1n\sum_{i=1}^n(\hat y_i-y_i)^2,\quad MAE=\frac1n\sum_{i=1}^n|\hat y_i-y_i|,\quad R^2=1-\frac{RSS}{TSS}=1-\frac{\sum_i(y_i-\hat y_i)^2}{\sum_i(y_i-\bar y)^2}$$

**Losses** (L3-p52), with e = yₙ − f(xₙ):

- squared: e²;
- absolute: |e|;
- Huber: e² for |e| ≤ δ, absolute beyond (standard form ½e² for |e| ≤ δ and δ(|e| − δ/2) otherwise; the slide shows only the sketch);
- ε-insensitive: max(0, |e| − ε).

---

## 8. Student questions asked in class and answers

| # | Time | Question (paraphrase) | Answer (paraphrase + key quote) |
|---|---|---|---|
| 1 | S01 39:53 | (Answering Mei) Why ML? | "We don't know how the result happens, but we have the results." Mei: "Exactly." |
| 2 | S02 02:01 | Can we have the slides before class? | "That's a good point. I will upload." |
| 3 | S02 01:15:18 | Shouldn't the learning algorithm also take the estimated price and compare it with the actual price? | "It will … you can add this arrow … the learning algorithm will take the estimated price into consideration … calculate the error, learn, make the model better." |
| 4 | S02 01:48:48 | Both the normal equation and GD need derivatives, so how does GD save computation? | "Because this differentiation is … analytical … every time we just put numbers in … you don't need to calculate the inverse." |
| 5 | S02 ~01:56 (inside 01:49:00–01:57:09) | Is it possible to keep bouncing around instead of reaching the minimum? | "Yes, it's possible." That leads into the learning-rate slide (α too large). |
| 6 | S02 01:59:52 | Does α have to stay the same, or can it change over time? | "It can be changed … in this course we usually keep it constant, but … many variations … make it smaller … when you get closer, you may want to slow down … to better converge." |
| 7 | S02 02:00:26 | Must θ₀ and θ₁ use the same α, or can they use α and β? | "Usually, we use the same … we can assign different, but not many people do that." |
| 8 | S02 02:21:00 | If you cap the iterations and it doesn't converge, what then? | Look at the outputs; if θ keeps changing a lot, "you know something is wrong". The cap makes sure "the program will stop" so you can inspect it. |
| 9 | S02 02:25:56 | With mini-batches, how does new data get in? | "Use new data and add it to mini batch." |
| 10 | S02 02:26:15 | Wouldn't training only on new batches become a different model? | GD is flexible: mix new and existing data; you don't restart, "I keep continue training the model because the cost function have changed"; the normal equation would have to "redo everything". |
| 11 | S02 02:28:00 | How many training examples are optimal? | "There's no quantitative way." Later lecture: train/validation/test split, over/under-fitting curves to see "whether we need more data". |
| 12 | S02 02:28:35 | Is α arbitrary, or is there an optimal α? | "Some empirical method … smaller than one … 0.01 or 0.001 … choose a big number … if it's too large … decrease. Or … start with small … keep increasing … there's no [formula]." |
| 13 | S02 02:29:38 | Can the model learn α by itself? | "Yes … but that's actually making the model a different one … integrate the hyperparameter into the parameter … usually it's more complicated." ASR "And I will suggest do that" probably means "I won't suggest". |
| 14 | S02 02:30:41 | Is there a solution to the local-minimum problem? | "Not perfect solution … random restart … compare the cost function from different random initiations … random disturbance … so that it has chance to jump out." |

---

## 9. Exam-style question ideas (new, verified)

Tags: [format | operation]. All numbers checked in `verify_q.py` / `verify_lr.py`.

**1. [Hand calc | normal equation, 1 feature]** Fit h = θ₀ + θ₁x to (1,2), (2,3), (3,5), (4,6) using θ = (XᵀX)⁻¹Xᵀy.

- Answer: XᵀX = [[4,10],[10,30]]; Xᵀy = [16, 47]; det = 20; θ₀ = (30·16 − 10·47)/20 = **0.5**; θ₁ = (−10·16 + 4·47)/20 = **1.4**. (Extra: J = 0.025, R² = 0.98.)
- Concept: normal equation with a 2×2 inverse.

**2. [Hand calc | one GD step, simplified model]** h = θ₁x (θ₀ = 0), data (1,2), (2,4), θ₁ = 0, α = 0.1. Give ∂J/∂θ₁, the new θ₁, and J before and after.

- Answer: ∂J/∂θ₁ = (1/2)[(0−2)·1 + (0−4)·2] = **−5**; θ₁ = **0.5**; J: **5 → 2.8125**.
- Concept: GD update; J decreases with a suitable α.

**3. [Inverse problem | GD]** Starting from θ₀ = θ₁ = 0 with α = 0.02, one batch-GD step gives θ₀ = 0.06. What is the mean of the training targets y?

- Answer: at θ = 0, ∂J/∂θ₀ = (1/m)Σ(0 − y) = −ȳ. So 0.06 = 0.02·ȳ and **ȳ = 3**.
- Concept: meaning of the θ₀ gradient.

**4. [Spot the error | simultaneous update]** Data (1,1), (2,2), (3,3), θ = (0,0), α = 0.1. A student reports θ₀ = 0.2, θ₁ = 0.4267. What went wrong, and what is the correct θ₁?

- Answer: the student updated θ₀ first and used θ₀ = 0.2 to compute ∂J/∂θ₁ (sequential update). Correct (simultaneous): ∂J/∂θ₁ = −14/3, so **θ₁ = 0.4667**.
- Concept: L3-p23 "Correct vs Incorrect".

**5. [Single choice | diagnose curve]** Batch GD on linear regression: J vs iteration rises steadily from the first iteration. Most likely cause?

- (A) α too small (B) **α too large** (C) the cost has local minima (D) too few features.
- Explanation: for a sufficiently small α, J must decrease on every iteration. A rising or oscillating J means overshooting.

**6. [T/F + why | fixed α]** "With a constant learning rate, gradient descent cannot converge because its steps never become smaller."

- Answer: **False**. The step is α·∇J and ∇J → 0 as θ approaches the minimum, so steps shrink automatically (L3-p25).

**7. [Predict effect | α threshold]** h = θ₁x, data (1,2), (2,4), θ₁ = 0. For which α does GD converge: 0.1, 0.5, 0.79, 0.8, 0.9?

- Answer: the update is θ₁ ← θ₁ − 2.5α(θ₁ − 2), which converges iff 0 < α < 0.8. So **0.1, 0.5 and 0.79** converge.
- α = 0.8 oscillates forever between 0 and 4. α = 0.9 diverges.
- Concept: too large α → divergence; the borderline α gives a period-2 oscillation.

**8. [Select all | normal eq vs GD]** Which are true?

- (A) **The normal equation needs no learning rate.**
- (B) **GD is preferable when m is in the millions.**
- (C) The normal equation can get stuck in a local minimum.
- (D) **When new data arrive, the normal equation must be recomputed from scratch, while GD can continue from the current θ.**
- (E) GD always gives a more accurate θ than the normal equation.
- Answer: A, B, D.

**9. [Edge case | singular XᵀX]** You have m = 4 houses and 4 features plus a bias. Can θ = (XᵀX)⁻¹Xᵀy be computed?

- Answer: **No**. X is 4×5, so XᵀX is 5×5 with rank ≤ 4 and is singular. There are infinitely many θ with the same minimal J. You need more data, fewer/independent features, or a pseudo-inverse.
- Concept: rank, invertibility, G = AᵀA is PD only if A has full column rank.

**10. [T/F + why | sample-deck style]** "Running gradient descent from two different random initialisations on a linear-regression SSE cost can produce two different final costs (both after convergence)."

- Answer: **False**. The cost is convex (a single global minimum), so converged runs reach the same minimal J.

**11. [Hand calc | orthogonality]** Is H = [[1,1],[1,−1]] orthogonal? Is H/√2?

- Answer: HᵀH = 2I, so **H is not orthogonal** even though its columns are perpendicular. (H/√2)ᵀ(H/√2) = I, so **H/√2 is orthogonal**.

**12. [T/F + why | definiteness trap]** "A = [[2,3],[3,2]] is positive definite because all of its entries are positive."

- Answer: **False**. Eigenvalues are 5 and −1 (trace 4, det −5), so A is indefinite. A counterexample vector is x = [1, −1]ᵀ, which gives xᵀAx = −2.

**13. [Select all | eigenvalue properties]** A symmetric 3×3 matrix has eigenvalues 2, 3, 0. Which are true?

- (A) **det A = 0** (B) **trA = 5** (C) **rank A = 2** (D) A is invertible (E) **A is positive semidefinite**
- Answer: A, B, C, E.

**14. [Hand calc | rank/inverse]** M = [[1,2,3],[2,4,6],[1,1,1]]: rank? Does M⁻¹ exist?

- Answer: row 2 = 2·row 1, so **rank 2, det 0, no inverse**.

**15. [Hand calc | norms]** x = [−6, 2, 3]ᵀ.

- Answer: ‖x‖₂ = **7**, ‖x‖₁ = **11**, ‖x‖∞ = **6**. Ordering: L1 ≥ L2 ≥ L∞.

**16. [Inverse problem | quadratic form]** Write f(x) = 3x₁² + 4x₁x₂ + x₂² as xᵀAx with symmetric A. Is A PD?

- Answer: A = [[3,2],[2,1]]; det = −1 < 0, so A is **indefinite** (eigenvalues ≈ 4.236 and −0.236).

**17. [Hand calc | matrix calculus]** f(x) = xᵀAx + bᵀx with A = [[2,1],[1,3]], b = [1,−1]ᵀ. Compute ∇f at x = [1,2]ᵀ.

- Answer: ∇f = 2Ax + b = [8,14] + [1,−1] = **[9,13]ᵀ** (f = 17).

**18. [Choose method | civil scenario, select all]** Which tasks are supervised regression?

- (A) **Predicting 28-day concrete compressive strength from mix proportions with lab-measured strengths.**
- (B) Grouping 500 bridges by vibration signatures without condition labels.
- (C) Labelling pavement images as cracked / not cracked from annotated images.
- (D) Learning a traffic-signal timing policy from rewards (delay reduction).
- Answer: A only. B is unsupervised (clustering), C is supervised classification, D is reinforcement learning.

**19. [T/F + why | AI vs ML]** "A program that designs a steel beam by following the code's step-by-step checks is a machine-learning model."

- Answer: **False**. It is rule-based: it may count as AI, but it does not learn from data or improve with more data (S01 30:55–36:19).

**20. [Single choice | traditional vs ML]** An engineer has measured strain-gauge readings and the corresponding observed crack widths, but no formula linking them, and fits a model. This is:

- (A) traditional programming (data + model → output) (B) **ML (data + output → model)** (C) reinforcement learning (D) unsupervised learning.

**21. [Code output | Python]**

```python
li = [1, 2, 'john', 'up', 'down']
print(li[2:4], li[-1])
tu = (3, 2, 4)
s = 0
for i in range(5, 10):
    s += i
print(s)
```

- Also ask: what happens with `tu[0] = 1`?
- Answer: `['john', 'up'] down`, then `35`. `tu[0] = 1` raises an error because tuples are immutable.

**22. [Code / shape | NumPy]** a = np.array([[1,2,3],[4,5,6]]); b = np.ones((2,3)). Which line raises an error?

- (A) a*b (B) a.dot(b.T) (C) **a.dot(b)** (D) a+b
- Answer: C. A 2×3 matrix times a 2×3 matrix has mismatched inner dimensions. a.dot(b.T) = [[6,6],[15,15]].

**23. [Compute | GD variants]** m = 10 000, mini-batch size 100. How many parameter updates per pass over the data for batch, SGD and mini-batch?

- Answer: **1, 10 000, 100**.

**24. [T/F + why | cost scaling]** "Replacing 1/(2m) by 1/m in the linear-regression cost changes the optimal θ."

- Answer: **False**. Scaling J by a positive constant does not move the minimiser. With the same α, the GD steps double, which could cause divergence.

**25. [Hand calc | metrics]** y = [2, 4, 6], ŷ = [3, 4, 5]. Compute MSE, MAE, R².

- Answer: RSS = 2, TSS = 8, **R² = 0.75**; MSE = **0.667**; MAE = **0.667**.

**26. [Choose & justify | loss]** Settlement data with a few sensor glitches producing huge errors: squared loss or Huber loss?

- Answer: **Huber** (or absolute). It grows linearly for large errors, so the outliers dominate less. Squared loss magnifies them.

**27. [Order the steps | GD loop]** Put in order:

- (a) compute h_θ(x⁽ⁱ⁾) for all i;
- (b) check the convergence criterion;
- (c) compute temp0, temp1 with the current θ;
- (d) compute the residuals and partial derivatives;
- (e) assign θ₀ := temp0, θ₁ := temp1.
- Answer: **a → d → c → e → b** (repeat).

**28. [Select all | convergence criteria]** Valid stopping rules for GD:

- (A) **relative change of J below 10⁻⁴**
- (B) **change of θ below a tolerance**
- (C) **a maximum number of iterations**
- (D) J exactly equal to its previous value
- Answer: A, B, C. D may never happen in floating point or oscillation.

**29. [Hand calc | least squares θ₀ = 0]** Data (1,2), (2,3), (3,5), model h = θ₁x.

- Answer: θ₁ = Σxy/Σx² = 23/14 ≈ **1.643**.

**30. [Figure question | contour ↔ line]** On a J(θ₀,θ₁) contour, point P has θ₁ = 0 and θ₀ ≈ 360. Which h_θ(x) is it?

- Answer: a **horizontal line at y ≈ 360** (as on L3-p19/p40). Its cost is higher than at the ellipse centre because it ignores the increasing trend.

**31. [T/F + why | SVM-style trap, cross-lecture]** "Gradient descent on a cost with several local minima always reaches the same solution regardless of the initial θ."

- Answer: **False**. Initial values matter (L3-p30). Remedy: multiple random restarts and keep the lowest J.

**32. [Edge case | scaling + polynomial, S03 material]** h = θ₀ + θ₁x + θ₂x² with x up to 3000 ft². Why does GD struggle, and what fixes it?

- Answer: x² ≈ 9·10⁶ dwarfs x and the bias, giving very elongated contours, so GD needs a tiny α and converges slowly or diverges.
- Fix: min-max normalization or standardization of each feature. The model is still linear in θ, so the normal equation also applies.

**33. [Hand calc | scaling, S03 material]** Size range 1000–3000 ft², μ = 2000, σ = 500. Scale x = 2500.

- Answer: min-max (2500 − 1000)/2000 = **0.75**; standardised (2500 − 2000)/500 = **1.0**.

---

## 10. Cross-reference: Lecture 3 pp. 54–72 (taught in S03, not S02)

These pages are included because the brief lists them. The S03 report should own the details.

- Multivariate model: h_θ(x) = θ₀ + θ₁x₁ + … + θₙxₙ = θᵀx with x₀ = 1 and x ∈ ℝⁿ⁺¹.
- The cost stays (1/2m)Σ(h − y)². Normal equation θ = (XᵀX)⁻¹Xᵀy. GD for every j = 0…n, updated simultaneously.
- Comparison table (L3-p67): see §6.
- Feature scaling (L3-p68): "Make sure features are on a similar scale … get every feature into approximately the same range". Example: x₁ = size/3000, x₂ = rooms/5. The slide shows elongated vs round contours.
- Normalization (L3-p69):
  - Min-max x' = (x − x_min)/(x_max − x_min): range [0,1]; "outliers may be affected"; "does not follow Gaussian distribution".
  - Standardization x' = (x − μ)/σ: unbounded; "outliers may not be affected"; "helpful if data follows a Gaussian distribution".
  - The slide does not specify 1/m vs 1/(m−1) for σ. NumPy's default `std` uses 1/m.
- Non-linear data (L3-p70): construct features x₁ = x, x₂ = x² (or x₂ = √x) and use multivariate linear regression. Choice of features (L3-p71): build features from the data (e.g., lot frontage × depth → area).

---

## Appendix A. Slide errata and transcript errors (the app must not copy these)

**Lecture 1**

- p61: "facorial" → factorial. p63: "strings than contain" → that contain.
- p65 (tuple): "Edit a tuple: append, remove" is correctly **struck through**. "Concatenate two tuple: li = li1 + li2" reuses list names (should be tu = tu1 + tu2).
- p71: dtype `int32` is platform-dependent (int64 on Linux/newer NumPy).
- p14 (third-party timeline): "1970: Backpropagation and CNN created" is historically loose (CNN ≈ 1980/1989; backprop popularised 1986). Do not quote as fact.
- Transcript S01 14:36: "77 %" assignments, "7 %" project are ASR errors. Use 37 % / 20 % (slide p3).
- Transcript S01: "IBM Watson … defense of U.S. actually for some chess game" is a misspeak. Slide p11: Watson won Jeopardy! (2011); Deep Blue beat Kasparov at chess (1997).
- Transcript S01: "2015 … AlphaGo"; slide p11: 2016, 4–1 vs Lee Sedol.
- Transcript S01: "Dr. Richard Sutton … professor at University of Maryland" is ASR; context says "our university" (University of Alberta).
- Transcript S01: "the programming language Python is named because it's a snake". Slide p43: named after **Monty Python**.
- Transcript S01: "zero plus one … until nine … minus 49" → **45**.

**Lecture 2**

- p5 (spoken): "844 … should be negative five" means A₄₄ = −5 (ASR).
- p7: "For all A ∈ ℝ^{m×n}, AI = IA = A" is only literally true for square A. For non-square A, A·Iₙ = I_m·A = A (different-size identities).
- p8–p9 use a different A from p4–p5 (entries (1,2) = 4 and (2,2) = 5). Transcript reads the trace as "1 + 5 + 3 + (−5) + (−5)" (ASR repeat); correct 1 + 5 + 3 − 5 = 4.
- p9: "tr(tA) = t × trAᵀ" is true but non-standard; write t·trA.
- p16: "Columns are normalized (l₂ norm is **0**)" → **1**.
- p18: "If we multiple a row" → multiply.
- p19: A is defined with a₁₃ = a₃₁ = **0**, but the multiplication and expansion use **5** (giving +10x₁x₃).
  - With the defined A, xᵀAx = x₁² + 4x₂² + 2x₃² + 2x₁x₂ + 6x₂x₃.
  - "We usually deal with quadratic forms for symmetric matrices. Therefore, xᵀAx = (xᵀAx)ᵀ" is a non-sequitur: a scalar equals its transpose for any A.
- p24: "rank of A = number of non-zero eigenvalues" holds for diagonalizable matrices (e.g., symmetric), not all matrices.
- p30: the last row of ∇_A f should use A_{m1}…A_{mn} (the slide writes A_{n·}).
- p32: the last Hessian row writes f(A) instead of f(x).
- p33: the third partial is labelled ∂x₂ (should be ∂x₃); x and b are written as row vectors.
- p35: "∇x₂²xᵀAx = 2A" is garbled → ∇ₓ²xᵀAx = 2A.
- Transcript S02 22:42–30:18: "If one vector can be represented by the linear combination of another two vectors, we call it linear independent" is a misspeak → **dependent** (slide correct).
- Transcript: "row rank equal to column rank … as long as it's square matrix". This holds for **any** matrix (slide p13 correct).
- Transcript: "if it's a full rank, it can be inverse". Only square full-rank matrices are invertible.
- Transcript S02 30:18–36:55: positive definiteness "really related to coefficients … all the coefficients they are larger than zero" is **misleading**. The slide-19 matrix itself is a counterexample (eigenvalues −0.42, 1.13, 6.29). Use the eigenvalue test.

**Lecture 3 (pp. 1–53)**

- p31–p33, p44–p47 titles: "Gradient **Decent**" → Descent.
- p13/p14/p35–p43: overlapping text "(for fixed θ₁ …)", "parameteθ₁" (rendering).
- **p45 (α = 0.01, iteration 2) numbers wrong**: J ≈ 4.31 → **4.2769**; ∂J/∂θ₀ ≈ −2.53 → **−2.64**; ∂J/∂θ₁ ≈ −9.18 → **−9.70**; θ₀ = 0.0553 → **0.0564**; θ₁ = 0.2018 → **0.2070**.
- **p47**:
  - header "Start with θ₀ = 1" is inconsistent: iteration 2 continues from p46's start (0, 0);
  - ∂J/∂θ₁ = 297.5/5 = 59.5 → **270/5 = 54**;
  - θ₁ = 5.5 − 29.75 = −24.25 → **5.5 − 27 = −21.5**;
  - θ₀ = −6 and J = 132.75 are correct. Mei read "−6, −24" aloud from the slide.
- p53: uses n for the number of samples (clash with n = number of features); MSE/MAE with 1/n vs cost with 1/(2m).
- p16 writes Y (capital); p63 writes y.
- Transcript S02 02:31:34–02:37:00 R² passage is garbled ("R square is equal to zero. Then it's good model … close to one … totally random"). Correct: R² = 1 is a perfect fit; ≈ 0 is no better than the mean.
- Transcript S02: "absolute loss … not commonly used because the derivative … not easy to calculate". This is acceptable (non-differentiable at 0), but the slide's point is that absolute loss is **more robust to outliers**. Keep both.
- Transcript S02 02:00:33–02:09:09 lists "support vector machine" among models whose cost has local minima. The standard SVM objective is convex. Do not use this as a fact.

**Lecture 3 (pp. 54–72, taught in S03)**

- p62: "(x⁽ⁿ⁾, y⁽ⁿ⁾)" → (x⁽ᵐ⁾, y⁽ᵐ⁾).
- **p63: X is 4×5 (4 examples, 4 features + bias), so XᵀX (5×5) has rank 4 and is singular.** θ = (XᵀX)⁻¹Xᵀy is not defined; a numerical inv() returns garbage (cond ≈ 10¹⁹). Never use this table for a hand normal-equation question.
- p69: standardization written with uᵢ (μᵢ) and a plain σ.
- p70: "y = θ₀ + θ₁x + θ₁x²" and "θ₀ + θ₁x + θ₁√x" repeat θ₁ → the second coefficient is θ₂.

---

## Appendix B. Errors found in the `estudio/` notes

**S01 `estudio/`**

- resumen.md: "After the break, the class *was to* continue with the fundamentals of Python … covered in the slides". Python **was** taught live after the break (S01 01:27:49–02:13), including a Jupyter demo.
- problemas.md P4 step 3 contains a garbled remark ("per the loop range in Python which runs 0 to n−1 relative to range…"). The numeric result (total = 33.0, last = 6.0, prints "Exceeds limit" then 33.0) is correct (verified).
- The rest (marking scheme 37/20/5/5/3/30, definitions, quiz answers) is consistent with the slides. The "AI winter 1970s–80s" dating is acceptable per slide p14.

**S02 `estudio/`**

- resumen.md "Class overview" and "Pending tasks" are **wrong**:
  - Claim: "The class ended halfway through the explanation of the learning rate … question remains open as the transcript is cut off". Claim: "Continue in the next class with the explanation of the learning rate … (it was interrupted)".
  - Reality: the transcript continues to 2:37. Mei answered the per-parameter α question ("Usually, we use the same") and then covered local minima, the GD derivation, the worked GD example, convergence criteria, batch/SGD/mini-batch, a long Q&A, loss functions and metrics.
- resumen.md: "Variants of gradient descent and model evaluation (slides only) … These topics were not developed verbally" is **wrong** (S02 02:21:08–02:37:00).
- resumen.md and glosario.md, quadratic forms: "if all squared terms have positive coefficients, the form is positive definite" / "The sign of the coefficients determines whether the associated matrix is positive or negative definite". This is **false** in general (cross terms matter; counterexamples in §6). Definiteness is determined by the eigenvalues.
- resumen.md: "Notes that tr(AB) = tr(BA) but the order does matter in products of three matrices". This is incomplete: cyclic permutations are equal (trABC = trBCA = trCAB); only non-cyclic reorderings may differ.
- resumen.md (least squares): the warning is paraphrased as "if the training data does not represent the phenomenon well". Mei's actual point was model misspecification: a line fitted to a non-linear trend is unusable no matter how low J is. Both are valid, but attribute the correct one.
- resumen.md key concepts: "in linear regression J is always convex (single minimum)". It is convex, but the minimum is unique only if XᵀX is invertible.
- The quiz/problem numerical answers in S02 problemas.md (norms 19/13/12; rank 2; eigenvalues 4 and 2; θ₁ = 1; GD step θ = (0.2, 0.4667) with J = 2.333; normal-equation θ = (0, 2)) were checked and are correct.
