# CIV E 779 — Source analysis: Sessions S03 (2026-09-18) and S04 (2026-09-25)

Sources read completely:

- S03 transcript `20260918 Linear and Logistic Regression Lecture` (Otter, 2:06:41).
- S04 transcript `20260925 Machine Learning Models and Optimization` (Otter, ~2:12:16).
- Lecture 3 deck pp. 54–72 (viewed as images; pp. 50–53 skimmed). Lecture 4 deck pp. 1–45, all viewed as images. Lecture 5 deck pp. 1–17, viewed as images (pp. 16–17 only to check where S04 stopped).
- `estudio/` notes of both sessions.
- Final Exam Sample Questions deck (pp. 2–7, which map to these sessions).
- Assignment 2 text: its logistic-regression part and quiz belong to this material.

Speaker identification:

- S03 "Hablante 2" = Dr. Qipei (Gavin) Mei. At ~37:30 he hands over: "our co-instructor Yu Zhengwa [Yuezhen Gao] is going to talk about that".
- S03 "Hablante 6" = Yuezhen Gao. The ASR start of her part ("Hey everyone, I'm Ken…") is garbled.
- S04 "Hablante 1" = Yuezhen Gao for the whole lecture. Mei does not lecture in S04.
- Other "Hablante" labels are students. Speaker labels are sometimes wrong. Example: at S03 1:23:52 the "Richard" introduction is labelled Hablante 6, but it is the student presenter.

Timestamps:

- Given as in the transcript (mm:ss or h:mm:ss).
- The S04 transcript has one long block from 00:00 to 28:28. Events inside it are marked "S04 00:00-block" with an approximate minute.

---

## 0. Final-exam information found in these sessions

| # | Session / time | Verbatim (ASR as transcribed) | Interpretation |
|---|---|---|---|
| 0.1 | S04 00:00-block (~3–6 min, while showing L4 pp. 20–22) | "So I just put it here, so I don't need to write down all the variations, and you can always do some calculation by yourself, but we don't need to keep in mind in all this process, and **we won't include it in the final film**. You just need to now the idea. We need to do this calculation, do this partial j, partial theta, to find the theta that can minimize our cost function." | "final film" is almost certainly the ASR for **"final exam"**. The step-by-step derivation of the logistic gradient (sigmoid derivative, chain rule, L4 pp. 20–22) is **not examinable**. The **idea and the result** are: ∂J/∂θ_j = (1/m)Σ(h−y)x_j, identical in form to linear regression, and σ' = σ(1−σ). The result is still fair game, e.g. one GD step by hand. |
| 0.2 | S04 00:00-block (~6 min) | "These are the only difference between the linear regression and logistic regressions optimization process when we use gradient descent. All the other things are the same." | Classic T/F target: the update rule looks identical; only h_θ differs. |
| 0.3 | S03 32:36 (Mei) | "we'll have some assignments about the linear regression. Maybe some basic concepts and coding… it's very important you get familiar with how you use different ways to code it." | This refers to assignments (A2: normal equation, GD, sklearn; logistic regression with sklearn and GD; a 10-question quiz). It is not about the exam. The A2 quiz style (single choice plus "select all that apply") is the exam style announced in S09. |
| 0.4 | S03 2:06:41 (Gao) | "we will post the solution for the assignment. So if you are not sure about whether your format is correct, you can just check it later." | Logistics only. |
| 0.5 | Sample Questions deck pp. 4–7 | p. 4 reproduces L4 p. 10 (decision-boundary quiz). p. 5 reproduces L4 p. 18 (cost values ∞, 0, 0.223). p. 6 reproduces L4 p. 39 (λ = 10¹⁰), "Answer: C". p. 7 reproduces L4 p. 30 (softmax example). | **All three in-lecture quiz slides of S03/S04 and the softmax worked example are in the official sample deck.** Expect variants of them. Deck p. 2 ("multiple local optimum solutions… linear regression… gradient descent: True/False → False. Why?") matches Mei's S03 19:26 answer (§8). |

No explicit "this will be in the exam" statement was found in S03 or S04 apart from 0.1, which is a negative signal (not examinable).

---

## 1. Actual topics per session (order of teaching)

The folder names say "Logistic Regression" (S03) and "Practical Tips" (S04). In reality:

- S03 = end of multivariate linear regression + first half of logistic regression.
- S04 = second half of logistic regression + multi-class + regularization + the start of "Practical implementation" (L5).

### S03 — 2026-09-18 (duration 2:06:41)

| Time | Lecturer | Content | Slides |
|---|---|---|---|
| 00:52 | Mei | Reminder that the first assignment is due this weekend. Recap of S02: univariate LR, least squares / normal equation, gradient descent. | — |
| ~01–11:00 | Mei | **Multivariate linear regression.** Examples of multiple features: size, bedrooms, floors, age. h_θ(x) = θ₀ + θ₁x₁ + … + θₙxₙ = θᵀx. Vector form, so formulas need not be written out for 100 features. Same cost J(θ). Least squares: all ∂J/∂θ_j = 0. Design matrix X: one row per training example, first column all 1s (x₀ = 1). "Does it sound familiar to you?": the normal equation is the same as in the univariate case. | L3 pp. 54–63 |
| 11:04–19:09 | Mei | Multivariate GD: simultaneous update of all θ_j. Normal equation vs GD comparison: normal eq. is accurate, needs no α and no iterations, but needs the inverse of a huge matrix, and a new data point forces full recomputation. GD is numerical, needs α and a convergence criterion, may oscillate near the minimum, and works with large m. | L3 pp. 64–67 |
| 19:09–20:51 | Mei + students | Student Q on combining analytic and GD solutions because of local minima (§8). Q on random subsets / patches (§8). | — |
| ~20:51–28:00 | Mei | **Feature scaling.** Very different scales give elongated cost contours; GD zig-zags down a "valley" and converges slowly. Question to the class (23:24). Min-max normalization vs standardization; effect of outliers. | L3 pp. 68–69 |
| ~28:00–31:33 | Mei | Non-linear data with linear regression: create new features (x² or √x as x₂). "More generally called kernel method." **Choice of features** is important and will be covered later. | L3 pp. 70–71 |
| 31:33–32:36 | Mei | Student Q: features with different importance (§8). | — |
| 32:36–38:34 | Mei | Summary (L3 p. 72). **Python demo** of three methods on y = 3x: sklearn LinearRegression, own GD and normal equation. GD convergence criteria are absolute error > tolerance and a cap of 100,000 iterations. Prediction at x = 10 is 30 with each method. "All three methods actually give you the same result." | L3 p. 72 + notebook |
| 38:34–~44 | Gao | **Logistic regression.** Classification vs regression. Crack-length damage example. A linear-regression line + threshold fails because one extra far point tilts the line and moves the threshold. A vertical line separates the classes perfectly. | L4 pp. 1–4 |
| ~44–49:03 | Gao | Logistic/sigmoid g(z) = 1/(1+e^(−z)), range (0, 1). h_θ(x) = g(θᵀx) = estimated P(y = 1 \| x). Example: output 0.2 means P(damaged) = 0.2 and P(not damaged) = 0.8. | L4 p. 5 |
| 49:03–49:31 | student + Mei | Q: difference between the logistic function and softmax (§8). | — |
| 50:02–56:40 | Gao | **Worked example** P(damage) = 0.047 (L4 p. 6). **Decision boundary** = surface/curve separating the feature space into two classes. The threshold is a design choice ("0.5… 0.3 or bigger like 0.6. It depends on you"). Convention: y = 1 positive, y = 0 negative. Derivation g(z) = 0.5 ⇒ z = 0 ⇒ θᵀx = 0. Example: x₁ = 10. | L4 pp. 6–8 |
| 56:40–58:03 | students + Gao | Q on choosing the threshold. Q "we don't need the threshold to find the boundary?" (§8). | — |
| 58:03–~1:00 | Gao | Two-feature boundary: x₁ + 5x₂ = 20. In practice θ is unknown and must be learned from data. | L4 p. 9 |
| ~1:00–1:05 | Gao | **QUIZ, decision boundary** (θ = [6, −1, 0]). 3 minutes given. Students answered "A" and "BA". Gao: "it's good no one comes with C and D". Answer A. | L4 p. 10 |
| ~1:05–1:11 | Gao | **Non-linear decision boundaries.** Circle data; new feature x₃ = x₁² + x₂² makes the data linearly separable. "This transformation method actually we call the kernel". Revisited in SVM. | L4 p. 11 |
| ~1:11–1:16:44 | Gao | **Statistical view**: π = P(y = 1) (not 3.14), odds, log-odds. "This is the natural log. We always use the natural [log]". Log-odds has range (−∞, ∞) like the linear function; solving for π gives the sigmoid. | L4 p. 12 |
| 1:16:44 | — | Break. | — |
| 1:17:34–1:23:41 | Student 1 | **Presentation: Large Language Models.** Tokens → token IDs → embeddings + positional information; transformer block; query/key/value attention; softmax → probabilities; multi-head attention; feed-forward; logits → softmax → next token, one token at a time. No instructor comment. | — |
| 1:23:52–1:35:05 | Student "Richard" | **Presentation: tree-based models (decision tree, random forest)** for concrete compressive strength, 1,000+ samples (details below). Gao: "Nice. Very nice." | — |
| 1:36:51–1:42:09 | Student 3 | **Presentation: semi-supervised learning** (details below). No instructor comment. | — |
| 1:43:07–1:47:47 | Student "Yiel" (ASR) | **Presentation: explainable AI** (details below). | — |
| 1:47:53 | Gao | "next week we will also have five presenters", reminder e-mail to follow. | — |
| 1:47:53–2:02:17 | Gao | How to choose θ: gradient descent. **Cost function**: should we reuse MSE? Question to class (§4). No: with the sigmoid inside, squared error is non-convex with multiple local minima, and GD "stuck in those local minimum". Piecewise −log cost with plot intuition. Merged single-equation form "so we can use it to do derivative". | L4 pp. 13–17 |
| 2:02:23–2:06:41 | Gao | **QUIZ, cost values** (3 minutes). A student answered "positive infinity… zero… 0.22", which is correct. End: GD for logistic regression next time; assignment solution will be posted. | L4 p. 18 |

**S03 student presentations (examinability unclear; no instructor said they are examinable; record for completeness):**

1. **LLMs** (1:17:34).
2. **Decision trees / random forest** (1:23:52).
   - Tree structure: root node ("parent", first split), internal nodes, leaves (predictions).
   - Best split = feature giving the most information: Gini impurity or entropy/information gain for classification, squared-error reduction for regression.
   - Random forest = ensemble of many trees. Each tree uses a bootstrap dataset (sampling with replacement) and random feature subsets at each split.
   - Prediction: average of the trees for regression, majority vote for classification.
   - sklearn settings: `random_state` fixed for reproducibility, `n_estimators = 100`, `max_depth = 10` "to prevent it from memorizing the training data".
   - "A tree model doesn't need scaling". He scaled with StandardScaler only to compare with linear regression.
   - Metrics: MAE, RMSE, R².
   - Results: the linear regression baseline had "R² of 0.36… only able to capture 58%". These numbers are inconsistent as transcribed. Random forest R² ≈ 0.91, RMSE 5.29.
3. **Semi-supervised learning** (1:36:51).
   - Few labelled + many unlabelled examples.
   - Assumption: similar points share labels.
   - Methods: self-training (keep high-confidence pseudo-labels and retrain; one wrong label can propagate), consistency regularization (augmented or noisy versions must get the same class, which gives a smoother boundary), graph-based label propagation.
   - Use when labelling is expensive, e.g. medical imaging.
4. **Explainable AI** (1:43:07).
   - Motivating example: a model with 95% accuracy and 93% on generalization data reached only 70% in deployment.
   - SHAP (Shapley additive explanations): used on 333 spinal-cord-injury features, reduced to 30 features with the same result.
   - CAM / Grad-CAM for CNNs: a children's-drawing autism classifier was found to rely on the background, which was fixed with a sketch-specific architecture.

### S04 — 2026-09-25 (duration ~2:12)

| Time | Lecturer | Content | Slides |
|---|---|---|---|
| 00:00 (~0–2 min) | Gao | Recap. Slip: "linear regression model is used for binary classification" (she means logistic). | — |
| 00:00-block (~2–7 min) | Gao | **Gradient descent for logistic regression**: simultaneous update. σ'(x) = σ(1−σ). The derivation was shown but "we won't include it in the final" (§0.1). Result identical to linear regression except h_θ. | L4 pp. 19–23 |
| 00:00-block (~7–9 min) | Gao | **Other optimizers**: conjugate gradient, BFGS, L-BFGS. "No need to manually pick" α ("the algorithm can update alpha as well"). Often faster than GD, but more complex. The goal is always min J(θ). | L4 p. 24 |
| 00:00-block (~9–17 min) | Gao | **Multi-class**: civil examples (damage none/mild/severe, repair urgency, structure type). **One-vs-all**: K classifiers, pick max h_θ^(i). Drawbacks: 100 classes need 100 classifiers ("not a very efficient solution", "time-consuming"). "So here, I want to stress this": outputs such as 0.6, 0.2, 0.9 sum to 1.7, are not exclusive, and "we cannot really explain using those values". | L4 pp. 25–28 |
| 00:00-block (~17–20 min) | Gao | **Softmax**: one classifier with K parameter vectors, exclusive probabilities summing to 1. **Worked example** θ₁ = [1,2,3], θ₂ = [−1,1,2], θ₃ = [3,0,1], x = [1, 0.3, 0.4] gives class 3 (0.63). Notes slide (L4 p. 31). "That concludes the linear and the logistic regression and softmax part." | L4 pp. 29–31 |
| 00:00-block (~20–28 min) | Gao | **Overfitting / underfitting**. Housing: degree 1 underfit, degree 2 "just right", degree 4 overfit (larger house predicted cheaper). Logistic example: three boundaries; the overfit one misclassifies a new circle. | L4 pp. 32–34 |
| 28:28–34:35 | students + Gao | Q: how to know whether a model is right (§8). "Don't worry about this. I have all the handwritten notes uploaded after the class." Q on outliers (§8). Q on θ₆ absorbing the effect of θ₅ / SHAP (unanswered, §8). | — |
| 34:35–44:28 | Gao | Overfitting definition (L4 p. 35). **Addressing overfitting**: (1) more data, (2) fewer features / manual selection, (3) regularization, (4) early stop, (5) decrease model size. She said "increase the model size" (ASR or slip; the slide says Decrease). **Regularization intuition**: +1000θ₃² + 1000θ₄² forces θ₃, θ₄ ≈ 0. | L4 pp. 35–37 |
| 44:40–~50 | Gao | Small parameter values give a "simpler" hypothesis (Occam: "sometimes very simple model can just solve our problem"). Regularized J for linear and logistic. "How we can choose this lambda… later." **QUIZ λ = 10¹⁰**, 3 minutes. | L4 pp. 38–39 |
| 50:31–1:04:31 | Gao | Quiz explanation (§4). Along the way: **GD for regularized linear regression**, θ₀ not penalized, θ_j(1 − αλ/m) shrink factor < 1. **Regularized normal equation** (diag with 0 in the θ₀ position; λ = 0 gives back the normal equation). **Regularized logistic regression** and its GD. "It will not affect the converge… so the option D is not correct." Break (20 min). | L4 pp. 40–45 |
| 1:14:33–1:21:32 | Student "Erwin Saeed" (ASR) | **Presentation: zero-shot and few-shot learning** (details below). | — |
| 1:21:37–1:29:30 | Student | **Presentation: transformers** (details below). | — |
| 1:29:30–1:33:59 | Student | **Presentation: ethics in ML** (details below). | — |
| 1:33:59–1:39:40 | Student | **Presentation: security threats to ML** (details below). | — |
| 1:39:40 | Gao | **Correction to the λ-quiz option on GD convergence**: convergence "highly depends on the learning rate". Too big an α may jump past the minimum. Too small an α takes a long time. Recap: logistic regression is for binary problems only; multi-class uses several logistic classifiers or one softmax classifier. | — |
| ~1:43–2:00 | Gao | **Lecture 5, practical implementation**: 5-step ML process (collect data → clean data / feature engineering → build model / select algorithm → evaluate → deploy). Steps 3↔4 iterate; even after deployment, user feedback leads back to step 3. "Build your first system quickly and then iterate". **Scale drives ML progress** plot: traditional algorithms plateau; larger NNs keep improving with more data; with little data a complex model wastes effort. **How to improve a learning algorithm** (beam-deflection example). | L5 pp. 1–5 |
| ~2:00–2:12:16 | Gao | Select/evaluate the model. Which model is better? Too many features overfit. **Train/test split**: hold out a smaller test part. Training with all data leaves no unseen data. Tune on the training set and evaluate on the test set. J_test for linear and logistic regression. "Overfitting problem": the training error is likely lower than the generalization error. Anecdote: a model "works really good on my data, but when I use my friend's data to test, it it's not working at all". Underfitting = a too-simple model. "**The rest of it I will give to the next lecture.**" | L5 pp. 6–13 |

**Important:**

- S04 stopped at L5 p. 13. The sesion.json range says pp. 1–15, but **model selection with a cross-validation set (L5 pp. 14–15) and train/dev/test definitions (p. 16) were NOT taught in S04.** They belong to S05.
- Bias/variance was not mentioned in S04.

**S04 student presentations (no instructor comment; examinability unclear):**

1. **Zero-shot / few-shot learning**.
   - Zero-shot = perform a new task from prior knowledge with no examples. Few-shot = with a few labelled examples.
   - Zero-shot uses shorter prompts, fewer tokens and is faster, but can be less precise. Use few-shot when zero-shot fails.
   - Example: a YOLO model pre-trained on ~1,200 images misread a "no entry" sign as a stop sign, while zero-shot detection with an LLM/VLM got it right.
2. **Transformers**.
   - RNN problems: short memory, slow sequential training ("one-lane highway").
   - 2017 Google paper "Attention is all you need": read all tokens at once; every token attends to every other.
   - Tokens → numbers + positional encoding ("dog bites man" vs "man bites dog").
   - Query/key/value, scores → percentages → blended values.
   - Pre-training (next-word prediction, no labels) + fine-tuning (small labelled set).
   - Civil uses: traffic forecasting, crack detection.
3. **Ethics in ML**.
   - Bias sources: data, model design/hyper-parameters, the development team.
   - Challenges: data availability/privacy, transparency/accuracy, laws/accountability.
   - Examples: the Amazon hiring algorithm; diabetic-retinopathy diagnosis less accurate for some groups; generative-AI stereotypes.
4. **ML security**: data poisoning (incl. backdoor triggers), model extraction (querying a model to copy it), adversarial examples (tiny perturbations change the prediction).

---

## 2. Nomenclature (instructors' notation in these sessions)

| Symbol | Meaning (as used) | Source |
|---|---|---|
| m | number of training examples | L3 pp. 55–56, L4 p. 13 |
| n | number of features | L3 p. 62 |
| x₁ … xₙ | input variables / features. Housing: x₁ size (ft²), x₂ bedrooms, x₃ floors, x₄ age | L3 p. 56 |
| x₀ = 1 | bias/intercept feature ("What is x zero?… It's just one", S03 ~09:00). Always included in x. | L3 p. 62, L4 p. 13 |
| x^(i), y^(i) | i-th training example (superscript in parentheses = example index, not a power) | L3 p. 62 |
| x^(i) ∈ ℝ^(n+1) | feature vector including x₀ | L3 p. 62 |
| X | design matrix, m × (n+1): row i = (x^(i))ᵀ, first column all 1s | L3 p. 63, L4 p. 43 |
| y (vector) | m × 1 targets. L4 p. 43 also writes Y. | L3 p. 63 |
| θ = [θ₀ … θₙ]ᵀ | parameters. θ₀ = intercept / constant term | L3 p. 58 |
| h_θ(x) | hypothesis. Linear: θᵀx. Logistic: g(θᵀx) = 1/(1+e^(−θᵀx)) | L3 p. 58, L4 pp. 5, 13 |
| J(θ) | cost. Linear: (1/2m)Σ(h−y)². Logistic: (1/m)ΣCost(h, y) | L3 p. 58, L4 p. 17 |
| α | learning rate | L3 p. 64 |
| := | assignment (update) | L3 p. 64 |
| g(z), z | logistic/sigmoid function and its argument z = θᵀx | L4 p. 5 |
| σ(x) | sigmoid. Used in the derivative slide L4 p. 20. **Clash**: σ also = standard deviation in L3 p. 69. | — |
| u_i (μ) | mean of feature i in standardization (slide writes u_i) | L3 p. 69 |
| x_{i,min}, x_{i,max} | min/max of feature i (min-max normalization) | L3 p. 69 |
| y ∈ {0, 1} | labels; y = 1 "positive" (e.g. damaged), y = 0 "negative" (Gao S03 ~53 min) | L4 p. 13 |
| π, π_i | P(Y_i = 1). **Not 3.14** (Gao S03 ~1:12) | L4 p. 12 |
| π/(1−π), ln(π/(1−π)) | odds, log-odds (logit). ln = natural log | L4 p. 12 |
| Cost(h_θ(x), y) | per-example logistic cost (also written lowercase "cost") | L4 pp. 15–18 |
| log | **natural logarithm** ("We always use the natural [log]", S03 ~1:13). −log 0.8 = 0.223 only with ln. | L4 p. 18 |
| h_θ^(i)(x) | **one-vs-all**: classifier for class i, = P(y = i \| x; θ). **Clash**: superscript (i) here = class index, not example index. | L4 pp. 27–28 |
| K | number of classes (softmax) | L4 p. 29 |
| θ_j (softmax) | **parameter vector of class j**. **Clash** with θ_j = j-th scalar parameter elsewhere. | L4 pp. 29–31 |
| P(y = j \| x; θ₁, …, θ_K) | softmax probability | L4 p. 29 |
| λ | regularization parameter. **Penalty sums from j = 1 (θ₀ not penalized)**. Slide L4 p. 42 crosses out j = 0. | L4 pp. 38–45 |
| m_test, x_test^(i), y_test^(i) | test set | L5 pp. 10–12 |
| m_cv, x_cv^(i), y_cv^(i) | cross-validation (dev) set (L5 p. 15, not yet taught in S04) | L5 pp. 15–17 |
| J_train, J_cv, J_test | errors on each split, each with its own 1/(2m_·) | L5 p. 17 |
| d | degree of polynomial (model-selection "extra parameter") | L5 p. 14 |
| θ^(5) | parameters of the degree-5 model (superscript = model index) | L5 p. 14 |

**Conventions to remember:**

- Bias unit x₀ = 1, and θ₀ is not regularized.
- Logistic labels are {0, 1} (not {−1, 1}; that comes later with SVM).
- log = ln.
- Linear-regression cost uses 1/(2m). Logistic cost uses 1/m (the slides are inconsistent, see Appendix A).
- Simultaneous update of all θ_j.
- Default threshold is 0.5, which gives the boundary θᵀx = 0.

---

## 3. Evaluation signals

**Emphasis / "keep in mind" statements (verbatim, ASR):**

| Session / time | Quote | Topic |
|---|---|---|
| S03 19:26 (Mei) | "keep in mind linear [regression]. We don't have local minimum problem because there's only one minimum, so we don't have that issue." | Convexity of the linear-regression MSE. Matches sample deck p. 2. |
| S03 ~25 min (Mei) | "So always keep in mind that try to keep the scale about the same level. It doesn't necessarily to be exactly all from zero to one… You don't want one is zero to one, another is 1 million to 2 million" | Feature scaling |
| S03 ~26 min (Mei) | "different ways you have to use the choose wisely depends on the data" | Min-max vs standardization |
| S03 ~29 min (Mei) | "another important thing need to keep in mind is [choice] of features… We have to make a choice, and that choice is very important for our model to work." | Feature choice |
| S03 ~53 min (Gao) | "this threshold is set by ourselves… you can choose whether you want to use this 0.5… or you may want to use 0.3 or bigger like 0.6. It depends on you." | Threshold is a design choice |
| S03 ~1:04 (Gao) | "we need to find out which side we should assign the positive class and which side should be the negative class" | The trick of the boundary quiz |
| S03 ~1:13 (Gao) | "this is the the natural log… We always use the natural." | log = ln |
| S03 ~1:52 (Gao) | "the plot would be like this. So you can see here we have multiple local minima… gradient descent when it detects the slope is zero… it will stop update" | Why not MSE for logistic regression |
| S03 ~2:01 (Gao) | "it's a very very very good design to make the piecewise function become one single function, so we can use it to do derivative" | Compact cost form |
| S04 00:00-block (Gao) | "we won't include it in the final [exam]. You just need to [know] the idea." | Derivation NOT examinable (§0.1) |
| S04 00:00-block (Gao) | "So here, I want to stress this." (then the one-vs-all probabilities 0.6 + 0.2 + 0.9 = 1.7 are not exclusive) | One-vs-all vs softmax |
| S04 ~29 min (Gao) | "Just keep in mind whether for the linear regression model or for logistic regression model, we always may have this overfitting or underfitting problem, and what we want is… that just right model." | Over/underfitting in both models |
| S04 ~52 min (Gao) | "So as long as we see there is a regularization term, we know that [it can] help with overfitting problem, and this this is just a lambda we choose it wrongly." | Why option B of the λ quiz is false |
| S04 1:39:40 (Gao) | "converge or not definitely actually it highly depends… on the learning rate… if you choose a really small one, you will take a long time to find the global minimum." | Convergence depends on α (correction, §4) |
| L5 p. 3 (red text) / S04 ~1:47 | "Build your first system quickly and then iterate!" | ML process philosophy |

**Not examinable / skipped:**

- The algebra of the logistic gradient derivation (§0.1).
- How to choose λ was postponed ("we're gonna talk about it later", S04 ~47 min).
- Evaluation metrics were postponed to later lectures.
- Feature selection / PCA was postponed ("we'll talk about that in later lectures").
- L5 pp. 14+ (model selection, CV) were not reached in S04.

**Repeated emphases (high-yield):**

- (i) Normal equation vs GD trade-offs (S03).
- (ii) h_θ(x) is a probability of y = 1 (S03).
- (iii) The boundary is θᵀx = 0 and you must check which side is y = 1 (S03).
- (iv) Squared error with a sigmoid is non-convex (S03).
- (v) One-vs-all outputs do not sum to 1; softmax outputs do (S04).
- (vi) Over/underfitting in both regression and classification (S04).
- (vii) Huge λ underfits even the training data (S04).

**Assignment-related remarks:**

- S03 00:52: first assignment due that weekend.
- S03 32:36: linear-regression assignment (concepts + coding). The demo script was uploaded "to the [handouts]".
- S03 2:06:41: the assignment solution will be posted.
- A2 (from the assignments folder) asks:
  - Linear regression: normal equation, GD (hint about feature scaling and the constant term), sklearn, R².
  - Logistic regression: "Why can't we use the mean square error cost function… for logistic regression?", plotting, sklearn vs GD decision boundaries.
  - 10-item quiz, e.g. "If y = 1, how does cost change with h_θ(x)? Select all that apply" and "Let g be the sigmoid. When a ≥ 0, what is g(a)?"
  - Sigmoid quiz: options g(a) ≥ 1/2 and g(a) ≥ 0 are both true, so this is a select-all trap.

---

## 4. In-lecture quiz questions and questions posed to the class

### Q-S03-1 — Decision boundary (L4 p. 10; = Sample deck p. 4)

**Statement:** "Consider a logistic regression model with two features. Suppose x = [1, x₁, x₂]ᵀ and θ = [6, −1, 0]ᵀ. Which one below shows the correct decision boundary?"

**Options:**

- A: vertical line at x₁ = 6, "y = 1" left, "y = 0" right.
- B: vertical line at x₁ = 6, "y = 0" left, "y = 1" right.
- C: horizontal line at x₂ = 6, "y = 0" above, "y = 1" below.
- D: horizontal line at x₂ = 6, "y = 1" above, "y = 0" below.

**Correct answer: A.**

**Slide solution:** θᵀx = 6 − x₁ + 0 = 0 ⇒ x₁ = 6. By definition θᵀx < 0 ⇒ y = 0 and θᵀx ≥ 0 ⇒ y = 1. Since θᵀx = 6 − x₁: x₁ > 6 ⇒ y = 0 and x₁ ≤ 6 ⇒ y = 1.

**Lecturer (Gao, ~1:03:56):** "it's good no one comes with C and D… the answer should be between A and B. But then we need to find out which side we should assign the positive class… when x1 is larger than six, we will assign the negative y equals zero, and when x1 is smaller than six, we will assign the positive". The ASR says "So the answer should be six"; from context she means A.

**Students:** "someone says A", "BA". Nobody chose C or D.

**Concept tested:** the boundary is θᵀx = 0, and the sign of θᵀx gives the class.

**Trick:**

- θ₂ = 0, so x₂ is irrelevant and the line is vertical (eliminates C/D).
- The negative coefficient on x₁ flips the usual "y = 1 to the right" intuition.

**Verified:** at x₁ = 0, θᵀx = 6 > 0 ⇒ y = 1. At x₁ = 10, θᵀx = −4 ⇒ y = 0.

### Q-S03-2 — Logistic cost values (L4 p. 18; = Sample deck p. 5)

**Statement:** cost(h_θ(x), y) = −y log(h_θ(x)) − (1−y) log(1−h_θ(x)).

1. y = 1, h = 0 → cost?
2. y = 0, h = 0 → cost?
3. y = 1, h = 0.8 → cost?

**Answers (slide):**

1. −1 × log 0 = ∞.
2. −1 × log 1 = 0.
3. −1 × log 0.8 = 0.223.

**Student (2:05:53):** "For the first case, it's positive infinity. Second is zero, and third is 0.22." Correct.

**Lecturer:** showed the answers without further explanation ("Put the value into the cost function… hope you get the correct answers").

**Verified:** −ln(0.8) = 0.22314.

**Traps:**

- In case 2 the y-term vanishes and you must use −log(1 − h) = −log 1.
- Using log₁₀ gives 0.0969, which is wrong. log₂ gives 0.322, also wrong.
- The cost is ∞ only in the limit (log 0 is undefined).

### Q-S04-1 — Huge λ (L4 p. 39; = Sample deck p. 6, "Answer: C")

**Statement:** "In regularized linear regression, we choose θ to minimize J(θ) = (1/2m)[Σᵢ(h_θ(x^(i)) − y^(i))² + λΣ_{j=1}^n θ_j²]. What if λ is set to an extremely large value (perhaps for too large for our problem, say λ = 10¹⁰)?"

**Options:**

- a) Algorithm works fine; setting λ to be very large can't hurt it.
- b) Algorithm fails to eliminate overfitting.
- c) Fails to fit even training data well.
- d) Gradient descent will fail to converge.

**Correct answer: c.**

**Lecturer's explanation (Gao, 50:31–1:04:31):**

- The λ term "will govern the cost function". The data-fit term has negligible influence, so all θ_j (j ≥ 1) → 0 and the model becomes a flat line h = θ₀ (L4 p. 40), which "cannot really capture the pattern of our data".
- (a) false.
- (b) false: "as long as we see there is a regularization term, we know that [it] help[s] with overfitting… this is just a lambda we choose wrongly". It eliminates overfitting, in fact by underfitting.
- (d): explained with the regularized GD update θ_j := θ_j(1 − αλ/m) − α(1/m)Σ(h − y)x_j. "It will not affect the converge of the algorithm. It's helping us to control the… update of our parameter theta… so the option D is not correct."
- Later correction (1:39:40): she said "option B about gradient descent" (she means D). Convergence "highly depends on the learning rate": a big α may jump past the minimum; a small α converges slowly.

**Concept:** λ trades data fit against parameter size. λ → ∞ gives high bias / underfitting **on the training set too**.

**Trick / nuance for the app (flag):**

- The official answer is C only, and D is considered false: the regularized cost is still convex, so GD with a suitable α converges.
- Strictly, with a *fixed* α and λ = 10¹⁰ the factor (1 − αλ/m) becomes hugely negative (α = 0.1, m = 50 gives −2×10⁷), and GD *would* diverge unless α is reduced. The instructors frame convergence as a matter of choosing α.
- For exam purposes: **C**. In a T/F with "why", state: "convergence depends on α, not λ; huge λ makes the model underfit."

**Asked to students:** "Any ideas?" (50:10). No audible student answers.

### Other questions the lecturers posed to the class

| # | Time | Question | Answer given | Concept |
|---|---|---|---|---|
| P1 | S03 ~09:00 (Mei) | "What is x zero?" | "It's just one… That's constant term" | Bias unit |
| P2 | S03 11:00 (Mei) | "Is it does it sound familiar to you?" (multivariate normal equation) | "It's exactly the same as the univariate version… The only difference is X now has more columns" | θ = (XᵀX)⁻¹Xᵀy for any n |
| P3 | S03 23:24 (Mei) | Two features with very different scales: "this kind of shape has a problem for gradient [descent]. Anyone have any idea what's the problem?" | Student: "The gradient [will] be dependent on one variable over the others." Mei: "Yes"; steepest direction across the valley, zig-zag, small steps, "takes much longer to converge"; with scaling "maybe just five steps". | Feature scaling and GD speed |
| P4 | S03 ~28 min (Mei) | Data generated by 1 + 2x²: "Is [it] linear? No… But what if we assume x square as a variable?… It is [linear]." | Linear in new features | Feature mapping ("kernel method") |
| P5 | S03 ~42 min (Gao) | Rhetorical: after linear-regression + threshold fails, "you may think yes, I can just draw a vertical line… how we can know the equation of this model?" | Logistic regression | Motivation |
| P6 | S03 ~1:50 (Gao), L4 p. 14 "The same?" | "Should we use the same [cost function] for logistic regression also? So have a guess." | Student: "Yeah, why not?" Gao: "Why not? Okay, sorry, it's not. We shouldn't use it": non-convex with multiple local minima | Convexity |
| P7 | S04 00:00-block (Gao) | "What does this 0.6 value mean?" (one-vs-all output) | Cannot be read as P(class 1) relative to the others, because the outputs are not exclusive and do not sum to 1 | OvA vs softmax |
| P8 | L5 p. 5 / S04 ~1:56 (Gao) | Beam-deflection model, error on new beams unacceptably large: "What should you do?" | More training examples; fewer features (possible overfitting); additional features; nonlinear features; regularization. "Two major issues… the feature, the model design, and… the data." | Debugging a model |
| P9 | L5 p. 8 / S04 ~2:04 (Gao) | "Which model is better?" (two blank plots; curves drawn live) | Discussed under/overfitting; too many features overfit | Model selection motivation |

**Total:** 3 quiz slides (all in the sample deck) + 9 posed questions.

---

## 5. Worked examples / calculations

All values were checked in Python (scripts in the scratchpad: `scripts/verify_s0304.py`, `scripts/verify2_s0304.py`, using `.venv` Python with `-I`).

| # | Source | Statement | Solution | Verified |
|---|---|---|---|---|
| W1 | L3 p. 63 (normal equation) | Housing table, 4 examples × 4 features. X = [[1,1200,3,2,40],[1,1800,4,2,35],[1,2200,4,3,30],[1,2900,4,2,60]], y = [296,462,587,887]. θ = (XᵀX)⁻¹Xᵀy. | Not computed on the slide. | **XᵀX is 5×5 with rank 4 (cond ≈ 1.3×10¹⁹): singular.** m = 4 < n+1 = 5, so the inverse does not exist and the normal equation as written cannot be applied. The pseudo-inverse gives one exact-fit solution θ ≈ [−11.13, 0.363, −46.56, −14.99, 1.033] (fit is exact; infinitely many solutions). Mei said θ "can get four numbers: theta zero, theta one, theta two, theta three", but there are **five** parameters. **Errata** (App. A). With λ = 1 regularization (diag(0,1,1,1,1)) the system becomes solvable: θ ≈ [−197.7, 0.318, −2.46, 3.06, 2.78]. Regularization fixing non-invertibility was not said in class. |
| W2 | S03 demo (Mei, ~34–38 min) | y = 3x, fit with sklearn, GD and normal equation; predict at x = 10. | sklearn coefficient 3, intercept ~0. GD stops when the absolute error is below the tolerance or after 100,000 iterations; it gives ≈3. Normal equation (XᵀX)⁻¹Xᵀy gives 3. Prediction 30 with all three. | Trivially consistent. |
| W3 | L3 p. 68 | Feature scaling: x₁ = size (1000–3000 ft²) → size/3000; x₂ = rooms (1–5) → rooms/5, both in [0, 1]. | Contours change from elongated ellipses to round shapes (drawn live). | Example: min-max of 2200 in [1200, 2900] gives 0.588. Standardization of sizes {1200, 1800, 2200, 2900}: mean 2025, population σ 617.96 (sample σ 713.56). **The slide does not specify which σ.** |
| W4 | L3 p. 70 | Non-linear housing data: y = θ₀ + θ₁x + θ₂x² or θ₀ + θ₁x + θ₂√x with x₁ = x, x₂ = x² (or √x). | Multivariate linear regression on the new features. | (Slide typo θ₁ twice, App. A.) The data plateaus, so √x fits the shape better than x² (x² eventually decreases or increases unboundedly). Not stated in class. |
| W5 | L4 p. 6 | x = [1, crack length = 17], θ = [−20, 1]. P(damage)? | θᵀx = −20 + 17 = −3. g(−3) = 1/(1+e³) = **0.047**. | 0.04743. Not damaged with P = **0.953**. The transcript says "0.53", an ASR/oral slip. |
| W6 | L4 p. 8 | x = [1, x₁], θ = [−10, 1], threshold 0.5. Boundary? | −10 + x₁ = 0 ⇒ **x₁ = 10** (vertical line). y = 1 for x₁ ≥ 10. | ✓ |
| W7 | L4 p. 9 | x = [1, x₁, x₂], θ = [−20, 1, 5], threshold 0.5. | **x₁ + 5x₂ = 20**. y = 1 where x₁ + 5x₂ ≥ 20 (long/wide cracks). | ✓ (marker meaning not labelled on the slide, App. A) |
| W8 | L4 p. 10 | Quiz Q-S03-1 | x₁ = 6, y = 1 for x₁ ≤ 6 → **A** | ✓ |
| W9 | L4 p. 11 | Circle data; x₃ = x₁² + x₂² | Predict y = 1 if x₃ ≥ 4 (circle of radius 2). The slide plot shows crosses inside and circles outside. | Radius = √4 = 2 ✓ |
| W10 | L4 p. 7 | Derivation of the boundary | g(z) = 0.5 ⇒ 1 = 0.5 + 0.5e^(−z) ⇒ e^(−z) = 1 ⇒ z = 0 ⇒ θᵀx = 0 | ✓ |
| W11 | L4 p. 12 | Log-odds derivation | ln(π/(1−π)) = θ₀ + θ₁x ⇒ π/(1−π) = e^(θ₀+θ₁x) ⇒ π = 1/(1+e^(−(θ₀+θ₁x))) | ✓. Gao's oral example (ASR): π = 0.75, 1−π = 0.25, odds = 3. Log-odds ln 3 = 1.0986. |
| W12 | L4 p. 18 | Quiz Q-S03-2 | ∞, 0, 0.223 | −ln 0.8 = 0.22314 ✓ |
| W13 | L4 p. 20 | Sigmoid derivative | σ'(x) = e^(−x)/(1+e^(−x))² = σ(x) − σ²(x) = σ(x)(1−σ(x)) | Numerical derivative at 0.7: 0.221713 = formula ✓. σ'(0) = 0.25 (maximum). |
| W14 | L4 pp. 21–22 | Gradient of the logistic J | ∂J/∂θ_j = −(1/m)Σ(y − h)x_j = (1/m)Σ(h − y)x_j, "Looks identical to linear regression!" | Analytic = finite-difference on random data ✓ (not examinable as a derivation, §0.1) |
| W15 | L4 pp. 29–30 | **Softmax**: x₁ = 0.3, x₂ = 0.4, θ₁ = [1,2,3], θ₂ = [−1,1,2], θ₃ = [3,0,1] | x = [1, 0.3, 0.4]. θ₁ᵀx = 1 + 0.6 + 1.2 = **2.8**. θ₂ᵀx = −1 + 0.3 + 0.8 = **0.1**. θ₃ᵀx = 3 + 0 + 0.4 = **3.4**. e^2.8 = 16.445, e^0.1 = 1.105, e^3.4 = 29.964, sum = 47.514. P(1) = **0.35**, P(2) = **0.023**, P(3) = **0.63**. **Predict class 3.** | 0.3461, 0.02326, 0.6306 (sum 1) ✓. If you wrongly apply a sigmoid to each (one-vs-all style): 0.943, 0.525, 0.968 (sum 2.44), illustrating the non-exclusivity point. |
| W16 | L4 p. 30 (top right) | Two-class softmax | P(y = 1) = e^(θ₁ᵀx)/(e^(θ₁ᵀx) + e^(θ₂ᵀx)) | Equals σ((θ₁−θ₂)ᵀx); checked numerically (0.7503 = 0.7503). Equivalence not stated in class. |
| W17 | S04 oral (Gao) | One-vs-all outputs 0.6, 0.2, 0.9 | Sum 1.7 ≠ 1, so they are not exclusive probabilities. You would still predict class 3 (max). | ✓ |
| W18 | L4 p. 37 | min (1/2m)Σ(h−y)² + 1000θ₃² + 1000θ₄² | Forces θ₃, θ₄ ≈ 0, so the quartic behaves like a quadratic. Gao's oral numbers (ASR) are unclear. | Conceptual |
| W19 | L4 p. 42 | Regularized GD factor | θ_j := θ_j(1 − αλ/m) − α(1/m)Σ(h − y)x_j. Slide note "λ < m ⇒ (1 − αλ/m) < 1". | Example: α = 0.1, λ = 5, m = 50 gives factor 0.99 (estudio problem verified). α = 0.01, λ = 10, m = 100 gives 0.999. |
| W20 | L4 p. 43 | Regularized normal equation | θ = (XᵀX + λ·diag(0,1,…,1))⁻¹Xᵀy; the (0,0) entry is 0, so θ₀ is not penalized | See W1 and question 17 (§9) for a hand example: X = [[1,1],[1,2],[1,3]], y = [1,2,2]. λ = 0 gives θ = [0.667, 0.5]. λ = 1 gives θ = [1, 0.333]. λ = 10⁶ gives θ ≈ [1.667, 0] = [mean(y), 0]. |
| W21 | L5 p. 10 | Housing table of 10 rows (size, price) split into a training part and a test part | Conceptual. A typical split is ~70/30 (not stated by Gao; the slide shows 7/3). | — |

**Discrepancies found:**

- W1 is singular (major).
- W5: the transcript gives 0.53 instead of 0.953.
- L4 p. 15/16 use 1/(2m) in the logistic J.
- L4 p. 19 has a sign error.
- L5 p. 12 J_test has log h instead of log(1−h).
- All are listed in Appendix A.

---

## 6. Conceptual key points and misconceptions (T/F and select-all material)

### Multivariate linear regression, normal equation, GD (S03, Mei)

- TRUE:
  - h_θ(x) = θᵀx with x₀ = 1.
  - The normal equation θ = (XᵀX)⁻¹Xᵀy has the same form for any number of features. Only X gets more columns, and y stays m × 1 (single output).
  - The normal equation needs **no α** and **no iterations**, and gives the exact optimum (derived from ∂J/∂θ_j = 0 for all j).
  - Normal equation weaknesses: it requires (XᵀX)⁻¹, which is slow / expensive with very many features or examples ("1 million by 1 million matrix"). With a new data point you "have to calculate everything" again, so there is no incremental update (Mei, S03 ~18 min).
  - GD needs α, many iterations and a convergence criterion. It may oscillate around the minimum (e.g. 0.011 / 0.009, "not 100% accurate"). It works well when m is large.
  - Simultaneous update of all θ_j in each iteration.
  - **Linear regression with MSE has a single (global) minimum: GD cannot get stuck in a local minimum** (sample deck p. 2, False statement).
  - All three methods (sklearn, GD, normal eq.) give the same answer on the demo.
- TEMPTING FALSE:
  - "Normal equation is preferable when n is huge." (False)
  - "GD needs no hyper-parameters." (False: α, iterations, tolerance)
  - "Linear regression can only model linear relationships." (False: you can create features x², √x, and the model stays linear in θ)
  - "The normal equation always exists." (False: XᵀX is singular when m < n+1 or features are redundant, see W1. Not stated in class.)
- Comparison slide (L3 p. 67, memorize the bullets):
  - Normal equation: no need to choose α; don't need to iterate; need to compute (XᵀX)⁻¹; slow if the number of training samples is very large.
  - GD: need to choose α; needs many iterations; works well even when the number of training samples is large.

### Feature scaling (S03)

- Unscaled features produce elongated cost contours, so GD zig-zags across the "valley" and converges slowly.
- Scaling changes **speed**, not the optimum of linear regression. The optimum is the same function, expressed in rescaled θ.
- Features need not be exactly [0, 1]: "zero to one… zero to five… still fine". Avoid 0–1 vs millions.
- Min-max x' = (x − min)/(max − min):
  - range [0, 1];
  - **sensitive to outliers** (one value of 100 squeezes the rest into 0.1–0.2);
  - "does not follow Gaussian distribution" (= no Gaussian assumption).
- Standardization x' = (x − μ)/σ:
  - **unbounded** (3σ, 4σ points exist);
  - outliers affect it less;
  - helpful if the data are Gaussian.
- Feature scaling does not matter for the normal equation. This is true, but it was not stated by the lecturers; mark it as an inference.
- Student presentation: tree models don't need scaling.

### Logistic regression basics (S03, Gao)

- Logistic regression is a **classification** algorithm despite its name. Linear regression is for regression/prediction (A2 quiz Q2).
- Linear regression + threshold is unstable for classification: one extra far-away point tilts the line and moves the effective boundary. Outputs are also not bounded to [0, 1].
- g(z) = 1/(1+e^(−z)):
  - range 0 < g < 1 (slide writes 0 ≤ g ≤ 1);
  - g(0) = 0.5;
  - g(z) ≥ 0.5 ⇔ z ≥ 0;
  - monotonically increasing.
- h_θ(x) = estimated P(y = 1 | x; θ), and P(y = 0 | x) = 1 − h_θ(x).
- Decision boundary:
  - a property of θ (and of the threshold), **not of the training data directly**;
  - with threshold 0.5, the boundary is θᵀx = 0;
  - y = 1 on the side where θᵀx ≥ 0.
- Threshold is a design choice (0.3, 0.5, 0.6…). A threshold t gives the boundary θᵀx = ln(t/(1−t)). Example: t = 0.7 gives θᵀx = 0.847 (inference, verified).
- Label convention: y = 1 = positive (e.g. damaged), y = 0 = negative. "Positive" does not mean "good".
- Non-linear boundaries: add polynomial features (x₁², x₂², x₁x₂…). The boundary is linear in feature space and non-linear in the original space. "Kernel: map the original observations into another space; using a linear classifier to solve a non-linear problem" (L4 p. 11).
- Statistical view: logistic regression models the **log-odds as a linear function** of the inputs. Odds ∈ (0, ∞). Log-odds ∈ (−∞, ∞), which matches the range of θᵀx.
- Sigmoid vs softmax (Mei, S03 49:31): softmax is for multiple categories and normalizes over all of them. The sigmoid output is in (0, 1) and "simulat[es] the probability" of one class.

### Logistic cost (S03)

- MSE + sigmoid gives a **non-convex** J(θ) with possible local minima/plateaus, so GD may stop where the slope is 0.
  - Verified numerically: the second derivative of MSE∘sigmoid changes sign (−0.22 … +0.35 on a toy set).
  - The cross-entropy second derivative stays ≥ 0 (convex).
- Cost(h, y) = −log h if y = 1; −log(1 − h) if y = 0.
  - y = 1: cost 0 at h = 1 and cost → ∞ as h → 0.
  - y = 0: cost 0 at h = 0 and cost → ∞ as h → 1.
  - **Confident wrong predictions are penalized heavily (unboundedly).**
- Compact form −y log h − (1−y) log(1−h) is exactly equivalent to the piecewise form for y ∈ {0, 1}. It was introduced to make differentiation convenient.
- Misconception: "cost grows exponentially" (estudio wording). It grows like −log (logarithmically divergent near 0), not exponentially.
- J(θ) = (1/m)ΣCost.
- With θ = 0, every h = 0.5 and J = ln 2 = 0.693, whatever the labels (inference, verified).

### GD for logistic regression and optimizers (S04)

- The update rule θ_j := θ_j − α(1/m)Σ(h_θ(x^(i)) − y^(i))x_j^(i) is **formally identical** to linear regression. **The algorithms are not identical**, because h_θ differs (sigmoid vs linear).
- Classic trap: "logistic and linear regression GD give the same θ" is false.
- σ'(z) = σ(z)(1 − σ(z)).
- Conjugate gradient, BFGS, L-BFGS:
  - advantages: no need to pick α manually, often faster than GD;
  - disadvantage: more complex;
  - same objective min J(θ).
  - Misconception: "they minimize a different cost" (false).

### Multi-class (S04)

- One-vs-all (one-vs-rest):
  - K independent binary logistic classifiers h_θ^(i)(x) = P(y = i | x; θ);
  - predict argmaxᵢ h_θ^(i)(x);
  - outputs each lie in [0, 1] but **do not sum to 1** and are not mutually exclusive;
  - K classifiers for K classes (inefficient for, e.g., 100 classes).
- Softmax:
  - **one** classifier with K parameter vectors;
  - P(y = j | x) = e^(θ_jᵀx)/Σ_k e^(θ_kᵀx);
  - outputs in [0, 1] and **sum to 1**;
  - predict the max.
- L4 p. 31 notes: (1) both output values in [0, 1]; (2) logistic regression [one-vs-all] requires multiple independent classifiers; (3) only one classifier in softmax regression.
- Extra true facts (inference, verified; useful for select-all):
  - softmax is invariant to adding the same constant to all θ_jᵀx;
  - the class with the largest θ_jᵀx always gets the largest probability;
  - with K = 2, softmax = sigmoid of the score difference;
  - parameter count K(n+1) for both one-vs-all and softmax.
- Logistic regression on its own is a binary classifier (Gao S04 1:39:40).

### Overfitting / underfitting / regularization (S04)

- Underfitting:
  - a too-simple model (e.g. a straight line through curved data) does not capture the trend and fits even the training data poorly;
  - also called "high bias" in the Ng terminology, which was **not used in S04**.
- Overfitting:
  - "too many features (model is too complex), but we don't have enough training data";
  - the hypothesis fits the training set very well (J(θ) ≈ 0) but fails to generalize;
  - it happens in both regression and classification.
- Addressing overfitting (L4 p. 36, memorize):
  - (1) increase the size of the training data;
  - (2) reduce the number of features / manually select features;
  - (3) regularization: keep all features but reduce the magnitude of θ; works well with many features each contributing a bit;
  - (4) early stop;
  - (5) decrease the model size.
  - **Tempting false options**: add more polynomial features; decrease λ; train longer; use the test set for training.
- Outliers are a data (sensor noise / measurement error) issue, not a feature-choice issue (Gao S04 31:36). Pre-process the data.
- Regularization:
  - adds λΣ_{j=1}^n θ_j² (θ₀ excluded);
  - small θ gives a "simpler" hypothesis that is "less prone to overfitting".
- Effect of λ:
  - λ = 0: no regularization, back to the ordinary cost / normal equation;
  - moderate λ: reduces overfitting;
  - λ → ∞: θ_j → 0 for j ≥ 1, h ≈ θ₀ (flat line), **underfits even the training data**;
  - training error is non-decreasing in λ (inference).
- Regularized GD: θ_j shrinks by the factor (1 − αλ/m) < 1 each step, plus the usual gradient term. θ₀ is updated without shrinkage.
- Regularized normal equation: θ = (XᵀX + λL)⁻¹Xᵀy with L = diag(0, 1, …, 1).
- T/F: "Adding regularization can make GD fail to converge." Instructors: false; convergence depends on α. Caveat in §4.
- Regularized logistic regression: same form, J + (λ/2m)Σ_{j≥1}θ_j², and the same shrink-factor update with the sigmoid h.

### Practical implementation (S04, L5 pp. 1–13)

- ML process, in order:
  1. collection of data from various sources (sensors, simulation);
  2. data cleaning and feature engineering;
  3. model building / selecting the correct ML algorithm (regression vs classification);
  4. evaluate the model;
  5. model deployment.
  - Steps 3↔4 iterate; feedback after deployment loops back to step 3.
- "Build your first system quickly and then iterate."
- Scale plot (Ng):
  - with a lot of data, large NN > medium NN > small NN > traditional algorithms;
  - traditional algorithms plateau, while large NNs keep improving with more data;
  - with small data, complex models are not worth the cost.
  - Misconception: "always choose the most complex model". Gao: "It's not always the [complex] model the better… depends on what kind of problem and how many data we have."
- How to improve when the error on new data is large: get more training examples; try smaller sets of features; try additional features; try nonlinear features; try regularization.
- Evaluation:
  - never evaluate on data used for training;
  - split into training (larger) and test (smaller);
  - learn θ on training by minimizing J;
  - compute J_test (MSE/2 for linear; cross-entropy for logistic) and other metrics on the test set.
  - The training error is likely lower than the generalization error.
  - "Just because hypothesis has low training error doesn't mean it's a good hypothesis" (L5 p. 9 red note).
  - Plotting to detect overfitting is infeasible with many features.

---

## 7. Formulas to USE (instructors' form)

Linear regression (multivariate):

$$h_\theta(x)=\theta_0+\theta_1x_1+\dots+\theta_nx_n=\theta^Tx,\qquad x_0=1$$

$$J(\theta)=\frac{1}{2m}\sum_{i=1}^{m}\left(h_\theta(x^{(i)})-y^{(i)}\right)^2$$

$$\theta=(X^TX)^{-1}X^Ty,\quad X\in\mathbb{R}^{m\times(n+1)}\ (\text{rows }(x^{(i)})^T),\ y\in\mathbb{R}^{m}$$

$$\theta_j:=\theta_j-\alpha\frac{1}{m}\sum_{i=1}^{m}\left(h_\theta(x^{(i)})-y^{(i)}\right)x_j^{(i)},\quad j=0..n\ \text{(simultaneously)}$$

Feature scaling:

- Min-max: $x_i'=\dfrac{x_i-x_{i,\min}}{x_{i,\max}-x_{i,\min}}\in[0,1]$.
- Standardization: $x_i'=\dfrac{x_i-\mu_i}{\sigma}$. The slide writes $u_i$ and does not say population vs sample σ.

Logistic regression:

$$g(z)=\frac{1}{1+e^{-z}},\qquad h_\theta(x)=g(\theta^Tx)=P(y=1\mid x;\theta)$$

- Decision rule: predict y = 1 if h_θ(x) ≥ 0.5 ⇔ θᵀx ≥ 0. The boundary is θᵀx = 0. For a general threshold t: θᵀx = ln(t/(1−t)).
- Log-odds:

$$\ln\frac{\pi}{1-\pi}=\theta_0+\theta_1x\ \Rightarrow\ \pi=\frac{1}{1+e^{-(\theta_0+\theta_1x)}}$$

- Cost:

$$\text{Cost}(h_\theta(x),y)=\begin{cases}-\log h_\theta(x) & y=1\\-\log(1-h_\theta(x)) & y=0\end{cases}=-y\log h_\theta(x)-(1-y)\log(1-h_\theta(x))$$

$$J(\theta)=-\frac{1}{m}\sum_{i=1}^{m}\left[y^{(i)}\log h_\theta(x^{(i)})+(1-y^{(i)})\log(1-h_\theta(x^{(i)}))\right]\quad(\log=\ln)$$

- Sigmoid derivative and gradient:

$$\sigma'(z)=\sigma(z)(1-\sigma(z));\qquad \frac{\partial J}{\partial\theta_j}=\frac{1}{m}\sum_{i=1}^{m}(h_\theta(x^{(i)})-y^{(i)})x_j^{(i)}$$

- The GD update has the same form as linear regression.

Multi-class:

- One-vs-all: $h^{(i)}_\theta(x)=P(y=i\mid x;\theta)=\dfrac{1}{1+e^{-\theta_i^Tx}}$, predict $\arg\max_i h^{(i)}_\theta(x)$.
- Softmax ($K$ classes; use a different summation index $k$ in the denominator):

$$P(y=j\mid x;\theta_1..\theta_K)=\frac{e^{\theta_j^Tx}}{\sum_{k=1}^{K}e^{\theta_k^Tx}}$$

Regularization (θ₀ not penalized, sum from j = 1):

$$J_{\text{lin}}(\theta)=\frac{1}{2m}\left[\sum_{i=1}^{m}(h_\theta(x^{(i)})-y^{(i)})^2+\lambda\sum_{j=1}^{n}\theta_j^2\right]$$

$$J_{\text{log}}(\theta)=-\frac{1}{m}\sum_{i=1}^{m}\left[y^{(i)}\log h_\theta(x^{(i)})+(1-y^{(i)})\log(1-h_\theta(x^{(i)}))\right]+\frac{\lambda}{2m}\sum_{j=1}^{n}\theta_j^2$$

GD for both models (with the respective h_θ):

$$\theta_0:=\theta_0-\alpha\frac{1}{m}\sum(h_\theta(x^{(i)})-y^{(i)})x_0^{(i)}$$

$$\theta_j:=\theta_j\left(1-\alpha\frac{\lambda}{m}\right)-\alpha\frac{1}{m}\sum(h_\theta(x^{(i)})-y^{(i)})x_j^{(i)},\quad j=1..n$$

Regularized normal equation:

$$\theta=\left(X^TX+\lambda\begin{bmatrix}0&&&\\&1&&\\&&\ddots&\\&&&1\end{bmatrix}\right)^{-1}X^Ty\quad((n+1)\times(n+1)\ \text{matrix},\ 0\ \text{in the }\theta_0\text{ position})$$

Evaluation:

$$J_{test}(\theta)=\frac{1}{2m_{test}}\sum_{i=1}^{m_{test}}(h_\theta(x^{(i)}_{test})-y^{(i)}_{test})^2\quad\text{(linear)}$$

$$J_{test}(\theta)=-\frac{1}{m_{test}}\sum_{i=1}^{m_{test}}\left[y^{(i)}_{test}\log h_\theta(x^{(i)}_{test})+(1-y^{(i)}_{test})\log(1-h_\theta(x^{(i)}_{test}))\right]\quad\text{(logistic)}$$

L5 p. 17, shown but taught later: $J_{train}$, $J_{cv}$ and $J_{test}$, each with $1/(2m_{\cdot})$.

---

## 8. Student questions asked in class and the answers

| # | Time | Question (paraphrased from ASR) | Answer |
|---|---|---|---|
| S1 | S03 19:09 | GD has a local-minimum problem; could we use the analytical method to find how many minima there are and combine both? | Mei 19:26: "Yes, there are some models you can do that, but keep in mind linear [regression]. We don't have local minimum problem because there's only one minimum… For more complicated models… [e.g.] support vector machine… it's possible to combine them, but usually people don't do that. Choose either way." |
| S2 | S03 20:01–20:51 | With a large dataset, why not pick a subset (sample) each time? Isn't GD also picking small "patches"? | Mei (garbled): with the closed form, each subset gives a separate answer with "no relation between output… no dependent to update them". GD keeps iterating and updating the same θ (mini-batch idea). Answer partly unintelligible. |
| S3 | S03 31:33 | What if features have different importance/sensitivity: is there a way to tell? | Mei 31:46: the magnitude of the weights θ (e.g. θ₁ = 1000 vs θ₂ = 0.x). PCA and correlation of inputs with the output; "similar to the sensitivity" question. Garbled; points to later lectures. |
| S4 | S03 49:03 | Difference between the logistic function and softmax? | Mei 49:31: "soft[max] usually [is] used for… multi-categories… you [normalize] among all them, but the sigmoid… output is always between zero and one… simulating the probability." Gao deferred to the break. |
| S5 | S03 56:40 | What conditions should we consider before setting the threshold to 0.5? | Gao 56:57: start with 0.5 ("in the middle"), check whether many points are correctly classified, then adjust a bit. Student 57:30 adds: depends on confidence; 50% if confident, maybe 80% if not. |
| S6 | S03 57:45 | The decision boundary is 10, so we don't need the threshold to find the boundary? | Gao 58:03: easy here because it is a simple case. In real cases you only have data, not θ, and must learn θ from training data. |
| S7 | S04 28:28 | How do you know a model is "just right" and not under/overfitting? Visually or with a metric? | Gao: visualize (matplotlib) in simple low-dimensional cases. With many features/classes you cannot, so evaluation methods come "later of this lecture or next lecture". Also choose features wisely (e.g. carpet colour is irrelevant to price). |
| S8 | S04 30:58 | Are the outlier points (two points outside the trend) caused by choosing the wrong features? | Gao 31:36: "that's not because of feature. That's more because of your data". Sensor noise / measurement error needs pre-processing. You cannot always get 100% scores. PCA later. |
| S9 | S04 33:40 | In the third model, isn't θ₆'s effect already absorbed by θ₅? Would SHAP show a larger effect for θ₅? | Gao 34:35: "I don't know…", not answered. |

---

## 9. Exam-style question ideas (new; not copies of the slide quizzes)

All numeric answers were verified in Python (`verify2_s0304.py`). log = ln.

1. **[Single choice, calculation]** A logistic regression model for "pier scour present (y = 1)" has θ = [−4, 2, −1] with x = [1, x₁, x₂]. For x₁ = 3, x₂ = 1, h_θ(x) is closest to: (A) 0.27 (B) 0.50 (C) 0.73 (D) 0.88.
   - **Answer: C.** θᵀx = −4 + 6 − 1 = 1 and g(1) = 0.731.
   - Concept: hypothesis evaluation.

2. **[Inverse problem]** A logistic classifier outputs h_θ(x) = 0.9 for a specimen. What is θᵀx?
   - **Answer: ln 9 ≈ 2.197.** g(z) = 0.9 ⇒ e^(−z) = 1/9.
   - Concept: inverting the sigmoid / log-odds.

3. **[Which figure]** θ = [4, 0, −1], x = [1, x₁, x₂], threshold 0.5. Which figure is correct? (A) vertical line x₁ = 4, y = 1 left (B) horizontal line x₂ = 4, y = 1 above (C) horizontal line x₂ = 4, y = 1 below (D) vertical line x₁ = 4, y = 1 right.
   - **Answer: C.** θᵀx = 4 − x₂ ≥ 0 ⇔ x₂ ≤ 4. Check: (0,0) gives 4 > 0 (y = 1); (0,5) gives −1 (y = 0).
   - Concept: boundary side. Trick: the zero coefficient and the negative sign.

4. **[Which side, non-linear]** Features [1, x₁, x₂, x₁², x₂²] and θ = [−9, 0, 0, 1, 1]. Which statements are true? (Select all) (A) The boundary is a circle of radius 3 (B) Point (1, 2) is predicted y = 1 (C) Point (3, 1) is predicted y = 1 (D) The model is still linear in θ.
   - **Answer: A, C, D.** (1,2) gives 1 + 4 − 9 = −4 < 0, so y = 0. (3,1) gives 9 + 1 − 9 = 1 ≥ 0, so y = 1.
   - Concept: non-linear boundary via feature mapping.

5. **[Edge case / inverse]** Same features as Q4, but θ = [9, 0, 0, −1, −1]. Where is y = 1 predicted?
   - **Answer: inside the circle of radius 3** (the sign flips the sides).
   - Concept: the same boundary with the opposite labelling.

6. **[Short calculation]** Compute the logistic cost for (a) y = 0, h = 0.9; (b) y = 0, h = 0.2.
   - **Answers: (a) −ln 0.1 = 2.303; (b) −ln 0.8 = 0.223.**
   - Concept: the y = 0 branch. Trick: (b) equals the slide's y = 1, h = 0.8 by symmetry.

7. **[Calculation, batch J]** Three training examples have (y, h) = (1, 0.8), (0, 0.3), (1, 0.5). Compute J(θ) (unregularized).
   - **Answer: (0.2231 + 0.3567 + 0.6931)/3 = 0.424.**
   - Concept: J = mean cost with 1/m (not 1/2m).

8. **[Spot the error]** A student writes: "y = 1, h = 0.8 ⇒ cost = −log 0.8 = 0.097." What is wrong?
   - **Answer:** they used log₁₀. With the natural log, cost = 0.223.
   - Concept: log convention.

9. **[Calculation, softmax]** Three damage classes (none / mild / severe), x = [1, 0.5, 1], θ₁ = [0, 1, −1], θ₂ = [1, 0, 1], θ₃ = [−1, 2, 0]. Compute P(y = j) and the predicted class.
   - **Answer:** scores −0.5, 2, 0 give P = 0.067, 0.821, 0.111. Predict **mild (class 2)**.
   - Concept: softmax.

10. **[Select all, softmax properties]** Which are true for softmax regression? (A) The probabilities sum to 1 (B) Adding 5 to every θ_jᵀx changes the probabilities (C) The class with the largest θ_jᵀx has the largest probability (D) It needs K separately trained binary classifiers (E) With K = 2 it is equivalent to logistic regression on the difference of scores.
    - **Answer: A, C, E.** Shift invariance was verified, so B is false. D describes one-vs-all.
    - Concept: softmax vs one-vs-all.

11. **[T/F + why]** "In one-vs-all with outputs 0.6, 0.2 and 0.9, we can say there is a 60% probability that the sample belongs to class 1."
    - **False.** The classifiers are independent; the outputs sum to 1.7 and are not mutually exclusive probabilities. Still predict class 3 (max).
    - Concept: the S04 emphasis.

12. **[Counting]** A model classifies 4 structure types using 3 input features (+ bias). How many parameters do (a) one-vs-all logistic regression and (b) softmax have? How many classifiers are trained in each?
    - **Answer:** (a) 4 × 4 = 16 parameters with 4 classifiers; (b) 16 parameters with 1 classifier.
    - Concept: model structure.

13. **[Which figure, λ]** For a 4th-order polynomial fit to 5 housing points, sketches show: (i) a wiggly curve through all points, (ii) a smooth curve, (iii) a horizontal line. Match λ = 0, moderate λ and λ = 10¹⁰.
    - **Answer:** λ = 0 gives (i) overfit; moderate λ gives (ii); λ = 10¹⁰ gives (iii) h ≈ θ₀ (underfit).
    - Concept: the effect of λ.

14. **[T/F + why]** "Increasing λ always decreases the training error."
    - **False.** A larger λ constrains θ, so the training error stays the same or increases. It may decrease the test error if the model was overfitting.
    - Concept: the bias side of regularization.

15. **[Inverse calculation]** In regularized GD, θ_j is multiplied by 0.98 each iteration before the gradient step. If α = 0.1 and m = 50, what is λ?
    - **Answer:** 1 − αλ/m = 0.98 ⇒ λ = 0.02 × 50/0.1 = **10**.
    - Concept: the shrink factor.

16. **[Spot the error]** A student writes the regularized cost as (1/2m)[Σ(h−y)² + λΣ_{j=0}^{n}θ_j²] and the regularized normal equation with λI (the identity). What is the common mistake?
    - **Answer:** θ₀ must not be penalized. The sum starts at j = 1, and the matrix is diag(0, 1, …, 1).
    - Concept: the intercept is not regularized.

17. **[Hand calculation, regularized normal equation]** Data (x, y) = (1, 1), (2, 2), (3, 2), with intercept. Compute θ with λ = 0 and with λ = 1.
    - **Answer:** XᵀX = [[3,6],[6,14]] and Xᵀy = [5, 11]. λ = 0 gives **θ = [0.667, 0.5]**. λ = 1 gives [[3,6],[6,15]], det = 9, **θ = [1, 0.333]**.
    - The slope shrinks and the intercept adjusts. As λ → ∞, θ → [ȳ, 0] = [1.667, 0].
    - Concept: the regularized normal equation.

18. **[Calculation]** If h_θ(x) = 0.8, what is dh/dz at that point? What is the maximum possible value of g'(z)?
    - **Answer:** 0.8 × 0.2 = 0.16. The maximum is 0.25 at z = 0.
    - Concept: σ' = σ(1−σ).

19. **[One GD step]** Logistic regression, θ = [0, 0], α = 0.5. Examples: x = [1, 2] with y = 1; x = [1, −1] with y = 0. Perform one simultaneous GD update.
    - **Answer:** h = 0.5 for both. ∂J/∂θ₀ = ½[(−0.5) + 0.5] = 0. ∂J/∂θ₁ = ½[(−0.5)(2) + (0.5)(−1)] = −0.75. New **θ = [0, 0.375]**.
    - Concept: the update rule (result only, no derivation).

20. **[Log-odds]** A bridge-deck classifier gives P(deterioration) = 0.8. What are the odds and the log-odds? What value of θᵀx produced it?
    - **Answer:** odds 4; log-odds ln 4 = 1.386 = θᵀx.
    - Concept: the statistical interpretation.

21. **[T/F + why]** "Because the gradient-descent update for logistic regression looks identical to that of linear regression, running GD on the same data gives the same θ for both."
    - **False.** h_θ differs (sigmoid vs linear) and so do the cost functions; only the form of the update is the same.
    - Concept: the S04 emphasis.

22. **[T/F + why]** "We cannot use squared error for logistic regression because it cannot be differentiated."
    - **False.** It is differentiable. The problem is that with the sigmoid inside, J(θ) is **non-convex**, so GD can stop at local minima / flat regions.
    - Concept: the reason MSE is not used.

23. **[Edge case]** Logistic regression is initialized with θ = 0. What is J(θ) for any dataset of size m?
    - **Answer:** every h = 0.5, so J = ln 2 ≈ 0.693.
    - Concept: the cost with an uninformative model.

24. **[Threshold change]** θ = [−10, 1]. A risk-averse engineer predicts "damaged" only if h ≥ 0.7. Where is the boundary now?
    - **Answer:** θᵀx = ln(0.7/0.3) = 0.847, so x₁ = 10.85 (it moves right from 10).
    - Concept: the threshold is a design choice.

25. **[Diagnose]** A beam-deflection regressor has J_train ≈ 0 but large errors on a new set of beams. Which actions are reasonable? (Select all) (A) Get more training examples (B) Add x³, x⁴ terms (C) Increase λ (D) Use fewer features (E) Decrease λ to 0.
    - **Answer: A, C, D.** This is overfitting; B and E make it worse.
    - Concept: L4 p. 36 / L5 p. 5.

26. **[Order the steps]** Put in order: model deployment; data cleaning and feature engineering; evaluate the model; collection of data; model building / algorithm selection.
    - **Answer:** collection → cleaning / feature engineering → model building → evaluation → deployment, with iteration between building and evaluation.
    - Concept: the ML process.

27. **[Choose a method, civil scenario]** You must assign each inspected bridge to one of {good, fair, poor} and report a probability for each class that sums to 1, with a single model. Which method, and why not linear regression with a threshold?
    - **Answer:** softmax regression. It is a single classifier and its probabilities are exclusive. Linear regression is unbounded and its threshold is unstable when new extreme points are added.
    - Concept: matching the method to the task.

28. **[Compare]** Normal equation vs gradient descent for a model with 10⁶ features: which, and why?
    - **Answer:** gradient descent. Inverting a 10⁶ × 10⁶ XᵀX is impractical. The normal equation needs no α but scales poorly and must be recomputed when new data arrive.
    - Concept: L3 p. 67.

29. **[Edge case, normal equation]** You have 4 houses and 4 features (+ intercept). Can θ = (XᵀX)⁻¹Xᵀy be computed? What can fix it?
    - **Answer:** no. XᵀX (5 × 5) has rank ≤ 4, so it is singular. Fixes: get more data, drop features, or regularize (XᵀX + λL becomes invertible for λ > 0).
    - Concept: invertibility (beyond the slides; based on the slide-63 data).

30. **[Feature scaling calculation]** Sizes range 1200–2900 ft². Min-max scale 2200. Which scaling would one outlier of 30,000 ft² distort more?
    - **Answer:** (2200 − 1200)/1700 = 0.588. Min-max is distorted more by the outlier; standardization is less affected.
    - Concept: L3 p. 69.

31. **[T/F + why]** "Feature scaling changes the minimum value of the linear-regression cost and is required for the normal equation."
    - **False.** It mainly speeds up GD convergence by making the contours rounder. The normal equation does not need it.
    - Concept: the purpose of scaling.

32. **[Evaluation, single choice]** You train on 100% of your data and report the training error as the expected performance on new beams. The main problem is: (A) J_train is likely lower than the generalization error (B) J_train is always higher (C) the cost is non-convex (D) α is too large.
    - **Answer: A.**
    - Concept: L5 p. 13.

---

## Appendix A. Slide errata and transcript errors (the app must not copy these)

**Lecture 3:**

1. **L3 p. 62**: "m training examples (x^(1), y^(1)), …, (x^(n), y^(n)) with n features". The last pair should be (x^(m), y^(m)).
2. **L3 p. 63**: X is 4 × 5 (m = 4 examples, 5 parameters), so **XᵀX is singular** (rank 4, cond ≈ 10¹⁹). θ = (XᵀX)⁻¹Xᵀy does not exist for this data. Mei (S03 ~11–12 min) said θ "can get four numbers: theta zero, theta one, theta two, theta three", but there are 5 (θ₀…θ₄).
3. **L3 p. 70**: y = θ₀ + θ₁x + **θ₁**x² and y = θ₀ + θ₁x + **θ₁**√x. The second coefficient should be θ₂.
4. **L3 p. 72**: "How to find the parameters θ₀ and θ₁" after the multivariate model. It should say θ (θ₀…θₙ).
5. **L3 p. 69**: standardization uses u_i (mean) and an unsubscripted σ. Write μ_i and σ_i; population vs sample σ is unspecified. "Does not follow Gaussian distribution" means "does not assume a Gaussian".
6. **L3 p. 58**: the x = and θ = vectors are blank in the PDF (animation/handwritten).

**Lecture 4:**

7. **L4 p. 4**: the threshold on the slide is **0.2**, while Gao said 0.5 orally (S03 ~42 min).
8. **L4 p. 5**: shows "h_θ(x) = θᵀx" (the g( ) is missing, probably animated). The correct form is h_θ(x) = g(θᵀx).
9. **L4 p. 6 / transcript**: P(not damaged) = 1 − 0.047 = **0.953**. The transcript says "0.53".
10. **L4 p. 9**: the plot does not label which symbol is y = 1. With θ = [−20, 1, 5], y = 1 is the region x₁ + 5x₂ ≥ 20 (the red circles). On p. 8, × marks y = 1. The symbol meaning is inconsistent across slides.
11. **L4 p. 10**: option D label typo "y = 0`".
12. **L4 pp. 15–16**: J(θ) = **1/(2m)** Σ cost(…). It should be **1/m** (p. 17 and onward use 1/m).
13. **L4 pp. 15–16**: the inset plot is f(x) = log(x) (negative values), not the cost −log(h). The axes for the cost curves are blank (drawn live).
14. **L4 p. 19**: "J(θ) = **−**(1/m)Σ cost(h_θ(x^(i)), y^(i)) = −(1/m)Σ[y log h + (1−y) log(1−h)]". The first expression has a spurious minus sign, because cost already contains the minus. It should be J = (1/m)Σcost = −(1/m)Σ[…].
15. **L4 pp. 19–23**: the title "Gradient **decent**" should be "descent".
16. **L4 p. 24**: "No need to manually pick" is missing its object (α, the learning rate).
17. **L4 pp. 29–31**: the softmax denominator reuses j (Σ_{j=1}^K e^(θ_jᵀx)) while j is also the numerator index. Use k.
18. **L4 p. 31**: "Logistic regression requires multiple independent classifiers" means **one-vs-all** with logistic classifiers.
19. **L4 p. 38**:
    - The linear J places λΣθ_j² **inside** the sum over i, i.e. (1/2m)Σᵢ[(h−y)² + λΣθ_j²], which multiplies the penalty by m. The correct form is (1/2m)[Σᵢ(h−y)² + λΣ_jθ_j²] (as on p. 39).
    - The logistic penalty is written (λ/2m)Σ_{**n=1**}^{**m**}θ_j². It should be Σ_{j=1}^{n}θ_j².
20. **L4 p. 42 / p. 45**: the line "θ_j := θ_j − α(1/m)Σ(h−y)x_j^(i) (j = 1…n)" is missing the regularization term **+ (λ/m)θ_j** inside the bracket. Only the final combined line θ_j(1 − αλ/m) − … is correct.
21. **L4 p. 42**: the side note "λ < m ⇒ (1 − αλ/m) < 1" is imprecise. (1 − αλ/m) < 1 holds for any α, λ > 0; the useful condition is 0 < 1 − αλ/m, i.e. αλ < m.
22. **L4 p. 44**: titled "Regularized logistic regression", but the displayed J has **no regularization term**. It should add (λ/2m)Σ_{j=1}^{n}θ_j².
23. **L4 p. 43**: XᵀY uses a capital Y while y is defined lowercase. The 4 × 4 diag matrix is an n = 3 example.

**Lecture 5:**

24. **L5 p. 11**: J_test uses m and x^(i), y^(i). It should use m_test and x_test^(i), y_test^(i) (as on p. 17).
25. **L5 p. 12**: J_test(logistic) = −(1/m_test)Σ[y log h + (1−y) **log h**]. The second log must be **log(1 − h)**.
26. **L5 p. 9**: the red note says "failing to generalize new examples **in** training set". It should be "not in the training set".
27. **L5 p. 13**: overlapping text "θ₀, θ₁, …, θ₄" and "J(θ)" (layout).

**Transcript / oral slips:**

28. S04 00:00: "linear regression model is used for binary classification" should be logistic regression.
29. S04 ~40 min: "increase the model size" should be **decrease** (L4 p. 36).
30. S04 ~57 min: "theta zero we started as a constant, we don't need to update theta zero". Correct statement: θ₀ **is updated** (normal GD step) but is **not regularized / not shrunk**.
31. S04 1:39:40: "the option B about gradient descent" refers to option **D**.
32. S03 ~1:04: "So the answer should be six" means **A** (boundary x₁ = 6).
33. S03 ~28 min: Mei calls feature mapping (x², √x) "more generally called kernel method". Gao (S03 ~1:10) also calls x₃ = x₁² + x₂² "the kernel". This is loose usage: it is explicit feature mapping, and the kernel trick proper comes with SVM. The app should say "feature mapping (called 'kernel' in class)".
34. S03 tree-presentation numbers are inconsistent as transcribed ("R² of 0.36… capture 58%").

---

## Appendix B. Errors found in the `estudio/` notes

**S03 (`03 - 2026-09-18 - Logistic Regression/estudio/`):**

1. resumen: "The class ended with student presentations on LLMs and tree-based models".
   - The presentations were **in the middle** (1:17–1:48), followed by the cost-function part and the quiz.
   - There were **four**: LLMs, trees/RF, **semi-supervised learning** and **explainable AI**. Two are omitted.
2. resumen / quiz Q8: "repeated as an important warning" and "This was repeated as a key warning in class" (about log-loss). This emphasis is invented; Gao explained it once with the plots.
3. resumen: "A quiz was solved showing numerically how cost grows **exponentially**". Wrong: −log grows logarithmically (unbounded as h → 0), not exponentially.
4. resumen: "The professor and the **invited instructor** emphasized…". Gao is the co-instructor listed on the slides, not an invited speaker. Also, the "raise the threshold to be more conservative" remark came from a **student** (57:30), not an instructor.
5. resumen: it says Mei "clarified that in linear regression there is no problem of local minima" in reply to "combining methods or using mini-batches". The local-minimum answer was for the combine question (19:26). The mini-batch exchange (20:01–20:51) is a separate, largely unintelligible answer.
6. Missing: no mention that L3 p. 63's normal-equation data is singular, nor of the slide 1/(2m) cost error.
7. glosario "Log-odds (logit)": fine. "Softmax… generalizes the sigmoid": fine, but softmax was only mentioned in S03 (Mei's answer); its treatment was in S04.

**S04 (`04 - 2026-09-25 - Practical Tips for Machine Learning/estudio/`):**

8. resumen: "The class closed with student presentations…". Wrong: the presentations were at 1:14–1:39, and Gao then lectured L5 pp. 1–13 until the end.
9. resumen: "The problem of selecting polynomial degree using the test set… motivates… validation set" and the quiz Q5 / flashcards on the cross-validation set. **Not taught in S04**: the lecture stopped at L5 p. 13 ("the rest of it I will give to the next lecture"). The content is on L5 pp. 14–15 (taught in S05).
10. resumen: "emphasizing that there is no single recipe: the choice depends on whether the problem is high bias or high variance". Bias/variance was **not mentioned** in S04. The glossary entries "High bias" / "High variance" are not from S04.
11. resumen / quiz Q4 / flashcard: "Option (d)… was discarded by clarifying that convergence depends on the chosen learning rate, not λ". Partly right, but oversimplified.
    - Gao first said the regularization term "will not affect the converge", and only after the break (1:39:40) added that convergence depends on α. She called it "option B" by mistake.
    - With a fixed α, λ = 10¹⁰ makes the shrink factor hugely negative and GD would diverge. The estudio problem 3 itself computes 1 − 2×10⁷ but then says the model underfits "regardless of gradient descent convergence". The nuance should be stated (§4).
12. resumen: the regularization section embeds L5 p. 8 with the caption "left plot has greater data variability and the right plot shows a more linear and concentrated trend". Wrong slide and wrong description: the two plots on L5 p. 8 are identical blank data plots ("Which model is better?").
13. quiz Q6: "The professor explicitly stated these strategies [early stopping, reducing model size, reducing features] are conceptually similar". She said "decrease the model size" is similar to the previous item (feature reduction), not early stopping.
14. quiz Q8: "outliers in engineering datasets (e.g., beam deflection)". The outlier discussion was about the logistic-regression overfitting plot, not beam deflection.
15. Pending tasks: the students "recommend practicing" the derivation. Gao only said "if you're interested, you can do a calculation by yourself", and that it won't be in the final. Acceptable, but the key fact is "**not in the final exam**", which the resumen states only parenthetically.
16. glosario "Regularization" formula J = (1/2m)Σ(h−y)² + λΣθ_j² omits the 1/(2m) factor on the penalty and the j = 1 start.
17. problemas 1, 2, 3, 5: numerically correct (verified: 0.852 / −0.148; 0.260 / 0.388 / 0.351; 0.99; derivation OK). Problem 4 (J_cv model selection) uses content not taught in S04.
