# CIV E 779 – Source analysis: Sessions S09 (2026-10-30) and S10 (2026-11-06)

Scope of this report
- **S09**, folder "09 - 2026-10-30 - Dimensionality Reduction". What was actually taught: **unsupervised learning, k-means clustering, GMM/EM**, then the start of **PCA motivation** (Lecture 10 pp. 1–10).
- **S10**, folder "10 - 2026-11-06 - Reinforcement Learning". What was actually taught: **PCA** (Lecture 10 pp. 10–36, first transcript, ~55 min), then an **introduction to reinforcement learning** (Lecture 11 pp. 1–11, second transcript, ~28 min).
- Sources read: all three transcripts in full; every page of Lecture 9 (44 pp.) and Lecture 10 – PCA (36 pp.) viewed as images; Lecture 11 pp. 1–11 (covered) plus pp. 12–24 skimmed for cross-reference (those pages were **not** taught in S10); `estudio/` notes for both sessions.
- Timestamps: Otter only gives block-level timestamps (some blocks are 7–9 min long). Times inside a block were **linearly interpolated by word position** (accuracy about ±1–2 min). "S10a" means the PCA transcript and "S10b" the RL transcript of 2026-11-06.
- Numerical checks: scripts in the scratchpad (`scripts0910/verify.py`, `verify_q.py`), run with the repo `.venv` Python.

---

## 0. Final-exam information found in these sessions

| # | Session / time | Verbatim (ASR-cleaned only where obvious) | Interpretation |
|---|---|---|---|
| E1 | S09 ~32:09–32:43 (Gao) | While posing the c^(i) quiz (L9 p.20): "Any ideas? Any thoughts? Multi multiple choice. So yeah, but yeah, **for final exam, we also have like single choice and multiple choice, and we will notify you, so you will notice.**" | The final has **single-choice** and **multiple-choice (select-all-that-apply)** items, and each question will say which type it is ("we will notify you"). She said this right after calling the current quiz "multiple choice", i.e. select-all like L9 p.20. |
| E2 | S09 32:43 (student) | "Objective. **The exam is objective, like this.**" | A student asked for confirmation that the exam has objective, quiz-like items. |
| E3 | S09 32:48–~33:00 (Gao) | "What do you mean? You mean for final exam? Yeah. Yeah, **something similar, but it won't be the same question we had on the slides.** It's just a formal thing that just made something simple and." (the sentence trails off) | Exam items look like the in-lecture quizzes in format and style but are **not copies**. The trailing "formal thing… simple" is unclear in the audio. It probably means the slide quizzes only show the format. |
| E4 | S09 ~1:46:56–1:47:05 (Gao), on GMM/EM (L9 p.43) | "here is how we can find the max probability cluster. **So you don't need to remember this. It's just for your reference, and we won't have kind of calculation for this part.** Just want you to have this thinking for the expectation and maximum[ization]." | **No GMM/EM calculations on the exam.** Only the concept is examinable: E-step = probabilities, M-step = update the Gaussian parameters, and k-means uses the mean only while GMM uses mean + variance. |
| E5 | S09 ~2:05 (end, garbled) | "Any other questions for the final project or final result? [It] is scheduled by universities or we cannot change it if we can we we don't want to set it at nine" | The final-exam time slot is set by the university, not by the instructors. The rest of the sentence is unintelligible. |
| E6 | S10b 0:15–~1:40 (Gao) | "some of you ask if we can reschedule the final exam date, but unfortunately it's not scheduled by us by instructors… we need to discuss with the department… **we won't change the final exam schedule.** I will also put an announcement later. But if any of you have any conflict about the time… just email me and Ji Pei [Qipei]." | The exam date is fixed by the department. Students with conflicts should email Gao and Mei. |
| E7 | S10b ~1:40 | "our course is giving you general content on some most common or basic machine learning models. So also for the reinforcement learning, **we won't go really in detail for lots of algorithms**, [we] will cover some basic things." | RL depth is introductory. (The sample deck still contains Q-learning table updates, which were taught in S11.) |
| E8 | S10a ~26:51 (Gao), on the "Reading" slides L10 pp.19–22 | "We have some additional materials here. If you want to know more details, you can take a look. **But it's not mandatory because the main six steps… already covered the major calculation steps.**" | The **6-step PCA algorithm (L10 pp.16–18) is the examinable core.** The SVD theory in the readings (pp.19–22) is optional. |
| E9 | S10a ~36:55 | After the 6-point example: "**you can do some calculation after class**, and let me know if you need any questions." | The 6-point PCA example (L10 p.26) is meant to be practised by hand. The brief confirms that "PCA by hand on 6 points" is in the Sample Questions deck. |
| E10 | S10b ~28:17 | "if you have any question for… final project or final exam, you can just ask me or ask on the education platform, so everyone can [see] it." | Logistics only. |

Cross-check with the brief: the sample deck includes "k-means cost behaviour", "PCA select-all" and "PCA by hand on 6 points". In these sessions they correspond to L9 p.25 (cost vs iterations), L9 p.35 (k=3 vs k=5), L10 p.10/p.31 (select-all) and L10 p.26 (hand PCA).

---

## 1. Actual topics per session (teaching order)

**Lecturer for all of S09 and S10: Yuezhen Gao.** She is Otter's "Hablante 2" in S09 and "Hablante 1" in S10. Evidence: "send to me or Dr. May" (S09 end) and "email me and Ji Pei" (S10b). Dr. Mei did not lecture in these sessions. There were **no student presentations** in S09 or S10.

### S09 – 2026-10-30 (duration 2:04:30)
| Time | Topic | Slides |
|---|---|---|
| 1:35–7:24 | Supervised vs unsupervised learning; applications of clustering (market segmentation, social networks, computing clusters, astronomy) | L9 pp.1–4 |
| 7:24–8:30 | **Quiz 1**: which statements are true (select-all) | L9 p.5 |
| ~9:00–14:30 | Other unsupervised algorithms: anomaly detection (outlier in a signal, "remove it at the beginning") and dimensionality reduction/PCA teaser | L9 p.6 |
| ~14:30–19:20 | k-means algorithm: random init, cluster assignment, move centroid; inputs K and training set; x ∈ ℝⁿ (drop x₀=1) | L9 pp.7–9 |
| 19:20–23:28 | Student questions: re-explanation of the update step, "is it like gradient descent?" | board / L9 p.8 |
| ~24:30–27:30 | Animated k-means example (K=2, red/blue centroids) | L9 pp.10–18 |
| ~27:40–29:40 | k-means for non-separated clusters (T-shirt sizing S/M/L) | L9 p.19 |
| ~29:40–35:52 | Notation c^(i); **Quiz 2** (c(1)=3, c(2)=3, c(3)=5); the **final-exam remark** at 32:09–33:00 | L9 p.20 |
| ~36:20 | Example video of k-means updates | L9 p.21 |
| ~36:50–39:30 | Optimization objective (distortion J); which step fixes what | L9 pp.22–24 |
| ~39:37–43:56 | **Quiz 3**: J vs iterations goes up (single choice) | L9 p.25 |
| ~44:20–51:10 | Random initialization: K < m, pick K training examples, local optima, 100 random restarts and keep the lowest J | L9 pp.26–30 |
| ~51:13–54:02 | **Quiz 4**: recommended initialization | L9 p.31 |
| ~54:10–58:40 | Choosing K: "right value of K?", elbow method, application-dependent (T-shirt XS–XL) | L9 pp.32–34 |
| ~58:41–1:02:51 | **Quiz 5**: J(k=5) ≫ J(k=3) | L9 p.35 |
| 1:02:51–1:35:07 | **Break** plus informal conversations (point clouds, an airport structure "173 meters", final-project team logistics). Not lecture content, not examinable. | — |
| 1:35:07–~1:37:50 | Choosing K for a downstream purpose; advantages/disadvantages of k-means (circular clusters) | L9 pp.36–37 |
| ~1:39:40–1:48:30 | Gaussian Mixture Models: 1-D and multivariate Gaussian, probabilistic (soft) assignment, EM (E-step/M-step), "no calculation", k-means vs GMM | L9 pp.38–44 |
| ~1:48:30–1:54:20 | Start of Lecture 10 (PCA): motivation, compression 2D→1D (9 points: 18 storage units → 9), 3D→2D | L10 pp.1–5 |
| ~1:54:25–1:58 | **Quiz 6**: output of dimensionality reduction | L10 p.6 |
| ~1:58–2:03 | Data visualization (country GDP table → z₁, z₂) | L10 pp.7–9 |
| ~2:03:13–2:04:30 | **Quiz 7** (visualization, select-all) posed and **left as homework** (answered in S10) | L10 p.10 |
| 2:04:30–end | Final-project teams, optional project proposal to Gao or Dr. Mei, exam scheduled by the university | — |

### S10a – 2026-11-06, PCA (≈ 0:57–55:55)
| Time | Topic | Slides |
|---|---|---|
| 0:57–~5:20 | Recap: compression 2D→1D (projection errors "like in SVM"), 3D→2D | L10 pp.3–5 |
| ~5:24 | Quiz 6 recap (answer C) | L10 p.6 |
| ~6:00–8:30 | Visualization; link to **Assignment 4** (~10 features, PCA to 2 components) | L10 pp.7–9 |
| ~8:33–10:20 | **Quiz 7** answered (B and D) | L10 p.10 |
| ~10:22–12:00 | Problem formulation: minimize projection error; 2D→1D vector u^(1), nD→kD vectors u^(1)…u^(k) | L10 pp.11–13 |
| ~12:02–13:50 | **PCA is not linear regression** (orthogonal vs vertical error) | L10 p.14 |
| ~13:50–23:30 | 6-step algorithm: preprocessing, C = XᵀX/(m−1), svd/eig, U_reduce, Z = XU_reduce, reconstruction | L10 pp.15–18 |
| ~23:30–26:30 | k = n thought experiment (keeping all components loses nothing); student question "Is U just an eigenvector of X?" | L10 p.18 |
| ~26:30–29:20 | Reading slides (not mandatory); reconstruction; "How PCA works?" animation | L10 pp.19–24 |
| ~29:24–36:55 | **Worked example: PCA by hand on 6 points**; descending order of S; student remark on S | L10 pp.25–26 |
| ~37:08–44:50 | Choosing k: average squared projection error / total variation ≤ 0.01; the S-matrix shortcut; 99/95/90 % | L10 pp.27–30 |
| ~44:50–46:30 | **Quiz 8**: k = n (select-all), students answered "ABC" | L10 p.31 |
| ~48:00–53:00 | Advice: fit the PCA mapping on the training set only; compression, speed-up and visualization; **not for overfitting (use regularization)** | L10 pp.32–35 |
| ~53:14–55:55 | "PCA is not something you should seek at the beginning": first try the raw data | L10 p.36 |

### S10b – 2026-11-06, RL introduction (0:15–28:31)
| Time | Topic | Slides |
|---|---|---|
| 0:15–1:40 | Final-exam reschedule poll (E6, E7) | — |
| ~2:30–5:00 | Motivation: Richard [Sutton] "won the Turing Award last year"; Atari Breakout agent; AlphaGo; robotics (LEGO, toy airplane) | L11 pp.1–4 |
| ~5:00–13:30 | What RL is: "learn to make a **good sequence of decisions**", trial and error, reward as feedback | L11 p.5 |
| ~13:30–18:20 | How RL differs from supervised and unsupervised learning: no fixed dataset, data not i.i.d., no ground truth (only success/failure), MDP | L11 p.6 |
| ~18:24–21:40 | Problem formulation: agent–environment loop (action → state, reward), the reward function is designed | L11 pp.7–8 |
| ~21:40–26:50 | Key terms: agent, environment, state s_t, action a_t, reward r_t, episode, MDP ⟨S,A,P,R,γ⟩, transition matrix, discount factor, episode diagram | L11 p.9 |
| ~27:00–28:20 | Frozen Lake (S start, F frozen, H hole, G goal): "we will talk more… in the next lecture" | L11 pp.10–11 |

L11 pp.12–33 (return, policy, value, Bellman, model-based/model-free, ε-greedy, Q-learning, DQN) were **not taught in S10**. They belong to S11.

---

## 2. Nomenclature (instructors' notation in these lectures)

### Clustering (Lecture 9)
| Symbol | Meaning | Source / notes |
|---|---|---|
| m | number of training examples | L9 pp.2–3, 28 |
| n | number of features; x^(i) ∈ ℝⁿ | L9 p.9: "x^(i) ∈ ℝⁿ (**drop x₀ = 1 convention**)", so k-means has no bias feature |
| x^(i) | i-th training example (unlabeled) | training set {x^(1),…,x^(m)} |
| y^(i) | label (supervised only) | L9 p.2 |
| **K** (capital) | number of clusters | L9 pp.8–9, 28, 34. The quiz slides often write lowercase k ("k=3", "k ∈ {1,…,K}") |
| k | cluster index, 1…K | L9 p.8 "for k = 1 to K" |
| **c^(i)** | index (1…K) of the cluster centroid closest to x^(i), i.e. the cluster to which x^(i) is currently assigned | L9 pp.8, 23 |
| **μ_k** | centroid of cluster k, μ_k ∈ ℝⁿ | L9 pp.8, 23. **Slides also write u_k** (typo; see Appendix A) |
| **μ_{c^(i)}** | centroid of the cluster to which x^(i) has been assigned | L9 p.23 |
| **J(c^(1),…,c^(m), μ_1,…,μ_K)** | distortion / cost: (1/m) Σ‖x^(i) − μ_{c^(i)}‖². **1/m, not 1/2m** | L9 pp.23, 30. L9 p.25 labels the y-axis "J(θ)" (inconsistent) |
| ε | small number used in the wrong init option D | L9 p.31 |
| μ, σ² | 1-D Gaussian mean and variance | L9 p.39 |
| μ, Σ | multivariate Gaussian mean vector and covariance matrix | L9 p.40. **Σ is a matrix here, not a sum** |
| π_k, w_ik, N_k, N, z_k | GMM mixing weight, responsibility of component k for point i, effective count, number of points, latent label | L9 p.43 (copied from UCI notes; uses x_i rather than x^(i)) |

### PCA (Lecture 10)
| Symbol | Meaning | Notes |
|---|---|---|
| X | data matrix, **m × n**, row i = x^(i)ᵀ (examples in rows) | S10a ~15:30–17:00 ("X is an m by n matrix") |
| μ_j | mean of feature j, (1/m)Σ_i x_j^(i) | L10 p.16. **Clash**: μ means a feature mean in PCA and a centroid in k-means |
| C | "covariance matrix" **C = (1/(m−1)) XᵀX** (n × n), computed on mean-normalized X | L10 pp.17, 26. Ng's original uses Σ = (1/m)Σ x^(i)x^(i)ᵀ, but **this course uses C and 1/(m−1)**. The choice does not change U, Z or the % variance retained (see §5) |
| [U,S,V] = svd(C) | U = [u^(1) … u^(n)] ∈ ℝ^{n×n}, orthogonal; S diagonal with S_11 ≥ S_22 ≥ … (eigenvalues of C); V = U for symmetric PSD C, "we will not use the V" | L10 p.17; S10a ~18:05 |
| u^(1),…,u^(k) | principal directions (unit vectors) | L10 p.13 |
| k (lowercase) | number of principal components kept, k ≤ n | **Clash** with K (clusters) and with the cluster index k |
| U_reduce | first k columns of U, **n × k** | L10 p.18 (glyph cut off on the slide) |
| Z | new features **Z = X U_reduce (m × k)**, row form | L10 p.18 step 5, p.26 |
| z^(i) | **z = U_reduceᵀ x** (k × 1), column form | L10 p.23 |
| x_approx^(i), X_re | reconstruction: x_approx = U_reduce z; X_re = Z U_reduceᵀ | L10 pp.18, 24, 26 |
| S_ii | i-th eigenvalue (diagonal entry of S) | L10 pp.29–31 |
| Reading slides pp.19–22 | use **n = number of samples, p = number of variables**, X = USVᵀ (SVD of X itself); there V holds the principal directions and λ_i = s_i²/(n−1) | **Opposite of the course's m, n. Here V plays the role of the course's U.** Optional reading (E8) |

### RL (Lecture 11 pp.1–11 as taught)
| Symbol | Meaning |
|---|---|
| s_t (S_t), a_t (A_t), r_t (R_t) | state, action and reward at time t ("we can say it's s t. That's the notation", S10b ~22:40) |
| ⟨S, A, P, R, γ⟩ | MDP: states, actions, transition matrix, reward, discount factor |
| P^a_{ss'} = ℙ[S_{t+1}=s' ∣ S_t=s, A_t=a] | transition matrix (L11 p.9) |
| γ ∈ [0,1] | discount factor (L11 p.9). Only named in S10 and not explained further |
| D = {(x_i, y_i)} | supervised dataset notation on L11 p.6 (subscript i, not superscript (i)) |
| Later in L11 (S11): G_t, π(s), π(a∣s), v_π(s), q_π(s,a), Q(S,A), α, ε | not taught in S10 |

Conventions: in k-means, distances are **squared Euclidean**. The labels {0,1} vs {−1,1} do not apply to these unsupervised topics. In the regularization formula on L10 p.35 the λ sum runs from **j = 1** to n with 1/(2m), consistent with earlier lectures.

---

## 3. Evaluation signals (emphasis, "keep in mind", skipped material)

Exam statements are in §0. Other emphasis, quoted:

**S09 (clustering)**
- ~18:35: "So **keep in mind the input**. We only need to have two things to be input. One is a number of clusters… and the second thing is the training set. And remember, this is unsupervised learning, so we don't need to input the label." Input = K and {x^(i)}.
- ~29:41: "Yeah, **just want to stress on here**. So this c^(i), what it means is this i data point, we assign it to the cluster, the centroid… it's c 10 equals to one. So this is just a notation thing." The c^(i) notation is emphasized.
- ~37:30: "Just keep in mind, we want to randomly initialize the centroid and then go this first step and second step… **for the first step, we are fixing the centroid… and we only update the assignment… for the second step, just remember we fix this assignment and we update the centroid**." Which variables each step fixes and which it updates (L9 p.24).
- ~43:56: "**we also need to keep in mind the cost function shouldn't go up, shouldn't increase.**"
- ~44:30: "**something we need to keep in mind: firstly, we should have k smaller than m**."
- ~1:02:40: "I think at least you shouldn't just like just believe your instinct. You just set three and just do it. At least try some different random initialization for different points and also for different k numbers."
- ~1:35:27: "there is **no rule of thumb** that we should choose k equals to any value. We can use that elbow method to help us make decision… but still you need to think of your application." (This answers the student question at 1:02:51.)
- ~1:37:56: "And the disadvantage here, **all the clusters created have a circular shape**… So that's **something we need to keep in mind** when we are using k-means algorithm."
- ~1:48:01: "**just keep in mind if you have a not circular distributed [data], you can use GMM** to solve your problem."
- ~1:46:56: GMM/EM formulas: "you don't need to remember this… we won't have kind of calculation for this part" (E4).
- Repeated across the session: J never increases (Quiz 3 and Quiz 5 explanations); multiple random restarts (pp.30, 31, 35); K depends on the application (pp.33–36, T-shirt example twice).

**S10a (PCA)**
- ~12:02: "So **one thing we need to keep in mind is that PCA is not linear regression**… In PCA, the error, that green line, is perpendicular to the feature vector. While in the linear regression, what we do is we measure the error between the predicted y value and the ground truth y value." Repeated twice ("This is something we need to keep in mind").
- ~20:02: "and then **something important is here**. So from the previous calculation, we didn't reduce anything. We didn't remove any information from our data… [U_reduce] we want to save k components… the rest… we want to remove it because they are less important." Information is lost only at step 4.
- ~33:58: "we try to put the eigenvalues in the descending order… **just something keep in mind: you always follow the descending order** to put all of your eigenvalues, and then you will keep the larger one."
- ~38:49 / ~40:05: the 0.01 threshold "is something you can decide by yourself. It's not like mandatory… 0.05 → 95 %, 0.1 → 90 %."
- ~42:18: shortcut: "we don't need to calculate this left side. This is a more complex equation. We can just use the eigenvalues."
- ~49:32: "**here is one thing we need to keep in mind** is for the PCA algorithm… everything we do is to the training dataset. Definitely, we still don't want our model to see anything on the validation set or the test set."
- ~52:15: overfitting: "it's not a good way to address overfitting… we want to use the regularization… **PCA is definitely not something that comes to our minds firstly when we want to address the overfitting**."
- ~53:14–55:55: "we recommend to not think of use PCA at the beginning… firstly we want to try to run your model on your original data… **definitely we don't want to use it at the very beginning**."
- ~26:51: the reading slides are "not mandatory" (E8).
- ~6:45: assignment link: "in our assignment, I think assignment four, we have some relatively bigger dataset, and we also have I think around like 10 features… we apply PCA, then we try to find the two principal components… and we visualize these two."

**S10b (RL)**
- ~5:58: "Learn to make a good sequence of decisions… **this is one important thing of RL**… It does not just give us a result, not a label, not a prediction, not a class. It will give us a sequence of decisions."
- ~9:26: "something important about reinforcement learning is it is close to the way humans learn: trial and error. **So this is the key thinking of reinforcement learning.**"
- ~16:00–18:00: RL data "is not independent identically distributed"; "each step of action… will affect the future actions… MDP"; "the ground truth we don't have it. We only know if we succeeded or not."
- ~19:30: "this **state is very important** because each time when agents take action, the state of the environment and the state of the agent itself will change."
- ~20:30: "the reward is something more related to the model itself. **We can design the reward function**."

**Skipped or de-emphasized**: GMM/EM formulas (no calculation); reading slides L10 pp.19–22; the anomaly-detection algorithm (only named, no method shown); L9 p.21 and p.24 videos (shown, not discussed). Quiz 7 was deferred to S10. L11 pp.12+ were deferred to the next lecture.

---

## 4. In-lecture quiz questions (8 quizzes)

### Quiz 1 – L9 p.5 (S09 ~7:24–8:30), select-all
"Which of the following statement are true? Check all that apply"
- A. In unsupervised learning, the training set is of the form {x^(1), x^(2), …, x^(m)} without labels y^(i)
- B. Clustering is an example of unsupervised learning
- C. In unsupervised learning, you are given an unlabeled dataset and are asked to find "structure" in the data
- D. Clustering is the only unsupervised learning algorithm.

**Answer: A, B, C.** Explanation (~8:06): "A… this is the correct answer. And for B… we just talk about it. And for C… This is also true. The structure is like the feature, the hidden relationship between the data… And the last one… not correct because we have lots of different unsupervised learning algorithm." She then named anomaly detection and dimensionality reduction (PCA). Student answers: inaudible. Concept: supervised vs unsupervised. Trick: the word "only" in D. Probably the "supervised vs unsupervised select-all" item referred to in the brief.

### Quiz 2 – L9 p.20 (S09 ~29:40–35:52), multiple choice (select-all; Gao: "Multi multiple choice")
"Suppose you run k-means and after the algorithm converges, you have: c^(1) = 3, c^(2) = 3, c^(3) = 5, …"
- A. The third example x^(3) has been assigned to cluster 5
- B. The first and second training examples x^(1) and x^(2) have been assigned to the same cluster
- C. The second and third training examples have been assigned to the same cluster.
- D. Out of all the possible values of k ∈ {1,2,…,K} the value k=3 minimizes ‖x^(2) − u_k‖²   (u_k is a slide typo for μ_k)

**Answer: A, B, D.** Students answered "ABD" (Otter wrote "ABB"); Gao: "Okay, that's correct" (~33:14). Explanation: "c^(3) equals to five means the same example has been assigned to cluster five… x1 and x2 assigned to the same cluster because they both equal three… For C… we know they are different. And for D… the algorithm has already converged… we calculate the distance between this x2 to any of the centroids. The third one gives the closest distance." Follow-up student question (35:34): "we cannot get the number of clusters?" Answer: "**we cannot tell**… at least… five, but there might be six, sevens." Concept: c^(i) = argmin_k ‖x^(i) − μ_k‖². Tricks: C (different indices); D needs "converged" (after convergence the assignment step no longer changes c^(i)); K is unknown but K ≥ 5.

### Quiz 3 – L9 p.25 (S09 ~39:37–43:56), single choice ("This is single option")
"Suppose you have implemented k-means and to check that it is running correctly. You plot the cost function J(c^(1),…,c^(m), μ_1,…,μ_k) as a function of the number of iterations. Your plot looks like this:" [the curve decreases overall but has **three upward bumps**; y-axis labelled J(θ)]
- A. The learning rate is too large.
- B. The algorithm is working correctly.
- C. The algorithm is working, but k is too large.
- D. It is not possible for the cost function to sometimes increase. There must be a bug in the code.

**Answer: D.** Students said "A. A." first, then "C maybe B". Explanation: "in k-means algorithm, we actually **do not have a learning rate**… for B… the cost function should be something like this with number of iterations, so **it won't go up**… every time when you update whether the new centroids or you give the new assignments… it's trying to minimize the distance… so we won't have a growing trend… for C… for k, it… depends on you… it doesn't mean if the k is large, you will get higher cost function… D… is the correct answer." Concept: each k-means step minimizes J over one block of variables, so J is non-increasing. Trick: A borrows gradient-descent diagnosis (an increasing J with GD means α too large). Likely the "k-means cost behaviour" sample question.

### Quiz 4 – L9 p.31 (S09 ~51:13–54:02), single choice
"Which of the following is the recommended way to initialize k-means?"
- A. Pick a random integer i from {1,…,k}. Set u_1 = u_2 = ⋯ = u_k = x^(i)
- B. Pick k distinct random integers i_1,…,i_k from {1,…,k}. Set u_1 = x^(i_1), …, u_k = x^(i_k)
- C. Pick k distinct random integers i_1,…,i_k from {1,…,m}. Set u_1 = x^(i_1), …, u_k = x^(i_k)
- D. Set every element of u_i ∈ ℝⁿ to a random value between −ε and ε, for some small ε.

**Answer: C.** A student said "Think it's C" (Otter: "Think it's seen"). Gao confirmed "So C is [the answer]" (Otter: "So C is at 10"). Explanation: A puts "all of the centroids to the same position"; B vs C: "This is from one to K, and this is from one to M… we are not picking from the centroids. We are picking from the data points"; D "though we are trying to set different centroids, we are still set them in very close distance… will not help us to avoid the local minima." Trick: B looks right but samples from the wrong index set, so it is not a random choice among the m examples. D mimics NN weight initialization (symmetry breaking), which is not appropriate here.

### Quiz 5 – L9 p.35 (S09 ~58:41–1:02:51), single choice
"Suppose you run k-means using k=3 and k=5. You find that the cost function J is much higher for k=5 than for k=3. What can you conclude?"
- A. This is mathematically impossible. There must be a bug in the code.
- B. The correct number of clusters is k=3
- C. In the run with k=5, k-means got stuck in a bad local minimum. You should try re-running k-means with multiple random initializations.
- D. In the run with k=3, k-means got lucky. You should try re-running k-means with k=3 and different random initializations until it performs no better than with k=5

**Answer: C.** Students said "C". Explanation: A: "when we see the cost function go up [over iterations] that's something wrong, but here… this cost function [decreasing with K] is for the global optima… the local optima may also make the algorithm converge… k equals to five has higher cost value. That maybe cause you're stuck in the local optimum"; B: "there's no correct or wrong number of clusters. It really depends on your need"; C correct; D: "There's no lucky or not… definitely not correct." Concept: the global-minimum J*(K) is non-increasing in K, but a single run can stop at a local optimum. Trick: A is tempting because of Quiz 3, but here J is compared **across K**, not across iterations.

### Quiz 6 – L10 p.6 (S09 ~1:54:25–1:58; recap S10a ~5:24), single choice
"Suppose we apply dimensionality reduction to a dataset of m examples {x^(1),…,x^(m)}, where x^(i) ∈ ℝⁿ. As a result of this, we will get out:"
- A. A lower dimensional dataset {z^(1),…,z^(k)} of k examples where k ≤ n.
- B. A lower dimensional dataset {z^(1),…,z^(k)} of k examples where k > n.
- C. A lower dimensional dataset {z^(1),…,z^(m)} of m examples where z^(i) ∈ ℝ^k for some value of k and k ≤ n.
- D. A lower dimensional dataset {z^(1),…,z^(m)} of m examples where z^(i) ∈ ℝ^k for some value of k and k > n.

**Answer: C.** Students said "C again. C." S10 recap: "k is definitely smaller or equal to n. And because when we are doing dimensionality reduction, we won't cut or remove any data points. So the data points should be the same as our original amount of data. So this one should be C." Trick: A reduces the number of examples instead of the dimension. (The S09 explanation of C, ~1:56–1:58, is garbled.)

### Quiz 7 – L10 p.10 (posed S09 ~2:03:13 as homework; answered S10a ~8:33–10:20), select-all
"Suppose you have a dataset {x^(1),…,x^(m)} where x^(i) ∈ ℝⁿ. In order to visualize it, we apply dimensionality reduction and get {z^(1),…,z^(m)} where z^(i) ∈ ℝ^k is k-dimensional. In a typical setting, which of the following would you expect to be true? Check all that apply."
- A. k > n
- B. k ≤ n
- C. k ≥ 4
- D. k = 2 or k = 3 (since we can plot 2D or 3D data but don't have ways to visualize higher dimensional data)

**Answer: B, D.** "the new dimension cannot be larger than the original one, so definitely the first one is not correct… the second one is right… we can visualize data on the plane, which is two dimension, or… in the cube, which is three dimension. So we will take B and D" (Otter: "D and D"). Trick: B is always true, and it is easy to tick only D.

### Quiz 8 – L10 p.31 (S10a ~44:50–46:30), select-all
"Suppose we run PCA with k = n, so that the dimension of the data is not reduced at all. (This is not useful in practice but is a good thought exercise.) Recall that the percent / fraction of variance retained is given by Σ_{i=1}^k S_ii / Σ_{i=1}^n S_ii. Which of the following will be true? Check all that apply."
- A. U_reduce will be an n × n matrix
- B. x_approx = x for every example x
- C. The percentage of variance retained will be 100%
- D. We have that Σ_{i=1}^k S_ii / Σ_{i=1}^n S_ii > 1

**Answer: A, B, C.** Students said "ABC" (also "ABN" = ABC). Explanation: "k is impossible to be larger than n… the sum… shouldn't be larger than one… we still have the n by n matrix… x approximate equals to x… because we didn't remove anything… 100%… because we save all the information." Concept: U is orthogonal, so UUᵀ = I and reconstruction is exact. Trick: D (the ratio is at most 1 because S_ii ≥ 0). Likely the "PCA select-all" sample question, or Quiz 7.

**Other questions posed to the class** (rhetorical, no options): "So what's the difference between supervised… and unsupervised learning?" (S09 ~2:00); "What is the right value of K?" (L9 p.33: "some people like me, I might say… two clusters, but some other people may prefer… four"); "I don't know if any of you have played some similar game" (S10b ~2:45).

---

## 5. Worked examples / calculations

### WE1 – PCA by hand on 6 points (L10 pp.25–26; S10a ~29:24–36:55). In the Sample Questions deck.
Data: (−1,−1), (−2,−1), (−3,−2), (1,1), (2,1), (3,2).

1. **X** (6×2), rows = points. Feature means μ₁ = μ₂ = 0, so no centering is needed ("Mean of two features are both 0. Do not need to zero-center"). Gao: "if you find the mean value of the feature is not zero, you will need to calculate the mean value, and then subtract".
2. **XᵀX** = [[28, 18], [18, 12]]. **C = XᵀX/(6−1) = [[5.6, 3.6], [3.6, 2.4]]**.
3. Eigen-decomposition: trace = 8, det = 5.6·2.4 − 3.6² = 13.44 − 12.96 = 0.48, λ = 4 ± √(16 − 0.48) = 4 ± 3.93954.
   - **S = diag(7.93954, 0.06046)**. The slide shows 7.9395 and **0.0604**; exact rounding is **0.0605**.
   - **U = [[0.838, −0.545], [0.545, 0.838]]** (exact 0.83849, 0.54491). Eigenvector signs are arbitrary: numpy returns −u, which flips the signs of Z.
4. Keep k = 1: **U_reduce = [0.838, 0.545]ᵀ**.
5. **Z = X U_reduce = [−1.38, −2.22, −3.61, 1.38, 2.22, 3.61]ᵀ**. Exact: −1.38341, −2.22190, −3.60530. With the rounded U the third value is −3.604, which rounds to −3.60, while the slide's −3.61 is the exact value rounded.
6. **X_re = Z U_reduceᵀ**: (−1.160, −0.754), (−1.863, −1.211), (−3.023, −1.965), and the mirror images. (Not computed on the slide; verified.)
- Extra checks (Python): squared projection errors 0.0862, 0.0632, 0.0018 (×2 each), average 0.05038. Total variation (1/m)Σ‖x‖² = 6.667. Ratio 0.00756 = 1 − 7.9395/8. **Variance retained 99.24 %**, so k=1 passes the 99 % rule.
- With C = XᵀX/m instead: C = [[4.667, 3], [3, 2]], eigenvalues 6.616 and 0.0504. **U, Z and the 99.24 % are identical**; only S scales by (m−1)/m.

### WE2 – k-means animation (L9 pp.10–18; S09 ~24:30–27:30)
About 30 2-D points in two blobs. K = 2, initial centroids red ≈ (−2, 2) and blue ≈ (2, −2).
- Iteration 1: assignment (p.12), then the centroids move to about red (−0.5, 1.5) and blue (0.5, −1.2) (p.13).
- Iteration 2: reassignment (p.14), then the centroids move to about red (0.8, 2.4) and blue (−0.5, −2.0) (p.15).
- Iteration 3: final assignment, with converged centroids at about red (2.2, 2.4) and blue (−2.0, −2.4) (pp.16–18).
- Coordinates are read off the plots and are approximate. Key point (Gao): "some of them may change because now they are closer to the new centroids… finally it will converge."

### WE3 – Storage compression (S09 ~1:51; S10a ~1:17)
9 points in 2-D need 9 × 2 = 18 storage units. Projected onto x₁′ (1-D) they need 9 × 1 = 9 units. In general: m×n numbers become m×k (+ n×k for U_reduce if you need to reconstruct). L10 p.33: x ∈ ℝ¹⁰⁰⁰⁰ → z ∈ ℝ¹⁰⁰⁰.

### WE4 – Choosing k narrative (S10a ~39:27–40:30)
10 features. Try k = 9, 8, …, 1 and compute the ratio each time. "until k equals to three, it meets the requirement… we will choose k equals to three… 99 % of variance is retained." Thresholds: 0.01 → 99 %, 0.05 → 95 %, 0.1 → 90 %.

### WE5 – Country data visualization (L10 pp.7–9)
About 50 country features (GDP, per-capita GDP, HDI, life expectancy, Gini, household income…) reduced to (z₁, z₂), e.g. Canada (1.6, 1.2), USA (2, 1.5). Gao: z₁ and z₂ "could be some combination like GDP over the population" (S10a ~7:00). Illustrative numbers only.

### WE6 – Random-restart procedure (L9 p.30)
For i = 1…100: random init, run k-means, compute J. Pick the clustering with the lowest J (no calculation).

### WE7 – GMM probability (L9 p.41)
A point inside the blue cluster gets P(blue)=1, P(green)=0, P(cyan)=0. A border point gets P(blue)=0.2, P(green)=0, P(cyan)=0.8, which sums to 1 as it should. The EM formulas on L9 p.43 are reference only (E4).

Verification of the `estudio` problems (see Appendix B): S09 P1 (centroids (1.5, 2.0), (4.33, 5.67)), P2 (J = 1.0556), P4 (responsibility 0.75), S10 P2/P3/P4 and S10 P1 (99.24 %) are numerically correct. S10 P1's S₂₂ = 0.2416 should be 0.2418.

---

## 6. Conceptual key points and misconceptions (T/F and select-all material)

### Supervised / unsupervised / RL
- T: unsupervised training data is {x^(i)} with no y^(i); the goal is to find structure.
- T: clustering, anomaly detection and dimensionality reduction (PCA) are all unsupervised (L9 p.6; S10b ~13:33 "PCA is also unsupervised learning").
- F: "clustering is the only unsupervised algorithm".
- T (S10b): RL has **no fixed dataset**. The data come from agent–environment interaction, are **not i.i.d.** ("previous outputs influence future inputs"), and there is **no ground truth** (only success/failure). The output is a **sequence of decisions**, not a label or prediction.
- T: RL is "closest to the way humans learn: trial and error".

### k-means
- Inputs: K and the unlabeled training set; x ∈ ℝⁿ without x₀.
- Two steps: **cluster assignment** (fix μ, update c) and **move centroid** (fix c, update μ = mean of the assigned points). Each step minimizes J over its own block of variables, so **J never increases from one iteration to the next**. An increase means a bug. J can stay constant; strictly decreasing is not required.
- F: "k-means has a learning rate". It has none.
- J*(K) (the **global** optimum) is non-increasing in K, and J* = 0 when K = m with distinct points. A single run can be worse for larger K (local optimum), so the fix is more random restarts, not concluding "K=3 is correct".
- **Requires K < m** (slide: "Should have K < m").
- Recommended init: pick K **distinct training examples at random** (indices from {1,…,m}) as centroids. Not all centroids equal, not indices from {1,…,K}, not small random values.
- **Local optima** depend on the init. Run e.g. 100 random inits and keep the clustering with the **lowest J** (not the average).
- Choosing K: **elbow method** (J vs K, choose near the elbow, e.g. 3). There is **no "correct" K**; it depends on the downstream purpose (T-shirt sizes S/M/L vs XS–XL). "No rule of thumb."
- k-means works even for **non-separated** data (T-shirt sizing).
- Advantages: simple, easy to implement, many use cases. Disadvantage: **clusters are circular (spherical)**, because the assignment uses only the Euclidean distance to the mean. It fails on elongated or diagonal clusters (L9 p.37).
- Misconception said in class (S09 ~24:05): "k-means… is **not an optimization algorithm**. It's just for classification." This is **false or misleading**. k-means is clustering, not classification, and it minimizes the distortion J by alternating minimization. The same lecture calls J the "optimization objective" (L9 pp.22–23). An exam would follow the slides.

### GMM / EM (concept only, no calculation, E4)
- Each cluster is a Gaussian with mean μ and variance σ² (1-D) or covariance matrix Σ (n-D). Points get **probabilities** of membership (soft assignment); k-means makes hard assignments by distance.
- GMM handles non-circular (elliptical) clusters. "K-means only considers the mean to update the centroid while GMM takes into account the mean as well as the variance."
- EM is described as an **idea**, not one algorithm: "It's not a method… more like the idea… first calculate and then update". E-step: probability that each point belongs to each cluster. M-step: update the Gaussian parameters. Gao says k-means follows the same two-step logic.
- DBSCAN, hierarchical clustering and anomaly-detection algorithms were **not covered** (anomaly detection was only named and shown as a spike in a signal).

### PCA
- Purposes: **compression** (less memory/disk, faster learning) and **visualization** (k = 2 or 3).
- Dimensionality reduction keeps **m examples** and reduces n → k with **k ≤ n**.
- PCA finds the low-dimensional (hyper)plane that minimizes the **squared projection error** (orthogonal distance). **It is not linear regression**: regression minimizes vertical error in y and treats y as special, while PCA treats all features alike and has no y.
- Preprocessing: **mean normalization** (subtract μ_j) is required, and **feature scaling** is needed if features have different scales (house size vs number of bedrooms). Otherwise the covariance is not XᵀX/(m−1) and large-scale features dominate.
- Steps 1–3 lose no information. Loss happens only when k < n columns are kept in **U_reduce (n×k)**.
- Eigenvalues must be sorted in **descending** order; keep the largest.
- **Choose k**: the smallest k such that (avg squared projection error)/(total variation) ≤ 0.01, equivalently Σ_{i≤k}S_ii / Σ_{i≤n}S_ii ≥ 0.99. The threshold is the user's choice (95 %, 90 %…). The S shortcut avoids recomputing the reconstruction for each k.
- k = n: U_reduce is n×n, x_approx = x, 100 % retained, and the ratio can never exceed 1. Note that **Z = XU is a rotation of X, not equal to X**. Gao said at ~24:00 that "the new feature will be exactly same as our original features", which is imprecise: only the **reconstruction** equals X.
- The **PCA mapping is fitted on the training set only** and then applied to the CV and test sets.
- **Using PCA to prevent overfitting is bad practice. Use regularization.** ("This might work OK, but isn't a good way.")
- **Do not start with PCA.** First run on the raw data, and use z only if that does not work (slow, memory).
- The choice of 1/m or 1/(m−1) in C changes the eigenvalues by a constant factor but **not U, Z or the % variance retained**.

### Effect of hyperparameters
- **K (k-means)**: larger K means a lower global-optimum J. K = m gives J = 0, which is useless. K = 1 puts the centroid at the overall mean and J equals the total variance.
- **Number of restarts**: more restarts mean a lower chance of a bad local optimum.
- **k (PCA)**: larger k means a lower reconstruction error and more variance retained. k = n retains 100 %.
- **Threshold (0.01 / 0.05 / 0.1)**: a smaller threshold gives a larger k.
- **γ (discount factor)**: only defined as γ ∈ [0,1] in S10.

### Diagnosis rules
- k-means J vs iterations goes up: **bug** (not a learning rate, not a too-large K).
- J(K) curve not monotone, e.g. J(5) > J(3): **local optimum**, so rerun with multiple random inits.
- PCA retained variance < target: increase k.

---

## 7. Formulas to USE (instructors' form)

**k-means**
$$c^{(i)} := \arg\min_{k\in\{1,\dots,K\}} \lVert x^{(i)}-\mu_k\rVert^2 ,\qquad \mu_k := \frac{1}{|\{i:c^{(i)}=k\}|}\sum_{i:c^{(i)}=k} x^{(i)}$$
- x^(i) ∈ ℝⁿ (no x₀); μ_k ∈ ℝⁿ centroid; c^(i) cluster index.

$$J(c^{(1)},\dots,c^{(m)},\mu_1,\dots,\mu_K)=\frac{1}{m}\sum_{i=1}^{m}\lVert x^{(i)}-\mu_{c^{(i)}}\rVert^2 ,\qquad \min_{c,\mu} J$$
- Factor 1/m (no ½). Called "distortion" on L9 p.30.

**Gaussian (GMM, reference only)**
$$f(x\mid\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}e^{-\frac{(x-\mu)^2}{2\sigma^2}} ,\qquad f(x\mid\mu,\Sigma)=\frac{1}{(2\pi)^{n/2}\lvert\Sigma\rvert^{1/2}}e^{-\frac12(x-\mu)^T\Sigma^{-1}(x-\mu)}$$
- The slide's multivariate normalisation "1/√(2πΣ)" is wrong; the correct form is above (Appendix A).

E-step: $w_{ik}=\dfrac{\pi_k\,p_k(x_i\mid\mu_k,\Sigma_k)}{\sum_{m=1}^K \pi_m\,p_m(x_i\mid\mu_m,\Sigma_m)}$. M-step: $N_k=\sum_i w_{ik}$, $\pi_k=N_k/N$, $\mu_k=\frac1{N_k}\sum_i w_{ik}x_i$, $\Sigma_k=\frac1{N_k}\sum_i w_{ik}(x_i-\mu_k)(x_i-\mu_k)^T$. **No calculation on the exam (E4).**

**PCA (6 steps, L10 pp.16–18)**
1. $\mu_j=\frac1m\sum_{i=1}^m x_j^{(i)}$; replace $x_j^{(i)}\leftarrow x_j^{(i)}-\mu_j$ (and scale features if needed).
2. $C=\dfrac{1}{m-1}X^TX$ (n×n), with X m×n mean-normalized.
3. `[U,S,V] = svd(C)` (or eig): $U=[u^{(1)}\cdots u^{(n)}]\in\mathbb{R}^{n\times n}$, $S=\mathrm{diag}(S_{11}\ge S_{22}\ge\dots)$.
4. $U_{reduce}=[u^{(1)}\cdots u^{(k)}]\in\mathbb{R}^{n\times k}$.
5. $Z=XU_{reduce}$ (m×k); per example $z^{(i)}=U_{reduce}^T x^{(i)}$ (k×1).
6. $X_{re}=ZU_{reduce}^T$ (m×n); per example $x_{approx}^{(i)}=U_{reduce}z^{(i)}$.

**Choosing k**
$$\frac{\frac1m\sum_{i=1}^m\lVert x^{(i)}-x^{(i)}_{approx}\rVert^2}{\frac1m\sum_{i=1}^m\lVert x^{(i)}\rVert^2}\le 0.01 \iff 1-\frac{\sum_{i=1}^{k}S_{ii}}{\sum_{i=1}^{n}S_{ii}}\le 0.01 \iff \frac{\sum_{i=1}^{k}S_{ii}}{\sum_{i=1}^{n}S_{ii}}\ge 0.99$$
- The numerator is the average squared projection error; the denominator is the "total variation in the data" (with mean-normalized x). L10 p.30 writes the denominator sum to m, which is a typo for n.
- For a 2×2 C: λ₁+λ₂ = trace(C) and λ₁λ₂ = det(C), so the % retained can be found without eigenvectors.

**Regularization (L10 p.35, recap)**
$$\min_\theta \frac{1}{2m}\sum_{i=1}^m\big(h_\theta(x^{(i)})-y^{(i)}\big)^2+\frac{\lambda}{2m}\sum_{j=1}^n\theta_j^2$$

**RL (as taught in S10)**: MDP ⟨S, A, P, R, γ⟩; $\mathcal{P}^a_{ss'}=\mathbb{P}[S_{t+1}=s'\mid S_t=s,A_t=a]$ (each row sums to 1 over s'); γ ∈ [0,1].

*Cross-reference only. Taught in S11, not S10 (L11 pp.12–24):* return $G_t=R_t+\gamma R_{t+1}+\dots=\sum_{k=0}^\infty\gamma^kR_{t+k}$; policy a = π(s) or π(a∣s); $v_\pi(s)=\mathbb{E}_\pi[G_t\mid S_t=s]$; $q_\pi(s,a)=\mathbb{E}_\pi[G_t\mid S_t=s,A_t=a]$; Bellman $v_\pi(s)=\mathbb{E}_\pi[R_t+\gamma v_\pi(S_{t+1})\mid S_t=s]$; ε-greedy (random action with probability ε_t, otherwise argmax_a′ Q); model-based (known MDP, planning by DP) vs model-free (unknown MDP); Q-learning update $Q(S_t,A_t)\leftarrow Q(S_t,A_t)+\alpha\big(R_t+\gamma\max_aQ(S_{t+1},a)-Q(S_t,A_t)\big)$ (off-policy). Note that the slides index the reward of the step as R_t, not R_{t+1}.

---

## 8. Student questions asked in class and the answers

| # | Time | Question (cleaned) | Answer (paraphrase + key quote) | Comment |
|---|---|---|---|---|
| Q1 | S09 19:20 | "Just explain again how you updated the new μ₁ and μ₂." | Re-explained on the board (19:36–22:51): assign each point to the closest centroid, then "we calculate this points' mean value… now you don't need to care about your initial centroid… go back to this first step". | Correct. |
| Q2 | S09 22:51 | "If we take the mean of those points within the first centroid, will they always be closest to that mean?" | "Yeah, for those centroids, they are close… in reality, later we will show the example." | **Answer is vague.** The correct answer is no: after the centroids move, some points can become closer to another centroid and get reassigned (shown on L9 p.14). |
| Q3 | S09 23:19 | "Is it similar to gradient descent or the normal equation?" | "they are different because gradient descent is like optimization method, and this k-means is for classification… It's not an optimization algorithm." | **Misleading** (see §6). k-means is coordinate descent on J. It needs no gradient and no learning rate, but it is an optimization of J. |
| Q4 | S09 32:43 | "The exam is objective, like this?" | "Yeah, something similar, but it won't be the same question we had on the slides." | E3. |
| Q5 | S09 35:34 | "From this [c^(i) values] we cannot get the number of clusters? We can't say there were five?" | "we cannot tell… at least… five, but there might be six, sevens." | Correct (K ≥ 5). Good T/F material. |
| Q6 | S09 1:02:51 | "Is there a rule of thumb on how many [clusters] you can build?" | Interrupted by the break. At 1:35:27: "there is no rule of thumb… we can use that elbow method… but still you need to think of your application." | Correct. |
| Q7 | S10a ~24:52 | "Is U just an eigenvector of X?" | "You can take it like that, but… u is computed from the SVD… orthogonal… like a directional." | **Imprecise.** The columns of U are eigenvectors of the covariance matrix C = XᵀX/(m−1), not of X (X is m×n and generally not square). Equivalently they are the right singular vectors of X. |
| Q8 | S10a 35:05 | "The numbers in the S matrix show the importance… we can eliminate [the components] with lower values in S?" | "Yes… we put the largest one as S₁₁… descending order… these bigger values… are more the principal component… we can just remove the rest… keep the first one or first two, first three." | Correct. |

---

## 9. Exam-style question ideas (32)

Tags: [format | cognitive operation]. All numbers verified in Python (`verify_q.py`).

**1. [Short hand calculation | apply k-means one iteration]**
Points: (1,1), (2,1), (1,2), (4,3), (5,4), (4,5). K=2, μ₁=(1,1), μ₂=(5,4). Perform one cluster-assignment step and one move-centroid step. Give c^(i), the new centroids, and J before and after the centroid move.
Answer: c = (1,1,1,2,2,2). μ₁ = (4/3, 4/3) ≈ (1.333, 1.333), μ₂ = (13/3, 4) ≈ (4.333, 4). J with the old centroids = (0+1+1+2+0+2)/6 = 1.0. J after the move = 0.667. Reassignment changes nothing, so the algorithm has converged.
Explanation: the move-centroid step cannot increase J. Concept: k-means steps and distortion.

**2. [Inverse problem | reason backwards from a centroid]**
1-D data {1, 3, 7, 9, x}. After convergence with K=2, cluster 1 = {1, 3} and cluster 2 = {7, 9, x} with μ₂ = 9. (a) Find x. (b) Compute J.
Answer: (a) (7+9+x)/3 = 9 gives **x = 11**. (b) J = (1+1+4+0+4)/5 = **2.0**.
Concept: the centroid is the mean; J has the 1/m factor.

**3. [T/F + why | edge case K = m]**
"If K = m and the centroids are initialized at the m (distinct) training examples, the distortion J is 0, so K = m is the best choice."
Answer: **False.** J = 0 is correct, but such a clustering is useless. K must be < m (L9 p.28), and K should be chosen with the elbow method or the downstream purpose. Concept: J alone cannot select K.

**4. [Short calc | edge case K = 1]**
1-D data {2, 4, 6, 8}, K = 1. Where does the centroid converge and what is J?
Answer: μ = 5 (the mean). J = (9+1+1+9)/4 = **5** (the population variance). Concept: k-means with K=1 is the mean, and J is the total variance.

**5. [Which plot is consistent | diagnose curves]**
Four curves of J vs iteration for a k-means run: (A) a staircase that decreases and then stays flat; (B) a smooth decrease with one upward spike; (C) an increase that flattens; (D) oscillating values. Which can come from a correct implementation?
Answer: **A only.** J is non-increasing and may plateau. B, C and D imply a bug. Concept: Quiz 3 logic, asked as a figure question.

**6. [Select-all | k-means facts]**
Which are true? (A) k-means needs a learning rate α. (B) The cluster-assignment step holds μ₁…μ_K fixed. (C) The move-centroid step can increase J if the clusters are unbalanced. (D) Running k-means 100 times with random inits and picking the run with the lowest J reduces the risk of a bad local optimum. (E) k-means always finds the global minimum of J.
Answer: **B, D.** Concept: steps, local optima.

**7. [Diagnose scenario | multiple restarts]**
For K = 4 you run 6 random initializations and get J = 12.1, 15.8, 12.1, 19.4, 12.1, 15.8. Which clustering should you report, and what do the 15.8 and 19.4 runs mean?
Answer: report one of the J = 12.1 runs (the lowest cost). The others are local optima. Do not average the J values. Concept: L9 p.30 procedure.

**8. [Diagnose table | elbow plus local optimum]**
Best-of-1 runs give J(K) = 820, 310, 140, 190, 120, 115 for K = 1…6. What is wrong and what do you do?
Answer: J(4) > J(3) is impossible for the global optima, so the K = 4 run is stuck in a local minimum. Rerun with many random inits. After that the elbow is likely at K = 3, but the choice still depends on the application. Concept: Quiz 5 with an elbow table.

**9. [Single choice | initialization validity]**
With m = 4 training examples, a student sets K = 5 and initializes the centroids by picking 5 distinct training examples. What happens?
(A) Works fine. (B) Impossible: you cannot pick 5 distinct examples from 4; K must be < m. (C) J becomes negative. (D) It reduces to K = 4 automatically.
Answer: **B.**

**10. [Civil scenario | choose a method]**
Weigh-in-motion data (axle spacing vs gross weight) form long diagonal, elongated groups for different truck classes. A colleague's k-means splits each elongated group across clusters. What would you use instead and why?
Answer: a **GMM** (covariance captures elongated or elliptical shapes; it gives soft probabilities). k-means makes circular clusters because it uses distance to the mean only. Concept: L9 pp.37–44.

**11. [Compare methods | k-means vs GMM, short calc]**
1-D, two clusters with equal weights: cluster A has μ = 0, σ² = 1; cluster B has μ = 4, σ² = 4. Point x = 2. (a) Which cluster does k-means assign it to? (b) What is the GMM probability of belonging to A?
Answer: (a) a tie: x is equidistant from 0 and 4, so k-means cannot use the spread. (b) P(A) = 0.5·N(2;0,1) / [0.5·N(2;0,1) + 0.5·N(2;4,4)] = 0.0270/(0.0270+0.0605) ≈ **0.31**, so B (the wider cluster) is more likely (0.69).
Note: the lecturer said GMM calculations will not be examined, so use this as a concept check only.

**12. [Short hand calc | full PCA, new data]**
Mean-centered points (3,1), (−3,−1), (1,3), (−1,−3). Using C = XᵀX/(m−1): (a) C; (b) eigenvalues; (c) u^(1); (d) z for (3,1); (e) % variance retained with k = 1.
Answer: (a) C = [[20/3, 4], [4, 20/3]] ≈ [[6.667, 4], [4, 6.667]]. (b) 10.667 and 2.667. (c) (1/√2, 1/√2). (d) z = 4/√2 ≈ **2.828**. (e) 10.667/13.333 = **80 %**.
Concept: 6 steps, done by hand.

**13. [Short calc | reconstruction and projection error]**
For Q12, reconstruct (3,1) with k = 1 and verify the "average squared projection error / total variation" ratio.
Answer: x_approx = 2.828·(0.7071, 0.7071) = **(2, 2)**. The error is ‖(1, −1)‖² = 2, and every point has error 2, so the average is 2. Total variation = (1/m)Σ‖x‖² = 10. Ratio = **0.2**, matching 1 − 0.8. Concept: the two forms of the k-selection rule agree.

**14. [Inverse problem | trace/det trick]**
For 2-D mean-normalized data, C = [[5, 2], [2, 2]]. Without computing eigenvectors, what fraction of the variance does k = 1 retain?
Answer: λ₁ + λ₂ = 7 and λ₁λ₂ = 6, so λ = 6 and 1. Retained = 6/7 ≈ **85.7 %**. Concept: S_ii are the eigenvalues; their sum is the trace.

**15. [Inverse problem | missing eigenvalue]**
2-D PCA retains exactly 90 % with k = 1, and S₁₁ = 4.5. Find S₂₂ and trace(C).
Answer: 4.5/(4.5 + S₂₂) = 0.9 gives **S₂₂ = 0.5** and trace = 5.

**16. [Short calc | choose k with thresholds, edge result]**
S = diag(5.0, 2.8, 1.3, 0.5, 0.25, 0.15), n = 6. The smallest k for ≥90 %, ≥95 % and ≥99 %?
Answer: cumulative 0.50, 0.78, 0.91, 0.96, 0.985, 1.00, so **k = 3, 4, 6**. For 99 % no reduction is possible (k = n). Concept: L10 p.30; the trap is assuming some k < n always works.

**17. [T/F + why | normalization constant]**
"Computing C with 1/m instead of 1/(m−1) changes the principal directions and the % variance retained."
Answer: **False.** Both scale C by a constant, so U, Z and the ratio are unchanged and only S_ii change. (Verified on the slide example: S = 7.9395/0.0605 vs 6.616/0.0504, both give 99.24 %.)

**18. [Spot the error | worked solution]**
A student does PCA on (2,3), (4,4), (6,8): "C = XᵀX/(m−1) = [[28, 35], [35, 44.5]]; eigenvalues 72.2, 0.29; u^(1) = (0.621, 0.784)." What is wrong?
Answer: the data were **not mean-normalized** (means are 4 and 5). After centering, C = [[4, 5], [5, 7]], with eigenvalues 10.72 and 0.28 and u^(1) = (0.597, 0.802). The uncentered "C" is not a covariance matrix. Concept: preprocessing step 1.

**19. [Spot the error | ordering]**
A student keeps the eigenvector with eigenvalue 0.06 "because its projection error is the smallest". What is wrong?
Answer: keep the eigenvector with the **largest** eigenvalue (sort S descending). Projecting onto the largest-variance direction minimizes the projection error. Projecting onto the 0.06 direction would discard 99 % of the variance.

**20. [Order the steps | PCA pipeline]**
Put in order: (a) Z = XU_reduce; (b) subtract feature means and scale; (c) [U,S,V] = svd(C); (d) choose the smallest k with Σ_{i≤k}S_ii/ΣS_ii ≥ 0.99; (e) C = XᵀX/(m−1); (f) U_reduce = the first k columns of U.
Answer: **b, e, c, d, f, a.**

**21. [Dimensions | sizes and storage]**
m = 500, n = 40, k = 6. Give the sizes of X, C, U, U_reduce, Z and X_re, and the storage ratio if you keep Z and U_reduce.
Answer: 500×40, 40×40, 40×40, 40×6, 500×6, 500×40. Storage: (3000 + 240)/20000 = **16.2 %**.

**22. [Single choice | data leakage]**
Which PCA workflow is correct? (A) Fit PCA on all data, then split. (B) Fit PCA on the training set and apply the same U_reduce (and training means) to the CV and test sets. (C) Fit separate PCAs on the train, CV and test sets. (D) Fit PCA on the test set to choose k.
Answer: **B** (L10 p.33).

**23. [Civil scenario | PCA misuse]**
A damage classifier uses 10,000-dimensional acceleration spectra. Training error is 1 % and CV error is 18 %. A teammate proposes PCA to k = 50 "to fix overfitting". Your advice?
Answer: this is overfitting (high variance). The course says to use **regularization** (increase λ) and/or more data. PCA "might work OK, but isn't a good way." PCA is still legitimate for **speed-up/memory**, and only after first trying the raw data.

**24. [Compare | PCA vs linear regression, figure]**
In a figure of 2-D points with a fitted line, which error segments does PCA minimize: vertical segments to the line, horizontal segments, or perpendicular segments?
Answer: **perpendicular (orthogonal projection) segments**, and both features are treated equally. Linear regression minimizes vertical segments in y.

**25. [T/F + why | reconstruction with k = n]**
"With k = n, the new features Z are identical to X."
Answer: **False.** Z = XU is a rotation of X (different coordinates). Only the reconstruction X_re = XUUᵀ = X is identical. This corrects an imprecise statement from the lecture.

**26. [Predict effect | k in PCA]**
As k increases from 1 to n, what happens to (a) the average squared projection error, (b) the % variance retained, (c) the size of U_reduce?
Answer: (a) it decreases (non-increasing) to 0 at k = n; (b) it increases to 100 %; (c) n×k grows to n×n.

**27. [Select-all | RL vs supervised]**
Which are true of RL as defined in class? (A) Training data are i.i.d. samples from a fixed dataset. (B) The agent learns from interaction with an environment through trial and error. (C) The ground-truth action is known for every state. (D) The output is a sequence of decisions rather than a single label. (E) Actions affect future states.
Answer: **B, D, E.**

**28. [Civil scenario | identify RL elements]**
An adaptive traffic-signal controller at an intersection changes the phase every 10 s to reduce queues. Identify the agent, environment, state, action, reward and an episode.
Answer: agent = the signal controller. Environment = the intersection and its traffic. State = queue lengths and current phase at time t. Action = keep or switch phase. Reward = for example minus the total queue or delay (designed by the engineer). Episode = for example one peak-hour simulation from start to end.

**29. [Short calc | transition matrix property]**
In a slippery Frozen-Lake cell, the action "Right" moves right with probability 0.7, down with 0.2, and up with p. Find p and name the MDP element.
Answer: the probabilities over s′ sum to 1, so **p = 0.1**. This is the transition matrix P^a_{ss′} of ⟨S,A,P,R,γ⟩.

**30. [Single choice | MDP tuple]**
Which tuple defines an MDP as given in the lecture? (A) ⟨S, A, P, R, γ⟩ (B) ⟨S, A, R⟩ (C) ⟨X, y, θ, α⟩ (D) ⟨S, A, P, π, ε⟩
Answer: **A**, with γ ∈ [0,1].

**31. [Classify scenarios | supervised / unsupervised / RL]**
(a) Group 2,000 bridges by deterioration patterns with no labels. (b) Predict compressive strength from mix proportions using lab data. (c) A drone learns flight paths for inspection by trial and reward. (d) Reduce 300 sensor channels to 10 features for plotting.
Answer: (a) unsupervised (clustering); (b) supervised (regression); (c) RL; (d) unsupervised (PCA).

**32. [Short calc, cross-session (S11 content) | discounted return]**
Frozen Lake: reward 0 per step and +1 at G, which is reached at the 3rd step, γ = 0.9. Return from the start (G = R_t + γR_{t+1} + γ²R_{t+2})?
Answer: 0 + 0.9·0 + 0.81·1 = **0.81**. Tag: uses L11 p.14, which was taught in S11 and not in S10.

---

## Appendix A. Slide errata and transcript errors (the app must not copy these)

**Lecture 9**
1. pp.8, 24, 27 write **"u_k := average (mean)…"**, p.20 D writes **‖x^(2) − u_k‖²**, and p.31 options use **u_1…u_k, u_i**. The centroid symbol elsewhere (pp.8, 23, 28, 30) is **μ_k**. Use μ_k throughout.
2. p.24 / p.25: "μ_1,…,μ_k" with lowercase k (should be K). p.25 plot y-axis "**J(θ)**", but the k-means cost has no θ: it is J(c^(1..m), μ_1..K).
3. p.34: both elbow plots are **blank axes** in the PDF (the curves were animated or drawn live). The lecture only described one curve with an elbow near K = 3. Do not invent the second curve as if it came from the instructors (it is probably Ng's "no clear elbow" curve, but that is not verifiable here).
4. p.40: multivariate Gaussian written as **1/√(2πΣ) · exp(−½(x−μ)ᵀΣ⁻¹(x−μ))**. This is wrong for n-D. The correct form is **(2π)^{−n/2}|Σ|^{−1/2} exp(…)**. Also, Σ is a matrix and cannot sit under a scalar square root.
5. p.43 (copied from UCI notes): normalisation **(2π)^{−1}|Σ_k|^{−1/2}** is valid only for 2-D data (general: (2π)^{−d/2}). The notation switches to x_i, N, z_k.
6. p.31 option A: "Pick a random integer i from {1,…,k}" (written that way on purpose, but note the lowercase k vs K).

**Lecture 10 – PCA**
7. p.17: **"[S, U] = eig(C)"**. In MATLAB, `[V,D] = eig(A)` returns the eigenvectors first and the eigenvalues second, so the slide reverses the order. `eig` also returns the eigenvalues in ascending order, so they must be re-sorted descending (the lecturer stressed this).
8. p.18: the U_reduce matrix is rendered as "U = [u^(1) u^(2) … u^( )] ∈ ℝ^{n× }". The last index k and the "×k" are cut off, and the left side says U instead of U_reduce. Correct: **U_reduce = [u^(1) … u^(k)] ∈ ℝ^{n×k}**.
9. p.26: **S₂₂ = 0.0604** should be **0.0605** (exact 0.060457). Other values on the slide are correct to the digits shown (C, U, S₁₁ = 7.9395, Z = ±1.38, ±2.22, ±3.61).
10. p.30: the denominator **Σ_{i=1}^{m} S_ii** should be **Σ_{i=1}^{n} S_ii** (S is n×n; p.29 and p.31 have n).
11. pp.19–22 (reading): use **n = samples, p = variables** and SVD of X (V = principal directions). This conflicts with the course's m = samples, n = features and U from svd(C). Do not mix them in questions.
12. p.28: "Total variation in the data = (1/m)Σ‖x^(i)‖²" is valid only after mean normalization (implicit).

**Lecture 11 (pp.1–11)**
13. p.10/11 legend "**S: Safe**". The lecturer called S "the starting state" (conventional FrozenLake: S = Start). Treat S as the start cell (safe).
14. p.12 (S11 page, cross-reference): "Total reward = R_t + R_{t+1} + ⋯ = Σ_t^∞ R_t" has a sloppy index (should be Σ_{k=0}^∞ R_{t+k}). The handwritten annotations on pp.11–13 come from the later lecture.

**Statements by the lecturer that are wrong or imprecise (transcripts)**
15. S09 ~24:05: "k-means… **is not an optimization algorithm. It's just for classification.**" k-means is a clustering algorithm that minimizes J (L9 pp.22–24).
16. S09 ~37:00: the cost is "the square of distance between from the data points to **all of the centroids**". It is to the **assigned** centroid μ_{c^(i)} only.
17. S09 ~40:30: k-means steps "find the **global optimum**". k-means converges to a **local** optimum (as the same lecture later explains with L9 p.29).
18. S10a ~17:20: "we subtract this mean value **because we want to do the feature scale**". Mean normalization (centering) and feature scaling are two different operations, and the slide lists both.
19. S10a ~22:30: "U reduce… it's a **n by n** matrix. So our [Z] matrix will be n by k". This is a slip or ASR error. Correct: U_reduce n×k, Z = XU_reduce **m×k**.
20. S10a ~24:00: with k = n "the new feature will be **exactly same** as our original features". Only the **reconstruction** equals X; Z is rotated.
21. S10a ~24:52: "Is U just an eigenvector of X?" "You can take it like that". The columns of U are eigenvectors of **C**, not of X.
22. S10b ~10–12 min: reward described as "an error… the RL model… try to minimize the error". RL **maximizes** (discounted) reward; "error" is only an analogy (negative reward).
23. S10b ~24:00: Markov property stated as "the action taken right now will affect the future state… but it won't be affected by the previous". Correct statement: the next state depends only on the **current state and action**, not on the earlier history.
24. S10b ~20:45: "every step I take action… I won't get any result. But finally, I will have a reward". This describes only a sparse-reward case. In general a reward r_t is received at every step (L11 p.9).

**ASR (Otter) mis-hearings to normalise**
"quantum" = clustering; "transfer device learning" / "consumerized learning" = unsupervised learning; "PZA / PTA / EKA / ECA / TCA / AZA / piece of A" = PCA; "Kenyan / hanging / Kingman's algorithm" = k-means; "Gaussian means term model" = Gaussian mixture model; "s 10" = x^(10); "ABB" = ABD; "So C is at 10" = "So C is the answer"; "Think it's seen" = "Think it's C"; "D and D" = B and D; "ABN" = ABC; "i minus 1m" = m − 1; "dialysis Di dimension" = dimensionality reduction; "this is the new budget" = μ₃ (unclear); "the az" = x; "May" = Mei; "Ji Pei" = Qipei; "Richard" = Richard Sutton; "linguistic regression" = logistic regression; "MDT clerical decision process" / "microsystem" = Markov decision process / Markov; "bit by that agent" = beaten by that agent; "jogging its pose" / "pose" = dropping into holes / holes; "arrow" = error; "rule of the sum" = rule of thumb; "after break, we will have five inventors" = unclear (possibly "five minutes"); "Oracle South Bay…", "az samos…" = break chatter.

---

## Appendix B. Errors found in the `estudio/` notes

**S09 (`09 - …/estudio/`)**
1. *resumen.md* throughout: the lecturer is called "el profesor", but S09 was taught by **Yuezhen Gao**, not Dr. Mei.
2. *resumen.md*, "Elección del número de clusters K": "el profesor advirtió que muchas veces la curva no muestra un codo claro". **Not said in S09.** The transcript describes only one elbow curve (near K = 3); the second plot on L9 p.34 is blank in the PDF. The same claim appears in *flashcards.csv* ("its limitation is that many real datasets don't show a clear elbow"). It is Ng-course knowledge, not supported by this session.
3. *resumen.md*, "Quiz sobre visualización típica" is placed in S09 as resolved ("Reforzó que… k=2 o k=3"). In S09 the quiz was **left as homework** (~2:04:30) and was answered in **S10** (~8:33).
4. *resumen.md*, "Tareas pendientes": "Dejó pendiente discutir el formato exacto del examen final". The lecturer actually stated it in S09 (single + multiple choice, different from the slide questions, "we will notify you"). Nothing was deferred.
5. *resumen.md*, "Función de costo": attributes to the lecturer that k-means "sí está minimizando implícitamente esta función". She actually said "It's **not an optimization algorithm**" (24:05). The note's content is correct, but it hides an error made in the lecture.
6. *problemas.md* P3: J values "averaged over several random initializations". The course procedure keeps the **lowest** J across restarts (L9 p.30), not the average.
7. *flashcards.csv*: "J decreasing monotonically every iteration". More precisely, J is **non-increasing** (it can stay constant at convergence).
8. Numerically verified as correct: P1 (assignments {A,B,C}/{D,E,F}, μ₁ = (1.5, 2.0), μ₂ = (4.33, 5.67)), P2 (J = 1.0556), P4 (w = 0.75/0.25; but GMM calculations are not examinable per E4), P5 (z = 3.6, −1.8, 5.0, −6.8).

**S10 (`10 - …/estudio/`)**
9. *resumen.md*: again "el profesor" for Yuezhen Gao ("Invita… a él y a Gavin": she said "email me and Ji Pei [Qipei]").
10. *quiz.md* Q8 and *problemas.md* P5: Frozen Lake rewards (±1, 0) and the state/reward definitions for Frozen Lake were **not given in S10**; the lecturer deferred them to the next lecture. They are invented, plausible numbers.
11. *problemas.md* P1: S₂₂ = 0.2416 (inherits the slide's 0.0604 × 4). The exact value is **0.2418**. The rest is verified (C = [[22.4, 14.4], [14.4, 9.6]], Z = 2× the lecture Z, 99.24 %).
12. *resumen.md* / *quiz.md* Q7 / *flashcards.csv*: the Markov property is phrased as "each action affects the future but is not affected by the past beyond the current state". This copies the lecturer's loose wording. Precise version: P(S_{t+1} ∣ S_t, A_t, history) = P(S_{t+1} ∣ S_t, A_t).
13. *flashcards.csv*: "S = Safe (starting position)". The slide legend says "Safe", and the lecturer said "starting state". Acceptable, but note the slide's non-standard "Safe" (Appendix A #13).
14. Verified as correct: P2 (k = 4 for 95 %, k = 5 for 99 %), P3 (C = [[2.5, 1.75], [1.75, 1.3]]), P4 (k = n statements).
