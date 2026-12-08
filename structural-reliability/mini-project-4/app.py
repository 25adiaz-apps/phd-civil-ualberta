"""
Web application for the Nataf multivariate distribution.

Run locally:      streamlit run app.py
Run in a browser: open index.html (it loads this file with stlite).
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

import nataf


def show_table(df):
    # Static table: it cannot be sorted or reordered by the user
    st.table(df.style.format(precision=4))


def show_help(help_text):
    # Button that opens the explanation; it works with mouse and touch screens (iPad)
    with st.popover("ⓘ Cómo se calcula"):
        st.markdown(help_text)


def distribution_label(code):
    # Text shown in the distribution selector, e.g. "LN - Lognormal"
    return code + " - " + nataf.DISTRIBUTION_NAMES[code]


# ---------------------------------------------------------------------------
# Tooltips: how each part is computed (Markdown with LaTeX)
# ---------------------------------------------------------------------------

HELP_MATRIX_TYPE = r"""
**Correlación:** se escriben directamente las correlaciones $\rho_{ij}$.

**Covarianza:** se escribe la matriz $\mathbf{C}$ y la herramienta calcula

1. Desviación estándar: $\sigma_i=\sqrt{C_{ii}}$
2. Correlación: $\rho_{ij}=\dfrac{C_{ij}}{\sqrt{C_{ii}\,C_{jj}}}$
"""

HELP_MARGINALS_INPUT = r"""
Los parámetros de cada distribución se calculan con su media $\mu$ y su desviación $\sigma$ ($\delta=\sigma/\mu$):

- **N:** $\mu$ y $\sigma$ directamente.
- **U:** $a=\mu-\sqrt{3}\,\sigma$, $\;b=\mu+\sqrt{3}\,\sigma$
- **SE:** $\lambda=1/\sigma$, $\;x_0=\mu-\sigma$
- **SR:** $\alpha=\sigma/\sqrt{2-\pi/2}$, $\;x_0=\mu-\alpha\sqrt{\pi/2}$
- **T1L:** $\alpha=\pi/(\sqrt{6}\,\sigma)$, $\;u=\mu-0.5772/\alpha$
- **T1S:** $\alpha=\pi/(\sqrt{6}\,\sigma)$, $\;u=\mu+0.5772/\alpha$
- **LN:** $\zeta=\sqrt{\ln(1+\delta^2)}$, $\;\lambda=\ln\mu-\zeta^2/2$
- **GM:** $k=(\mu/\sigma)^2$, $\;\lambda=\mu/\sigma^2$
- **T2L:** $k$ se despeja numéricamente de $\delta^2=\dfrac{\Gamma(1-2/k)}{\Gamma^2(1-1/k)}-1$; luego $u=\mu/\Gamma(1-1/k)$
- **T3S:** $k$ se despeja numéricamente de $\delta^2=\dfrac{\Gamma(1+2/k)}{\Gamma^2(1+1/k)}-1$; luego $u=\mu/\Gamma(1+1/k)$
"""

HELP_MATRIX_INPUT = r"""
La matriz debe ser simétrica: $\rho_{ji}=\rho_{ij}$ (o $C_{ji}=C_{ij}$).

Por eso solo se escriben los valores sobre la diagonal y los de abajo se copian.
En la matriz de correlación la diagonal es $\rho_{ii}=1$.
"""

HELP_MARGINALS_RESULT = r"""
Valores de la distribución construida con los parámetros de la entrada:

1. Media $\mu$ y desviación $\sigma$: deben coincidir con los datos de entrada.
2. Coeficiente de variación: $\delta=\sigma/\mu$
3. Límites: menor y mayor valor que puede tomar la variable (por ejemplo, $0$ y $\infty$ en la lognormal).
"""

HELP_PAIRS = r"""
Para cada par $(X_i, X_j)$ con correlación $\rho$:

1. Transformación marginal: $z=\Phi^{-1}[F_X(x)]$, es decir $x=F_X^{-1}[\Phi(z)]$.
2. Ec. 12 del artículo, con $s=(x-\mu)/\sigma$:

   $$\displaystyle \rho=\iint s_i\,s_j\;\varphi_2(z_i,z_j,\rho')\,dz_i\,dz_j$$

3. La integral se calcula con Gauss-Hermite (64 puntos $t_a$ y pesos $w_a$), escribiendo $Z_j=\rho' Z_i+\sqrt{1-\rho'^2}\,W$:

   $$\displaystyle \rho(\rho')\approx\sum_a\sum_b w_a\,w_b\;s_i(t_a)\;s_j\!\left(\rho' t_a+\sqrt{1-\rho'^2}\,t_b\right)$$

4. Se busca el $\rho'\in[-1,1]$ con $\rho(\rho')=\rho$ (método de Brent).
5. Factor: $F=\rho'/\rho$
6. Rango de $\rho$: $\rho_{\min}=\rho(\rho'=-1)$ y $\rho_{\max}=\rho(\rho'=1)$. Si $\rho$ queda fuera, la app da error.
"""

HELP_R0 = r"""
1. Diagonal: $R'_{ii}=1$. Fuera de la diagonal: $R'_{ij}=\rho'_{ij}$ de cada par.
2. Revisión: $\mathbf{R}'$ debe ser definida positiva, es decir, todos sus valores propios deben ser mayores que 0. Si no lo es, la app da error.
"""

HELP_L = r"""
Factorización de Cholesky: $\mathbf{R}'=\mathbf{L}\mathbf{L}^T$, con $\mathbf{L}$ triangular inferior.

Se calcula columna por columna ($j=1,2,\dots$):

1. Diagonal: $l_{jj}=\sqrt{1-\sum_{k<j} l_{jk}^2}$
2. Debajo de la diagonal ($i>j$): $l_{ij}=\dfrac{\rho'_{ij}-\sum_{k<j} l_{ik}\,l_{jk}}{l_{jj}}$

Con dos variables: $\mathbf{L}=\begin{bmatrix}1 & 0\\ \rho' & \sqrt{1-\rho'^2}\end{bmatrix}$
"""

HELP_PDF = r"""
PDF conjunta de Nataf (Ec. 11 del artículo) del par $(X_i, X_j)$, en una malla de puntos entre los cuantiles 0.1 % y 99.9 % de cada variable:

1. $z_i=\Phi^{-1}[F_i(x_i)]$ y $z_j=\Phi^{-1}[F_j(x_j)]$
2. Normal bivariada:

   $$\displaystyle \varphi_2(z_i,z_j,\rho')=\frac{1}{2\pi\sqrt{1-\rho'^2}}\exp\!\left[-\frac{z_i^2-2\rho' z_i z_j+z_j^2}{2(1-\rho'^2)}\right]$$

3. PDF conjunta:

   $$\displaystyle f(x_i,x_j)=f_i(x_i)\,f_j(x_j)\,\frac{\varphi_2(z_i,z_j,\rho')}{\varphi(z_i)\,\varphi(z_j)}$$


donde $f_i$ es la PDF marginal y $\varphi$ la PDF normal estándar.
"""

HELP_SAMPLES = r"""
Cada muestra se genera en tres pasos:

1. $\mathbf{u}$: $n$ valores normales estándar independientes (con la semilla elegida).
2. Se correlacionan: $\mathbf{z}=\mathbf{L}\,\mathbf{u}$
3. Se regresa a cada variable: $x_i=F_i^{-1}[\Phi(z_i)]$

Estadísticos de las $N$ muestras:

- Media: $\bar{x}=\frac{1}{N}\sum x$
- Desviación: $s=\sqrt{\frac{1}{N}\sum (x-\bar{x})^2}$
- Correlación: $r_{ij}=\dfrac{\sum (x_i-\bar{x}_i)(x_j-\bar{x}_j)}{N\,s_i\,s_j}$
"""

HELP_TRANSFORM = r"""
1. Transformación marginal: $z_i=\Phi^{-1}[F_i(x_i)]$. Ejemplo lognormal: $z=(\ln x-\lambda)/\zeta$.
2. Quitar la correlación, $\mathbf{u}=\mathbf{L}^{-1}\mathbf{z}$, por sustitución hacia adelante:

   $$\displaystyle u_1=z_1,\qquad u_i=\frac{z_i-\sum_{k<i} l_{ik}\,u_k}{l_{ii}}$$

3. PDF conjunta en $\mathbf{x}$ (Ec. 11):

   $$\displaystyle f(\mathbf{x})=\prod_i f_i(x_i)\;\frac{\varphi_n(\mathbf{z},\mathbf{R}')}{\prod_i \varphi(z_i)}$$


$\mathbf{z}$: normales estándar correlacionadas ($\rho'$). $\mathbf{u}$: normales estándar independientes.
"""


st.set_page_config(page_title="Distribución de Nataf", layout="wide")

st.title("Distribución multivariada de Nataf")
st.write("Construye la distribución conjunta de Nataf a partir de las distribuciones marginales "
         "y de la matriz de correlación (o de covarianza) de las variables. "
         "Método: Liu y Der Kiureghian (1986).")

with st.expander("Instrucciones"):
    st.markdown(
        "1. En **Datos de entrada**, elija el número de variables y el tipo de matriz "
        "(correlación o covarianza).\n"
        "2. Elija la distribución de cada variable y escriba su media y su desviación estándar.\n"
        "3. Escriba los valores de la matriz sobre la diagonal; los de abajo se completan por simetría. "
        "Con la matriz de covarianza, escriba también las varianzas de la diagonal; "
        "la desviación estándar se calcula de ellas.\n"
        "4. Pulse **Construir modelo**. Si cambia algún dato, púlselo otra vez.\n"
        "5. Revise los **Resultados** en las pestañas: matrices, PDF conjunta, muestras y "
        "transformación al espacio normal estándar."
    )

with st.expander("Distribuciones disponibles"):
    rows = []
    for code in nataf.DISTRIBUTION_NAMES:
        if code in nataf.GROUP_1:
            group = 1
        else:
            group = 2
        rows.append([code, nataf.DISTRIBUTION_NAMES[code], group])
    st.table(pd.DataFrame(rows, columns=["Código", "Distribución", "Grupo"]).set_index("Código"))
    st.caption("Las distribuciones del Grupo 2 necesitan media positiva. "
               "T3S es la Weibull con límite inferior 0.")


# ---------------------------------------------------------------------------
# 1. Input data
# ---------------------------------------------------------------------------

st.header("1. Datos de entrada")
st.caption("Valores que escribe el usuario. Por defecto están los datos del Problema 1 de la tarea "
           "(R y S lognormales con correlación 0.2).")

n = st.number_input("Número de variables", min_value=2, max_value=10, value=2, step=1)
n = int(n)
matrix_type = st.radio("Tipo de matriz", ["Correlación", "Covarianza"], horizontal=True)
show_help(HELP_MATRIX_TYPE)

# Default values: Problem 1 of Homework 4; extra variables are standard normal
default_names = []
default_means = []
default_stds = []
for i in range(n):
    if i == 0:
        default_names.append("LN")
        default_means.append(150.0)
        default_stds.append(22.5)
    elif i == 1:
        default_names.append("LN")
        default_means.append(100.0)
        default_stds.append(20.0)
    else:
        default_names.append("N")
        default_means.append(0.0)
        default_stds.append(1.0)

# ---- Marginal distributions: one row per variable
st.subheader("Distribuciones marginales")
show_help(HELP_MARGINALS_INPUT)
codes = list(nataf.DISTRIBUTION_NAMES.keys())
header = st.columns([1, 3, 2, 2])
header[0].markdown("**Variable**")
header[1].markdown("**Distribución**")
header[2].markdown("**Media**")
if matrix_type == "Correlación":
    header[3].markdown("**Desv. estándar**")
else:
    header[3].markdown("**Desv. estándar** (de la diagonal de la covarianza)")

labels = []
names = []
means = []
stds_input = []
for i in range(n):
    label = "X" + str(i + 1)
    labels.append(label)
    row = st.columns([1, 3, 2, 2], vertical_alignment="center")
    row[0].markdown("**" + label + "**")
    name = row[1].selectbox("Distribución de " + label, codes, index=codes.index(default_names[i]),
                            format_func=distribution_label, key="dist_" + str(i),
                            label_visibility="collapsed")
    mean = row[2].number_input("Media de " + label, value=default_means[i], format="%.4f",
                               key="mean_" + str(i), label_visibility="collapsed")
    if matrix_type == "Correlación":
        std = row[3].number_input("Desv. estándar de " + label, value=default_stds[i], min_value=0.0001,
                                  format="%.4f", key="std_" + str(i), label_visibility="collapsed")
    else:
        # With the covariance matrix the standard deviation comes from its diagonal
        std = None
        row[3].markdown("√ varianza")
    names.append(name)
    means.append(mean)
    stds_input.append(std)

# ---- Matrix: values above the diagonal are typed, values below are copied
st.subheader("Matriz de " + matrix_type.lower())
show_help(HELP_MATRIX_INPUT)
if matrix_type == "Correlación":
    st.caption("Escriba los valores sobre la diagonal (entre -1 y 1). La diagonal es 1 y "
               "los valores de abajo se copian por simetría.")
else:
    st.caption("Escriba las varianzas (diagonal) y las covarianzas sobre la diagonal. "
               "Los valores de abajo se copian por simetría.")

matrix_values = np.zeros((n, n))
header = st.columns(n + 1)
for j in range(n):
    header[j + 1].markdown("**" + labels[j] + "**")

for i in range(n):
    row = st.columns(n + 1, vertical_alignment="center")
    row[0].markdown("**" + labels[i] + "**")
    for j in range(n):
        if j < i:
            # Below the diagonal: same value as the symmetric entry
            matrix_values[i, j] = matrix_values[j, i]
            row[j + 1].markdown(str(round(matrix_values[i, j], 4)))
        elif j == i:
            if matrix_type == "Correlación":
                matrix_values[i, i] = 1.0
                row[j + 1].markdown("1")
            else:
                matrix_values[i, i] = row[j + 1].number_input(
                    "Varianza de " + labels[i], value=default_stds[i] ** 2, min_value=0.0001,
                    format="%.4f", key="cov_" + str(i) + "_" + str(i), label_visibility="collapsed")
        else:
            # Above the diagonal: typed by the user (default 0.2 between X1 and X2)
            if i == 0 and j == 1:
                default_rho = 0.2
            else:
                default_rho = 0.0
            if matrix_type == "Correlación":
                matrix_values[i, j] = row[j + 1].number_input(
                    "ρ " + labels[i] + "-" + labels[j], value=default_rho, min_value=-1.0, max_value=1.0,
                    step=0.05, format="%.4f", key="corr_" + str(i) + "_" + str(j),
                    label_visibility="collapsed")
            else:
                matrix_values[i, j] = row[j + 1].number_input(
                    "Cov " + labels[i] + "-" + labels[j], value=default_rho * default_stds[i] * default_stds[j],
                    format="%.4f", key="cov_" + str(i) + "_" + str(j), label_visibility="collapsed")


# ---------------------------------------------------------------------------
# 2. Build the model
# ---------------------------------------------------------------------------

if st.button("Construir modelo", type="primary"):
    try:
        # Step 1: correlation matrix and standard deviations
        if matrix_type == "Correlación":
            corr = matrix_values
            stds = np.array(stds_input)
        else:
            corr, stds = nataf.covariance_to_correlation(matrix_values)

        # Step 2: Nataf model
        with st.spinner("Calculando ρ′ para cada par de variables..."):
            model = nataf.build_nataf(names, means, stds, corr)
        model["labels"] = labels
        st.session_state["model"] = model

    except ValueError as error:
        st.session_state.pop("model", None)
        st.error(str(error))


# ---------------------------------------------------------------------------
# 3. Results
# ---------------------------------------------------------------------------

if "model" in st.session_state:
    model = st.session_state["model"]
    labels = model["labels"]
    n_model = len(labels)

    st.divider()
    st.header("2. Resultados")
    st.caption("Valores calculados por la herramienta con los datos de entrada del momento en que "
               "se pulsó Construir modelo.")
    tab_matrices, tab_pdf, tab_samples, tab_transform = st.tabs(
        ["Matrices", "PDF conjunta", "Muestras", "Transformación X → U"])

    # ---- Tab 1: marginals and matrices
    with tab_matrices:
        st.subheader("Distribuciones marginales")
        show_help(HELP_MARGINALS_RESULT)
        rows = []
        for i in range(n_model):
            dist = model["distributions"][i]
            lower_support, upper_support = dist.support()

            # Limits of the support as text (infinite limits as -∞ and ∞)
            if np.isinf(lower_support):
                lower_text = "-∞"
            else:
                lower_text = str(round(lower_support, 4))
            if np.isinf(upper_support):
                upper_text = "∞"
            else:
                upper_text = str(round(upper_support, 4))

            # Coefficient of variation (not defined when the mean is 0)
            if dist.mean() == 0:
                cov = np.nan
            else:
                cov = dist.std() / dist.mean()

            rows.append([labels[i], nataf.DISTRIBUTION_NAMES[model["names"][i]],
                         dist.mean(), dist.std(), cov, lower_text, upper_text])
        marginals = pd.DataFrame(rows, columns=["Variable", "Distribución", "Media", "Desv. estándar",
                                                "COV", "Límite inferior", "Límite superior"])
        show_table(marginals.set_index("Variable"))

        st.subheader("Correlación de cada par")

        show_help(HELP_PAIRS)
        st.write("ρ: correlación de X (entrada). ρ′: correlación equivalente de Z. F = ρ′/ρ. "
                 "ρ mín. y ρ máx.: rango de ρ que el modelo puede describir para el par.")
        rows = []
        for i in range(n_model):
            for j in range(i + 1, n_model):
                dist_i = model["distributions"][i]
                dist_j = model["distributions"][j]
                lower, upper = nataf.correlation_bounds(dist_i, dist_j)
                rows.append([labels[i] + " - " + labels[j], model["corr"][i, j], model["R0"][i, j],
                             model["F"][i, j], lower, upper])
        pairs = pd.DataFrame(rows, columns=["Par", "ρ", "ρ′", "F", "ρ mín.", "ρ máx."])
        show_table(pairs.set_index("Par"))

        column_1, column_2 = st.columns(2)
        with column_1:
            st.subheader("Matriz R′")
            show_help(HELP_R0)
            show_table(pd.DataFrame(model["R0"], index=labels, columns=labels))
        with column_2:
            st.subheader("Factor de Cholesky L (R′ = L Lᵀ)")
            show_help(HELP_L)
            show_table(pd.DataFrame(model["L"], index=labels, columns=labels))

    # ---- Tab 2: joint PDF of one pair
    with tab_pdf:
        st.subheader("PDF conjunta de dos variables")
        show_help(HELP_PDF)
        column_1, column_2 = st.columns(2)
        with column_1:
            label_i = st.selectbox("Variable del eje x", labels, index=0, key="pdf_i")
        with column_2:
            label_j = st.selectbox("Variable del eje y", labels, index=1, key="pdf_j")
        i = labels.index(label_i)
        j = labels.index(label_j)

        if i == j:
            st.warning("Elija dos variables distintas.")
        else:
            # Step 1: two-variable Nataf model of the pair
            dist_i = model["distributions"][i]
            dist_j = model["distributions"][j]
            pair_model = {
                "names": [model["names"][i], model["names"][j]],
                "distributions": [dist_i, dist_j],
                "R0": np.array([[1.0, model["R0"][i, j]], [model["R0"][i, j], 1.0]]),
            }

            # Step 2: grid of points between the 0.1 % and 99.9 % quantiles
            x_values = np.linspace(dist_i.ppf(0.001), dist_i.ppf(0.999), 120)
            y_values = np.linspace(dist_j.ppf(0.001), dist_j.ppf(0.999), 120)
            x_grid, y_grid = np.meshgrid(x_values, y_values)
            points = np.column_stack([x_grid.ravel(), y_grid.ravel()])

            # Step 3: joint PDF on the grid
            pdf = nataf.joint_pdf(points, pair_model)
            pdf_grid = pdf.reshape(x_grid.shape)

            fig, ax = plt.subplots(figsize=(6, 5))
            contour = ax.contourf(x_grid, y_grid, pdf_grid, levels=20, cmap="Blues")
            fig.colorbar(contour, ax=ax, label="Joint PDF")
            ax.set_xlabel(label_i)
            ax.set_ylabel(label_j)
            ax.set_title("ρ = " + str(round(model["corr"][i, j], 3))
                         + ",  ρ′ = " + str(round(model["R0"][i, j], 4)))
            st.pyplot(fig, width=600)

    # ---- Tab 3: random samples
    with tab_samples:
        st.subheader("Muestras del modelo")
        show_help(HELP_SAMPLES)
        st.write("Genera muestras del modelo y compara sus estadísticos con los datos de entrada.")
        column_1, column_2 = st.columns(2)
        with column_1:
            n_samples = st.number_input("Número de muestras", min_value=100, max_value=200000,
                                        value=10000, step=1000)
        with column_2:
            seed = st.number_input("Semilla", min_value=0, value=2026, step=1)

        # Step 1: samples x = F^-1[Phi(L u)]
        samples = nataf.generate_samples(model, int(n_samples), int(seed))

        # Step 2: statistics of the samples vs. the input data
        rows = []
        for i in range(n_model):
            rows.append([labels[i], model["means"][i], np.mean(samples[:, i]),
                         model["stds"][i], np.std(samples[:, i])])
        stats_table = pd.DataFrame(rows, columns=["Variable", "Media (entrada)", "Media (muestras)",
                                                  "Desv. (entrada)", "Desv. (muestras)"])
        st.subheader("Media y desviación estándar")
        show_table(stats_table.set_index("Variable"))

        column_1, column_2 = st.columns(2)
        with column_1:
            st.subheader("Correlación de entrada")
            show_table(pd.DataFrame(model["corr"], index=labels, columns=labels))
        with column_2:
            st.subheader("Correlación de las muestras")
            sample_corr = np.corrcoef(samples.T)
            show_table(pd.DataFrame(sample_corr, index=labels, columns=labels))

        # Step 3: scatter plot of one pair
        column_1, column_2 = st.columns(2)
        with column_1:
            label_i = st.selectbox("Variable del eje x", labels, index=0, key="samples_i")
        with column_2:
            label_j = st.selectbox("Variable del eje y", labels, index=1, key="samples_j")
        i = labels.index(label_i)
        j = labels.index(label_j)

        n_plot = min(3000, int(n_samples))
        fig, ax = plt.subplots(figsize=(6, 5))
        ax.scatter(samples[:n_plot, i], samples[:n_plot, j], s=4, alpha=0.5)
        ax.set_xlabel(label_i)
        ax.set_ylabel(label_j)
        ax.set_title("First " + str(n_plot) + " samples")
        st.pyplot(fig, width=600)

        # Step 4: download the samples
        samples_table = pd.DataFrame(samples, columns=labels)
        st.download_button("Descargar muestras (CSV)", samples_table.to_csv(index=False),
                           file_name="nataf_samples.csv", mime="text/csv")

    # ---- Tab 4: transformation of one point
    with tab_transform:
        st.subheader("Transformación de un punto")
        show_help(HELP_TRANSFORM)
        st.write("Transforma un punto x al espacio normal estándar: z = Φ⁻¹[F(x)] y u = L⁻¹ z. "
                 "También da la PDF conjunta en ese punto.")

        # Step 1: point x typed by the user (default: the means)
        st.markdown("**Punto x (entrada)**")
        columns = st.columns(n_model)
        x_point = []
        for i in range(n_model):
            value = columns[i].number_input(labels[i], value=float(model["means"][i]), format="%.4f",
                                            key="x_" + str(i))
            x_point.append(value)
        x_point = np.array(x_point)

        # Step 2: z, u and joint PDF
        u_point = nataf.x_to_u(x_point, model)[0]
        z_point = model["L"] @ u_point
        pdf_value = float(nataf.joint_pdf(x_point, model)[0])

        st.markdown("**Resultados**")
        result = pd.DataFrame([z_point, u_point], index=["z", "u"], columns=labels)
        show_table(result)
        summary = pd.DataFrame([["PDF conjunta en x", format(pdf_value, ".4e")]],
                               columns=["Resultado", "Valor"])
        st.table(summary.set_index("Resultado"))
