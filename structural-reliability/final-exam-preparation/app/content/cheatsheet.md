+++
title: Mi hoja resumen
+++

# Mi hoja resumen (1–2 páginas, a mano)

::: idea
El profesor permite una hoja **escrita por ti**: "you have to write… summarize your own stuff. Don't just crop the image from my notes". Esta guía dice **qué** poner; tú la escribes. Marca cada bloque cuando lo tengas en el papel.
:::

::: tip Cómo organizarla
- **Página 1:** probabilidad + confiabilidad básica + factores + FOSM/HL/FORM/SORM.
- **Página 2:** simulación + Bayes + normas/$\beta$ objetivo + checklist de trampas.
- Pon **solo lo que usarías para calcular o decidir**, no derivaciones. Usa la notación del profesor.
:::

## Página 1

### 1. Tabla $\beta \leftrightarrow P_f$
- [ ] $\beta$: $0 \to 0.5$ · $1 \to 0.159$ · $1.645 \to 0.05$ · $2 \to 0.0228$ · $2.33 \to 0.01$ · $2.5 \to 6.2\times10^{-3}$ · $3 \to 1.35\times10^{-3}$ · $3.09 \to 10^{-3}$ · $3.5 \to 2.33\times10^{-4}$ · $3.72 \to 10^{-4}$ · $4 \to 3.17\times10^{-5}$ · $4.26 \to 10^{-5}$ · $4.75 \to 10^{-6}$
- [ ] $P_f = \Phi(-\beta)$, $\beta = -\Phi^{-1}(P_f)$; percentiles: $\mu \pm 1.645\sigma$ (5% / 95%)

### 2. Reglas de probabilidad
- [ ] Inclusión–exclusión (2 y 3 eventos), De Morgan, $P[B \mid A] = P[AB]/P[A]$, TPT, Bayes
- [ ] s.i.: $P[AB] = P[A]P[B]$ · m.e.: $P[AB] = 0$ (¡no son lo mismo!)
- [ ] Máximo / mínimo de $n$ iid: $F_{\max} = F_X^n$, $F_{\min} = 1 - (1-F_X)^n$

### 3. Lognormal (las "cuatro ecuaciones")
- [ ] $\zeta^2 = \ln(1+\delta^2)$, $\lambda = \ln\mu - \tfrac12\zeta^2$
- [ ] $\mu = e^{\lambda + \zeta^2/2}$, $\delta = \sqrt{e^{\zeta^2}-1}$, mediana $= e^{\lambda}$
- [ ] Producto $Y = c\prod X_i^{n_i}$ de lognormales s.i.: $\lambda_Y = \ln c + \sum n_i\lambda_i$, $\zeta_Y^2 = \sum n_i^2\zeta_i^2$ ("exact" → logaritmos)

### 4. Funciones de VA
- [ ] $f_Y(y) = f_X(x)\,|dx/dy|$ con $x = g^{-1}(y)$ **+ soporte de $Y$**
- [ ] Lineal: $\mu_Y = a\mu_X + b$ exacto; $\sigma_Y^2 = \sum a_i^2\sigma_i^2 + 2\sum a_ia_j\rho_{ij}\sigma_i\sigma_j$ (no olvidar $\rho$)
- [ ] Primer orden: $\mu_Y \approx g(\mu)$, $\sigma_Y^2 \approx \sum (\partial g/\partial x_i)^2\sigma_i^2 + \dots$ (en la media)
- [ ] Producto s.i.: $\delta_Y^2 = \delta_1^2 + \delta_2^2 + \delta_1^2\delta_2^2 \approx \delta_1^2 + \delta_2^2$ (si $\delta < 0.3$)

### 5. Confiabilidad básica
- [ ] $P_f = P[g(\mathbf{X}) \le 0] = \int_{g \le 0} f_{\mathbf{X}}$; $R$–$S$: $P_f = \int F_R(s) f_S(s)\,ds$ (NO es el traslape)
- [ ] Cornell: $\beta = \dfrac{\mu_R - \mu_S}{\sqrt{\sigma_R^2 + \sigma_S^2 - 2\rho\sigma_R\sigma_S}}$ (exacto si normales)
- [ ] Lognormal: $\beta = \dfrac{\lambda_R - \lambda_S}{\sqrt{\zeta_R^2 + \zeta_S^2 - 2\rho_{\ln}\zeta_R\zeta_S}}$ (exacto con $\ln(R/S)$); aprox. $\beta \approx \ln(\mu_R/\mu_S)/\sqrt{\delta_R^2 + \delta_S^2}$

### 6. Factores de seguridad
- [ ] Normal: $\beta = \dfrac{\theta - 1}{\sqrt{\theta^2\delta_R^2 + \delta_S^2}}$; $\theta = \dfrac{1 + \sqrt{1 - (1-\beta_0^2\delta_S^2)(1-\beta_0^2\delta_R^2)}}{1 - \beta_0^2\delta_R^2}$; cota $\beta_0 \le 1/\delta_R$
- [ ] Lognormal: $\theta = e^{\beta_0\sqrt{\delta_R^2+\delta_S^2}}$
- [ ] Lind $\alpha = 0.75$: $\bar\varphi_R = 1 - \beta_0\alpha\delta_R$, $\bar\gamma_S = 1 + \beta_0\alpha\delta_S$ (lognormal: $e^{\mp\beta_0\alpha\delta}$)
- [ ] Nominal: $\theta_n = \theta\,(1 - k_R\delta_R)/(1 + k_S\delta_S)$

### 7. FOSM / HL / FORM / SORM
- [ ] MVFOSM: $\beta = g(\boldsymbol\mu)/\sqrt{\nabla g\,\mathbf{C}_X\,\nabla g^T}$ en la media (no invariante)
- [ ] $\mathbf{U} = \mathbf{L}^{-1}\mathbf{D}^{-1}(\mathbf{X}-\boldsymbol\mu)$, $\mathbf{X} = \mathbf{D}\mathbf{L}\mathbf{U} + \boldsymbol\mu$, $\nabla_u\bar g = \nabla_x g\,\mathbf{D}\mathbf{L}$
- [ ] HL-RF: $\hat{\boldsymbol\alpha} = -\nabla\bar g/\|\nabla\bar g\|$; $\mathbf{u}^{(i+1)} = \left[\hat{\boldsymbol\alpha}\cdot\mathbf{u}^{(i)} + \bar g/\|\nabla\bar g\|\right]\hat{\boldsymbol\alpha}$; $\beta = \|\mathbf{u}^*\|$
- [ ] Casos: I normal conjunta (lineal) · II independientes $U_i = \Phi^{-1}(F_{X_i}(X_i))$ · III Rosenblatt (orden) · IV Nataf (aprox.) · solo $\mu$, $\mathbf{C}$ → **no FORM**
- [ ] Breitung: $P_f \approx \Phi(-\beta)\prod(1+\beta\kappa_i)^{-1/2}$; $\kappa > 0 \Rightarrow P_{\text{SORM}} < P_{\text{FORM}}$
- [ ] Error de FORM: no linealidad de $g$ + no normalidad de $X$

## Página 2

### 8. Monte Carlo
- [ ] $\hat P_{\text{failure}} = K/N$ (aleatorio); insesgado; $\text{Var} = P_f(1-P_f)/N$
- [ ] $\delta \approx \sqrt{(1-P_f)/(N P_f)} \approx 1/\sqrt{K}$; $N \approx (1-P_f)/(P_f\delta^2) \approx 100/P_f$ ($\delta = 0.1$)
- [ ] IC 95%: $\hat P_f \pm 1.96\sqrt{\hat P_f(1-\hat P_f)/N}$
- [ ] Sin transformar (espacio original); el costo = evaluaciones de $g$

### 9. Métodos avanzados
- [ ] Comunes (diferencias) / antitéticas (sumas); control: $\text{Var} = (1-\rho^2)\,\text{Var}$
- [ ] IS: $\hat P_f = \frac1N\sum I\,\varphi/h$, $h$ centrada en $u^*$, $h > 0$ en todo $\Omega_{\text{failure}}$
- [ ] Subset: $P_f = \prod P[F_{k} \mid F_{k-1}]$, $p_s = 0.1$ $\Rightarrow$ $\approx \log_{10}(1/P_f)$ niveles
- [ ] Tabla FOSM / FORM / SORM / CMC (información, gradiente, resultado, costo)

### 10. Bayes
- [ ] Discreto: $\text{posterior} \propto \text{prior} \times \text{verosimilitud}$; lote = recursivo; prior 0 irreversible
- [ ] Normal–normal: $\mu'' = \dfrac{\bar x\,\sigma'^2 + \mu'\,\sigma^2/n}{\sigma'^2 + \sigma^2/n}$, $\sigma''^2 = \dfrac{\sigma'^2\,\sigma^2/n}{\sigma'^2 + \sigma^2/n}$, predictiva $\tilde\sigma^2 = \sigma^2 + \sigma''^2$
- [ ] Poisson: $P[X=k] = e^{-\nu l}(\nu l)^k/k!$

### 11. Normas y $\beta$ objetivo
- [ ] $P_{f,T} \approx 1 - (1-P_{f,1})^T \approx T\,P_{f,1}$ $\Rightarrow$ $\beta$ anual > $\beta$ 50 años (ISO ULS 4.7 vs 3.8; SLS 2.9 vs 1.5)
- [ ] ULS > SLS; más consecuencia → más $\beta$; mayor costo relativo de seguridad → menos $\beta$
- [ ] Calibración (inversa) vs evaluación (directa); "effect of factored loads"; consistencia
- [ ] $\text{Riesgo} = \sum P_i C_i$; error de modelo $\theta = R_{\text{test}}/R_{\text{model}}$

### 12. Checklist de trampas (una línea cada una)
- [ ] Traslape $\neq P_f$ · Cornell no exacto · $\rho = 0$ $\neq$ s.i. · soporte de $Y$ · "exact" · no cambiar la $g$ · camino simple
- [ ] Solo $\mu$, $\mathbf{C}$ $\Rightarrow$ no FORM · punto de diseño en $\mathbf{U}$ · mismo $\beta$ $\neq$ misma $P_f$ · MVFOSM no invariante
- [ ] $\hat P_f$ aleatorio · error relativo · CMC sin transformar · IS con pesos · $\beta$ anual > 50 años · ULS > SLS
