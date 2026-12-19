# CIV E 779 — Source analysis, Sessions S07 (2026-10-16) and S08 (2026-10-23)

Real content: **S07 = Neural networks (Lecture 7, all 71 slides)**; **S08 = Deep learning and CNNs (Lecture 8, all 49 slides)**.
The folder names ("Deep Learning", "Clustering") are syllabus labels and do not match. The Otter titles ("Introduction to Neural Networks", "Introduction to Deep Learning and CNNs") do match this time.

Sources read in full: both transcripts (`.txt` plus `.srt` for the cue timestamps), Lecture 7 p.1–71 and Lecture 8 p.1–49 (rendered as images), the `estudio/` notes of both sessions, and, for cross-checking, the instructor notebook `CIV_E_779_Lecture_8_CNN_Example.ipynb`, the Assignment 4 statement and pages 16–28 of the "Final Exam – Sample Questions" deck. Every number below was checked in Python (scripts in the scratchpad: `s0708/verify.py`, `s0708/ideas.py`, `s0708/zero.py`).

Timestamp convention: Otter gives one timestamp per speaker turn, and some turns last 5–9 minutes. A quote marked "[S07 1:24–1:30]" lies inside the cue that starts at 1:24:16 and ends at 1:30:23. Hablante labels change between files: in S07, Hablante 1 = Mei; in S08, Hablante 2 = Mei and Hablante 1 is a student chatting before class.

---

## 0. Final-exam information found in these sessions

Neither session says anything explicit about the final exam: no format, no date, and no "this will be on the exam". What the sessions do give:

| Quote (verbatim, ASR as is) | Session / time | Interpretation |
|---|---|---|
| "So maybe I'll give you two minutes, three minutes. Do a calculation. See if we can get the the right answer for it." (forward-propagation exercise, L7 p.16–17) | S07 21:40–30:38 | This exact example (x=[1,2,3], Θ(1) 3×4, Θ(2)=[0.4 0.2 0.3 0.5] → 0.717) is **slide 16 of the Sample Questions deck**. In-class timed exercises become exam items. |
| "It's okay if you have a hard time to follow. I mean, it's the mathematical hybrid [=derivation]. We are going to share the slide so you can try to follow it after the class." | S07 1:24–1:30 | The general backprop derivation (L7 p.46–51) is not expected to be reproduced symbolically. The numeric mattmazur example is what was assigned for practice. |
| "after class go into details of numbers, try to replicate what is calculated here. You have a much better understanding how things work." (mattmazur example) | S07 1:30–1:37 | Explicit homework to redo the numeric backprop. It appears in the **Sample deck, slides 20–23**, with a handwritten weight update (w5 ← 0.4 − 0.1×0.0822). |
| "I don't think you will any ever write a complete backpropagation method by yourself. This is just you need to what you need to keep in mind." | S07 1:37–1:43 | Conceptual knowledge is expected (gradient checking, then turn it off), not implementation from scratch. |
| "Run [random] initialization. This is another very important point." | S07 1:37–1:43 | Zero / symmetric initialization is flagged as important. It is also Assignment 4 Q3.3. |
| "If we have a color image with three channels, so this the the picture is too small, so I will not ask you to calculate that. But after the class, you can look at it." … "It's a 308. You can do the calculation after the class." | S08 1:26–1:30 | The 3-channel conv quiz (−25) was left as homework and **is slides 27–28 of the Sample deck**. Expect a similar multi-channel computation. |
| "Tell me what's the what's the output size? … It's two by two, right?" (Quiz slide L8 p.36) | S08 1:18–1:30 | An output-size quiz was done in class. The Sample deck has an output-size slide (p.26) with a 5×5 example. |
| "So this is not a computer vision class. So I'm not expecting you to know how those computer images are calculated." | S08 12:58–14:13 | Image representation details are **not** examinable beyond "a matrix of 0–255 values, 1 channel (grayscale) or 3 channels (RGB)". |
| "batch normalization won't talk about it but just basically, we have a one batch of input. We just normalize them" | S08 1:04–1:12 | Batch normalization: only its name and its role as a vanishing-gradient remedy. |
| "So the first two [data, GPU] very obvious, right? So I will talk about the third one [gradient vanishing/exploding]." | S08 59:55–1:04 | Gradient vanishing/exploding is the technical challenge that was emphasized. |

Related course logistics announced in these sessions (not exam content):
- S07 1:11–1:14: "Look at the assignment [due] on this weekend, and also the new assignment will be released." Project: "team project and open topic … up to three people, and you have a presentation at the end of the class and submit a report." Details to follow by email.
- S08 1:43–1:45: the PyTorch MNIST notebook "will be part of your assignment to run it. You don't need to write too much code, but I would strongly suggest you to understand how that how that code work." This became **Assignment 4 Q2** (complete step 9: test your own handwriting).
- S08 02:30–08:29: the co-instructor (ASR "Eva", i.e. Yuezhen Gao) "is not a TA. She is actually officially a co-instructor"; Mei is "on sabbatical next year", so she will probably teach the course next year. S08 1:45: "next lecture will be present[ed] … about the cluster" (S09 = clustering, by the co-instructor).
- S07 00:08: "the last few weeks was taught by the [co-instructor; ASR 'contract']". So Mei took over from S07.

**Assignment 4 Q3 (quiz, 10 single-answer MCQs) covers exactly S07–S08.** The instructors' style for this material is therefore known. Items and answers are in §4.C.

---

## 1. Actual topics per session

### S07 — Friday 2026-10-16 — "Lecture 7 – Neural Network" — lecturer: **Qipei Mei** (whole session). Duration 1:43:04.

| Time (cue) | Topic | Slides L7 |
|---|---|---|
| 00:08–03:28 | All previous models are linear (linear/logistic regression, SVM: "the decision boundary … always a line"). Non-linear hypothesis. | p.1–3 |
| 03:29–08:54 | What we see vs what the computer sees (pixel matrix); bridge-vs-building classification; idealized pixel-1/pixel-2 plot; high dimensionality. | p.4–7 |
| 08:54–14:45 | Brain vs computer (FEA contour vs recognizing a bridge); biological neuron and threshold; introduction of the logistic unit. | p.8–12 |
| 14:45–21:40 | Logistic unit = logistic regression (θᵀx, sigmoid); bias x0 = 1; stacking units; input / hidden / output layers; forward propagation. | p.13–14 |
| 21:40–30:38 | Θ index convention; dimension s_{j+1} × (s_j + 1); **in-class exercise** (2–3 min): forward pass → 0.426, 0.599, 0.525 → 0.717. | p.15–17 |
| 30:38–34:18 | Output activation depends on the task (no sigmoid for house price); "Why do we need activation function?" (student answer); nonlinearity in every layer. | p.17 |
| 34:18–40:17 | NN learns its own features (hidden layer = learned features; face-recognition anecdote); deeper architectures; AND gate. | p.18–20 |
| 40:17–46:46 | AND boundary 20x1 + 20x2 = 30; OR; NOT; multi-class one-hot output; sigmoid smooth and differentiable. | p.20–25 |
| 46:46–53:03 | Other activations (ReLU emphasized); LeNet-5 digit video (CNN, 1990s); history: Rosenblatt perceptron 1962. | p.26–29 |
| 53:03–59:33 | Minsky & Papert 1969; XOR not linearly separable → "first winter"; symbolic rules / expert systems; 1986 backprop (Rumelhart, Hinton, Williams); "MLP = multi-layer perceptron = neural network". | p.30–32 |
| 59:33–1:05:46 | 1990–2005 SVM / Bayesian dominance; NNs "banished from NeurIPS"; 2005–2012 attempts; ImageNet + Hinton's GPU-trained deep net. | p.33–36 |
| 1:05:46–1:11:53 | Importance of data; the term "deep learning"; AlphaGo, ChatGPT; Turing Award 2018; Nobel 2024. | p.37–38 |
| 1:11:53–1:14:19 | Hinton, Fei-Fei Li, NVIDIA (people + data + GPU); break; announcements (assignment, project). | p.39 |
| 1:14:19–1:14:36 | "So who wants to go first?" / "Sure." / "That's finished." Unclear: possibly a student activity that was not recorded. No content. Whether anything here is examinable is unknown. | — |
| 1:14:36–1:21:12 | Training: cost function for classification (log loss summed over K outputs + regularization) and regression (squared error); gradient descent; vectorized forward propagation. | p.40–45 |
| 1:21:14–1:30:23 | Backprop = chain rule; ∂J/∂a = a − y; ∂a/∂z = a(1 − a) ("if there's no activation … just one"); ∂z/∂Θ = a_j; δ terms; error propagated right to left; algorithm; advantages (fast, analytical, only the learning rate to tune). | p.46–53 |
| 1:30:23–1:37:13 | mattmazur 2-2-2 numeric example (forward → J = 0.2984 → δ → ∂J/∂w5 = 0.0822 → hidden δ → ∂J/∂w1); gradient checking (two-sided difference; slow, use only for verification). | p.54–62 |
| 1:37:13–1:43:04 | Important notes (turn gradient checking off); zero / symmetric initialization fails; random init in [−ε, ε]; putting it together (architecture choice, steps 1–6); sklearn `MLPClassifier`; Canvas demo: XOR solved with `hidden_layer_sizes=(5,5,5)`, impossible with no hidden layer. | p.63–71 |

All 71 slides were shown. L7 p.36 (AlexNet diagram) was shown during the history part and its numbers were **not** explained.

### S08 — Friday 2026-10-23 — "Lecture 8 – Deep Learning" — lecturer: **Qipei Mei** (whole session). Duration 1:45:51.

| Time (cue) | Topic | Slides L8 |
|---|---|---|
| 00:04–02:30 | Students chatting before class (no content). | — |
| 02:30–08:29 | Admin (co-instructor role); "probably the most exciting topic of this course"; what a CNN is; filters (photography → digital → math g(x,y) = T[f(x,y)]). | p.1–6 |
| 08:29–14:43 | Filter = weighted linear combination of a pixel neighbourhood (mask w1…w9); cross-correlation vs convolution formulas (+i, +j vs −i, −j); pixels, RGB channels 0–255, grayscale = 1 channel. | p.7–8 |
| 15:06–23:35 | Hand calculation: correlation of the 5×5 image with mask [1..9] (first value 122, ASR "102"); why the result is 3×3; convolution = flip rows and columns, then correlate (118, 133…). | p.9–10 |
| 23:40–34:08 | Padding (zero → 7×7; duplication; reflection); box filter (blur), Gaussian filter (smoother blur), Sobel vertical / horizontal (edges). | p.11–14 |
| 34:18–43:29 | Normalizing constants 1/9, 1/16 ("weights … add to one"); **train the mask → CNN**; CNNs actually compute cross-correlation ("one thing you need to keep in mind"); why the flip does not matter when weights are learned. | p.15–16 |
| 43:34–48:10 | Convolution vs fully connected: parameter explosion (20 MP image → 20 M weights per neuron), resolution dependence, overfitting; flattening RGB for an FC network. | p.17 |
| 48:10–53:59 | Deep learning = very deep NN + representation learning; no clear boundary (>~10 layers); scaling with data (older algorithms plateau). | p.18–20 |
| 53:59–59:55 | Deep representation: edges → parts (eyes, nose) → faces, learned without being told. | p.21 |
| 59:55–1:12:04 | Why not 30 years ago: data, GPU, **gradient vanishing / exploding** (0.7^20 vs 2^20 illustration); ReLU, batch norm, ResNet skip connections; break (~1:11, "come back 3:25"); VGG-16 introduced. | p.22–28 |
| 1:12:04–1:18:51 | Conv layer with a "trained" ±1 filter on a 6×6 binary image; stride 1 vs 2; multiple filters → feature maps; colour image: a filter has 3 channel matrices. | p.29–33 |
| 1:18:56–1:30:55 | Input / output channels; "valid" vs "same" padding (zeros); output-size formula; **Quiz 1**: 5×6, 3×3, stride 2, valid → 2×2; **Quiz 2**: 3-channel conv with bias → 308 − 498 + 164 + 1 = −25 (homework); VGG-16 shapes (224×224×64: "64 sets of filters"). | p.34–39 |
| 1:30:57–1:37:34 | Pooling (max: 3, 9, 10, 5; average: 7/4 …), why pooling (subsampling keeps the object); halving 224 → 112 … → 7×7×512; flatten → FC → softmax; growth of CNN models; TensorFlow vs PyTorch. | p.40–46 |
| 1:37:34–1:45:50 | CPU vs GPU (the video on p.49 was not shown); **Colab demo of the PyTorch MNIST CNN** (explicit in/out channels, kernel size, CUDA, loss, SGD, `zero_grad`/`backward`/`step`, test with your own handwriting → Assignment 4 Q2); next lecture: clustering by the co-instructor. | p.47–49 |

All 49 slides were shown. p.45 (chart of CNN models: ResNet, Inception, EfficientNet, ViT…) was only flashed ("parameters just getting bigger").

**Topics in the task brief that were NOT covered in S07/S08** (the app should not treat them as taught content from these sessions):
- **Dropout, data augmentation, early stopping:** not mentioned. `early_stopping=False` and `validation_fraction` only appear as text in the sklearn signature on L7 p.71.
- **Batch normalization:** named only.
- **Receptive field:** not mentioned.
- **Number of parameters of a conv layer or of an FC layer:** never computed explicitly, but derivable from what was said: "64 set of filters … each filter will take three channels as the input". The instructor notebook (step "Parameters In-Depth") prints the kernel and bias sizes.
- **Softmax:** only referenced ("remember we have a soft max layer", S07 40:17–46:46; VGG legend "softmax"; notebook comment "softmax --> cross entropy loss"). No formula in these sessions.
- **tanh, Leaky ReLU, Maxout, ELU:** only on slide L7 p.26, not discussed. ReLU was discussed.
- **LeNet:** video only (L7 p.27). **AlexNet:** diagram (L7 p.36) plus history. **VGG-16:** walked through. **ResNet:** skip-connection concept (L8 p.26). Others: only on the p.45 chart.

---

## 2. Nomenclature (instructors' notation in L7/L8)

| Symbol | Meaning | Source / remarks |
|---|---|---|
| x = [x0, x1, …, xn]ᵀ, **x0 = 1** | input with bias unit | L7 p.13. "What is that usually? Just one" (S07 14:45). The bias is drawn as a "+1" node (p.20–22, 52, 65). |
| θ = [θ0 … θn]ᵀ, h_θ(x) = 1/(1+e^{−θᵀx}) | logistic unit = logistic regression | L7 p.13 ("Sigmoid (logistic) activation function"). |
| g(z) | activation function (sigmoid unless stated otherwise) | L7 p.15–17. "What is g here? The logistic function … or we call it activation function." |
| a_i^{(j)} | "activation" of unit i in layer j | L7 p.15. a^{(1)} = x (p.45). |
| a_0^{(j)} = 1 | bias unit added to each hidden layer | p.45 "(add a_0^{(2)})". |
| Θ^{(j)} | weight matrix mapping layer j → j+1; **dimension s_{j+1} × (s_j + 1)** | L7 p.15. Capital Θ for networks; lower-case θ for a single unit. Slide 17 writes h_θ(x) where it means h_Θ(x). |
| Θ^{(j)}_{ik} | weight **to unit i of layer j+1 from unit k of layer j**; k = 0 is the bias | p.15: a_1^{(2)} = g(Θ^{(1)}_{10}x0 + Θ^{(1)}_{11}x1 + …). Mei: "this one means the neuron number in the later layer. This zero is the early layer" (S07 21:40). |
| z^{(l)} = Θ^{(l−1)} a^{(l−1)}, a^{(l)} = g(z^{(l)}) | pre-activation / activation | p.45. |
| h_Θ(x) ∈ ℝ^K, (h_Θ(x))_k | network output, k-th output | p.23, 41. |
| L | total number of layers | p.25. |
| s_l | number of units in layer l, **not counting the bias unit** | p.25. |
| K | number of classes = number of output units (binary → 1 output unit) | p.25. |
| y ∈ ℝ^K one-hot | e.g. pedestrian [1 0 0 0]ᵀ, car [0 1 0 0]ᵀ, motorcycle [0 0 1 0]ᵀ, truck [0 0 0 1]ᵀ | p.24–25. |
| m, (x^{(i)}, y^{(i)}) | number of training examples, i-th example | p.24, 41. |
| λ | regularization parameter; the NN sum runs over l = 1..L−1, i = 1..s_l, j = 1..s_{l+1} (**bias weights excluded**) | p.41–42. |
| α | learning rate (gradient descent θ_j := θ_j − α ∂J/∂θ_j, "simultaneously update") | p.43. **Clash:** sklearn `MLPClassifier(alpha=0.0001)` (p.71) is the **L2 penalty**, but Mei said "alpha is learning rate" (S07 1:37) — wrong. |
| δ_k^{(l)} | error term of unit k in layer l. Output: δ_k^{(4)} = (a_k^{(4)} − y_k) a_k^{(4)}(1 − a_k^{(4)}) (**squared error + sigmoid**) | p.49. Not Ng's δ = a − y (cross-entropy). |
| ΔΘ^{(l)}_{ji} = −α δ_j^{(l+1)} a_i^{(l)}; update Θ := Θ + ΔΘ | ΔΘ here is **the step, with α and the minus sign inside** | p.46–51. Not Ng's gradient accumulator Δ. |
| ε | (a) gradient-checking perturbation; (b) random-init half-range [−ε, ε] | p.62, p.66. Same symbol, two meanings. |
| J | mattmazur "total error" J = Σ ½(target − out)², **no 1/m** | p.58. |
| w1…w8, b1 = 0.35, b2 = 0.60, i1, i2, h1, h2, o1, o2 | mattmazur network labels; Z_{h1}^{(2)}, a_{h1}^{(2)}, Z_{01}^{(3)} ("01" means o1) | p.54–59. |
| log | natural log (log loss) | p.41. |
| S[f] = w ⊗ f (cross-correlation), S[f] = w ∗ f (convolution); w(i, j), i, j = −k…k | filtering operators | L8 p.8. Mask indexed from its centre. |
| mask / filter / kernel | used interchangeably ("kernel size is the mask size", S08 1:43) | L8 p.7, 15, 35. |
| feature map | output of one filter | L8 p.32. |
| input channel / output channel | e.g. RGB = 3 input channels; number of filters = output channels | S08 1:18–1:26; L8 p.37. |
| stride (height, width), padding (top, bottom, left, right), kernel height/width | output-size formula terms | L8 p.35. |
| "valid" / "same" padding | none / zeros so that output = input size (stride 1) | L8 p.34. |
| f(x,y), g(x,y) = T[f(x,y)] | input image, filtered image, operator on a neighbourhood | L8 p.5–6. Here g is the output image, not the activation. |

Label conventions: binary y ∈ {0, 1} (AND/OR/NOT, sigmoid outputs); logic inputs x1, x2 ∈ {0, 1}. Pixel values 0–255.

---

## 3. Evaluation signals

**Emphasized (repeatedly or with "important" / "keep in mind")**
1. Activation functions provide nonlinearity, **in every layer**: "this activation function is actually really play a very important role to make the model nonlinear" (S07 32:46). "We need the Nonlinear nonlinearity in every single layer … Otherwise … it reduces to what logistic regression model" (S07 34:18).
2. NNs **learn their own features**: "That's a very actually important feature … the features are learned … none of them [linear/logistic] is capable of doing that … So that's very important" (S07 34:18–40:17). Repeated in S08 53:59–59:14 (edges → eyes/nose → faces).
3. Activation must be differentiable: "Remember … The loss function we need to take derivative. What the activation function that can be taken derivative … so that it's smooth and we can do the gradient descent" (S07 30:38).
4. Chain rule = key idea of backprop: "That's a key idea. That's key idea." (S07 1:21:14).
5. Gradient checking: implement it, compare, then turn it off. "This is really time consuming" ×2 (S07 1:37). Slide p.63 has "Important:" in bold and "**very** slow" underlined.
6. "Run [random] initialization. This is another very important point." (S07 1:37).
7. **CNN = cross-correlation**: "But one thing you need to keep in mind is that it's actually doing cross correlation, not convolution. But it doesn't matter because you don't know anything [about the weights]" (S08 41:00). Slide L8 p.16 is titled "One thing to keep in mind".
8. Filter numbers matter: "You see, the filters number is very important, very important." (S08 27:44–34:08).
9. Padding: "padding, that's important if you want to keep image the same, the same size" (S08 1:17–1:18), repeated at 1:18:56.
10. Output-size bookkeeping: "we need to precisely calculate the input output size. Otherwise, if they do not match, we'll not be able to actually get the code work" (S08 1:18:56). Again in the demo: "If you calculate it wrong, it gives you error" (1:37–1:43).
11. Why CNN beats FC on images: fewer parameters → "less complex model. Usually, deal better with overfitting … that the main reason convolutional neural works much better on images" (S08 43:34–47:51).
12. Deep learning needs data: "With more complex model, we want huge amount of data. Otherwise, you go over[fit]" (S08 53:12).

**Explicitly de-emphasized**
- Image representation / computer vision: "not a computer vision class. So I'm not expecting you to know…" (S08 12:58).
- Writing backprop by hand in code: "I don't think you will any ever write a complete backpropagation…" (S07 1:37).
- Batch norm: "won't talk about it" (S08 1:04–1:12).
- Following the full symbolic derivation: "It's okay if you have a hard time to follow" (S07 1:24).

**Skipped or barely shown**
- L7 p.36 AlexNet numbers.
- L7 p.26 activations other than sigmoid / ReLU.
- L8 p.45 model chart.
- L8 p.49 video ("we'll not show it today").
- L8 p.37–38 computed live only partly (left as homework).

**Assignment / code remarks**
- "in every class we actually have some code uploaded to the canvas. So try to play with those" (S07 1:37–1:43).
- Canvas demo: sklearn `MLPClassifier`, XOR with hidden layers (5,5,5) works; with no hidden layer "you will never be able [to solve it]".
- S08: Colab + PyTorch notebook → Assignment 4 Q2.

---

## 4. In-lecture quiz questions and questions posed to the class

### 4.A Session S07

**Q7.1** [S07 00:08–03:28] *"All those models we have talked about. What are the common theme among them? … what kind of models are there?"*
- **Answer (Mei):** "they all linear model … when you see the decision boundary, it's always a line … even … if you change to higher level [polynomial features] … The only thing you change is the feature. You can do … kernel … but it's still a linear model."
- **Concept:** linear models stay linear in their parameters/features; polynomial features and kernels only change the features.
- **Trick:** a curved boundary in x-space produced by polynomial or kernel features does not make the model "nonlinear" in the instructors' sense. An NN is nonlinear because of its activations.
- **Sample deck:** not as such.

**Q7.2** [S07 00:08–03:28, L7 p.3] *"Is this a nonlinear or linear … classification problem?"*
- **Answer:** "Nonlinear … it's not possible you draw a line to separate the classes."
- **Concept:** linear separability.

**Q7.3** [S07 14:45–21:40, L7 p.13] *"Anyone familiar with this? What is this?"* (a single neuron g(θᵀx))
- **Answer:** "Exactly, this is logistic regression model … That's why it's called a logistic unit."
- **Trick:** a single neuron with sigmoid activation **is** logistic regression. With another activation it is no longer logistic regression.

**Q7.4** [S07 14:45–21:40] *"x0 … What is that usually?"*
- **Answer:** "Just one."

**Q7.5** [S07 21:40–30:38, L7 p.15] *"What is g here?"* / *"What is zero [index 0]?"*
- **Answer:** "The logistic function … or we call it activation function"; index 0 = "bias term".

**Q7.6 — in-class timed exercise** [S07 21:40–30:38, L7 p.16–17]
- **Statement:** "maybe I'll give you two minutes, three minutes. Do a calculation." x = (1, 2, 3)ᵀ, Θ^{(1)} = [[0.5, 0.1, 0, −0.3], [0.8, 0.2, −0.3, 0], [0, 0.4, 0.6, −0.5]], Θ^{(2)} = (0.4, 0.2, 0.3, 0.5), sigmoid at every unit. Find h_Θ(x).
- **Answer:** z^{(2)} = (−0.3, 0.4, 0.1); a^{(2)} = (0.426, 0.599, 0.525); z^{(3)} = 0.9274; **h = 0.717**. Students did not finish ("you haven't finished, but I'll just show you").
- **Mei's remarks:** "you add one at the top" (bias); "If there are two neurons in the next layer, this one is two by four."
- **Concepts:** forward propagation, Θ dimensions, bias.
- **Trick:** the first column of Θ multiplies x0 = 1. Do not multiply 0.5 by x1.
- **Sample deck:** **YES, p.16 (identical).**

**Q7.7** [S07 30:38–32:40] *"If what I want to do is predict the house price, should we have a activation function [at the output]?"*
- **Answer:** "Probably no need … if you pass through a logistic function, all the things will be between zero and one. Then how do you predict the house price?"
- **Concept:** the output activation depends on the task (regression: linear output; classification: sigmoid).

**Q7.8** [S07 32:40] *"Why do we need activation function in one [=neural network]?"*
- **Student:** "since we are dealing with a linear function, so … nonlinearity."
- **Mei:** "Exactly, that's the main reason … What if we don't have activation function? … It's just a linear regression model. No matter how many layers … it's always linear."
- **Trick:** stacked linear layers collapse into a single linear map. Verified: without activations, the example network equals 0.74 + 0.28x1 + 0.21x2 − 0.31x3 = 0.51.

**Q7.9** [S07 33:56, student] *"Doesn't [a sigmoid in the hidden layer] transform the nature of the values … I was thinking sigma should be at the end."*
- **Answer:** "We need the nonlinearity in every single layer … if we only have [it] at last layer, all those will be linear combination. Then it reduces to … logistic regression model."

**Q7.10** [S07 34:18–46:46, L7 p.20] AND gate: weights −30, 20, 20; compute the 4 outputs.
- **Answer:** g(−30) ≈ 0, g(−10) ≈ 0, g(−10) ≈ 0, g(10) ≈ 1. Mei: decision boundary "20x1 plus 20x2 equals to 30".
- **Trick:** one neuron suffices because AND is linearly separable ("Even just one layer").
- **Sample deck:** **YES, p.17** (that slide has a typo; see Appendix A).

**Q7.11** [S07 40:17–46:46, L7 p.21] OR gate (−10, 20, 20) → g(−10) ≈ 0, g(10), g(10), g(30) ≈ 1.
- **Sample deck:** **YES, p.18.**

**Q7.12** [S07 40:17–46:46, L7 p.22] NOT (10, −20): x1 = 0 → g(10) ≈ 1; x1 = 1 → g(−10) ≈ 0. "We just need one input."
- **Sample deck:** **YES, p.19** (handwritten "XOR" and XOR points on that slide, i.e. used as a lead-in to XOR / XNOR).
- The slide also shows "(NOT x1) AND (NOT x2)" without weights. Standard weights (10, −20, −20) were not given in class; see W3.

**Q7.13** [S07 53:03–59:33, L7 p.30–31] *"Can perception do this? Classify this [XOR] … Why?"*
- **Answer:** "you cannot draw a line to separate them. It's not linearly separable problem." A multi-layer network can ("it becomes non-linear").
- **Concept:** a perceptron / single layer is a linear classifier.

**Q7.14** [S07 53:03–59:33] *"Why people stick with one neuron?"*
- **Answer:** before 1986, "when it has multiple layers … people realize it's almost impossible to train … no proper way to do that." Backprop solved it.

**Q7.15** [S07 1:14:36–1:21:12, L7 p.46] *"How do we calculate the partial derivative of J against a weight here? … Can anyone tell what this is?"*
- **Answer:** "the chain rule … That's the key idea of back propagation."

**Q7.16** [S07 1:21:14–1:24:15] *"If your activation … there's no activation function, what this [∂a/∂z] should be?"*
- **Student:** "So just…" **Mei:** "one, one, right? Just one. It's this [a(1−a)] only because it's logistic function."
- **Sample deck:** **YES**, handwritten annotation "1 if no activation" on p.22 next to a(1 − a).

**Q7.17** [S07 1:37:13–1:43:04, L7 p.65] *"Can we do zero initialization? Can we assume everything to zero at begin? No."*
- **Answer:** "zero go that way, zero go back. Everything is zero all the time … and you cannot do symmetrical initialization either, because you cannot really distinguish." Use random initialization.
- **Assignment 4 Q3.3:** "The network will get stuck due to symmetry."

**Q7.18** [S07 1:37:13–1:43:04, Canvas demo] *XOR with `MLPClassifier`. "Now, if I remove the hidden layer, what it becomes?"*
- **Answer:** "Just single layer … the same as … logistic regression … no matter what you do here, you change all those parameters. You will not be able to get answer."
- Verified: logistic regression on XOR predicts [0, 0, 0, 0] (accuracy 0.5); MLP(5,5,5) predicts [0, 1, 1, 0].

### 4.B Session S08

**Q8.1** [S08 12:46, student] *"If we have an RGB … three channels … What if we have the black and white? How many channels?"*
- **Answer:** one channel; 0 = black, 255 = white, values in between = grey.

**Q8.2** [S08 15:06–20:00, L8 p.9] Cross-correlation of image [[1,2,3,4,5],[5,4,3,2,1]×…] with mask [[1,2,3],[4,5,6],[7,8,9]], first value.
- **Spoken:** "1×1 + 2×2 + 3×3 + 5×4 + 4×5 + 3×6 + 1×7 + 2×8 + 3×9 … the number is 102". The ASR / slip says **102**; the correct value is **122**, as handwritten on the Sample deck. Next window "two times one plus three times two plus four times three…".
- **Sample deck:** **YES, p.24** (handwritten 122, 138 [sic, correct is 137], "?").

**Q8.3** [S08 ~19:50–20:37] *"Why is it three by three result? Why is the three by three matrix?"*
- **Student:** "Does the mask is three by three? No, because when you move [the window]…"
- **Mei:** "you can move it here, here, and then … You cannot go beyond … there's no value there."
- **Trick:** the output is 3×3 because 5 − 3 + 1 = 3 positions per direction (valid). It is a coincidence that it equals the mask size.

**Q8.4** [S08 20:37–20:42, student] *"If the mask was one extra wide, that would be two by three."*
- **Mei:** "You mean we have one more column, right? Yeah. And that would be two by three."
- **Correct:** a 3 (rows) × 4 (cols) mask on a 5×5 image gives **3 rows × 2 columns**. "2×3" is right only if written width × height; the rows × cols order was not specified (ambiguous).

**Q8.5** [S08 20:42–22:37, L8 p.10] Convolution of the same image and mask.
- **Answer:** flip rows and columns → [[9,8,7],[6,5,4],[3,2,1]], then correlate: **118, 133, 148 / 152, 137, 122 / 118, 133, 148**.
- **Sample deck:** **YES, p.25** (handwritten 118, 133).

**Q8.6** [S08 22:37–23:35, students] *"What about the data in the bottom two rows?"*
- **Answer:** the window keeps sliding down row by row until no further row fits. Result 3×3.

**Q8.7** [S08 23:35, student] *"We would use the same filter for each channel, or different?"*
- **Answer:** "It can be different for convolutional network." Later (1:17:55): "each filter … has three matrices", one per input channel.

**Q8.8** [S08 23:40–27:30] Padding motivation: "This is a five by five image … becomes three by three. What if you apply again? You get a one by one." Zero padding: "five by five matrix becomes … seven by seven … apply that filter three by three … five by five."

**Q8.9** [S08 27:44–34:08, L8 p.12] Box filter: *"What it does? Can you see…?"*
- **Answer:** "Make the image blurry … taking average of all nine pixels around it." Gaussian = weighted average, smoother. Sobel = difference → vertical (horizontal) edges.

**Q8.10** [S08 34:08, student] *"the constant outside, how does that affect one over nine, one over 16?"*
- **Answer:** "You want the all the weights added together to be one … one plus two … plus four … that's 16." (Correct for smoothing filters; see §6 for the misconception about Sobel.)

**Q8.11** [S08 34:18–43:29, L8 p.15–16] *"Why is not called a cross correlation neural [network]? Why do we need convolution?"* and *"Would it cause any difference if w1, …, w9, they all train, and you have nothing?"*
- **Answer:** no difference, because "those things are figured out by the training process … it doesn't matter you call it W1 or W9". CNNs never flip; "it saves some computations"; the name is historical.

**Q8.12** [S08 43:34–47:51, L8 p.17] *"What benefit would it [far fewer weights] bring?"*
- **Answer:** "It's a less complex model. Usually, deal better with overfitting … if you don't have enough data, but you have 20 million parameters, very likely you will overfit."

**Q8.13** [S08 47:51, student] *"If we were to use a fully connected neural network for an image … RGB three channels. How do we convert … to inputs?"*
- **Answer:** "You just flatten them … first row, second row … put them together in one line … But nobody ever do that because it's too huge."

**Q8.14** [S08 52:57, student] *"[As] the complexity of these models increase … will cause overfitting?"*
- **Answer:** "That's why we need more data … Otherwise, you go over[fit]."

**Q8.15** [S08 53:44, student] *"Will deep learning outperform any other ML models for all types of data?"*
- **Answer:** "almost for most of the task, neural network based method can do better job … tabular data, image data, natural language … of course, if you only have a small amount of data, you won't see that."

**Q8.16** [S08 59:16, student] *"Hidden layers are the filters?"*
- **Answer:** "They could be filters … not exactly how people use to train … you can now just consider as filters."

**Q8.17** [S08 59:46, student] *Recognize other objects (beds, trees)?* — "Yeah, we can."

**Q8.18** [S08 59:55–1:04:00, L8 p.23] *"What happens to the magnitude of the gradient as we back propagate through many layers? … Anyone guess?"*
- **Answer:** "Either increase exponentially or decrease exponentially." Illustration: 0.5 × 0.7^20 (vanishing), 2^20 (exploding).
- Students (1:04:00–1:04:21) objected that each layer has its own weights. Mei: "I'm just for the illustration purpose."

**Q8.19** [S08 1:12:04–1:17:55, L8 p.31] *"Why is this smaller than the original image?"*
- **Answer:** "Because there's no padding … four strides … out of boundary." 6×6 with 3×3, stride 1 → 4×4. Stride 2 → 2×2 ("you can only have two elements in the column direction").

**Q8.20** [S08 1:18:51, student] *"Having multiple filters, does each filter get applied to the entire image?"*
- **Answer:** "The entire image, three channels … each filter you have three channels as input channel … multiple filters as output, that's output channel … two filters, each filter corresponding to three channel, so three by two."

**Q8.21 — QUIZ slide** [S08 1:18:56–1:30:55, L8 p.36] *"If we have a 5×6 grayscale image, what is the output size if we apply a filter of 3×3 with a stride of 2? Assume we have valid padding."*
- **Students:** "It's two by two." **Answer: 2 × 2.**
- **Mei's two methods:** (i) sliding visually; (ii) formula. Height: floor((5 + 0 + 0 − 3)/2) + 1 = 2. Width: floor((6 − 3)/2) + 1 = floor(1.5) + 1 = 2 ("you are getting floor … because we cannot really go beyond").
- **Trick:** the floor in the width (3/2 = 1.5 → 1).
- **Sample deck:** an output-size slide exists (**p.26**) with the 5×5 image. Handwritten: (5 + 1 + 1 − 3)/1 + 1 = **5**, i.e. "same" padding with p = 1 per side.

**Q8.22 — QUIZ slide** [S08 1:26:46–1:30:55, L8 p.37–38] *"If we have color image with three channels … The convolutional layer has 3 input channels and 1 output channel … Assume we use 'same' padding. What is the value of the first row and first column in the output? The bias term is 1."*
- **Answer:** R: 308, G: −498, B: 164; 308 − 498 + 164 + 1 = **−25**. Mei read "negative 498, and this one is 166, 164" (the 166 is a slip; 164 is correct).
- **Mei:** "sometimes we just assume [bias] zero. It doesn't really affect too much." With bias 0 the answer is −26.
- **Trick:** "same" padding → the zero border enters the top-left window. One output channel = sum over all three channel products **plus one bias**.
- **Sample deck:** **YES, p.27–28** (handwritten "Assume bias term is 1"; on p.28 "3 input / 2 output", which suggests a follow-up variant with 2 output channels = 2 sets of 3 kernels).

**Q8.23** [S08 1:26:46–1:30:57, L8 p.39] *"224 times 224 times 64. What does that 64 mean?"*
- **Student:** "64 layers." **Mei:** "64 layers or 64 set of filters applied. Each filter will take three channels as the input, so there are three separate matrices as one set of filter, and there are 64 of them."

**Q8.24** [S08 1:30:57–1:37:34, L8 p.40] Max pooling 2×2 stride 2 on [[3,1,3,5],[1,2,7,9],[8,1,3,5],[2,10,2,1]]: *"What is the maximum value in that window?"*
- **Answer:** 3, 9, 10, 5. Average pooling: "three plus one plus one plus two … seven divided by four" → [[1.75, 6], [5.25, 2.75]].
- **Concept:** pooling halves width and height ("The only parameter there is the stride … usually stride is two").

### 4.C Assignment 4, Question 3 (quiz on S07–S08 material; one correct answer each)
Not lecture slides, but written by the same instructors for this material; useful as a style reference.

1. Forward propagation involves → **C** (passing input through the layers to get the output).
2. Backpropagation is used for → **B** (error correction and weight adjustment).
3. All weights initialized to zero → **C** (gets stuck due to symmetry).
4. Main purpose of gradient checking → **B** (verify the correctness of backpropagation).
5. Typical output of a multi-class NN → **B** (multiple output units, one per class).
6. How the gradient is computed in backprop → **B** (derivatives of the cost with respect to each weight). Note: A, "numerical estimation", is gradient checking, a distractor.
7. Best description of deep learning → **B** (NNs with a large number of layers for representation learning).
8. Effect of max pooling → **B** (subsampling to reduce size). A, "reducing the number of channels", is a trap: pooling acts per channel.
9. True about padding → **C** ("same" keeps output size = input size). A is tempting but padding only prevents shrinking.
10. 7×7 input, 3×3 kernel, stride 1, no padding → **B** (5×5).

---

## 5. Worked examples and calculations (all verified in Python)

### W1. Forward propagation, 3-3-1 network (L7 p.16–17; Sample p.16)
- a^{(1)} = [1, 1, 2, 3] (bias first).
- z^{(2)} = Θ^{(1)} a^{(1)}:
  - z1 = 0.5·1 + 0.1·1 + 0·2 − 0.3·3 = −0.3
  - z2 = 0.8 + 0.2 − 0.6 − 0 = 0.4
  - z3 = 0 + 0.4 + 1.2 − 1.5 = 0.1
- a^{(2)} = g(z) = 0.42556, 0.59869, 0.52498 → slide 0.426, 0.599, 0.525 ✔.
- z^{(3)} = 0.4·1 + 0.2·0.426 + 0.3·0.599 + 0.5·0.525 = 0.9274 with rounded values (exact 0.92721).
- **h = g(0.9274) = 0.7166 ≈ 0.717** ✔ (exact 0.71651).
- Side facts:
  - no activations anywhere: output 0.51, equivalent to the single linear model 0.74 + 0.28x1 + 0.21x2 − 0.31x3;
  - no hidden activation, sigmoid only at the output: g(0.51) = 0.6248;
  - parameter count of this network: 3×4 + 1×4 = **16**.

### W2. Logic gates with one sigmoid unit (L7 p.20–22; Sample p.17–19)
g(10) = 0.99995, g(−10) = 4.54×10⁻⁵, g(30) ≈ 1, g(−30) ≈ 9.4×10⁻¹⁴.

| gate | θ0, θ1, θ2 | z for (00, 01, 10, 11) | output |
|---|---|---|---|
| AND | −30, 20, 20 | −30, −10, −10, 10 | 0 0 0 1 (boundary 20x1 + 20x2 = 30, i.e. x1 + x2 = 1.5) |
| OR | −10, 20, 20 | −10, 10, 10, 30 | 0 1 1 1 (boundary x1 + x2 = 0.5) |
| NOT | 10, −20 | x1 = 0 → 10, x1 = 1 → −10 | 1, 0 |
| (NOT x1) AND (NOT x2) = NOR | 10, −20, −20 (standard Ng weights, **not given in class**) | 10, −10, −10, −30 | 1 0 0 0 |
| NAND (derived) | 30, −20, −20 | 30, 10, 10, −10 | 1 1 1 0 |

### W3. XNOR / XOR need a hidden layer (L7 p.31, derived; the slides only state the problem)
- **XNOR:** a1 = AND(x) (−30, 20, 20), a2 = NOR(x) (10, −20, −20), output = OR(a1, a2) (−10, 20, 20).
  - Outputs: (0,0) → 0.99995; (0,1) → 0.00005; (1,0) → 0.00005; (1,1) → 0.99995 ✔.
  - Hidden values at (0,1): a1 = g(−10) ≈ 0, a2 = g(−10) ≈ 0 → output g(−10) ≈ 0.
- **XOR:** OR and NAND in the hidden layer, AND at the output → 0, 1, 1, 0 ✔.
- **Why:** no single line separates {(0,0),(1,1)} from {(0,1),(1,0)}. The hidden layer remaps the inputs so that the classes become linearly separable for the output unit.

### W4. Θ dimensions / multi-class (L7 p.15, 23–25)
- 3 → 3: Θ^{(1)} is 3 × (3+1) = 3×4.
- 3 → 1: Θ^{(2)} is 1×4.
- With 2 output units: 2×4 (Mei).
- Four classes → 4 output units, y one-hot. Logistic one-vs-all would need K separate classifiers ("100 classes, we need to train 100 different classifiers").
- L7 p.19 architecture 3-3-2-1: 3×4 + 2×4 + 1×3 = 23 parameters.
- L7 p.23 architecture 3-5-5-4: 5×4 + 5×6 + 4×6 = 74.

### W5. Quadratic features explosion (L7 p.7)
- 50×50 grayscale → n = 2500 (7500 if RGB).
- All quadratic terms x_i x_j (i ≤ j): 2500·2501/2 = **3,126,250 ≈ 3 million** ✔. With RGB: 28,128,750.

### W6. mattmazur forward and backward propagation (L7 p.54–59; Sample p.20–23)
Data: i1 = 0.05, i2 = 0.10; w1 = .15, w2 = .20, w3 = .25, w4 = .30, w5 = .40, w6 = .45, w7 = .50, w8 = .55; b1 = .35, b2 = .60; targets 0.01, 0.99. Wiring: w1 i1→h1, w2 i2→h1, w3 i1→h2, w4 i2→h2, w5 h1→o1, w6 h2→o1, w7 h1→o2, w8 h2→o2.

| quantity | slide | exact (Python) |
|---|---|---|
| z_h1 = .15·.05 + .2·.1 + .35 | **0.3375 (typo)** | **0.3775** |
| a_h1 | 0.5933 | 0.593270 |
| z_h2 | 0.3925 | 0.392500 |
| a_h2 | 0.5969 | 0.596884 |
| z_o1 | 1.1059 | 1.105906 |
| a_o1 | 0.7514 | 0.751365 |
| z_o2 | 1.2249 | 1.224921 |
| a_o2 | 0.7729 | 0.772928 |
| J = ½(0.01 − 0.7514)² + ½(0.99 − 0.7729)² | 0.2984 | 0.298371 (= 0.274811 + 0.023560) |
| δ_o1 = (a − y)a(1 − a) | 0.1385 | 0.138499 |
| ∂J/∂w5 = δ_o1·a_h1 | **0.0822** | 0.082167 |
| ∂J/∂w6 = δ_o1·a_h2 | 0.0827 | 0.082668 |
| δ_o2 | −0.0381 | −0.038098 |
| ∂J/∂w7 = δ_o2·a_h1 | −0.0226 | −0.022603 |
| ∂J/∂w8 = δ_o2·a_h2 | −0.0227 | −0.022740 |
| δ_h1 = (δ_o1 w5 + δ_o2 w7)·a_h1(1 − a_h1) | 0.0088 | 0.008771 |
| ∂J/∂w1 = δ_h1·0.05 | 0.00044 | 0.000439 |
| ∂J/∂w2 = δ_h1·0.1 | 0.00088 | 0.000877 |
| δ_h2 = (δ_o1 w6 + δ_o2 w8)·a_h2(1 − a_h2) | 0.00995 | 0.009954 |
| ∂J/∂w3 | 0.00049 | 0.000498 (≈ 0.00050) |
| ∂J/∂w4 | 0.000995 | 0.000995 |

- **Weight update** (gradient descent w ← w − α ∂J/∂w). The Sample deck p.22 has a handwritten α = 0.1: w5 = 0.4 − 0.1×0.0822 = **0.39178**.
  - α = 0.1: w5 = 0.391783, w6 = 0.441733, w7 = 0.502260, w8 = 0.552274, w1 = 0.149956, w2 = 0.199912, w3 = 0.249950, w4 = 0.299900.
  - α = 0.5 (mattmazur's value): w5 = 0.358916, w6 = 0.408666, w7 = 0.511301, w8 = 0.561370, w1 = 0.149781, w2 = 0.199561, w3 = 0.249751, w4 = 0.299502.
  - After one full α = 0.5 step, J drops from 0.298371 to 0.291028.
- Important details:
  - Hidden δ uses the **old** w5 and w7 (all weights are updated at once, L7 p.51).
  - The sign of ∂J/∂w7 is negative, so w7 **increases**.
  - Bias gradients (not on the slides): ∂J/∂b2 = δ_o1 + δ_o2 = 0.1004 if b2 is shared; ∂J/∂b1 = δ_h1 + δ_h2 = 0.0187.
  - With a linear (no-activation) output, δ_o1 would be (a − y) only ("1 if no activation").

### W7. Gradient checking (L7 p.60–63)
- Two-sided estimate: [J(θ + ε) − J(θ − ε)]/(2ε).
- On the mattmazur network with ε = 10⁻⁴: ∂J/∂w5 numeric 0.0821670405 vs backprop 0.0821670406; ∂J/∂w1 numeric 0.000438568 vs backprop 0.000438568.
- With ε = 0.01: one-sided 0.082106 vs two-sided 0.082167. The two-sided estimate is more accurate (slide p.61 "More accurate").
- Cost: each parameter needs 2 extra forward passes, so it is too slow for training. Disable it after checking.

### W8. Zero initialization (L7 p.65–66; zero.py)
- 2-2-1 sigmoid network, Θ = 0, OR data, α = 1:
  - After iteration 1: W1 is still all 0 (hidden δ ∝ Θ^{(2)} = 0) and W2 = [0.25, 0.125, 0.125] (hidden units get identical weights).
  - After iterations 2–3: both rows of W1 are identical ([0.00475, 0.00615, 0.00615] …). Hidden activations stay equal (0.5 at the start).
- Conclusion: all hidden units compute the same function, so the network acts as if it had one hidden unit.
- Constant non-zero init (0.5 everywhere) gives the same symmetry.
- Mei's "the outputs are going to be zero" is imprecise: with sigmoid the outputs are 0.5. The real issue is symmetry, plus zero hidden δ at the first step.

### W9. sklearn XOR demo (S07 1:37–1:43)
`MLPClassifier(hidden_layer_sizes=(5,5,5))` → [0, 1, 1, 0] ✔. Logistic regression → [0, 0, 0, 0] (acc 0.5). An MLP with no hidden layer fails.

### W10. Cross-correlation vs convolution, 5×5 image, mask [1..9] (L8 p.9–10; Sample p.24–25)
Image rows: [1 2 3 4 5], [5 4 3 2 1], [1 2 3 4 5], [5 4 3 2 1], [1 2 3 4 5].

| | col 1 | col 2 | col 3 |
|---|---|---|---|
| **Correlation** row 1 | **122** | **137** | 152 |
| row 2 | 148 | 133 | 118 |
| row 3 | 122 | 137 | 152 |
| **Convolution** row 1 | **118** | **133** | 148 |
| row 2 | 152 | 137 | 122 |
| row 3 | 118 | 133 | 148 |

- Correlation (1,1): 1+4+9 + 20+20+18 + 7+16+27 = 122.
- Correlation (1,2): 2+6+12 + 16+15+12 + 14+24+36 = **137**. The Sample deck's handwritten **138 is wrong**.
- Convolution (1,1) with the flipped mask [[9,8,7],[6,5,4],[3,2,1]]: 9+16+21 + 30+20+12 + 3+4+3 = 118.
- Checked with `scipy.signal.correlate2d` / `convolve2d` (mode "valid").
- "Same" (zero-padded) results, in case a variant asks for them:
  - corr = [[93,126,117,108,63],[83,122,137,152,95],[115,148,133,118,67],[83,122,137,152,95],[39,54,63,72,45]]
  - conv = [[27,54,63,72,57],[67,118,133,148,115],[95,152,137,122,83],[67,118,133,148,115],[81,126,117,108,75]]

### W11. Padding types on the 5×5 (L8 p.11; slide shows only the original, the padding was drawn/animated)
- Zero → 7×7 with a zero border.
- Duplication = edge replication: row 1 becomes [1 1 2 3 4 5 5].
- Reflection (mirror about the edge, edge not repeated): row 1 becomes [2 1 2 3 4 5 4]; the column [2,4,2,4,2] becomes [4,2,4,2,4,2,4] (matches Mei's "42424").
- Zero padding keeps a 3×3 output at 5×5 (5 + 2 − 3 + 1 = 5).

### W12. Classic filters (L8 p.12–14)
- Box (1/9)·ones(3): averages, blur.
- Gaussian (1/16)[[1,2,1],[2,4,2],[1,2,1]]: weighted average, smoother blur; weights sum to 1.
- Sobel vertical [[−1,0,1],[−2,0,2],[−1,0,1]] (horizontal = transpose-like [[1,2,1],[0,0,0],[−1,−2,−1]]): horizontal differences, highlights vertical edges; weights sum to 0.
- Gaussian and box are 180°-symmetric, so correlation = convolution. For Sobel, flipping changes the sign.
- On the 5×5 example: box → [[2.67, 3, 3.33], [3.33, 3, 2.67], …]; Gaussian → all 3; Sobel vertical → all 0 (rows are symmetric around the centre column).

### W13. Conv layer on the 6×6 binary image (L8 p.29–32)
Image rows: 100001, 010010, 001100, 100010, 010010, 001010.
- Filter 1 [[1,−1,−1],[−1,1,−1],[−1,−1,1]] (diagonal detector), stride 1 → [[3,−1,−3,−1],[−3,1,0,−3],[−3,−3,0,1],[3,−2,−2,−1]] ✔. The value 3 appears where the diagonal pattern occurs (top-left and bottom-left).
- Filter 1, stride 2 → [[3,−3],[−3,0]] (slide shows the first row 3, −3 ✔).
- Filter 2 [[−1,1,−1]]×3 (vertical line), stride 1 → [[−1,−1,−1,−1],[−1,−1,−2,1],[−1,−1,−2,1],[−1,0,−4,3]] ✔.
- Two filters → a 4×4×2 feature map (L8 p.17). The FC alternative has 36 inputs.

### W14. Output size (L8 p.35–36; Sample p.26; A4 Q3.10)
Formula: out = floor((n + p_top + p_bottom − k)/s) + 1.
- 5×6, k = 3, s = 2, valid → **2×2** (width floor(3/2) + 1 = 2).
- Same with p = 1 → 3×3.
- 5×5, k = 3, s = 1: valid → 3; p = 1 → 5 (Sample p.26 annotation).
- 6×6, k = 3: s = 1 → 4; s = 2 → 2.
- 7×7, k = 3, s = 1, valid → 5.
- VGG conv 224, k = 3, s = 1, p = 1 → 224; pool k = 2, s = 2 → 112.
- MNIST notebook: 28, k = 5, s = 1, p = 2 → 28; pool → 14 → conv 14 → pool 7.
- Stride > kernel (edge case): 7, k = 2, s = 3 → 2 (rows 2, 5, 6 never visited).

### W15. Three-channel convolution with bias (L8 p.37–38; Sample p.27–28)
Same padding → top-left windows with a zero border:
- R [[0,0,0],[0,156,155],[0,153,154]] ⊙ [[−1,−1,1],[0,1,−1],[0,1,1]] = 156 − 155 + 153 + 154 = **308**
- G [[0,0,0],[0,167,166],[0,164,165]] ⊙ [[1,0,0],[1,−1,−1],[1,0,−1]] = −167 − 166 − 165 = **−498**
- B [[0,0,0],[0,163,162],[0,160,161]] ⊙ [[0,1,1],[0,1,0],[1,−1,1]] = 163 − 160 + 161 = **164**
- Output = 308 − 498 + 164 + **1** = **−25** ✔. Without bias: −26.
- Flipped kernels (true convolution) would give 337, which shows that the operation matters for **given** weights.
- A ReLU after the layer would output 0.
- Parameters of this layer: 3·3·3·1 + 1 = **28**. With 2 output channels: 56.

### W16. Pooling (L8 p.40)
- Max 2×2, stride 2 → [[3, 9], [10, 5]].
- Average → [[1.75, 6], [5.25, 2.75]] (7/4, 24/4, 21/4, 11/4).
- Pooling has **no trainable parameters**. It acts on each channel separately (the channel count is unchanged).

### W17. VGG-16 shapes and parameters (L8 p.28, 39, 42; parameters derived, not in lecture)
- Shapes: 224×224×3 → [conv1-1, conv1-2] 224×224×64 → pool 112×112×128 [after conv2] → 56×56×256 → 28×28×512 → 14×14×512 → pool 7×7×512 → FC 4096 → FC 4096 → 1000 softmax.
- 13 conv + 3 dense = **16 weight layers**. Pooling layers are not counted.
- Parameter counts: conv1-1 = 3·3·3·64 + 64 = 1,792; conv1-2 = 36,928.
- Totals: conv 14,714,688; FC 123,642,856; overall **138,357,544**.
- Flatten 7·7·512 = 25,088 inputs into FC-4096: 102,760,448 weights + 4,096 biases.

### W18. AlexNet first layer (L7 p.36 diagram; not discussed)
224 input, 11×11 kernel, stride 4, no padding → floor(213/4) + 1 = **54**, not the 55 in the diagram. 55 requires a 227 input (or p = 2 per side). This is a famous inconsistency of the original figure.

### W19. Instructor PyTorch MNIST CNN (S08 1:37–1:45; Assignment 4 Q2)
- Architecture: Conv2d(1→16, k = 5, s = 1, p = 2) + ReLU → MaxPool(2) → Conv2d(16→32, k = 5, p = 2) + ReLU → MaxPool(2) → Linear(32·7·7 = 1568 → 10).
- CrossEntropyLoss (softmax + cross-entropy); SGD with lr = 0.01; batch 100; 3000 iterations (5 epochs).
- Training loop: `optimizer.zero_grad()`, `outputs = model(images)`, `loss.backward()`, `optimizer.step()`.
- Parameters: 416 + 12,832 + 15,690 = **28,938**.
- The notebook uses O = (W − K + 2P)/S + 1 with "same" P = (K − 1)/2 = 2. For pooling, the PyTorch default stride = kernel, so O = W/K.

### W20. Vanishing / exploding numbers (S08 59:55–1:04)
- Mei: "0.5 times 0.7 to the 20 … 0.00005, something like that". Actual: 0.5·0.7²⁰ = **3.99×10⁻⁴**.
- 2²⁰ = 1,048,576, so 0.5·2²⁰ = 524,288.
- Sigmoid derivative ≤ 0.25: 0.25¹⁰ = 9.5×10⁻⁷ and 0.25²⁰ = 9.1×10⁻¹³. This is the usual reason sigmoid deep networks vanish; not said in class.

### W21. Parameter explosion, FC vs CNN (S08 43:34–47:51)
- "20 megapixels … 20 million weights just for a single [neuron]."
- FC from 224×224×3 to 64 units: 9,633,856 parameters, versus 1,792 for 64 3×3 filters.
- The FC network is tied to one input resolution ("trained for one image … may not work for another … 4k … 2k").

---

## 6. Conceptual key points and misconceptions (T/F and select-all material)

**Neural network basics**
- T: A single logistic unit with sigmoid = logistic regression (S07).
- T: Without nonlinear activations, any number of layers is equivalent to one linear model. With a sigmoid only at the output, it is equivalent to logistic regression.
- T: Nonlinearity is needed in every hidden layer.
- T: Hidden units are learned features; they "doesn't necessarily have a physical meaning".
- T: Θ^{(j)} has s_{j+1} rows and s_j + 1 columns. The +1 is for the bias of the **source** layer; output-layer units have no bias unit.
- T: s_l does not count the bias unit.
- F (trap): "Logistic regression/SVM with polynomial or kernel features is a nonlinear model" — in the instructors' framing it is linear in the (transformed) features.
- T: For regression, use no activation at the output (a linear output); for binary classification, use a sigmoid output; for K classes, use K output units with one-hot targets (softmax was only referenced).
- T: An NN can do multi-class with one model; one-vs-all logistic regression needs K classifiers.
- T: AND, OR, NOT, NAND, NOR are each implementable by **one** neuron (linearly separable). XOR/XNOR need **at least one hidden layer**.
- F (trap): "A perceptron can learn XOR given enough training" — it cannot, in principle (Minsky & Papert 1969).
- T: MLP = multi-layer perceptron = (feed-forward) neural network; sklearn calls it `MLPClassifier`.

**Training**
- T: Backprop = chain rule, ∂J/∂Θ_kj = ∂J/∂a_k · ∂a_k/∂z_k · ∂z_k/∂Θ_kj = (a_k − y_k) · a_k(1 − a_k) · a_j (MSE + sigmoid).
- T: For a linear output unit, ∂a/∂z = 1.
- T: Errors are propagated backwards, weighted by the same weights used in the forward pass. You cannot compute an earlier layer's gradient before the later layer's δ.
- T: One forward plus one backward pass gives **all** gradients. Numerical differentiation needs about 2 passes per parameter → slow.
- T: Gradient checking verifies the backprop implementation (A4 Q3.4). It is not part of training. Disable it before training.
- F (trap): "Gradient checking computes the gradients used for training"; "backprop computes gradients by numerical estimation" (A4 Q3.6 distractor).
- T: The two-sided difference is more accurate than the one-sided difference.
- T: Zero init → all hidden units identical forever (symmetry). Any identical constant init has the same problem.
- T: Random init in [−ε, ε] breaks symmetry.
- F (trap): "Zero init only slows convergence".
- T: Updates are simultaneous: compute all δ with the current weights, then update ("all at once", L7 p.51).
- T: Slide default architecture: input units = feature dimension; output units = number of classes; 1 hidden layer, or the same number of units in each hidden layer, "usually the more the better" (with the bias/variance caveat from earlier lectures).
- T: Implementation order (L7 p.69–70): (1) random init → (2) forward propagation h_Θ(x^{(i)}) → (3) cost J(Θ) → (4) backprop ∂J/∂Θ → (5) gradient checking, then disable → (6) gradient descent or an advanced optimizer.
- T: The activation must be differentiable (smooth) for gradient descent (S07 30:38). ReLU is not differentiable at 0 but works in practice; not discussed.
- T: ReLU = max(0, x). It is cheap and is the most common activation today; it was adopted only about 10–15 years ago (S07). It helps against vanishing gradients (L8 p.25).
- sklearn trap: in `MLPClassifier`, `alpha` = L2 regularization strength (λ), **not** the learning rate (`learning_rate_init` = 0.001). `hidden_layer_sizes=(100,)` = 1 hidden layer of 100 units; `(5,5,5)` = 3 hidden layers of 5 units.

**History** (likely T/F only)
- Perceptron 1962 (Rosenblatt).
- Minsky & Papert 1969 → first winter.
- Backprop 1986 (Rumelhart, Hinton, Williams).
- 1990–2005: SVM / Bayesian dominate (SVMs have convergence proofs, cheaper, need less data).
- 2012: ImageNet won by a deep GPU-trained CNN (AlexNet; Mei said "2011 or something", "10 layers").
- Three enablers: algorithms/tricks, data, GPUs.
- Turing Award 2018: Bengio, Hinton, LeCun. Nobel Physics 2024: Hopfield and Hinton.

**CNN**
- T: A filter is a weighted linear combination of a neighbourhood. CNN = filters whose weights are **learned**.
- T: Cross-correlation uses f(m+i, n+j); convolution uses f(m−i, n−j), which equals flipping the mask in both directions and then correlating.
- T: CNN libraries compute cross-correlation. For learned weights it makes no difference; the name is historical ("As far as neural networks are concerned, convolution and correlation are identical!", L8 p.16).
- F (trap): "Cross-correlation and convolution always give the same result" — only for 180°-symmetric masks (box, Gaussian). For given asymmetric weights they differ: 122 vs 118; −25 vs 337.
- T: Without padding ("valid"), the output shrinks: n − k + 1 for stride 1. "Same" padding (zeros) keeps the size **when stride = 1** (L8 p.34). With stride 2, "same" padding p = 1 on a 5×5 gives 3×3.
- Misconception spoken in class: "Same means the output and the input have the same dimension" holds only for stride 1. The channel count also changes (number of filters).
- T: Padding types in image processing: zero, duplication, reflection. In CNN terminology: "valid" (none) and "same" (zeros). Zero padding has little effect on results (S08 1:18:56).
- T: Larger stride → smaller output. The floor in the formula means windows that would run past the border are dropped.
- T: Each filter spans **all** input channels (3 for RGB). One filter yields one output channel (one feature map). Number of output channels = number of filters. One bias per filter.
- T: Pooling (max/avg, usually 2×2, stride 2) halves height and width, has no parameters, keeps the number of channels, and works because "subsampling pixels will not change the object". Pooling is not something that reduces channels (A4 Q3.8 trap).
- T: Typical CNN: [conv(+ReLU) → pool] × N → flatten → fully connected → softmax output. Height and width shrink while depth (number of filters) grows (VGG: 64 → 128 → 256 → 512).
- T: CNNs have far fewer parameters than FC networks on images (weight sharing: one small mask reused over the whole image) → less overfitting. They also do not depend on a fixed resolution the way an FC network does.
- T: Smoothing filters have weights that sum to 1 (preserve brightness), e.g. 1/9, 1/16. Mei generalized: "requirement for the filter … all the weights added together to be one". **False for edge filters** (Sobel sums to 0) and for learned CNN filters.
- T: Box filter → blur; Gaussian → smoother, "more natural" blur; Sobel vertical → vertical edges (differences along the horizontal direction); Sobel horizontal → horizontal edges.
- T: Deep networks learn hierarchical features: edges in early layers → parts → whole objects (faces).

**Deep learning**
- T: DL = NNs with many layers + representation learning. There is no sharp boundary ("usually more than 10 … no clear boundary").
- T: With little data, classical ML can match or beat DL. With huge data, DL keeps improving while older algorithms plateau (L8 p.20).
- T: The challenges were data, compute (GPU), and vanishing/exploding gradients.
- T: In a deep chain, the gradient is multiplied layer after layer: small weights (or small derivatives) → exponential shrinkage (vanishing; early layers barely learn); large → exponential growth (exploding).
- Remedies: ReLU, batch normalization, residual connections (ResNet: f(x) = g(x) + x, skip connections let the error reach early layers directly → much deeper networks; "skip two layers … train 20 layer network").
- T: GPUs suit NN training because it is massive amounts of simple multiply/add operations in parallel (many simpler cores vs few strong CPU cores).
- Frameworks: TensorFlow (Google), PyTorch (Meta).

**Hyperparameter / design effects**
- Kernel size k ↑ → output smaller (valid) and more parameters (k²·C_in per filter).
- Stride ↑ → output smaller and positions skipped.
- Padding ↑ → output larger.
- Number of filters ↑ → more output channels and more parameters; spatial size unchanged.
- Pooling → halves height and width, no parameter change.
- Depth ↑ → more capacity, risk of vanishing gradients and need for more data.
- α (learning rate) → step size of w ← w − α∂J/∂w.
- ε (init range) → magnitude of random initial weights.

---

## 7. Formulas to use (instructors' forms)

**Logistic unit** (L7 p.13):
$$h_\theta(x)=g(\theta^Tx)=\frac{1}{1+e^{-\theta^Tx}},\qquad \theta^Tx=\theta_0\cdot1+\theta_1x_1+\theta_2x_2+\theta_3x_3$$

**Forward propagation** (L7 p.15, 45). Here a^{(1)} = x, a_0^{(l)} = 1 is added before each multiplication, and Θ^{(j)} ∈ ℝ^{s_{j+1}×(s_j+1)}:
$$z^{(l+1)}=\Theta^{(l)}a^{(l)},\quad a^{(l+1)}=g(z^{(l+1)}),\quad h_\Theta(x)=a^{(L)}$$
$$a^{(2)}_1=g(\Theta^{(1)}_{10}x_0+\Theta^{(1)}_{11}x_1+\Theta^{(1)}_{12}x_2+\Theta^{(1)}_{13}x_3)$$

**Activations** (L7 p.26). σ(x) = 1/(1+e^{−x}); tanh(x); ReLU max(0, x); Leaky ReLU max(0.1x, x); Maxout max(w₁ᵀx + b₁, w₂ᵀx + b₂); ELU x if x ≥ 0, α(eˣ − 1) if x < 0. Sigmoid derivative: g′(z) = g(z)(1 − g(z)) = a(1 − a). Linear (no activation): derivative 1.

**Cost, classification** (L7 p.41; natural log; bias weights excluded from the penalty):
$$J(\Theta)=-\frac1m\Big[\sum_{i=1}^m\sum_{k=1}^K y_k^{(i)}\log(h_\Theta(x^{(i)}))_k+(1-y_k^{(i)})\log(1-(h_\Theta(x^{(i)}))_k)\Big]+\frac{\lambda}{2m}\sum_{l=1}^{L-1}\sum_{i=1}^{s_l}\sum_{j=1}^{s_{l+1}}(\Theta^{(l)}_{ji})^2$$

**Cost, regression** (L7 p.42):
$$J(\Theta)=\frac{1}{2m}\sum_{i=1}^m\sum_{k=1}^K\big((h_\Theta(x^{(i)}))_k-y_k^{(i)}\big)^2+\frac{\lambda}{2m}\sum_{l=1}^{L-1}\sum_{i=1}^{s_l}\sum_{j=1}^{s_{l+1}}(\Theta^{(l)}_{ji})^2$$

**Backprop, one sample, J = ½Σ_k(a_k^{(L)} − y_k)², sigmoid** (L7 p.46–51):
$$\delta_k^{(L)}=(a_k^{(L)}-y_k)\,a_k^{(L)}(1-a_k^{(L)}),\qquad \delta_j^{(l)}=\Big[\sum_k\delta_k^{(l+1)}\Theta^{(l)}_{kj}\Big]a_j^{(l)}(1-a_j^{(l)})$$
$$\frac{\partial J}{\partial\Theta^{(l)}_{kj}}=\delta_k^{(l+1)}a_j^{(l)},\qquad \Delta\Theta^{(l)}_{kj}=-\alpha\,\delta_k^{(l+1)}a_j^{(l)},\qquad \Theta:=\Theta+\Delta\Theta\ \text{(all at once)}$$

**mattmazur form**:
- J = ½(t₁ − o₁)² + ½(t₂ − o₂)²
- δ_o = (o − t)o(1 − o); ∂J/∂w = δ_o · a_h
- δ_h = (Σ δ_o w_{h→o}) a_h(1 − a_h); ∂J/∂w = δ_h · input
- Update: w⁺ = w − α ∂J/∂w

**Gradient descent** (L7 p.43): θ_j := θ_j − α ∂J/∂θ_j, updating all θ_j simultaneously.

**Gradient checking** (L7 p.62):
$$\frac{\partial J}{\partial\Theta_p}\approx\frac{J(\dots,\Theta_p+\varepsilon,\dots)-J(\dots,\Theta_p-\varepsilon,\dots)}{2\varepsilon}$$

**Random initialization** (L7 p.66): Θ^{(l)}_{ji} ∈ [−ε, ε].

**Cross-correlation / convolution** (L8 p.8), with the mask indexed i, j = −k…k from its centre:
$$S[f](m,n)=\sum_{i=-k}^{k}\sum_{j=-k}^{k}w(i,j)f(m+i,n+j)\quad(\otimes),\qquad S[f](m,n)=\sum_{i,j}w(i,j)f(m-i,n-j)\quad(\ast)$$

**Output size** (L8 p.35, verbatim structure):
- Output height = floor((Input height + padding height top + padding height bottom − kernel height)/(stride height)) + 1
- Output width = floor((Input width + padding width right + padding width left − kernel width)/(stride width)) + 1

Notebook / symmetric form: O = (W − K + 2P)/S + 1. "Same" padding with stride 1: P = (K − 1)/2. Pooling with stride = kernel: O = W/K.

**Multi-channel conv output** (L8 p.37–38):
$$\text{out}(r,c)=\sum_{ch=1}^{C_{in}}\sum_{u,v}K_{ch}(u,v)\,X_{ch}(r+u,c+v)+b$$
(one bias per output channel / filter)

**Parameter counts** (derived; standard):
- conv layer: (k_h·k_w·C_in + 1)·C_out
- FC layer: (n_in + 1)·n_out
- NN layer: s_{j+1}(s_j + 1)
- pooling: 0

**Pooling**: max = max of window; average = mean of window. Usually 2×2, stride 2.

**ResNet block** (L8 p.26): f(x) = g(x) + x, followed by the activation.

---

## 8. Student questions asked in class and the answers

| # | Time | Question (paraphrase / verbatim) | Answer |
|---|---|---|---|
| 1 | S07 32:40 | (asked by Mei) Why activation functions? — student: "to … [add] nonlinearity" | Confirmed: without them the model is linear no matter how many layers. |
| 2 | S07 33:56 | "Can we have the sigmoid function in the [hidden layer]? … I was thinking sigma should be like at the end." | Needed in every layer; otherwise the network reduces to logistic regression. |
| 3 | S07 1:24:15 | (Mei asks ∂a/∂z with no activation) student: "So just [one]" | "Just one … only because it's logistic function [we get a(1−a)]." |
| 4 | S08 12:46 | RGB = 3 channels; "black and white? How many channels?" | One channel, 0 = black … 255 = white. |
| 5 | S08 ~11:00 (inside the 08:29–12:46 cue) | "What's the pixel value?" | A number 0–255 per channel; an image is a matrix (3 matrices for RGB). |
| 6 | S08 20:00 | "Does the mask is three by three? No, because when you move…" | Output 3×3 because the window has only 3 valid positions per direction. |
| 7 | S08 20:37 | Mask one column wider → "two by three"? | Mei agreed "two by three". Correct: 3 rows × 2 cols (ambiguous ordering). |
| 8 | S08 22:37 | "What about the data in the bottom two rows?" | The window keeps sliding down; covered until no row fits. |
| 9 | S08 23:35 | Same filter for each channel or different? | Can be different; each filter has one matrix per input channel. |
| 10 | S08 34:08 | How do the constants 1/9, 1/16 matter? | Weights should add to one (true for smoothing filters). |
| 11 | S08 43:29 | (Mei: "Any other questions?") | — |
| 12 | S08 47:51 | How to feed an RGB image to an FC network? | Flatten row by row into one long vector (20–30 M inputs) — "nobody ever do that". |
| 13 | S08 52:57 | Does growing complexity cause overfitting? | Yes, hence the need for huge data. |
| 14 | S08 53:44 | Does DL beat other ML on all data types? | On most tasks with lots of data, yes; not with small data. |
| 15 | S08 59:16 | Are hidden layers the filters? | They can be seen as filters (simplification). |
| 16 | S08 59:46 | Can it recognize other objects (beds, trees)? | Yes. |
| 17 | S08 1:04:00–1:04:21 | "The weights aren't necessarily always decreasing or increasing … each layer has its own weights." | Agreed; the constant weight was "just for the illustration purpose". The point is the multiplication of the error through many layers. |
| 18 | S08 1:18:51 | Is each filter applied to the entire image? | Yes, over all three channels; 2 filters × 3 channels ("three by two"). |
| 19 | S08 1:30:55 | (Mei asks "What does 64 mean?") student: "64 layers" | 64 sets of filters (each 3×3×3). |

---

## 9. Exam-style question ideas (new, varied; all answers verified)

Tags: format / cognitive operation.

1. **[Short calc / apply]** A 2-2-1 sigmoid network has x = (1, 2), Θ^{(1)} = [[0.5, −1, 1], [−0.5, 2, 0]] (first column = bias), Θ^{(2)} = [−1, 1, 1]. Compute h_Θ(x).
   - **Answer:** z^{(2)} = (1.5, 1.5), a^{(2)} = (0.8176, 0.8176), z^{(3)} = 0.6351, **h = 0.654**.
   - *Concept:* forward propagation and bias placement.

2. **[Single choice / apply]** A network has 10 inputs, two hidden layers of 5 units and 3 outputs. How many trainable weights, including biases? (a) 75 (b) 90 (c) **103** (d) 118
   - **Explanation:** Θ^{(1)} 5×11 = 55, Θ^{(2)} 5×6 = 30, Θ^{(3)} 3×6 = 18. Option (a) is the count without biases.
   - *Concept:* s_{j+1}(s_j + 1).

3. **[T/F + why]** "Adding three more hidden layers with identity (linear) activations lets the network classify XOR."
   - **Answer:** False. A composition of linear maps is linear, so the network is still a single linear (logistic) classifier.

4. **[Select all / evaluate]** Which networks can only produce a linear decision boundary? (a) one sigmoid unit (b) 3 hidden layers, all linear, sigmoid output (c) 1 hidden ReLU layer, sigmoid output (d) 1 hidden sigmoid layer, linear output used with threshold 0.5
   - **Answer:** (a) and (b).
   - **Explanation:** (c) and (d) contain a nonlinear hidden layer.

5. **[Inverse problem]** One sigmoid unit with θ1 = θ2 = 20. Which bias θ0 gives OR with |z| ≥ 10 for every input in {0,1}²?
   - **Answer:** θ0 = −10. It needs θ0 ≤ −10 for (0,0) and θ0 + 20 ≥ 10. For AND, θ0 = −30 (θ0 + 20 ≤ −10 and θ0 + 40 ≥ 10).

6. **[Construct / create]** Using only the units AND(−30,20,20), NOR(10,−20,−20) and OR(−10,20,20), build XNOR, and give the hidden activations for x = (0,1).
   - **Answer:** a1 = AND ≈ 0.00005, a2 = NOR ≈ 0.00005, output OR(a1, a2) = g(−10 + 20a1 + 20a2) ≈ 0.

7. **[Short calc]** One sigmoid output neuron with loss J = ½(a − y)². Given a = 0.8, y = 1, the incoming activation is 0.5 and w = 0.3. With α = 0.5, find δ, ∂J/∂w and the updated w.
   - **Answer:** δ = (0.8 − 1)(0.8)(0.2) = −0.032; ∂J/∂w = −0.016; **w_new = 0.308** (it increases).

8. **[Spot the error]** A student writes for the mattmazur net: δ_h1 = [δ_o1·w5 + δ_o2·w6]·a_h1(1 − a_h1). What is wrong?
   - **Answer:** w6 connects h2 → o1. The hidden δ of h1 must use the weights **leaving h1**: w5 (to o1) and w7 (to o2).

9. **[Inverse]** In the mattmazur example, ∂J/∂w5 = 0.0822 and after one update w5 = 0.3589. What learning rate was used?
   - **Answer:** α = (0.4 − 0.3589)/0.0822 ≈ **0.5**.

10. **[Calc + compare]** J(θ) = θ³ at θ = 1 with ε = 0.01. Compute the one-sided and two-sided estimates. Which is closer to the true derivative?
    - **Answer:** one-sided 3.0301, two-sided **3.0001**, true 3. Two-sided is more accurate.

11. **[Order the steps]** Put in order: compute J(Θ); disable gradient checking; random init; backprop; forward propagation; gradient checking; gradient descent.
    - **Answer:** random init → forward propagation → J(Θ) → backprop → gradient checking → disable gradient checking → gradient descent.

12. **[Edge case / T-F]** "If all weights start at 0.5 instead of 0, the symmetry problem disappears."
    - **Answer:** False. Any identical initialization gives identical hidden units with identical updates. Use random values in [−ε, ε].

13. **[Single choice]** A crack classifier has 5 damage classes. The output layer and the target for class 3 are: (a) 1 unit, y = 3 (b) **5 units, y = [0 0 1 0 0]ᵀ** (c) 3 units, y = [0 0 1]ᵀ (d) 5 units, y = [1 1 1 0 0]ᵀ.

14. **[Choose / justify]** A network predicts mid-span deflection (mm) from load features. Which activation should the output unit use?
    - **Answer:** Linear (none). A sigmoid would bound the output to (0, 1) (Mei's house-price argument). Hidden layers keep a nonlinearity (e.g. ReLU).

15. **[Hand calc, 2×2 mask]** Image [[1,0,2,1],[3,1,0,2],[0,2,1,3],[1,1,0,1]], mask [[1,2],[0,−1]], valid, stride 1. Compute the cross-correlation and the convolution.
    - **Answer:** corr = [[0,4,2],[3,0,1],[3,4,6]]; flipped mask [[−1,0],[2,1]]; conv = [[6,2,0],[−1,4,5],[3,0,0]]. With stride 2, corr = [[0,2],[3,6]].

16. **[Chain of output sizes]** 32×32×3 → conv 5×5, stride 1, p = 2 → max pool 2×2, stride 2 → conv 3×3, stride 2, p = 0. Final height and width?
    - **Answer:** 32 → 16 → floor(13/2) + 1 = **7**.

17. **[Inverse]** 28×28 input, 5×5 kernel, stride 1. How much padding per side keeps a 28×28 output?
    - **Answer:** p = 2, since (28 + 4 − 5)/1 + 1 = 28.

18. **[Edge case]** 7×7 input, 2×2 kernel, stride 3, valid. Output size, and are any pixels never used?
    - **Answer:** 2×2. Rows and columns 2, 5 and 6 (0-indexed) are never covered.

19. **[Parameter count]** Conv layer with 64×64×3 input, 16 filters of 3×3, same padding, biases. How many parameters, and what output shape? Compare with an FC layer from the same input to 16 units.
    - **Answer:** 3·3·3·16 + 16 = **448**; output 64×64×16. The FC layer has 196,624 parameters.

20. **[Hand calc, 2 channels + ReLU]** Two 3×3 input channels, C1 = [[1,2,0],[0,1,3],[2,1,1]] and C2 = [[2,0,1],[1,1,0],[0,2,2]]; one filter with K1 = [[1,0],[−1,1]], K2 = [[0,1],[1,−1]]; bias −2; valid; ReLU. Find the output.
    - **Answer:** C1 part [[2,4],[−1,1]], C2 part [[0,2],[−1,0]], sum + bias [[0,4],[−4,−1]], **ReLU [[0,4],[0,0]]**.

21. **[Calc + concept]** Max and average pooling (2×2, stride 2) on [[2,4,1,0],[6,1,3,8],[0,5,2,2],[7,1,9,4]]. How many trainable parameters does the pooling layer have?
    - **Answer:** max [[6,8],[7,9]]; average [[3.25,3],[3.25,4.25]]; **0 parameters**.

22. **[T/F + why]** "A trained CNN would give different accuracy if the library switched from cross-correlation to true convolution."
    - **Answer:** False (in principle). Training would learn the flipped kernel; the two are equivalent for learnable weights. For a **fixed** kernel they differ.

23. **[T/F]** "For the Gaussian kernel (1/16)[[1,2,1],[2,4,2],[1,2,1]], convolution and cross-correlation give identical outputs; for the Sobel kernel they do not."
    - **Answer:** True. The Gaussian is symmetric under a 180° rotation; Sobel changes sign.

24. **[Diagnose]** A 40-layer plain sigmoid network trains its last layers while the first layers' weights barely change. Name the problem and two remedies from the lecture.
    - **Answer:** Vanishing gradient (the gradient is multiplied through many layers, sigmoid′ ≤ 0.25). Remedies: ReLU, batch normalization, residual (skip) connections.

25. **[Short calc]** An error signal passes back through 10 sigmoid layers, each contributing at most a factor of 0.25 (weights = 1). Upper bound on the gradient scale factor?
    - **Answer:** 0.25¹⁰ ≈ **9.5×10⁻⁷**.

26. **[Choose method, civil scenario]**
    - (i) 60,000 labelled photos of bridge-deck cracks. **Answer:** CNN (spatial structure, lots of data, learned filters).
    - (ii) 300 rows of concrete-mix tabular data with 8 features. **Answer:** a small MLP or a classical model (SVM / regression) with cross-validation. A deep CNN would overfit; with little data classical ML is competitive (L8 p.20).

27. **[Compare, parameters]** A 256×256 grayscale image goes into (a) an FC layer with 100 hidden units, or (b) 32 conv filters of 3×3. Parameters of each?
    - **Answer:** (a) 6,553,700; (b) 320. CNN advantages: fewer parameters, less overfitting, works for any resolution.

28. **[T/F trap]** "In sklearn `MLPClassifier(alpha=0.0001)`, alpha is the learning rate."
    - **Answer:** False. `alpha` is the L2 regularization strength (≈ λ); the learning rate is `learning_rate_init`.

29. **[Predict effect]** 5×5 image, 3×3 kernel, zero padding of 1 per side. What is the output size with stride 1? With stride 2? Is "same" padding still "same"?
    - **Answer:** 5×5; 3×3. No: "same" keeps the size only for stride 1.

30. **[Apply, VGG]** VGG-16 ends its conv part with a 7×7×512 map. How many inputs does the first FC layer receive, and how many weights does FC-4096 need?
    - **Answer:** 25,088 inputs; 25,088 × 4,096 = **102,760,448** weights (+4,096 biases).

31. **[Padding types]** Pad the row [1 2 3 4 5] by 2 on each side using zero, duplication and reflection.
    - **Answer:** zero [0 0 1 2 3 4 5 0 0]; duplication [1 1 1 2 3 4 5 5 5]; reflection [3 2 1 2 3 4 5 4 3].

32. **[Select all]** Why did NNs lose to SVMs in 1990–2005? (a) SVMs had convergence proofs (b) NNs needed more data and computation for similar accuracy (c) backprop had not been invented (d) NNs cannot represent nonlinear functions
    - **Answer:** (a) and (b).
    - **Explanation:** backprop dates from 1986; multi-layer NNs are nonlinear.

33. **[Predict effect]** With a 6×6 input and a 3×3 kernel (valid), what does changing the stride from 1 to 2 do to the output size? What does adding a second filter do?
    - **Answer:** 4×4 → 2×2. A second filter adds a second output channel (depth 2) and doubles the parameters (10 → 20 with bias, for 1 input channel).

34. **[Spot the error]** "Same padding, bias 1: output = 308 − 498 + 164 = −26." What is wrong?
    - **Answer:** The bias was omitted. The correct value is −25 (one bias per filter, added once, not once per channel).

35. **[Inverse, channels]** A conv layer has 3×3 kernels, 1,792 parameters and an RGB input. How many filters?
    - **Answer:** (3·3·3 + 1)·F = 1,792 → **F = 64** (VGG conv1-1).

---

## Appendix A. Slide errata and transcript errors (the app must not copy these)

**Lecture 7 slides**
1. **p.56 (and Sample p.21):** Z_{h1}^{(2)} = 0.15×0.05 + 0.2×0.1 + 1×0.35 = "0.3375" → correct **0.3775**. The next value, a = 0.5933, is consistent with 0.3775 (g(0.3375) would be 0.5836).
2. **p.58 (and Sample p.22):** "∂J/∂w6 = a_{02}^{(2)} = 0.1385 × 0.5969" → should read δ_{01}^{(3)} × a_{h2}^{(2)}. The number 0.0827 is right. The Sample deck has it hand-corrected.
3. **p.59:** ∂J/∂w3 = 0.00049; the exact value 0.000498 rounds to 0.00050 (truncation).
4. **p.42:** linear-regression penalty written λ/2m Σ_{i=1}^{m} θ_j² → should be Σ_{j=1}^{n} θ_j².
5. **p.44:** J(Θ) error term is missing Σ_{k=1}^{K}; the outer penalty sum is indexed "i = 1" instead of "l = 1".
6. **p.50:** in ΔΘ^{(1)}_{ih} the first line uses (a_j^{(3)} − y_j) as if layer 3 were the output layer. The correct factor is δ_j^{(3)} = [Σ_k δ_k^{(4)}Θ_{kj}^{(3)}]a_j^{(3)}(1 − a_j^{(3)}). The second line (with δ_j^{(3)}) is right.
7. **p.51:** "Set ΔΘ_{ji}^{(l)}" has no value (should be "= 0", or simply omitted). δ_j^{(l+1)} = Σ_k[δ_k^{(L+2)}Θ_{kj}^{(l+1)}]… → should be δ_k^{(l+2)}.
8. **p.61:** ∂J/∂Θ_{kj}^{(l)} = δ_k^{(l+1)} a_l^{(l)} → should be a_j^{(l)}.
9. **p.43** "Gradient decent"; **p.46–53** "backpropagation propagation"; **p.63** "backpropation" (typos).
10. **p.17:** h_θ (lower-case) used for the network output; the course notation is h_Θ.
11. **p.36:** AlexNet diagram 224 input → 55×55 after 11×11 / stride 4 is arithmetically impossible (gives 54; needs 227). Not discussed in class.
12. **p.53:** "It has no parameters to tune apart from the numbers of input" (copied from guru99) is dubious; Mei said instead "There's no parameters to tune except the learning rate".
13. **p.26:** Leaky ReLU shown as max(0.1x, x). The slope 0.1 is the slide's choice (0.01 is the common default). Use 0.1 only if quoting this slide.

**Lecture 8 slides**
14. **p.16:** "coss correlation" (typo). **p.14:** "Horizonal", "Vertica l". **p.28/39/42:** "Pooing", "fully nected+ReLU".
15. **p.15 vs p.16:** p.15 says a conv layer "does **convolutional** operation" and p.16 says it is actually cross-correlation (intentional contrast; quote p.16 for exam facts).
16. **p.9–10:** the result grids are empty in the PDF (filled live). Use the verified values in W10.

**Sample Questions deck (relevant pages; do not copy)**
17. **p.17 AND:** last row "g(10) ≈ 0" → **≈ 1** (hand-corrected on the slide). Lecture p.20 is correct.
18. **p.18 OR:** formula "g(−30×1 + 20x1 + 20x2)" → **−10** (hand-corrected to 10); the table uses −10.
19. **p.19 NOT:** "x1 = 1 → g(−10) ≈ 1" → **≈ 0**. Lecture p.22 is correct.
20. **p.24:** the handwritten second correlation value "138" → **137**.
21. **p.26:** "Output width = floor((**Output** width + …" → **Input** width. Lecture L8 p.35 is correct.

**Transcript / spoken errors**
22. S08 15:06–20:00: "So the number is **102**" → **122** (ASR or slip; the Sample deck shows 122).
23. S08 1:26–1:30: "this one is 166, 164" → the blue channel contributes **164**.
24. S08 20:42: agreeing that a mask with one extra column gives "two by three" → 3 rows × 2 columns (ordering ambiguous).
25. S08 34:18: "requirement for the filter … all the weights added together to be one" → only for smoothing (averaging) filters. Sobel sums to 0; learned CNN filters have no such constraint.
26. S08 ~1:02: "0.5 × 0.7^20 … 0.00005" → **≈ 0.0004**. The qualitative point stands.
27. S07 ~1:00 and S08 ~1:08: AlexNet "10 layers" → **8** weight layers (5 conv + 3 FC). S07: "2011 or something" → **2012**.
28. S08 ~1:08: ResNet "2014 or 2013" → **2015** (He et al.; CVPR 2016). S08 ~1:34: VGG "2005, 15" → VGG 2014.
29. S07 ~40:00 and S08 ~1:34: modern networks have "millions or billions of layers" → should be **parameters**; layer counts are in the tens to hundreds.
30. S07 1:37–1:43: sklearn "alpha is learning rate" → `alpha` is the **L2 penalty**.
31. S07 1:37–1:43: zero init "the outputs are going to be zero as well" → with sigmoid, the outputs are 0.5. The real failure is symmetry (and zero hidden deltas at the first step).
32. S07 1:05–1:11: ChatGPT "starting 2023" → Nov 2022. The Fei-Fei Li / AMD sale anecdote is unverified (not examinable).
33. S08 1:43: "By default, kernel size is the mask size … So five by five. In the example, we use three by three" → the instructor notebook uses kernel_size = 5; the lecture's hand examples use 3×3.
34. Common ASR substitutions in these files: "new network / mirror / universe / New York" = neural network; "arrow" = error; "future(s)" = feature(s); "perception" = perceptron; "Theta" sometimes "Q"; "contract" = co-instructor; "Eva" = the co-instructor (Yuezhen Gao); "pollinator / poly layer / fully layer" = pooling layer; "strand" = stride; "IS term / bias current" = bias term.

## Appendix B. Errors found in the `estudio/` notes

**S07 (`07 - … Deep Learning/estudio/`)**
1. `problemas.md` Problem 3: "z_{h1} = 0.0075 + 0.02 + 0.35 = 0.3375" → arithmetic error; it is **0.3775** (copied from the slide typo). a_{h1} = 0.5933 is correct.
2. `resumen.md`, "Tareas pendientes": "Continue the backpropagation derivation … (the lecture was cut off mid-derivation)" → false. S07 completed backprop, the numeric example, gradient checking, random initialization, the implementation steps and the sklearn demo (1:21–1:43).
3. `resumen.md`: the panorama says the lecture covered "logical functions (AND, OR, NOT, XNOR)" as worked examples → XNOR was **not** constructed in class. Only AND/OR/NOT were computed; XOR/XNOR were presented as the perceptron's limitation (and solved in the sklearn demo).
4. `resumen.md`: "2012 AlexNet's ImageNet win (10% accuracy jump …)" → the year and the % are consistent with history, but the lecturer said "2011 or something" and "10 layers" (AlexNet has 8). The note silently corrects the year without flagging it. Minor.
5. `resumen.md` / flashcards: "it took the field roughly 35–40 years to adopt [ReLU]" → the lecturer said ReLU came into use "10, 15 years ago" while NNs are "more than 40, 50 years" old. The 35–40 figure is the note's own inference. Acceptable, but not a quote.
6. `resumen.md`: the `MLPClassifier` part is omitted; the note never flags that `alpha` ≠ learning rate (the lecturer's error goes uncorrected).
7. `quiz.md` and `problemas.md` are otherwise numerically correct: Problem 1 (0.717), Problem 2 (x1 + x2 = 0.5), Problem 4 (deltas and gradients), Problem 5 (2.9188 / 3.0988, natural log), Problem 6 (4×4, 2×5).

**S08 (`08 - … Clustering/estudio/`)**
8. Folder, `glosario.md` title ("Glosario — Clustering") and topic map are labelled **Clustering**, but the content is deep learning / CNNs.
9. `glosario.md` "Convolutional output size formula — O = (W − K + 2P)/S + 1" → omits the **floor** and assumes symmetric padding. The instructors' form (L8 p.35) uses floor(…) + 1 with separate top/bottom and left/right padding. Without the floor, the in-class quiz gives 2.5 for the width.
10. `resumen.md`: "the specific numbers … (e.g., Gaussian weights must sum to 1, hence the normalizing constants 1/9, 1/16)" → 1/9 belongs to the **box** filter, not the Gaussian. Also, the sum-to-1 rule does not apply to Sobel (sum 0). The note repeats the lecturer's overgeneralization.
11. `resumen.md` panorama: "ends with … an in-class quiz on computing convolutional output size" → wrong order and incomplete. The output-size quiz came **before** pooling (1:18–1:30). The note omits the **3-channel conv quiz (−25)**, the VGG shape walk-through ("64 sets of filters"), and the **Colab/PyTorch MNIST demo** that became Assignment 4 Q2.
12. `resumen.md`, "Tareas pendientes / Estudiantes: Ninguna mencionada" → wrong. Mei said the notebook "will be part of your assignment to run it" and asked students to upload their own handwriting. The 3-channel quiz was left "after the class".
13. `resumen.md`: "Professor: Explained he will later walk through building an actual deep convolutional network in Python" → this was done in the same session (1:37–1:45), not later.
14. Flashcard "CPU vs GPU" and the other S08 flashcards are acceptable. "ReLU prevents gradients from shrinking for positive inputs" is true but was not stated in class (the lecturer only listed ReLU as a remedy).
