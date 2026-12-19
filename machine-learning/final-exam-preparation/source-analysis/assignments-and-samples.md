# CIV E 779 Final Exam: Sample Questions and Assignments (source analysis, report 1)

Course: CIV E 779 Machine Learning for Engineers, Fall 2026, University of Alberta. Instructors: Dr. Qipei (Gavin) Mei and Yuezhen Gao.
Sources:
- `files/final-exam-sample-questions/CIV E 779 - Final Exam - Sample Questions.pdf` (46 slides). I read every page as an image. Red text, check marks and handwriting are the instructors' answers and notes.
- `files/assigments/*.pdf`, assignment statements A1 to A6.

Every number below was checked in Python (scripts `verify_samples.py` and `verify_assign.py` in the session scratchpad, not in the repo). Where a slide is wrong, this report says so. **The app must use the corrected values, never the slide typos.**

Notation follows the course: m = number of examples, n = number of features, x^(i), y^(i), θ, h_θ(x), J(θ), α, λ, g(z) = sigmoid, a^(l), Θ^(l), δ, C, f (kernel features), l^(i) (landmarks), c^(i), μ_k, U_reduce, z^(i), S_ii, Q(s,a), γ, ε. log means the natural logarithm.

---

## 0. What the sample deck shows about the exam

### 0.1 Topics and their share
The deck has 46 slides: 1 title slide, 40 content slides, and slides 42 to 46, which repeat slides 37 to 41 exactly. Shares are by unique content slide (40):

| Block | Topic | Slides | Count | Share |
|---|---|---|---|---|
| Classical supervised | Linear regression | 2, 3 | 2 | 5% |
| | Logistic regression | 4, 5 | 2 | 5% |
| | Regularization | 6 | 1 | 2.5% |
| | Softmax / multi-class | 7 | 1 | 2.5% |
| | Bias / variance diagnosis | 8, 9, 10 | 3 | 7.5% |
| | SVM and kernels | 11, 12, 13, 14, 15 | 5 | 12.5% |
| Neural networks / DL | Forward propagation and logic gates | 16, 17, 18, 19 | 4 | 10% |
| | Backpropagation (worked example) | 20, 21, 22, 23 | 4 | 10% |
| | CNN (correlation, convolution, output size, multi-channel) | 24 to 28 | 5 | 12.5% |
| Unsupervised | Unsupervised learning / k-means | 29 to 32 | 4 | 10% |
| | PCA | 33 to 36 | 4 | 10% |
| RL | Q-learning | 37 to 41 (repeated 42 to 46) | 5 | 12.5% |

By block: classical supervised 35%, NN/DL 32.5%, unsupervised 20%, RL 12.5%. **Nothing** on LLMs (lecture 12), evaluation metrics (precision, recall, F1, R², RMSE), gradient descent as a standalone topic, feature scaling, GMM, dropout or pooling.

### 0.2 Question formats
The deck has about 33 distinct question items:
- **Numeric by hand: 18 items (about 55%).** Normal equation, logistic cost, softmax, ‖θ‖ from projections, 3-point SVM, kernel prediction, forward pass, 3 logic-gate tables, backprop, cross-correlation, convolution, output size, 3-channel convolution, PCA, Q-learning.
- **Conceptual multiple choice: 12 items (about 36%).** 1 T/F with "Why?", 5 single-choice, 4 select-all ("Check all that apply"), 1 figure-choice (decision boundary), plus 1 figure diagnosis (k-means cost curve).
- **Diagnosis with short justification: 3 items (9%).** Bias/variance from train, dev and target error.

### 0.3 Typical numbers
Numbers are small and friendly:
- Small integers in 2D. A 5×5 image with a 3×3 mask; 3 SVM points; 6 PCA points with zero mean; θ = [6, −1, 0].
- Sigmoid arguments that are multiples of 10 (±10, ±30), where g ≈ 0 or 1.
- Probabilities such as 0.8.
- Percentages 5 / 6 / 15 / 16 / 30 %.
- α = 1, γ = 0.8 and rewards 0 / 100 in Q-learning.
- λ = 10^10 as an edge case.

The heaviest calculations (normal equation with values near 2,400; 2×2 eigen decomposition; backprop to 4 decimals) need a scientific calculator but take less than 5 minutes when organised. The instructors wrote "You can use whatever way to calculate (XᵀX)⁻¹Xᵀy", so any correct method is accepted.

### 0.4 Hand-calculation skills required
1. Invert a 2×2 matrix, or use the centred formulas for slope and intercept.
2. Evaluate sigmoid and exp, and the natural log (cost values).
3. Do a dot product with the bias x0 = 1 prepended.
4. Run a two-layer forward pass.
5. Apply one chain-rule step: δ = (a − y)·a(1 − a), ∂J/∂w = δ·a_prev, then one gradient update w ← w − α∂J/∂w.
6. Compute a 3×3 window sum, and know when to flip the kernel (convolution) and when not to (cross-correlation).
7. Use the output-size formula.
8. Compute a multi-channel convolution plus bias.
9. Find a 2×2 covariance, its eigenvalues (characteristic polynomial) and eigenvector, the projection Z = XU_reduce, and the reconstruction.
10. Solve the hard-margin SVM from 2 support vectors (w ∥ P3 − P1, constraints θᵀx = ±1).
11. Do Q-table updates with α = 1.

### 0.5 Where the deck asks "why"
- Slide 2 says "Answer: False. **Why?**". The expected justification is that the squared-error cost of linear regression is convex.
- Slides 8 to 10 ask "What kind of problem is this? **Would adding more training data help significantly?**" The answer needs reasoning: bias = training error compared with the target; variance = dev − train gap.
- Slides 31 and 32 (k-means) ask the student to explain an observation ("What can you conclude?").
- The handwriting on slides 11, 12 and 13 shows a derivation, not just the result. Expect to justify how an answer was reached, not only to select it.

### 0.6 Where the questions come from
Many conceptual items are copied word for word from Andrew Ng's Coursera *Machine Learning* quizzes: slides 6, 11, 12, 15, 29 to 34 and 36. The numerical examples cite web sources on the slides:
- Slide 13: Stanford IR book.
- Slides 20 to 23: mattmazur.com backprop example.
- Slides 24 to 25: UNR CS485 image filtering.
- Slide 26: neurohive VGG16.
- Slides 37 to 41: the classic "rooms A to F, goal F" Q-learning tutorial.
- Slide 3 is a UK A-level statistics item.

The lecture said the exam will be "something similar, but it won't be the same question". So expect the same structures with new numbers or contexts.

---

## 1. Sample deck, slide by slide

Tag legend. **Format:** TF+why, SC (single choice), SA (select all), NUM (numeric by hand), FIG (figure choice or figure interpretation), DIAG (diagnosis with short justification). **Operation:** recall, apply formula, interpret figure, diagnose, compare, derive, edge case.

### Slide 1: Title
"CIV E 779: Machine Learning for Engineers. Sample Questions. Qipei Mei, PhD, Yuezhen Gao, Msc."

### Slide 2: Linear regression, local optima (TF+why; recall + explain)
**Statement:** "We can get multiple local optimum solutions if we solve a linear regression problem by minimizing the sum of squared errors using gradient descent. • True • False"
**Instructors' answer:** "Answer: False. Why?"
**Solution:**
- J(θ) = (1/2m)Σ(θᵀx^(i) − y^(i))² is a quadratic function of θ with Hessian XᵀX/m, which is positive semidefinite. So J is **convex**, a single "bowl".
- Every local minimum is the global minimum. Gradient descent with a suitable α converges to it.
- If the features are linearly dependent, XᵀX is singular and there is a flat valley of θ values with the **same** minimal cost. These are all global minima, not distinct local optima.
- A too-large α makes gradient descent diverge, but that is not a local optimum either.

**Concept:** convexity of the MSE cost for linear models.
**Trick:** students mix this up with neural networks and k-means, which do have local optima, and with logistic regression trained with MSE, which is non-convex.

### Slide 3: Linear regression, normal equation (NUM; apply formula)
**Statement:** "The table shows data on the number of visitors to the UK in a month, v (1000s), and the amount of money they spent, m (£ millions), for each of 8 months.

| v | 2450 | 2480 | 2540 | 2420 | 2350 | 2290 | 2400 | 2460 |
|---|---|---|---|---|---|---|---|---|
| m | 1370 | 1350 | 1400 | 1330 | 1270 | 1210 | 1330 | 1350 |

1) Find the parameters for the model using normal equation."

**Instructors' answer:** "m = −467 + 0.74v. You can use whatever way to calculate (XᵀX)⁻¹Xᵀy."

**Solution (verified):**
- XᵀX = [[8, 19390], [19390, 47039100]]; Xᵀy = [10610, 25747500].
- det = 8·47039100 − 19390² = 340700.
- (XᵀX)⁻¹ = (1/340700)·[[47039100, −19390], [−19390, 8]].
- θ1 = (−19390·10610 + 8·25747500)/340700 = 252100/340700 = **0.73995**.
- θ0 = (47039100·10610 − 19390·25747500)/340700 = −159174000/340700 = **−467.20**.
- Easier by hand (same result): v̄ = 2423.75, m̄ = 1326.25, Sxx = Σ(v − v̄)² = 42587.5, Sxy = 31512.5. Then θ1 = Sxy/Sxx = 0.73995 and θ0 = m̄ − θ1·v̄ = −467.20.
- R² = 0.926 (not asked).

**Verified:** m = −467.20 + 0.73995v. The slide's answer is correct.
**Concept:** normal equation θ = (XᵀX)⁻¹Xᵀy with the column of ones.
**Trick:** forgetting the column of ones gives a model through the origin. Large numbers cause catastrophic cancellation on a calculator; centring avoids it. Rounding θ1 to 0.74 changes predictions by about 0.3 (at v = 2400: 1309.0 rounded vs 1308.68 exact).

### Slide 4: Quiz, logistic decision boundary (FIG; apply + interpret)
**Statement:** "Consider a logistic regression model with two features. Suppose x = [1, x1, x2]ᵀ and θ = [6, −1, 0]ᵀ. Which one below shows the correct decision boundary?"
- A. vertical line at x1 = 6, "y = 1" on the left, "y = 0" on the right.
- B. vertical line at x1 = 6, "y = 0" left, "y = 1" right.
- C. horizontal line at x2 = 6, "y = 0" above, "y = 1" below.
- D. horizontal line at x2 = 6, "y = 1" above, "y = 0" below.

**Instructors' answer:** the slide's own explanation: "θᵀx = 0 … 1 × 6 − x1 + 0 = 0, x1 = 6 … When θᵀx < 0 ⇒ y = 0; θᵀx ≥ 0 ⇒ y = 1 … x1 > 6 ⇒ y = 0; x1 ≤ 6 ⇒ y = 1". **Answer: A.**
**Solution:** boundary θᵀx = 6 − x1 = 0, so the line is x1 = 6, vertical because θ2 = 0. The side with y = 1 is where 6 − x1 ≥ 0, that is x1 ≤ 6 (left).
**Concept:** h = g(θᵀx) ≥ 0.5 ⇔ θᵀx ≥ 0.
**Trick:** the negative coefficient flips the side, so B is the mirror distractor. A zero θ2 means a vertical line; C and D test whether the student confuses which axis.
**Typo:** option D reads "y = 0`" (stray backtick).

### Slide 5: Logistic regression cost values (NUM; apply formula + edge case)
**Statement:** "cost(h_θ(x), y) = −y log(h_θ(x)) − (1 − y) log(1 − h_θ(x)).
- For a training example that has a label y = 1, the prediction h_θ(x) = 0, what is the cost function?
- For a training example that has a label y = 0, the prediction h_θ(x) = 0, what is the cost function?
- For a training example that has a label y = 1, the prediction h_θ(x) = 0.8, what is the cost function?"

**Instructors' answer:** "1. cost = −1 × log 0 = ∞. 2. cost = −1 × log 1 = 0. 3. cost = −1 × log 0.8 = 0.223."
**Verified:** −ln 0.8 = 0.2231. With log10 the result would be 0.0969, so the course uses the **natural log**.
**Concept:** cross-entropy (log) loss. A confident wrong prediction costs infinitely much; a correct confident prediction costs 0.
**Trick:** pick the active term from the label. Use the log base consistently. Recognise log 0 → ∞.

### Slide 6: Regularization with huge λ (SC; edge case / predict effect)
**Statement:** "In regularized linear regression, we choose θ to minimize J(θ) = (1/2m)[Σ_{i=1}^m (h_θ(x^(i)) − y^(i))² + λ Σ_{j=1}^n θ_j²]. What if λ is set to an extremely large value (perhaps for too large for our problem, say λ = 10^10)?
- a) Algorithm works fine; setting λ to be very large can't hurt it
- b) Algorithm fails to eliminate overfitting.
- c) Fails to fit even training data well
- d) Gradient descent will fail to converge."

**Instructors' answer:** "Answer: C".
**Solution:** the penalty dominates, so θ1…θn → 0 and h_θ(x) ≈ θ0, a flat line at the mean of y. θ0 is not penalised because the sum starts at j = 1. The result is underfitting (high bias), even on the training set.
**Concept:** the regularization trade-off; λ → ∞ gives underfitting.
**Trick and caveat:** (a) and (b) are opposite-direction distractors. (d) *can* happen in practice: the gradient descent update θ_j := θ_j(1 − αλ/m) − … diverges if αλ/m > 2 with a fixed α. The intended answer (from Ng's quiz) is still C. Avoid writing new questions where both readings are defensible.
**Typo:** "perhaps for too large" should be "perhaps far too large".

### Slide 7: Softmax example (NUM; apply formula)
**Statement:** "P(y = j | x; θ1, θ2, …, θK) = e^{θjᵀx} / Σ_{j=1}^K e^{θjᵀx}. [Top right: P(y = 1|x; θ1, θ2) = e^{θ1ᵀx}/(e^{θ1ᵀx} + e^{θ2ᵀx}).] For a multi-class classification problem, the input features x1 and x2 are 0.3 and 0.4, the parameters for three classes are θ1 = [1, 2, 3], θ2 = [−1, 1, 2], θ3 = [3, 0, 1],"
**Instructors' worked answer:**
- x = [1, 0.3, 0.4].
- θ1ᵀx = 2.8, θ2ᵀx = 0.1, θ3ᵀx = 3.4.
- P(y = 1) = e^2.8/(e^2.8 + e^0.1 + e^3.4) = 0.35; P(y = 2) = 0.023; P(y = 3) = 0.63.

**Verified:** z = [2.8, 0.1, 3.4]; p = [0.3461, 0.0233, 0.6306] (sum 1). The predicted class is 3.
**Concept:** softmax normalisation. With K = 2, softmax reduces to the sigmoid of (θ1 − θ2)ᵀx.
**Trick:** prepend x0 = 1 (θ's first entry is the bias). Exponentiate before normalising, not after.

### Slides 8, 9, 10: Variance / bias diagnosis, "bridge type classifier" (DIAG; diagnose)
**Common statement:** "Suppose you are building a bridge type classifier. Your target error is 5%. Right now, your training set has an error rate of X%, and your dev set has an error rate of Y%. What kind of problem is this? Would adding more training data help significantly?"

| Slide | Train | Dev | Instructors' answer (typed) | Bias (train − target) | Variance (dev − train) | More data helps? |
|---|---|---|---|---|---|---|
| 8 | 15% | 16% | "It is a high bias problem … 15% … bias … 1% worse … variance" | 10 pts (high) | 1 pt (low) | **No.** The curves have already converged (handwritten learning curve: train and dev plateau together). Fix bias: bigger model, more features, less regularization. |
| 9 | 6% | 16% | "It is a high variance problem … 6% … 10% worse on the dev set" | 1 pt (low) | 10 pts (high) | **Yes, likely** (handwritten: a gap that narrows with m), plus regularization or a simpler model. |
| 10 | 15% | 30% | "The classifier has both high bias and high variance … 15% … 15% worse" | 10 pts | 15 pts | Only for the variance part. Fix bias first (more data does not lower the 15% training error). |

**Concept:** informal decomposition (Ng, *ML Yearning*): bias ≈ training error, judged against the target or optimal error; variance ≈ dev − train.
**Trick:** "high" is judged **against the target (5%)**, not in absolute terms. A training error of 6% is "low bias" here. The second question ("more data?") is not answered in the typed text, so the app must supply it.
**Note:** the typed text calls the training error itself "bias" (15%). Strictly, the *avoidable* bias is 15 − 5 = 10 percentage points.

### Slide 11: SVM, equivalence of C and λ (SC; derive / compare)
**Statement:** "Consider the following minimization problems:
1. min_θ (1/m)[Σ y^(i) cost1(θᵀx^(i)) + (1 − y^(i)) cost0(θᵀx^(i))] + (λ/2m) Σ_{j=1}^n θ_j²
2. min_θ C[Σ y^(i) cost1(θᵀx^(i)) + (1 − y^(i)) cost0(θᵀx^(i))] + (1/2) Σ_{j=1}^n θ_j²

These two optimization problems will give the same value of θ (i.e., the same value of θ gives the optimal solution to both problems) if: a. C = λ b. C = −λ c. C = 1/λ d. C = 2/λ"

**Instructors' answer (handwritten):** they cross out the 1/m factors, write "λC/2 = 1/2" and "C = 1/λ". **Answer: c.**
**Solution:** multiplying an objective by a positive constant does not change its argmin.
- (1)×m gives Σ… + (λ/2)Σθ².
- (2)÷C gives Σ… + (1/(2C))Σθ².
- These are equal when λ/2 = 1/(2C), so C = 1/λ.

**Concept:** C acts like 1/λ. Large C means weak regularization (low bias, high variance).
**Trick:** m is irrelevant. C = 2/λ is the distractor for a student who forgets the 1/2.

### Slide 12: SVM, ‖θ‖ from projections (SC from figure + NUM; interpret figure)
**Statement:** "The SVM optimization problem we used is: min_θ (1/2)Σ_{j=1}^n θ_j² s.t. ‖θ‖·p^(i) ≥ 1 if y^(i) = 1; ‖θ‖·p^(i) ≤ −1 if y^(i) = 0, where p^(i) is the (signed - positive or negative) projection of x^(i) onto θ. Consider the training set above. At the optimal value of θ, what is ‖θ‖? A. 1/4 B. 1/2 C. 1 C. 2"
**Figure:** negatives (o) at x1 ≈ −2 and −3; positives (×) at x1 = 2 and 3. The optimal θ points along the x1 axis, so the boundary is the x2 axis (θ0 = 0).
**Instructors' answer (handwritten):** "‖θ‖·p ≥ 1, ‖θ‖·p = 1, p = 2, ‖θ‖·2 = 1, ‖θ‖ = 1/2"; and on the negative side "‖θ‖·p^(1) = −1, p^(1) = −2, ‖θ‖ = 1/2". **Answer: B.**
**Concept:** SVM as large-margin classifier. Minimising ‖θ‖ means maximising the projections; the margin is 1/‖θ‖ = 2 on each side.
**Trick:** use the **closest** points (support vectors), not the farthest. The projection formulation assumes θ0 = 0.
**Error:** two options are labelled "C." (C. 1 and C. 2). The second should be "D. 2".

### Slide 13: SVM by hand with 3 points (NUM / derive)
**Statement:** "Given three data points P1(1,1), P2(2,0), P3(2,3) where P3 is in one class and the remaining are in the other. Find the SVM model for classification."
**Instructors' worked answer:**
- "By definition, min (1/2)‖θ‖² s.t. θᵀx ≥ 1, if y = 1; θᵀx ≤ −1, if y = −1."
- "∴ θ = (b, a, 2a) ⇒ b + a x1 + 2a x2"
- "θᵀx^(P3) = 1: b + a×2 + 2a×3 = 1"
- "θᵀx^(P1) = −1: b + a + 2a×1 = −1"
- "⇒ a = 2/5, b = −11/5 ⇒ θᵀx = −11/5 + (2/5)x1 + (4/5)x2"
- Geometric check: "with P4(1.5, 2): (x2 − 2)/(x1 − 1.5) = −1/2 → 2x1 + 4x2 − 11 = 0" (handwriting also gives 4x1 + 8x2 − 22 = 0, and both lines are crossed out).
- Handwritten final: "θ0 = −11/3, θ1 = 2/5, θ3 = 4/5".

**Verified:**
- θ = (−11/5, 2/5, 4/5) gives θᵀP1 = −1, θᵀP3 = +1 and θᵀP2 = −1.4 (P2 lies outside the margin, so it is not a support vector).
- A numerical QP (scipy) gives θ = (−2.2, 0.4, 0.8) exactly.
- ‖w‖ = ‖(0.4, 0.8)‖ = 0.8944. Total margin width 2/‖w‖ = √5 = 2.236 = |P3 − P1|; half-margin 1.118.
- The boundary 2x1 + 4x2 − 11 = 0 passes through the midpoint P4(1.5, 2).

**Why w ∥ (1, 2):** the support vectors are P1 and P3, so the optimal w is parallel to P3 − P1 = (1, 2).
**Why the geometric lines are crossed out (interpretation):** 2x1 + 4x2 − 11 = 0 and 4x1 + 8x2 − 22 = 0 describe the same **boundary**, but the SVM θ is fixed by the **functional margin** θᵀx = ±1 at the support vectors. That gives (2x1 + 4x2 − 11)/5.
**Errors in the handwriting:**
1. "θ0 = −11/3" is a slip for **−11/5**. With −11/3, θᵀP3 = −0.47, which breaks the constraint.
2. "θ3 = 4/5" should be **θ2**.

The slide also mixes label conventions: y ∈ {1, −1} here versus y ∈ {1, 0} on slide 12.
**Trick:** identify the support vectors first (P2 is farther away). Scale θ so the support vectors give exactly ±1.

### Slide 14: SVM kernels, landmark prediction (NUM + FIG; apply)
**Statement:** three landmarks l^(1), l^(2), l^(3) in the (x1, x2) plane. "Predict "1" when θ0 + θ1 f1 + θ2 f2 + θ3 f3 ≥ 0". Handwritten: "θ0 = −0.5, θ1 = 1, θ2 = 1, θ3 = 0". Points P, Q, R are near l^(1), l^(2) and l^(3).
**Worked answer:**
- "P: y = −0.5 + 0.9 × 1 + 0 + 0 = 0.4 > 0"
- "Q: y = −0.5 + 0 + 0.9 + 0 = 0.4 > 0"
- "R: y = −0.5 + 0 + 0 + 0 × 0.9 = −0.5 < 0"

**Verified:** 0.4, 0.4 and −0.5. P and Q are predicted 1; R is predicted 0. A point far from all landmarks gets −0.5, so it is predicted 0.
**Concept:** f_i = exp(−‖x − l^(i)‖²/(2σ²)), about 1 near the landmark and about 0 far away. The resulting boundary is nonlinear (handwritten o/× sketch).
**Trick:** a point next to a landmark whose θ is 0 is still predicted 0 (θ0 < 0). Variants could change σ (wider or narrower regions) or ask for f by hand.

### Slide 15: Choosing kernel and C, σ² (SC; recall procedure)
**Statement:** "Suppose you are trying to decide among a few different choices of kernel and are also choosing parameters such as C, σ², etc. How should you make the choice?
- A. Choose whatever performs best on the training data
- B. Choose whatever performs best on the cross-validation data
- C. Choose whatever performs best on the test data
- D. Choose whatever gives the largest SVM margin"

**Instructors' answer:** B (underlined in orange). The handwritten sketch shows an outlier × among the o's with a separating line, illustrating overfitting to training points.
**Concept:** hyperparameters are tuned on the validation (CV) set; the test set is used only once for the final estimate.
**Trick:** C is the "leakage" distractor; D sounds SVM-specific but is not a selection criterion (the margin is always largest with small C).

### Slide 16: Neural network forward propagation (NUM; apply)
**Statement:** a 3-3-1 network (x1, x2, x3 → a1^(2), a2^(2), a3^(2) → a1^(3) → h_Θ(x)).
- x = (1, 2, 3)ᵀ
- Θ^(1) = [[0.5, 0.1, 0, −0.3], [0.8, 0.2, −0.3, 0], [0, 0.4, 0.6, −0.5]]
- Θ^(2) = (0.4, 0.2, 0.3, 0.5)

**Worked answer:**
- "a1^(2) = g(0.5×1 + 0.1×1 + 0×2 − 0.3×3) = g(−0.3) = 0.426"
- "a2^(2) = g(0.8×1 + 0.2×1 + (−0.3)×2 − 0×3) = g(0.4) = 0.599"
- "a3^(2) = g(0×1 + 0.4×1 + 0.6×2 − 0.5×3) = g(0.1) = 0.525"
- "h = a1^(3) = g(0.4×1 + 0.2×0.426 + 0.3×0.599 + 0.5×0.525) = g(0.9274) = 0.717"

**Verified:** z^(2) = (−0.3, 0.4, 0.1); a^(2) = (0.4256, 0.5987, 0.5250). z^(3) = 0.9272 exact (0.9274 with rounded a^(2)). **h = 0.7165 ≈ 0.717.** The red marks on the slide point at the missing bias: x must be extended to (1, 1, 2, 3), and the first column of Θ holds the bias weights.
**Trick:** prepend the bias unit at **every** layer, including a0^(2) = 1. Θ^(l) has size s_{l+1} × (s_l + 1).

### Slide 17: Simple example, AND (NUM truth table; apply)
**Statement:** "x1, x2 ∈ {0,1}, y = x1 AND x2", weights +1: −30, x1: 20, x2: 20. "h_θ(x) = g(−30×1 + 20x1 + 20x2)". Table: (0,0) g(−30) ≈ 0; (0,1) g(−10) ≈ 0; (1,0) g(−10) ≈ 0; (1,1) "g(10) ≈ 0" (handwritten correction to 1).
**Verified:** g(10) = 0.99995 ≈ **1**. The typed "≈ 0" is a typo, corrected by hand. A handwritten sketch shows the 4 points with a line separating (1,1).
**Concept:** a single sigmoid neuron is a linear classifier and can implement AND, OR and NOT.

### Slide 18: Simple example, OR
**Statement:** weights +1: −10, x1: 20, x2: 20. Table: g(−10) ≈ 0, g(10) ≈ 1, g(10) ≈ 1, g(30) ≈ 1. The typed formula reads "h_θ(x) = g(−30 × 1 + 20x1 + 20x2)", and the handwriting overwrites 30 with "10".
**Error:** the formula should be **g(−10 + 20x1 + 20x2)**. With −30 the formula is AND (verified: (0,1) → 0.00005).

### Slide 19: Simple example, NOT; (NOT x1) AND (NOT x2); XOR
**Statement:** "Negation:" weights +1: 10, x1: −20. "h_Θ(x) = g(10 − 20x1)". Table: x1 = 0 → "g(10) ≈ 1"; x1 = 1 → "g(−10) ≈ 1". Right panel: "(NOT x1) AND (NOT x2)". Handwritten: XOR points with the word "XOR".
**Error:** g(−10) = 0.000045 ≈ **0**, not 1.
**Completion:** (NOT x1) AND (NOT x2) = g(10 − 20x1 − 20x2). XOR / XNOR are **not linearly separable**, so they need a hidden layer: XNOR = OR(AND(x1, x2), NOR(x1, x2)).
**Trick for new questions:** inverse problems ("find weights for NAND": g(30 − 20x1 − 20x2)) and "which gate does this neuron compute?".

### Slides 20 to 23: Neural network training, forward and backward propagation (NUM; apply chain rule)
**Setup (slide 20, from mattmazur.com):**
- Inputs i1 = 0.05, i2 = 0.10.
- Weights w1 = 0.15 (i1→h1), w2 = 0.20 (i2→h1), w3 = 0.25 (i1→h2), w4 = 0.30 (i2→h2), w5 = 0.40 (h1→o1), w6 = 0.45 (h2→o1), w7 = 0.50 (h1→o2), w8 = 0.55 (h2→o2).
- Biases b1 = 0.35, b2 = 0.60. Targets o1 = 0.01, o2 = 0.99. Sigmoid everywhere.

**Slide 21, forward (typed):**
- "Z_h1^(2) = 0.15×0.05 + 0.2×0.1 + 1×0.35 = 0.3375; a_h1 = 0.5933"
- "Z_h2 = 0.3925; a_h2 = 0.5969"
- "Z_o1 = 0.4×0.5933 + 0.45×0.5969 + 1×0.6 = 1.1059; a_o1 = 0.7514"
- "Z_o2 = 1.2249; a_o2 = 0.7729"

**Error:** 0.0075 + 0.02 + 0.35 = **0.3775**, not 0.3375. a = 0.5933 corresponds to 0.3775; g(0.3375) would be 0.5836.

**Slide 22, error and output-layer gradients:**
- "J = ½(0.01 − 0.7514)² + ½(0.99 − 0.7729)² = 0.2984"
- "δ_o1^(3) = (0.7514 − 0.01) × 0.7514 × (1 − 0.7514) = 0.1385"
- "∂J/∂w5 = δ_o1 × a_h1 = 0.1385 × 0.5933 = 0.0822"
- "∂J/∂w6 = 0.1385 × 0.5969 = 0.0827"
- "δ_o2 = (0.7729 − 0.99) × 0.7729 × (1 − 0.7729) = −0.0381"
- "∂J/∂w7 = −0.0381 × 0.5933 = −0.0226"
- "∂J/∂w8 = −0.0381 × 0.5969 = −0.0227"

Handwriting:
- "1 if no activation", next to the a(1 − a) factor: with a linear output, δ = a − t.
- An update example: "α = 0.1, w5 ← w5 − α ∂J/∂w5 = 0.4 − 0.1 × 0.0822".
- The typed ∂J/∂w6 line reads "= a_02^(2) = 0.1385 × 0.5969". The δ factor is missing and was hand-corrected to "δ_01^(3) × a_h2".

**Slide 23, hidden-layer deltas:**
- "δ_h1^(2) = [δ_o1 × w5 + δ_o2 × w7] × a_h1 × (1 − a_h1) = 0.0088"
- "∂J/∂w1 = δ_h1 × 0.05 = 0.00044"; "∂J/∂w2 = δ_h1 × 0.1 = 0.00088"
- "δ_h2 = [δ_o1 × w6 + δ_o2 × w8] × a_h2 × (1 − a_h2) = 0.00995"
- "∂J/∂w3 = δ_h2 × 0.05 = 0.00049"; "∂J/∂w4 = δ_h2 × 0.1 = 0.000995"

**Verified (full precision):**

| Quantity | Value |
|---|---|
| z_h1, a_h1 | 0.3775, 0.59327 |
| z_h2, a_h2 | 0.3925, 0.59688 |
| z_o1, a_o1 | 1.10591, 0.75137 |
| z_o2, a_o2 | 1.22492, 0.77293 |
| J | 0.29837 |
| δ_o1, δ_o2 | 0.138499, −0.038098 |
| ∂J/∂w5, w6, w7, w8 | 0.082167, 0.082668, −0.022603, −0.022740 |
| w5 after one step, α = 0.1 (α = 0.5) | 0.391783 (0.358916) |
| δ_h1, δ_h2 | 0.0087714, 0.0099543 |
| ∂J/∂w1, w2, w3, w4 | 0.00043857, 0.00087714, 0.00049771, 0.00099543 |
| ∂J/∂b2 (shared bias), ∂J/∂b1 | 0.100400, 0.018726 |

The slide's ∂J/∂w3 = 0.00049 is truncated; 0.000498 rounds to **0.00050**. All other slide values are correct.
**Concept:** δ^(L) = (a − y)·g′(z) for squared error with sigmoid output. Hidden δ = (Σ downstream δ·w)·a(1 − a). Gradient = δ × (input to that weight).
**Trick:**
- Use the **old** w5 and w7 when back-propagating to h1. Update weights only after all deltas are computed.
- This example uses squared error. With the course's cross-entropy cost and sigmoid output, δ^(L) = a − y (the a(1 − a) factor cancels). Questions can exploit this difference.

### Slide 24: CNN, cross-correlation (NUM; apply)
**Statement:** "Cross correlation S[f] = w ⊗ f, S[f](m,n) = Σ_{i=−k}^{k} Σ_{j=−k}^{k} w(i,j) f(m + i, n + j)".
- Image (5×5): rows [1 2 3 4 5], [5 4 3 2 1], [1 2 3 4 5], [5 4 3 2 1], [1 2 3 4 5].
- Mask: [[1, 2, 3], [4, 5, 6], [7, 8, 9]].
- Result grid 3×3 with handwritten "122 | 138 | ?". Handwriting: "i ∈ {−1, 0, 1}, j ∈ {−1, 0, 1}", "w(−1,−1) f(2−1, 2−1)", "1×1 + 2×2 + 3×3 + 5×4 + 4×5 + 6×3 + 1×7 + 2×8 + 3×9 =".

**Full verified result (valid, 3×3):**

```
122 137 152
148 133 118
122 137 152
```

**Error:** the handwritten second entry "138" is wrong. The second window [[2,3,4],[4,3,2],[2,3,4]] gives 2 + 6 + 12 + 16 + 15 + 12 + 14 + 24 + 36 = **137**.
**Trick:** cross-correlation slides the mask **without flipping**. This is what CNN libraries call "convolution".

### Slide 25: CNN, convolution (NUM; apply)
**Statement:** "Convolution S[f] = w ∗ f, S[f](m,n) = Σ Σ w(i,j) f(m − i, n − j)", same image and mask. Handwriting:
- "w(−1,−1) f(2−(−1), 2−(−1)) = w(−1,−1) × f(3,3)"
- The flipped mask [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
- "9×1 + 2×8 + 7×3 + 5×6 + 5×4 + 3×4 + 1×3 + 2×2 + 3×1"
- Result "118 | 133 | ".

**Full verified result (valid, 3×3):**

```
118 133 148
152 137 122
118 133 148
```

The 118 and 133 on the slide are correct.
**Trick:** convolution = cross-correlation with the mask rotated 180°. A symmetric mask gives identical results; this mask is not symmetric. For reference, the "same" (zero-padded) outputs are: cross-correlation first row [93, 126, 117, 108, 63]; convolution first row [27, 54, 63, 72, 57].

### Slide 26: CNN output size (NUM; apply formula)
**Statement:** "Output height = floor((Input height + padding height top + padding height bottom − kernel height) / (stride height)) + 1. Output width = floor((Output width + padding width right + padding width left − kernel width) / (stride width)) + 1" (shown with the same 5×5 image).
Handwriting: 5 over "input height", 3 over "kernel height", 1 over "stride", paddings written as 0 then over-written in blue (they appear to be 1s), and "(5 + 0 + 0 − 3)/1 + 1 … = 5".
**Verified:**
- Padding 0: (5 − 3)/1 + 1 = **3**, matching the 3×3 result grids on slides 24 and 25.
- Padding 1 on each side ("same"): (5 + 1 + 1 − 3)/1 + 1 = **5**. The blue overwrite and "= 5" correspond to this case.
- Stride 2, no padding: 2.
- A4 Q10: 7×7, k = 3, s = 1, p = 0 gives 5.

**Error:** the width formula says "**Output** width" where it should say **Input** width.
**Trick:** padding is counted on **both** sides. Keep the floor.

### Slides 27 to 28: Output of a convolutional layer, 3 channels (NUM; apply)
**Statement (slide 27):** "If we have color image with three channels as shown below. The convolutional layer has 3 input channels and 1 output channel. The parameters of the convolutional layer is shown below. Assume we use "same" padding. What is the value of the first row and first column in the output?" Handwritten: "Assume bias term is 1"; channels labelled R, G, B.
- Inputs (zero-padded top-left 3×3 windows): R [[0,0,0],[0,156,155],[0,153,154]]; G [[0,0,0],[0,167,166],[0,164,165]]; B [[0,0,0],[0,163,162],[0,160,161]].
- Kernels: K_R [[−1,−1,1],[0,1,−1],[0,1,1]]; K_G [[1,0,0],[1,−1,−1],[1,0,−1]]; K_B [[0,1,1],[0,1,0],[1,−1,1]].

**Slide 28 answer:** "308 + (−498) + 164 + 1 = −25" (Bias = 1). Handwritten note: "3 input, 2 output".
**Verified with the visible numbers:**
- R: 156 − 155 + 153 + 154 = **308**.
- G: −167 − 166 − 165 = **−498**.
- B: 163 − 160 + 161 = **164**.
- Sum + 1 = **−25**.

**Concept:** each output channel uses one kernel of depth = number of input channels, and the per-channel sums are added together with one bias per output channel. The operation is cross-correlation (no flip).
**Trick and variants:** with 2 output channels (the handwritten note) the layer needs 2 kernels of 3×3×3 plus 2 biases. Parameter count = (3·3·3 + 1)·2 = 56 (28 for one output channel). The typed statement on slide 27 omits the bias value; it was added by hand.
**Typo:** "The parameters … is shown".

### Slide 29: Unsupervised learning (SA; recall)
**Statement:** "Which of the following statement are true? Check all that apply.
- A. In unsupervised learning, the training set is of the form {x^(1), x^(2), …, x^(m)} without labels y^(i)
- B. Clustering is an example of unsupervised learning
- C. In unsupervised learning, you are given an unlabeled dataset and are asked to find "structure" in the data
- D. Clustering is the only unsupervised learning algorithm."

**Instructors' answer:** D is underlined and marked with a red ✗, so **A, B, C** are true.
**Trick:** absolute word "only". PCA, GMM, anomaly detection and autoencoders are also unsupervised.

### Slide 30: K-means notation (SA; interpret notation)
**Statement:** "Suppose you run k-means and after the algorithm converges, you have: c^(1) = 3, c^(2) = 3, c^(3) = 5, …
- A. The third example x^(3) has been assigned to cluster 5
- B. The first and second training examples x^(1) and x^(2) have been assigned to the same cluster
- C. The second and third training examples have been assigned to the same cluster.
- D. Out of all the possible values of k ∈ {1, 2, …, K} the value k = 3 minimizes ‖x^(2) − μ_k‖²"

**Instructors' answer:** ✓ on **A, B, D** ("True" written next to the c values; handwritten "‖x^(2) − μ_3‖²").
**Trick:** c^(i) is the **index** of the closest centroid, so D follows from the assignment step. Here k is a cluster index, not the number of clusters K.
**Typo:** "u_k" for μ_k.

### Slide 31: K-means cost vs iterations (FIG + DIAG / SC)
**Statement:** "Suppose you have implemented k-means and to check that it is running correctly. You plot the cost function J(c^(1), …, c^(m), μ1, …, μk) as a function of the number of iterations. Your plot looks like this: [J(θ) decreasing with bumps, one bump circled]
- A. The learning rate is too large.
- B. The algorithm is working correctly.
- C. The algorithm is working, but k is too large.
- D. It is not possible for the cost function to sometimes increase. There must be a bug in the code."

**Instructors' answer:** not marked with a letter. They circled the increase and drew a monotonically decreasing curve. **Answer: D.**
**Solution:** k-means is coordinate descent. The assignment step minimises J over c with μ fixed, and the update step minimises J over μ with c fixed, so J never increases.
**Trick:** A borrows "learning rate" from gradient descent (k-means has none). The y-axis label "J(θ)" is itself sloppy, because k-means has no θ.

### Slide 32: K-means, k = 3 vs k = 5 (SC / DIAG)
**Statement:** "Suppose you run k-means using k = 3 and k = 5. You find that the cost function J is much higher for k = 5 than for k = 3. What can you conclude?
- A. This is mathematically impossible. There must be a bug in the code.
- B. The correct number of clusters is k = 3
- C. In the run with k = 5, k-means got stuck in a bad local minimum. You should try re-running k-means with multiple random initializations.
- D. In the run with k = 3, k-means got lucky. You should try re-running k-means with k = 3 and different random initializations until it performs no better than with k = 5"

**Instructors' answer:** A, B, D crossed (✗); "got stuck in a bad local minimum" underlined; "Quiz" written. **Answer: C.**
**Solution:** the *global* minimum of J does not increase with K, but each run finds only a local minimum. The fix is multiple random initialisations, keeping the lowest J.
**Trick:** contrast with slide 31. An increase over iterations means a bug; an increase across K means a local optimum. Compare with A5 Q4, "decrease or stay the same as K increases", which is true for the global optimum.

### Slide 33: PCA output (SC; careful reading)
**Statement:** "Suppose we apply dimensionality reduction to a dataset of m examples {x^(1), …, x^(m)}, where x^(i) ∈ ℝⁿ. As a result of this, we will get out:
- A. A lower dimensional dataset {z^(1), …, z^(k)} of k examples where k ≤ n.
- B. A lower dimensional dataset {z^(1), …, z^(k)} of k examples where k > n.
- C. A lower dimensional dataset {z^(1), …, z^(m)} of k examples where z^(i) ∈ ℝᵏ for some value of k and k ≤ n.
- D. A lower dimensional dataset {z^(1), …, z^(m)} of k examples where z^(i) ∈ ℝᵏ for some value of k and k > n."

**Instructors' answer:** ✓ **C**. "PCA" written above; in C and D "k examples" is corrected by hand to "**m** examples"; "k > n" underlined in B and D.
**Error:** the typed options C and D say "of k examples", which should be "of m examples". Without the correction, no option is strictly true.
**Trick:** the number of examples stays m; only the dimension drops to k ≤ n.

### Slide 34: Dimensionality reduction for visualization (SA)
**Statement:** "Suppose you have a dataset {x^(1), …, x^(m)} where x^(i) ∈ ℝⁿ. In order to visualize it, we apply dimensionality reduction and get {z^(1), …, z^(m)} where z^(i) ∈ ℝᵏ is k-dimensional. In a typical setting, which of the following would you expect to be true? Check all that apply.
- A. k > n
- B. k ≤ n
- C. k ≥ 4
- D. k = 2 or k = 3 (since we can plot 2D or 3D data but don't have ways to visualize higher dimensional data)"

**Instructors' answer:** ✓ **B, D**.
**Trick:** B is always true for reduction; D comes from the purpose (visualise).

### Slide 35: PCA example by hand (NUM; apply)
**Statement:** "If we have 6 data points and each data point has two features. How do we perform PCA on it? (−1 −1), (−2 −1), (−3 −2), (1 1), (2 1), (3 2)"
**Instructors' steps:**
1. X (6×2). "Mean of two features are both 0. Do not need to zero-center."
2. "Compute "covariance matrix" C = (1/(6 − 1)) XᵀX = [[5.6, 3.6], [3.6, 2.4]]"
3. "Compute the eigenvectors of C: U = [[0.838, −0.545], [0.545, 0.838]], S = diag(7.9395, 0.0604)"
4. "Keep one principal component, get U_reduce = [0.838, 0.545]ᵀ"
5. "New features Z_new = X U_reduce = [−1.38, −2.22, −3.61, 1.38, 2.22, 3.61]ᵀ"
6. "Reconstruction features X_re = Z_new U_reduceᵀ"

**Verified by hand (characteristic polynomial):**
- λ² − 8λ + (5.6·2.4 − 3.6²) = λ² − 8λ + 0.48 = 0, so λ = (8 ± √61.92)/2 = **7.9395, 0.0605** (numpy: 7.93954, 0.06046; the slide's 0.0604 is truncated).
- Eigenvector for λ1: (5.6 − 7.9395)u1 + 3.6u2 = 0, so u2 = 0.6499u1. Normalising gives u = (0.8385, 0.5449).
- Z = (−1.383, −2.222, −3.605, 1.383, 2.222, 3.605). Using the rounded U gives 3.604; both round to the slide's 3.61.
- Variance retained with k = 1: 7.9395/8 = **99.24%**.
- Reconstruction, first row: −1.383·(0.838, 0.545) = (−1.159, −0.754) versus the original (−1, −1).

**Convention note:** the slide divides by m − 1. Ng's lectures define Σ = (1/m)XᵀX, which gives eigenvalues 6.616 and 0.0504. The eigenvectors, Z and the variance-retained ratio are **identical** either way.
**Sign note:** numpy returns −u. The sign of an eigenvector is arbitrary, so Z flips sign.
**Trick:** mean-centre first, unless the mean is already 0, as here. Order eigenvalues from largest to smallest.

### Slide 36: PCA with k = n (SA; edge case)
**Statement:** "Suppose we run PCA with k = n, so that the dimension of the data is not reduced at all. (This is not useful in practice but is a good thought exercise.) Recall that the percent / fraction of variance retained is given by: Σ_{i=1}^k S_ii / Σ_{i=1}^n S_ii. Which of the following will be true? Check all that apply.
- A. U_reduce will be an n × n matrix
- B. x_approx = x for every example x
- C. The percentage of variance retained will be 100%
- D. We have that Σ_{i=1}^k S_ii / Σ_{i=1}^n S_ii > 1"

**Instructors' answer:** "Answer: ABC". Handwritten U boxes "n×n" vs "n×k"; D underlined.
**Solution:**
- U_reduce = U (n × n, orthogonal), so x_approx = UUᵀx = x.
- The ratio is 1 (100%).
- D is impossible, because the ratio is always ≤ 1.

**Trick:** the impossible-value distractor (a fraction greater than 1).

### Slides 37 to 41 (repeated as 42 to 46): Q-learning, rooms A to F (NUM + interpretation)
**Slide 37, "Modeling Environment":** floor plan with rooms A, B, C, D, E and outside F; graph A↔E, B↔D, B→F (100), E→F (100), F→F (100), F→B, F→E, D↔E, D↔C. "State: room. Action: movement from one room to another room. Target action: Highest Q-value."

**Slide 38:** "Step 1: Initialization Q-table" (shown with Q(B,F) = 100 already filled in), "Step 2: Take an Action", "Step 3: Obtain the Reward", "Step 4: Update Q-table".
- R matrix ("−" = no door): A: E 0; B: D 0, F 100; C: D 0; D: B 0, C 0, E 0; E: A 0, D 0, F 100; F: B 0, E 0, F 100.
- "Q(S_t, A_t) = Q(S_t, A_t) + α(R_t + γ max_a Q(S_{t+1}, a) − Q(S_t, A_t))"
- "Q(S_t, A_t) = R_t + γ max_a Q(S_{t+1}, a) (α = 1, γ = 0.8)"
- "Q(B, F) = R(B, F) + 0.8 · Max(Q(F, B), Q(F, E), Q(F, F)) = 100 + 0.8 · 0 = 100"

**Slide 39:** Q-table with Q(D,B) = 80. "Q(D, B) = R(D, B) + 0.8 · Max(Q(B, D), Q(B, F)) = 0 + 0.8 · Max{0, 100} = 80"
**Slide 40:** same as slide 38 with a different layout.

**Slide 41, "Q-table reach convergence":**
- Q: A: E 400; B: D 320, F 500; C: D 320; D: B 400, C 256, E 400; E: A 320, D 320, F 500; F: B 400, E 400, F 500.
- "Normalization" (÷ 500 × 100): 80; 64, 100; 64; 80, 51, 80; 64, 64, 100; 80, 80, 100.
- "The sequence decision that makes maximum Q-value … eg. C → D → B → F".

**Verified:**
- Q(B,F) = 100 and Q(D,B) = 80. Iterating Q = R + 0.8·max Q(s′, ·) to a fixed point reproduces the converged table exactly.
- Q(F,F) = 100/(1 − 0.8) = 500. Q(D,C) = 0.8·320 = 256, which normalises to 51.2 ≈ 51.
- The greedy path from C is C→D→B→F. **There is a tie:** Q(D,B) = Q(D,E) = 400, so C→D→E→F is equally optimal (hence the slide's "eg.").

**Concept:** with α = 1 (deterministic environment) the update overwrites Q with the Bellman target. γ discounts future reward.
**Tricks:**
- The max is over the actions **available in the next state** only.
- The **order** of updates matters: Q(D,B) = 80 only because Q(B,F) had already been updated. Computing it first gives 0.
- The normalised table is for display; the policy is the same.

**Errors:**
1. "Step 1: Initialization Q-table" shows a table that already contains 100, and 80 on slide 39. A true initialisation is all zeros.
2. Slides 42 to 46 are exact duplicates of slides 37 to 41.

### 1.x Errata summary (the app must never copy these)

| Slide | Error | Correct |
|---|---|---|
| 4 | Option D label "y = 0`" | stray backtick |
| 6 | "perhaps for too large" | "far too large" |
| 12 | Two options labelled "C." | C. 1, D. 2 |
| 13 | Handwritten θ0 = −11/3 | −11/5 |
| 13 | Handwritten "θ3 = 4/5" | θ2 = 4/5 |
| 13 vs 12 | Labels y ∈ {1, −1} vs {1, 0} | state the convention in each question |
| 17 (AND) | g(10) ≈ 0 (typed) | ≈ 1 (hand-corrected) |
| 18 (OR) | Formula g(−30 + 20x1 + 20x2) | g(−10 + 20x1 + 20x2) (hand-corrected) |
| 19 (NOT) | g(−10) ≈ 1 | ≈ 0 |
| 21 | Z_h1 = …= 0.3375 | 0.3775 (a = 0.5933 is right) |
| 22 | ∂J/∂w6 = a_02^(2) = … (missing δ, wrong subscript) | δ_o1 × a_h2 (hand-corrected) |
| 23 | ∂J/∂w3 = 0.00049 | 0.00050 (0.000498) |
| 24 | Handwritten second entry 138 | 137 |
| 26 | "Output width = floor((**Output** width + …" | Input width |
| 26 | Handwritten "= 5" with the zeros visible | 3 for p = 0; 5 for p = 1 ("same") |
| 27 | Bias not given in the typed statement | bias = 1 (handwritten) |
| 27 | "parameters … is shown" | are shown |
| 29 | "statement are" | statements are |
| 30 | u_k | μ_k |
| 31 | J(θ) on a k-means plot | J(c, μ) |
| 33 | Options C, D "of k examples" | of m examples (hand-corrected) |
| 35 | S22 = 0.0604 | 0.0605 (0.06046) |
| 35 | Covariance with 1/(m − 1) | course formula is 1/m; eigenvectors unchanged |
| 38, 40 | "Initialization Q-table" already filled | all zeros at initialisation |
| 41 | Path C→D→B→F presented as the answer | tie with C→D→E→F |
| 42 to 46 | Duplicates of 37 to 41 | n/a |

---

## 2. Assignment conceptual questions: model answers

These are written at the level the instructors seem to expect: 2 to 3 marks, short, key terms present, a cause and a fix. Numbers come from my own runs of the assignment data.

### A2 2.1. "Why can't we use the mean square error cost function used in linear regression for logistic regression?" [2]
- With h_θ(x) = g(θᵀx) (sigmoid), the MSE J(θ) = (1/2m)Σ(g(θᵀx) − y)² is **non-convex** in θ. It has plateaus and multiple local minima, so gradient descent is not guaranteed to reach the global minimum.
- The log loss −y log h − (1 − y)log(1 − h) is **convex** for logistic regression. It comes from maximum likelihood, and it penalises confident wrong predictions heavily (cost → ∞ as h → 0 when y = 1).
- MSE gradients also vanish when the sigmoid saturates, so learning is slow.

### A2 2.4 (context for 2.5). Comparing normal equation, GD and sklearn
The A2 house data satisfy **exactly** y = −30000 + 220x1 + 20000x2 (verified; R² = 1; prediction at (2900, 3) = 668,000 CAD). So the normal equation and sklearn give the exact θ, and GD converges to it only with feature scaling and enough iterations.
- **Normal equation:** one-shot, no α, cost O(n³) to invert XᵀX; best for small n.
- **GD:** iterative, needs α, scaling and a stopping rule; scales to large n.
- **sklearn:** solves least squares directly (lstsq).

### A2 2.5. "Compare and comment on the decision boundaries obtained from 2.3 [sklearn] and 2.4 [GD]. If the estimated parameters … are different, explain why." [2]
- The boundaries are similar in **direction**, and both classify all 22 points correctly. The parameters differ, sometimes greatly in magnitude.
- **Reasons:**
  1. sklearn's `LogisticRegression` applies **L2 regularization by default (C = 1)**, which shrinks θ. Verified: θ = (−2.39, 0.594, 2.153).
  2. The data are **linearly separable**. Without regularization the log loss has no finite minimiser: ‖θ‖ → ∞ as the cost → 0, so GD's θ depends on α, iterations and tolerance. Weaker regularization gives ever larger θ with nearly the same direction (verified): C = 100 gives (−18.4, 7.6, 9.4); C = 1e4 gives (−44.7, 19.7, 20.7); C = 1e6 gives (−55.5, 24.6, 25.2).
  3. Different optimiser (lbfgs vs plain GD), initial values, learning rate and feature scaling.
- Only the **ratio** of the θ's defines the boundary. The magnitude sets how steep the sigmoid is.

### A3 1.1. "How can you identify a High Bias (Low Variance) model?" [2]
- The **training error is high**, well above the target, baseline or human-level error, and the **validation error is close to the training error** (small gap).
- On learning curves, both curves plateau quickly at a high error and converge. Adding data does not help.
- It typically comes from a model that is too simple or from too much regularization (large λ). It underfits.

### A3 1.2. "Give an example of a High Variance model. How do you fix the issue if the number of training samples stays the same?" [2]
- **Example:** a high-degree polynomial (say degree 10) fitted to 15 points, or a large NN or deep decision tree trained on a small dataset. Training error ≈ 0 but validation error is high (a **large gap**).
- **Fixes without new samples:**
  - Increase regularization (λ ↑ / C ↓ / weight decay α ↑).
  - Reduce model complexity: fewer features, lower polynomial degree, fewer layers or units.
  - Feature selection, or PCA (with care).
  - Early stopping, dropout (NN).
  - Ensembling / bagging; data augmentation (new synthetic views from the same samples).

### A3 1.3. "Why do we usually split the dataset into three instead of two?" [2]
- **Training set:** fit the parameters θ.
- **Validation (dev / CV) set:** choose hyperparameters and the model (degree, λ, C, σ², architecture).
- **Test set:** an unbiased estimate of generalisation on data never used for any decision.
- If the test set is used to choose hyperparameters, the reported test error is **optimistically biased**, because the hyperparameter is effectively fitted to it.

### A3 1.4. "List at least 3 different types of Cross-Validation techniques. What are their pros and cons." [2]
| Technique | Pros | Cons |
|---|---|---|
| Hold-out (single train/val/test split, e.g. 60/20/20) | Simple, cheap | High-variance estimate; wastes data; depends on one random split |
| k-fold (k = 5 or 10) | Each point validated once; lower-variance estimate; good use of data | k times the training cost |
| Leave-one-out (k = m) | Nearly unbiased; deterministic; good for tiny datasets | m fits, very expensive; high-variance estimate |
| Stratified k-fold | Keeps class proportions per fold (imbalanced classification) | Classification only |
| Repeated k-fold / shuffle-split | Averages out split randomness | More computation |
| Time-series (forward chaining) | Respects temporal order, so no look-ahead leakage | Fewer training points in early folds |

### A3 1.5. "Why can regularization help overcome the overfitting issue?" [2]
- The penalty λΣθ_j² (j ≥ 1) is added to the cost, so large weights become expensive. The optimiser prefers **small θ**, which gives a **smoother, simpler** hypothesis with fewer effective degrees of freedom.
- The model can no longer chase noise in the training points, so variance drops and validation error improves.
- λ controls the trade-off. λ too large leads to underfitting (θ → 0, h ≈ θ0, slide 6); λ too small leaves overfitting. Choose λ on the validation set.

### A3 1.6 (numeric reference). 5-fold CV, no shuffle, linear regression on the A3 house data
Verified R² per fold: **0.6805, 0.9809, 0.7006, 0.9773, 0.9674; mean 0.8614.**

### A3 2.1. "What is the difference between Hard Margin SVM and Soft Margin SVM?" [3]
- **Hard margin:** requires every training point to be correctly classified **outside or on** the margin (θᵀx ≥ 1 for y = 1; ≤ −1 for y = 0). It is feasible only if the data are **linearly separable** (in feature or kernel space), and it is very sensitive to outliers: one outlier can shrink the margin drastically.
- **Soft margin:** adds slack. Points may lie inside the margin or be misclassified at a hinge-loss penalty weighted by **C**: min C Σ hinge + ½‖θ‖².
  - Large C leads to few violations, a narrow margin, behaviour close to hard margin, low bias / high variance.
  - Small C leads to a wide margin, more violations, more regularization.
- Soft margin works for non-separable or noisy data.

### A3 2.2 (numeric reference). Linear SVM on the A2/A3 classification data
- With large C (1e3 to 1e6): θ = (−7.408, 3.316, 3.449), 3 support vectors, margin width 2/‖w‖ = 0.418, 100% training accuracy.
- C = 1: (−3.452, 1.265, 2.021).

### A3 2.3. "Compare the SVM decision boundary with the logistic regression boundary from A2. Improvement? If not, why?" [2]
- Both separate the training data perfectly, because the data are linearly separable. So the **training accuracy does not improve**.
- The SVM boundary is the **maximum-margin** one: it lies as far as possible from the closest points of both classes.
  - sklearn logistic regression with default C = 1 places the boundary close to some points. Verified distance from the closest training point to the boundary: 0.024 vs 0.209 for the SVM.
  - Unregularized GD logistic regression approaches the SVM direction as ‖θ‖ grows, because far-away points then contribute almost nothing to the cost, like the hinge loss.
- Little visible improvement is expected when the classes are well separated with few points. The benefit is **robustness on new points near the boundary**.

### A3 2.4. "Add (1.92, 0.66, y = 0). Investigate how the regularization parameter affects the decision boundary." [5]
The new point is a class-0 point inside the class-1 region, an outlier. Verified sweep:

| C | Training accuracy | Support vectors | Boundary behaviour |
|---|---|---|---|
| 0.1 | 87.0% | 22 | Very wide margin; w ≈ (0.03, 0.95), almost horizontal |
| 1 | 95.7% | 12 | Ignores the outlier; similar to the boundary without it |
| 10 | 95.7% | 4 | Narrower margin |
| 1000, 1e6 | 100% | 3 | Twists to separate the outlier; w = (10.2, 36.6), margin 0.053 |

- **Large C** behaves like hard margin and overfits the outlier (high variance).
- **Small C** gives a wider margin and tolerates the outlier, but too small underfits.
- Choose C by cross-validation.

### A4 Q1. Concrete compressive strength with an NN: how each requirement should be met [30]
Dataset: Yeh (1998); 8 inputs (7 mix components in kg/m³ + age in days); output: strength in MPa.
1. **NN model:** e.g. `MLPRegressor` (or Keras) with standardized inputs (`StandardScaler` inside a Pipeline so scaling is fitted on the training folds only), ReLU hidden layers and a linear output.
2. **Bias/variance check:**
   - Compare training vs validation error across model sizes and regularization, against a baseline or target error (for example the scatter of repeated tests, or a linear-regression baseline).
   - High training error means high bias: add units, layers or features, or lower α.
   - A large val − train gap means high variance: raise the L2 α, use early stopping, use fewer units.
   - Learning curves are the expected diagnostic.
3. **k-fold CV:** 5- or 10-fold on train/val, reporting the mean ± std of the chosen metric per configuration.
4. **Single metric with justification:**
   - **RMSE** in MPa: the same units as strength, so it is directly interpretable; it penalises large errors, which are dangerous for structural safety.
   - Alternatives: MAE (robust to outliers) or R² (unit-free, but it can look good on wide-range data).
   - State the metric explicitly and use it for every decision.
5. **Improvement effort:**
   - Feature engineering: water/cement and water/binder ratios, log(age) (strength grows roughly with log t).
   - Architecture search, L2 α, learning rate, early stopping.
   - Outlier and duplicate checks; one-hot encoding of age as categories (the statement suggests it).
   - Report every attempt in tables.
6. **Test performance:** retrain the selected model on all train/val data, evaluate **once** on the test set (RMSE, plus R² for context), and compare with the CV estimate.

### A5 1.3. "Compare and comment on the results [k-means vs GMM accuracy on the test set]" [2]
- Verified: k-means accuracy **0.912**; GMM about **0.93 to 0.94** (0.9368 with sklearn defaults, 0.9333 with n_init = 10, random_state = 20; GMM results depend on initialisation).
- Both are unsupervised. Labels are used only for evaluation, and the label flip is handled.
- **GMM** models each cluster as a Gaussian with its own covariance (elliptical, correlated clusters, soft probabilistic assignment). **k-means** assumes spherical clusters of similar size with hard assignment by Euclidean distance.
- GMM's slightly higher accuracy suggests elongated or correlated clusters in the 30-D standardised feature space.
- Both are sensitive to initialisation (use n_init) and assume K = 2 is known.

### A5 2.1/2.2 (numeric reference)
PC1 explains **45.39%** of the variance (numpy and sklearn agree). Cumulative: 5 PCs 85.1%, 10 PCs 95.25%, 16 PCs 99.0%.

### A5 "2.2" (second, the SVM one; called 2.3 here). "How does the number of principal components affect the performance?" [6]
- Verified test accuracy:
  - RBF SVC (default): original 0.968; 1 PC 0.923; 5 PCs 0.965; 10 PCs 0.968; 30 PCs 0.968.
  - Linear SVC: original 0.972; 1 PC 0.919; 5 PCs 0.961; 10 PCs 0.979; 16 PCs 0.979; 30 PCs 0.972.
- **Too few PCs** (1 PC, 45% of the variance) lose discriminative information, so accuracy drops.
- **About 95% of the variance** (10 PCs) recovers full performance, and can slightly improve it by discarding noisy low-variance directions (a mild regularization effect).
- **k = n = 30** is just a rotation of the (centred) data. Linear and RBF kernels depend only on dot products and distances, which an orthogonal rotation preserves, so accuracy is **identical** to the original features.
- Fewer PCs also mean faster training.

### A6 1.3. CartPole Q-learning analysis [20]
1. **Reach a test average ≥ 1000; observations [5]:**
   - Test rewards vary widely between episodes (random initial state, discretisation error, states rarely visited during training).
   - The test policy is **greedy** (ε = 0), so test rewards can exceed the training average, which includes ε-random actions.
   - Average performance needs several episodes to estimate.
2. **Parametric analysis of 3 hyperparameters [10]:** show reward-vs-episode curves for at least 3 values each. Expected effects:

| Hyperparameter | Too low | Too high | Why |
|---|---|---|---|
| Learning rate α | Very slow learning | Noisy, unstable Q values; forgets old estimates | Q ← (1 − α)Q + α·target |
| Discount γ | Myopic; cannot plan to keep the pole up long-term | Close to 1 values long horizons, which CartPole needs, but slower or less stable convergence | Weight of future rewards in the target |
| Exploration ε (initial) | Exploitation of a poor early Q-table; stuck | Mostly random actions, slow convergence | ε-greedy |
| Exploration decay | Fast decay stops exploring too early | Slow decay keeps exploring after learning | ε_t = ε0·d^t |
| Episodes | Not enough experience | Diminishing returns, long run time | n/a |
| Observations (bins) | Coarse states alias different situations | Huge Q-table, sparse visits, slow learning | 30⁴·2 = 1.62 M entries at 30 bins |

   Prioritise ε (and its decay) and α for "quick learning without getting stuck", then the number of bins.
   **Instructor-code caveat:** `train_agent` receives `exploration_decay` but never uses it. It hard-codes `epsilon_decay_value = 0.99995` per episode, floored at 0.05, so the "Exploration Decay" slider has **no effect**. A sharp answer would notice this.
3. **500-word essay with citations on RL challenges in one field (civil) [5]:**
   - Safety during exploration on real structures.
   - Sample inefficiency, so training is done in simulation, which creates a sim-to-real gap and model error.
   - Reward design; delayed and sparse rewards (maintenance over decades).
   - Partial observability and sensor noise (SHM).
   - Non-stationarity (deterioration, changing properties).
   - Large continuous state and action spaces.
   - Interpretability, codes and regulation, liability.
   - Scarce failure data.
   - Typical applications to cite: bridge maintenance planning (MDP/POMDP), active/semi-active structural control, traffic signal control, HVAC/energy.

---

## 3. All assignment quiz questions (A2 to A6)

Format of each entry: **Answer**, justification, concept, notes on ambiguity. A1 has no quiz.

### A2 Quiz (statement: "Note that multiple choice questions are labeled 'select all that apply'")
1. "We are building a model to predict housing prices based on the size of each house. What type of regression should we use? A. Logistic Regression B. Linear Regression C. Multivariate Linear Regression D. Multivariate Logistic Regression"
   **B.** One continuous input (size) and a continuous output. *Concept:* regression vs classification; univariate. *Note:* C is the "more features" distractor.
2. "Which of the following correctly describes linear regression and logistic regression? A. Both are for prediction. B. Both are for classification. C. Linear regression is for prediction; logistic regression is for classification. D. Linear regression is for classification; logistic regression is for prediction."
   **C.** *Concept:* task types. *Note:* "prediction" is loose wording for regression.
3. "What does (x(5), y(5)) represent or imply? A. There are 5 training examples. B. The values of x and y are 5. C. The fifth input feature. D. The fifth training example."
   **D.** The superscript (i) indexes examples; the subscript j indexes features. *Concept:* notation.
4. "If h(x) = y. What is the cost (h(x), y)? A. −infinite B. infinite C. 0 D. always h(x)"
   **C.** A perfect prediction has zero cost (squared error and log loss).
5. "If y = 1. How does cost(h_θ(x), y) in logistic regression change with h_θ(x)? Select all that apply: A. cost = 0 when h_θ(x) = 0 B. cost = infinite when h_θ(x) = 0 C. cost = infinite when h_θ(x) = 1 D. cost = 0 when h_θ(x) = 1 E. It is independent of h_θ(x)"
   **B, D.** −log h: h → 0 gives ∞, h = 1 gives 0. *Concept:* log loss (same as sample slide 5).
6. "Assuming the threshold is 0.5, we get h(x) = 0.7 for a particular instance. What is the class of the training example? A. 0 B. 0.3 C. 0.7 D. 1"
   **D.** 0.7 ≥ 0.5 means y = 1. *Note:* "training example" should read "instance" or "prediction".
7. "Let g be the sigmoid function. When a ≥ 0, what is the value of g(a)? A. g(a) ≥ 1/2 B. g(a) ≤ 0 C. g(a) ≤ 1/2 D. g(a) ≥ 0"
   **A** (intended). g(0) = 0.5 and g is increasing. *Ambiguity:* D (g(a) ≥ 0) is also literally true, since g is always positive, and the item is not labelled select-all. Grade A as the intended answer.
8. "What is the goal of gradient descent? A. Reduce complexity B. Reduce overfitting C. Maximize cost function D. Minimize cost function"
   **D.**
9. "What is the output of gradient descent after each iteration? A. J(θ1, θ0) B. J(θ0, θ1) C. Updated θ0, θ1 D. A better learning rate"
   **C.** Each step updates the parameters simultaneously. *Note:* A and B are the same quantity written in a different order.
10. "What happens when the learning rate is too high? A. Most of the times, it overshoots the minima. B. It overshoots the maxima. C. It always reaches the minima quickly. D. Nothing happens."
    **A.** A large α overshoots, oscillates and may diverge. *Note:* "minima" is used as a singular.

### A3 Quiz ("Note there is only one correct answer for each question")
1. "Which dataset is used to fine-tune hyperparameters in a machine learning model? A. Training set B. Validation (dev) set C. Test set D. Production data"
   **B.**
2. "In K-fold cross-validation, what does 'K' represent? A. Number of data points in each subset B. Number of features used C. Number of splits for the dataset D. Number of epochs in model training"
   **C.** K = the number of folds.
3. "Which statement about model selection is true? A. Training error is the best metric for selecting a model B. Test set error should be used to decide on hyperparameter values C. Cross-validation accuracy is a reliable metric for model selection D. Increasing model complexity always improves cross-validation accuracy"
   **C.** *Distractors:* A (overfitting), B (leakage), D ("always").
4. "You observe that adding more training data does not improve your model's performance. What does this suggest? A. The model has high variance B. The model suffers from high bias C. The model is optimally tuned D. The training data contains too many features"
   **B.** Under high bias the learning curves have already converged at a high error (sample slide 8). *Note:* C could also be true if the error is already at the target. "Performance" does not say whether it is good or bad.
5. "Which of the following statements is NOT true about SVM? A. It has regularization capabilities. B. It handles non-linear data efficiently. C. It has much improved stability. D. Choosing an appropriate kernel function is easy."
   **D.** Kernel selection is a known difficulty. *Ambiguity:* the items come from a generic "SVM pros and cons" list. "Much improved stability" (C) is vague (improved compared with what?). B depends on the kernel trick and on dataset size. Accept D as intended.
6. "Which of the following statements is NOT true about SVM? A. It is memory efficient. B. It is versatile. C. It can address a large number of predictor variables. D. It doesn't require feature scaling."
   **D.** SVMs are distance/margin based, so feature scaling matters. A is from the same pros list: only the support vectors define the model. Kernel SVM training memory is O(m²), so A is debatable.
7. "What happens to the decision boundary if a support vector is removed from the training set? A. The decision boundary remains unaffected B. The margin between the classes may increase C. The decision boundary may shift D. The SVM optimization fails to converge"
   **C** (intended). Support vectors define the boundary. *Ambiguity:* B is also true. Removing an active constraint can only keep or increase the optimal margin. Single-answer convention: C.
8. "What is a key advantage of using SVM with a soft margin in noisy datasets? A. It eliminates noisy data points B. It provides perfect separation between classes C. It allows some data points to lie within the margin or be misclassified D. It removes outliers automatically"
   **C.**
9. "How does the Gaussian kernel measure similarity between two data points? A. It computes the dot product between the two points B. It measures the Euclidean distance and applies a non-linear transformation C. It compares the angular distance between the points D. It evaluates the sum of squared differences between the points"
   **B.** K = exp(−‖x − l‖²/(2σ²)). *Distractor:* D is only the inner part. A is the linear kernel.
10. "What happens when C is set to a very large value in an SVM? A. The margin becomes wider, and more points are misclassified B. The model becomes less sensitive to training data C. The margin becomes smaller, with fewer misclassifications allowed D. The model behaves like logistic regression"
    **C.** Large C means weak regularization (C ≈ 1/λ, slide 11).

### A4 Quiz ("Note there is only one correct answer for each question")
1. "What does the process of 'forward propagation' in neural networks involve? A) Adjusting weights based on errors B) Calculating cost functions C) Passing input data through the network layers to get output D) Normalizing data before inputting to the network"
   **C.**
2. "What is 'backpropagation' used for in neural networks? A) Data normalization B) Error correction and weight adjustment C) Feature extraction D) Data visualization"
   **B.** *Note:* strictly, backprop computes the gradients and the optimiser adjusts the weights. "Error correction" is loose wording.
3. "What happens if all weights in a neural network are initialized to zero? A) The network will learn effectively B) The gradients will be different for each neuron C) The network will get stuck due to symmetry D) The network will converge faster"
   **C.** Identical hidden units receive identical updates, so symmetry is never broken. Use random initialisation.
4. "What is the main purpose of gradient checking? A) To ensure the forward propagation code is correct B) To verify the correctness of backpropagation C) To optimize the learning rate D) To adjust the weights in the network"
   **B.** Compare the numerical estimate (J(θ + ε) − J(θ − ε))/(2ε) with the backprop gradients.
5. "What is the typical output of a multi-class classification neural network? A) Single output unit B) Multiple output units representing each class C) Continuous regression values D) Confusion matrix"
   **B.** K output units (one-hot targets, softmax or one-vs-all sigmoids).
6. "How is the gradient of the cost function computed during backpropagation? A) By numerical estimation of derivatives B) By calculating the derivatives of the cost function with respect to each weight C) By averaging the input data D) By reducing the number of hidden layers"
   **B.** Analytic chain rule. *Distractor:* A describes gradient checking.
7. "Which of the following best describes deep learning? A) A machine learning method based on decision trees B) A subset of neural networks that use a large number of layers for representation learning C) A statistical approach to linear regression models D) An unsupervised learning technique for clustering"
   **B.** *Note:* deep learning is usually called a subset of machine learning that uses deep neural networks. The wording is odd but the intent is clear.
8. "What is the effect of using max pooling in a CNN? A) Reducing the number of channels in the image B) Subsampling the image to reduce its size C) Increasing the resolution of the image D) Adding additional layers to the network"
   **B.** Pooling reduces the spatial size (H, W). The channel count is unchanged, which is the trap in A.
9. "Which of the following is true about padding in CNNs? A) It increases the size of the output feature map. B) It reduces the computation time. C) 'Same' padding keeps the output size the same as the input size. D) 'Valid' padding adds extra pixels to the input."
   **C.** *Ambiguity:* A is also true *relative to no padding*. "Same" holds exactly only for stride 1.
10. "If we have an input image of size 7x7, a kernel of size 3x3, a stride of 1, and no padding, what will be the output size? A) 6x6 B) 5x5 C) 7x7 D) 4x4"
    **B.** (7 − 3)/1 + 1 = 5 (verified).

### A5 Quiz ("Note that multiple choice questions are labeled 'select all that apply'"; none is labelled, so all are single-answer)
1. "In the K-means algorithm, which of the following describes the centroid update process? A. Randomly reinitialize centroids at each iteration. B. Reassign points to clusters based on the closest mean. C. Assign points randomly to clusters. D. Use labels to categorize points."
   **B** (best available). *Poorly worded:* B describes the **assignment** step. The centroid update (μ_k = mean of the points assigned to k) is not among the options. Treat this as "which step is part of the k-means iteration".
2. "Is it possible that the assignment of observations to clusters does not change between successive iterations in K-Means? A. Yes B. No"
   **A.** That is exactly the convergence condition. *Ambiguity:* the wording invites overthinking ("does K-means always change assignments?"). There are no traps beyond reading "possible".
3. "Which of the following statements is true about random initialization in K-means? A. It's ideal to pick the same centroid for each cluster. B. It uses random centroids initially. C. K-means does not require initialization. D. K-means should avoid any random initialization for consistency."
   **B.** Randomly pick K training examples as the initial μ, and repeat several times.
4. "If you increase the number of clusters K in K-means, what would you expect to happen to the cost function J? A. It will increase with K. B. It will decrease or stay the same as K increases. C. It will oscillate randomly. D. It will only decrease if K is odd."
   **B.** True for the optimal J. *Caveat:* a single run with larger K can be worse because of local optima (sample slide 32). "Expect" saves the item.
5. "What is a major limitation of the K-Means algorithm? A. It cannot handle large datasets. B. It requires a large number of clusters. C. It cannot account for non-spherical distribution. D. It cannot handle categorical data."
   **C.** *Ambiguity:* D is also a real limitation (means and Euclidean distance are undefined for categories; k-modes exists for that). The intended answer is C (spherical-cluster assumption; compare GMM in A5 1.2).
6. "Which of the following is a difference between PCA and linear regression? A. PCA minimizes mean squared error. B. PCA aims to reduce dimensionality, while linear regression makes predictions. C. Linear regression maximizes variance, unlike PCA. D. PCA only applies to labeled datasets."
   **B.** *Note:* A is half-true. PCA minimises the *orthogonal* projection error, while linear regression minimises *vertical* errors. Ng's lecture contrasts exactly this.
7. "Which step is necessary in PCA preprocessing? A. Label encoding. B. Feature scaling or mean normalization. C. Cross-validation. D. Assigning clusters."
   **B.** Mean centring is required; scaling is needed when units differ.
8. "Generally, when should we uses PCA? A. You want to find potential features and reduce dimensionality. B. Everytime before uses a Machine Learning algorithm. C. When my data is small and with a few features. D. Everytime When I have a overfit case."
   **A.** *Distractors:* B and D use "every time". PCA is not the first fix for overfitting (use regularization).
9. "If we reduce a dataset from 3 dimensions to 2 dimensions with 99% variance retained using PCA, which of the following is true? A. The third dimension has zero variance. B. The two principal components capture the most variance in the data. C. All original data points are exactly preserved in the new dimensions. D. PCA ignores any correlation between the features."
   **B.** A is false (1% remains). C is false (lossy). D is false (PCA exploits correlation).
10. "Why are eigenvalues ranked when performing PCA? A. To ensure all eigenvectors are orthogonal. B. To help identify the principal components that capture the most variance in the data. C. To minimize the mean of the dataset. D. To match each data point with a specific eigenvalue."
    **B.** Eigenvalue = variance along its eigenvector. Orthogonality (A) comes from symmetry, not from ranking.

### A6 Quiz ("All the questions are single-choice questions")
1. "Which of the following is NOT a component of a reinforcement learning system? A. Agent B. Environment C. Reward D. Robot"
   **D.** The agent may be a robot, but a robot is not a required component.
2. "Which of the following best defines reinforcement learning? … B. A machine learning paradigm where an agent learns to make decisions by interacting with an environment." **B.**
3. "In reinforcement learning, what is the role of the 'reward' signal? A. To penalize incorrect predictions. B. To indicate the action space available to the agent. C. To guide the agent toward desirable actions by providing feedback. D. To initialize the agent's policy."
   **C.** *Note:* A is partially true (rewards can be negative) but it uses supervised language ("predictions").
4. "What is a 'policy' in reinforcement learning? A. The function that maps states to rewards. B. The function that maps actions to rewards. C. The strategy that the agent uses to decide actions based on states. D. The agent's estimate of future rewards."
   **C.** π: s → a. *Distractor:* D is the value function.
5. "Which of the following statements about reinforcement learning is FALSE? A. It does not require labeled input or output pairs. B. It requires a balance between exploration and exploitation. C. It assumes that the environment is deterministic. D. It focuses on maximizing cumulative rewards."
   **C.** RL handles stochastic environments (MDP transition probabilities). *Link:* sample slides 37 to 41 use α = 1, which is valid because that example *is* deterministic.
6. "In the ε-greedy algorithm, how is exploration implemented? A. By always selecting the action with the highest Q-value. B. By randomly choosing an action with probability ε. C. … immediate rewards. D. … lowest Q-value."
   **B.**
7. "As the ε value decreases over time in the ε-greedy algorithm: A. The agent increasingly exploits the learned policy. B. The agent explores more frequently. C. The learning rate increases proportionally. D. The rewards from exploration actions increase."
   **A.**
8. "What does the Q-value represent in Q-learning? A. The immediate reward received after taking an action. B. The probability of transitioning to the next state. C. The expected total discounted future rewards for a given state-action pair. D. The penalty for taking a suboptimal action."
   **C.**
9. "Which of the following is true about Q-learning? A. It requires a model of the environment's dynamics. B. It is a model-free reinforcement learning algorithm. C. It can handle environments with continuous state and action spaces without modifications. D. It is a supervised learning algorithm."
   **B.** C is false: CartPole needed discretisation (A6 code).
10. "What does the term max_a Q(s′, a) in the Q-learning update rule represent? A. The maximum Q value from the next state. B. The reward for the best action in the current state. C. The reward for the action taken in the previous state. D. The expected immediate reward in the next state."
    **A.** The estimate of the optimal future value from s′.

### 3.x Wording problems and errata in the assignment statements
- A1: "Strenth", "fomulated", "behviors".
- A2: the Q1 sub-questions are numbered 2.1 to 2.4 (should be 1.x). 2.4 says "draw the decision boundary on the plot given in question 2.1" (should be 2.2). Quiz Q7 has two literally true options (A and D).
- A2 data: the regression data are noise-free (exact fit, R² = 1).
- A3: quiz Q5/Q6 pros/cons wording; Q7 has two defensible options (B and C).
- A4: page numbers "3/2", "4/2". Q9 has two defensible options (A relative to no padding, C).
- A5: two questions numbered "2.2". 1.2 (GMM) tells you to use `kmeans.labels_` (copy-paste). The quiz header promises "select all that apply" labels that never appear. Q1 has no option that describes the centroid update.
- A6: "Marcov". The code imports `gym` while the setup installs `gymnasium`. `train_agent` ignores the `exploration_decay` argument (hard-coded 0.99995). The logging line "mean_reward = total_reward / 2000" also runs at episode 0, dividing 1 episode by 2000.

---

## 4. How the instructors write questions

### 4.1 Sources and register
- **Conceptual MC** is mostly Andrew Ng's Coursera ML quizzes, verbatim. Typical phrasings: "Suppose you…", "Which of the following statements are true? Check all that apply", "What can you conclude?", "In a typical setting, which of the following would you expect to be true?", "(This is not useful in practice but is a good thought exercise.)", "What if λ is set to an extremely large value (perhaps for too large for our problem, say λ = 10^10)?".
- **Numeric items** are worked examples taken from public tutorials, often with the URL kept on the slide. The exam will likely use the same templates with new numbers.
- **Assignment quizzes** are written in a different, generic register, apparently from quiz banks or generated lists. Typical phrasings: "Which of the following best describes…", "What is the main purpose of…", "Which statement is NOT true / FALSE". They contain more ambiguous items. 4 of 5 quizzes say single-answer; A2 and A5 announce select-all labels.

### 4.2 Contexts
- **Engineering-flavoured:** "bridge type classifier" (bias/variance, slides 8 to 10), concrete compressive strength (A4, Yeh 1998), house prices (A2, A3), CartPole and RL in civil/environmental/mining/petroleum engineering (A6), rooms and building floor plan (Q-learning).
- **Generic:** UK visitors/spending, Breast Cancer Wisconsin (A5), MNIST (A4 Q2).
- New questions in this style should wrap standard computations in civil contexts: crack/no-crack images, bridge condition rating, pavement distress, sensor anomaly detection, traffic signal RL, concrete mix, soil classification, SHM mode clustering.

### 4.3 Recurring question devices
- **"NOT" / "FALSE" items:** A3 Q5, Q6; A6 Q1, Q5.
- **"Check all that apply":** slides 29, 30, 34, 36; A2 Q5.
- **Thought-experiment edge cases:** λ = 10^10 (slide 6), k = n (slide 36), all-zero weights (A4 Q3), C very large (A3 Q10), learning rate too high (A2 Q10), log 0 (slide 5).
- **Diagnosis from symptoms:** train/dev/target numbers (slides 8 to 10), cost curve shape (slide 31), cost across K (slide 32), "adding more data does not help" (A3 Q4).
- **Figure-based:** decision-boundary choice (slide 4), projections onto θ (slide 12), landmarks (slide 14), cost curve (slide 31), state graph (slide 37).
- **Algebraic equivalence:** C ↔ λ (slide 11).
- **Notation reading:** (x^(5), y^(5)) (A2 Q3), c^(i) (slide 30), z^(i) ∈ ℝᵏ with m examples (slide 33).
- **Hand computation chains** where later steps reuse earlier results (forward → backward pass; Q(B,F) → Q(D,B)). An early error propagates, so expect partial credit per step.

### 4.4 Distractor types
1. **Mirror / sign flip:** option B on slide 4 (wrong side); C = −λ; k > n.
2. **Absolute words:** "can't hurt", "only", "always", "impossible", "every time", "perfect separation", "eliminates noisy data".
3. **Concept imported from another algorithm:** "learning rate too large" for k-means; "behaves like logistic regression" for large C; "numerical estimation" (gradient checking) for backprop; "reduces the number of channels" for pooling.
4. **Wrong data split:** choose by training or test performance (slide 15, A3 Q3).
5. **Over-reaching conclusion:** "The correct number of clusters is k = 3" (slide 32); "the model is optimally tuned" (A3 Q4).
6. **Partial truth:** the Gaussian kernel as "sum of squared differences"; PCA "minimizes mean squared error"; reward "penalizes incorrect predictions".
7. **Impossible value:** a variance ratio > 1 (slide 36); a negative or > 1 probability.
8. **Neighbouring numeric values:** 1/4, 1/2, 1, 2 (slide 12); C = 2/λ vs 1/λ; 6×6 / 5×5 / 7×7 / 4×4 (A4 Q10). These come from off-by-one and missing factor-of-2 mistakes.
9. **Inverted monotonic relation:** large C → wider margin; decreasing ε → more exploration.
10. **Swapped roles:** linear for classification / logistic for prediction (A2 Q2); policy maps states to rewards (A6 Q4).

### 4.5 Plausible questions not yet covered
- **Gradient descent:** one hand update of θ for linear regression with given α; cost-vs-iterations plots to diagnose α (too small / just right / too large); feature scaling (x − μ)/s by hand; why scaling speeds up GD.
- **Logistic / softmax:** compute h and the class for a given θ and x; the cross-entropy loss of a softmax output (−log p_true); number of classifiers in one-vs-all (K); a decision boundary with θ2 ≠ 0 (slanted line) or a polynomial boundary (circle x1² + x2² = r²).
- **Regularization:** effect of λ on train/val curves (figure); which θ is not regularised (θ0); λ → 0.
- **Bias/variance:** learning-curve figure choice; ordering remedies; a "which action helps?" select-all (more data, more features, larger λ…).
- **Evaluation metrics (no item at all so far):** R² by hand, RMSE vs MAE choice, accuracy on imbalanced data, confusion matrix → precision/recall/F1, metric justification (asked in A4).
- **SVM:** Gaussian kernel value by hand (‖x − l‖² = 2, σ² = 1 gives e^{−1} = 0.368); effect of σ² (large σ² → smoother, high bias); margin width 2/‖w‖ from a given θ; identifying support vectors in a figure; logistic vs SVM vs NN choice by n and m.
- **NN:** parameter count of an MLP (Σ(s_l + 1)s_{l+1}); output-layer δ with cross-entropy (a − y); ReLU forward pass; dropout/early stopping as regularization; "find weights for NAND/NOR"; XOR needs a hidden layer (T/F + why).
- **CNN:** max/average pooling by hand; output size with stride 2 and padding; parameter count of a conv layer (k·k·C_in + 1)·C_out; receptive field; why convolution beats a fully connected layer on images (parameter sharing).
- **K-means:** one full iteration by hand (assign, then update the means); elbow-plot interpretation; the initialisation procedure; k-means vs GMM (soft vs hard, covariance).
- **PCA:** choose k from a list of S_ii for 99% variance; reconstruction error; PCA misuse (to fix overfitting, or fitted on the test set); the effect of not scaling features with different units.
- **RL:** discounted return Σγ^t r_t by hand; one Q update with α < 1 (e.g. α = 0.5); ε-greedy action probabilities (greedy action prob = 1 − ε + ε/|A|); effect of γ → 0 or 1; Q-table size for a given discretisation (e.g. 30⁴ × 2 = 1,620,000).
- **LLMs (lecture 12; nothing in samples or assignments):** tokens / context window, transformer / attention concept, pre-training vs fine-tuning vs prompting, hallucination and grounding (retrieval), agents and tool use, LLM-as-judge bias (the lecture mentions "an agent grading its own work skews positive"). Formats: SC / T/F.

---

## 5. Topic × format matrix

Codes: **S#** = sample slide; **A#Q#** = assignment quiz item; **A#-x.y** = assignment conceptual or written question; — = empty (deliberate target for new questions).

| Topic | TF + why | Single choice (concept) | Select all | Numeric by hand | Figure-based | Diagnosis | Edge case | Written compare / explain |
|---|---|---|---|---|---|---|---|---|
| Linear regression | S2 | A2Q1, A2Q2, A2Q3 | — | S3 | — | — | — | A2-2.4 |
| Gradient descent | S2 (local optima) | A2Q8, A2Q9, A2Q10 | — | S22 (one weight update, handwritten) | — | — | A2Q10 (α too high) | A2-2.2 hint, A2-2.5 |
| Logistic regression | — | A2Q2, A2Q4, A2Q6, A2Q7 | A2Q5 | S5 | S4 | — | S5 (log 0) | A2-2.1, A2-2.5 |
| Regularization | — | S6 | — | — | — | — | S6 (λ = 10^10) | A3-1.5, A3-2.4 |
| Multi-class / softmax | — | A4Q5 | — | S7 | — | — | — | — |
| Bias / variance, model selection | — | S15, A3Q1, A3Q2, A3Q3, A3Q4 | — | — (only % differences) | S8, S9 (handwritten learning curves only) | S8, S9, S10 | — | A3-1.1 to 1.4, A4-Q1 req. 2 |
| Evaluation metrics | — | — | — | — (code only: A2/A3 R², A5 accuracy) | — | — | — | A4-Q1 req. 4 |
| SVM & kernels | — | S11, S12, S15, A3Q5 to A3Q10 | — | S12, S13, S14 | S12, S14 | — | A3Q10 (C large), A3Q7 | A3-2.1, A3-2.3, A3-2.4 |
| NN forward / backprop | — | A4Q1 to A4Q7 | — | S16 to S23 | S16, S20 (network diagrams) | — | A4Q3 (zero init) | A4-Q1 |
| CNN | — | A4Q8, A4Q9 | — | S24 to S28, A4Q10 | — (grids only) | — | — | A4-Q2 |
| K-means / clustering | — | S32, A5Q1 to A5Q5 | S29, S30 | — | S31 | S31, S32 | — | A5-1.3 |
| PCA | — | S33, A5Q6 to A5Q10 | S34, S36 | S35 | — | — | S36 (k = n) | A5-2.3 (SVM vs #PCs) |
| RL / Q-learning | — | A6Q1 to A6Q10 | — | S38 to S41 | S37 (state graph) | — | — | A6-1.3 |
| LLMs | — | — | — | — | — | — | — | — |

**Largest gaps to fill with new questions:**
1. **Select-all** outside unsupervised learning: no select-all item exists for SVM, NN, CNN, RL, regularization or bias/variance.
2. **TF + why** is used only once (S2). It suits convexity, XOR, pooling vs channels, k-means monotonicity, model-free Q-learning and PCA with unscaled features.
3. **Numeric** items for gradient descent (one θ update), k-means (one iteration), regularization (cost with the λ term), evaluation metrics (R², RMSE, confusion matrix), RL with α < 1 or a discounted return, CNN pooling / parameter count, and the Gaussian kernel value.
4. **Figure-based** items for learning curves, GD cost-vs-iterations with different α, SVM with different C, the elbow method and PCA projection direction.
5. **Diagnosis** items for NN training (train/val loss curves), RL reward curves (A6-like) and CNN overfitting.
6. **Edge cases** for CNN (stride > kernel, 1×1 conv), RL (γ = 0, ε = 0 or 1), k-means (K = m) and softmax (all z equal gives 1/K).
7. **The LLM row is completely empty.** Lecture 12 material is the only source, so questions should stay conceptual (SC / TF).
