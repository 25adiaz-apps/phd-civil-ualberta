"""
Web application for the Nataf multivariate distribution (English version).

Run locally:      streamlit run app_en.py
Run in a browser: open en/index.html (it loads this file with stlite).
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
    with st.popover("ⓘ How it is computed"):
        st.markdown(help_text)


def distribution_label(code):
    # Text shown in the distribution selector, e.g. "LN - Lognormal"
    return code + " - " + nataf.DISTRIBUTION_NAMES[code]


# ---------------------------------------------------------------------------
# Tooltips: how each part is computed (Markdown with LaTeX)
# ---------------------------------------------------------------------------

HELP_MATRIX_TYPE = r"""
**Correlation:** the correlations $\rho_{ij}$ are typed directly.

**Covariance:** the matrix $\mathbf{C}$ is typed and the tool computes

1. Standard deviation: $\sigma_i=\sqrt{C_{ii}}$
2. Correlation: $\rho_{ij}=\dfrac{C_{ij}}{\sqrt{C_{ii}\,C_{jj}}}$
"""

HELP_MARGINALS_INPUT = r"""
The parameters of each distribution are computed from its mean $\mu$ and its standard deviation $\sigma$ ($\delta=\sigma/\mu$):

- **N:** $\mu$ and $\sigma$ directly.
- **U:** $a=\mu-\sqrt{3}\,\sigma$, $\;b=\mu+\sqrt{3}\,\sigma$
- **SE:** $\lambda=1/\sigma$, $\;x_0=\mu-\sigma$
- **SR:** $\alpha=\sigma/\sqrt{2-\pi/2}$, $\;x_0=\mu-\alpha\sqrt{\pi/2}$
- **T1L:** $\alpha=\pi/(\sqrt{6}\,\sigma)$, $\;u=\mu-0.5772/\alpha$
- **T1S:** $\alpha=\pi/(\sqrt{6}\,\sigma)$, $\;u=\mu+0.5772/\alpha$
- **LN:** $\zeta=\sqrt{\ln(1+\delta^2)}$, $\;\lambda=\ln\mu-\zeta^2/2$
- **GM:** $k=(\mu/\sigma)^2$, $\;\lambda=\mu/\sigma^2$
- **T2L:** $k$ is solved numerically from $\delta^2=\dfrac{\Gamma(1-2/k)}{\Gamma^2(1-1/k)}-1$; then $u=\mu/\Gamma(1-1/k)$
- **T3S:** $k$ is solved numerically from $\delta^2=\dfrac{\Gamma(1+2/k)}{\Gamma^2(1+1/k)}-1$; then $u=\mu/\Gamma(1+1/k)$
"""

HELP_MATRIX_INPUT = r"""
The matrix must be symmetric: $\rho_{ji}=\rho_{ij}$ (or $C_{ji}=C_{ij}$).

That is why only the values above the diagonal are typed and the ones below are copied.
In the correlation matrix the diagonal is $\rho_{ii}=1$.
"""

HELP_MARGINALS_RESULT = r"""
Values of the distribution built with the input parameters:

1. Mean $\mu$ and standard deviation $\sigma$: they must match the input data.
2. Coefficient of variation: $\delta=\sigma/\mu$
3. Limits: lowest and highest value the variable can take (for example, $0$ and $\infty$ for the lognormal).
"""

HELP_PAIRS = r"""
For each pair $(X_i, X_j)$ with correlation $\rho$:

1. Marginal transformation: $z=\Phi^{-1}[F_X(x)]$, that is, $x=F_X^{-1}[\Phi(z)]$.
2. Eq. 12 of the paper, with $s=(x-\mu)/\sigma$:

   $$\displaystyle \rho=\iint s_i\,s_j\;\varphi_2(z_i,z_j,\rho')\,dz_i\,dz_j$$

3. The integral is computed with Gauss-Hermite (64 points $t_a$ and weights $w_a$), writing $Z_j=\rho' Z_i+\sqrt{1-\rho'^2}\,W$:

   $$\displaystyle \rho(\rho')\approx\sum_a\sum_b w_a\,w_b\;s_i(t_a)\;s_j\!\left(\rho' t_a+\sqrt{1-\rho'^2}\,t_b\right)$$

4. The $\rho'\in[-1,1]$ with $\rho(\rho')=\rho$ is found (Brent's method).
5. Factor: $F=\rho'/\rho$
6. Range of $\rho$: $\rho_{\min}=\rho(\rho'=-1)$ and $\rho_{\max}=\rho(\rho'=1)$. If $\rho$ is outside, the app gives an error.
"""

HELP_R0 = r"""
1. Diagonal: $R'_{ii}=1$. Off the diagonal: $R'_{ij}=\rho'_{ij}$ of each pair.
2. Check: $\mathbf{R}'$ must be positive definite, that is, all its eigenvalues must be greater than 0. If it is not, the app gives an error.
"""

HELP_L = r"""
Cholesky factorization: $\mathbf{R}'=\mathbf{L}\mathbf{L}^T$, with $\mathbf{L}$ lower triangular.

It is computed column by column ($j=1,2,\dots$):

1. Diagonal: $l_{jj}=\sqrt{1-\sum_{k<j} l_{jk}^2}$
2. Below the diagonal ($i>j$): $l_{ij}=\dfrac{\rho'_{ij}-\sum_{k<j} l_{ik}\,l_{jk}}{l_{jj}}$

With two variables: $\mathbf{L}=\begin{bmatrix}1 & 0\\ \rho' & \sqrt{1-\rho'^2}\end{bmatrix}$
"""

HELP_PDF = r"""
Nataf joint PDF (Eq. 11 of the paper) of the pair $(X_i, X_j)$, on a grid of points between the 0.1 % and 99.9 % quantiles of each variable:

1. $z_i=\Phi^{-1}[F_i(x_i)]$ and $z_j=\Phi^{-1}[F_j(x_j)]$
2. Bivariate normal:

   $$\displaystyle \varphi_2(z_i,z_j,\rho')=\frac{1}{2\pi\sqrt{1-\rho'^2}}\exp\!\left[-\frac{z_i^2-2\rho' z_i z_j+z_j^2}{2(1-\rho'^2)}\right]$$

3. Joint PDF:

   $$\displaystyle f(x_i,x_j)=f_i(x_i)\,f_j(x_j)\,\frac{\varphi_2(z_i,z_j,\rho')}{\varphi(z_i)\,\varphi(z_j)}$$


where $f_i$ is the marginal PDF and $\varphi$ the standard normal PDF.
"""

HELP_SAMPLES = r"""
Each sample is generated in three steps:

1. $\mathbf{u}$: $n$ independent standard normal values (with the chosen seed).
2. They are correlated: $\mathbf{z}=\mathbf{L}\,\mathbf{u}$
3. They are taken back to each variable: $x_i=F_i^{-1}[\Phi(z_i)]$

Statistics of the $N$ samples:

- Mean: $\bar{x}=\frac{1}{N}\sum x$
- Standard deviation: $s=\sqrt{\frac{1}{N}\sum (x-\bar{x})^2}$
- Correlation: $r_{ij}=\dfrac{\sum (x_i-\bar{x}_i)(x_j-\bar{x}_j)}{N\,s_i\,s_j}$
"""

HELP_TRANSFORM = r"""
1. Marginal transformation: $z_i=\Phi^{-1}[F_i(x_i)]$. Lognormal example: $z=(\ln x-\lambda)/\zeta$.
2. Remove the correlation, $\mathbf{u}=\mathbf{L}^{-1}\mathbf{z}$, by forward substitution:

   $$\displaystyle u_1=z_1,\qquad u_i=\frac{z_i-\sum_{k<i} l_{ik}\,u_k}{l_{ii}}$$

3. Joint PDF at $\mathbf{x}$ (Eq. 11):

   $$\displaystyle f(\mathbf{x})=\prod_i f_i(x_i)\;\frac{\varphi_n(\mathbf{z},\mathbf{R}')}{\prod_i \varphi(z_i)}$$


$\mathbf{z}$: correlated standard normals ($\rho'$). $\mathbf{u}$: independent standard normals.
"""


st.set_page_config(page_title="Nataf distribution", layout="wide")

st.title("Nataf multivariate distribution")
st.write("Builds the Nataf joint distribution from the marginal distributions "
         "and the correlation (or covariance) matrix of the variables. "
         "Method: Liu and Der Kiureghian (1986).")

with st.expander("Instructions"):
    st.markdown(
        "1. In **Input data**, choose the number of variables and the type of matrix "
        "(correlation or covariance).\n"
        "2. Choose the distribution of each variable and type its mean and its standard deviation.\n"
        "3. Type the values of the matrix above the diagonal; the ones below are filled in by symmetry. "
        "With the covariance matrix, also type the variances on the diagonal; "
        "the standard deviation is computed from them.\n"
        "4. Press **Build model**. If you change any data, press it again.\n"
        "5. Check the **Results** in the tabs: matrices, joint PDF, samples and "
        "transformation to the standard normal space."
    )

with st.expander("Available distributions"):
    rows = []
    for code in nataf.DISTRIBUTION_NAMES:
        if code in nataf.GROUP_1:
            group = 1
        else:
            group = 2
        rows.append([code, nataf.DISTRIBUTION_NAMES[code], group])
    st.table(pd.DataFrame(rows, columns=["Code", "Distribution", "Group"]).set_index("Code"))
    st.caption("Group 2 distributions need a positive mean. "
               "T3S is the Weibull with lower bound 0.")


# ---------------------------------------------------------------------------
# 1. Input data
# ---------------------------------------------------------------------------

st.header("1. Input data")
st.caption("Values typed by the user. By default they are the data of Problem 1 of the homework "
           "(R and S lognormal with correlation 0.2).")

n = st.number_input("Number of variables", min_value=2, max_value=10, value=2, step=1)
n = int(n)
matrix_type = st.radio("Type of matrix", ["Correlation", "Covariance"], horizontal=True)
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
st.subheader("Marginal distributions")
show_help(HELP_MARGINALS_INPUT)
codes = list(nataf.DISTRIBUTION_NAMES.keys())
header = st.columns([1, 3, 2, 2])
header[0].markdown("**Variable**")
header[1].markdown("**Distribution**")
header[2].markdown("**Mean**")
if matrix_type == "Correlation":
    header[3].markdown("**Std. deviation**")
else:
    header[3].markdown("**Std. deviation** (from the diagonal of the covariance)")

labels = []
names = []
means = []
stds_input = []
for i in range(n):
    label = "X" + str(i + 1)
    labels.append(label)
    row = st.columns([1, 3, 2, 2], vertical_alignment="center")
    row[0].markdown("**" + label + "**")
    name = row[1].selectbox("Distribution of " + label, codes, index=codes.index(default_names[i]),
                            format_func=distribution_label, key="dist_" + str(i),
                            label_visibility="collapsed")
    mean = row[2].number_input("Mean of " + label, value=default_means[i], format="%.4f",
                               key="mean_" + str(i), label_visibility="collapsed")
    if matrix_type == "Correlation":
        std = row[3].number_input("Std. deviation of " + label, value=default_stds[i], min_value=0.0001,
                                  format="%.4f", key="std_" + str(i), label_visibility="collapsed")
    else:
        # With the covariance matrix the standard deviation comes from its diagonal
        std = None
        row[3].markdown("√ variance")
    names.append(name)
    means.append(mean)
    stds_input.append(std)

# ---- Matrix: values above the diagonal are typed, values below are copied
st.subheader(matrix_type + " matrix")
show_help(HELP_MATRIX_INPUT)
if matrix_type == "Correlation":
    st.caption("Type the values above the diagonal (between -1 and 1). The diagonal is 1 and "
               "the values below are copied by symmetry.")
else:
    st.caption("Type the variances (diagonal) and the covariances above the diagonal. "
               "The values below are copied by symmetry.")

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
            if matrix_type == "Correlation":
                matrix_values[i, i] = 1.0
                row[j + 1].markdown("1")
            else:
                matrix_values[i, i] = row[j + 1].number_input(
                    "Variance of " + labels[i], value=default_stds[i] ** 2, min_value=0.0001,
                    format="%.4f", key="cov_" + str(i) + "_" + str(i), label_visibility="collapsed")
        else:
            # Above the diagonal: typed by the user (default 0.2 between X1 and X2)
            if i == 0 and j == 1:
                default_rho = 0.2
            else:
                default_rho = 0.0
            if matrix_type == "Correlation":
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

if st.button("Build model", type="primary"):
    try:
        # Step 1: correlation matrix and standard deviations
        if matrix_type == "Correlation":
            corr = matrix_values
            stds = np.array(stds_input)
        else:
            corr, stds = nataf.covariance_to_correlation(matrix_values)

        # Step 2: Nataf model
        with st.spinner("Computing ρ′ for each pair of variables..."):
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
    st.header("2. Results")
    st.caption("Values computed by the tool with the input data at the moment "
               "Build model was pressed.")
    tab_matrices, tab_pdf, tab_samples, tab_transform = st.tabs(
        ["Matrices", "Joint PDF", "Samples", "Transformation X → U"])

    # ---- Tab 1: marginals and matrices
    with tab_matrices:
        st.subheader("Marginal distributions")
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
        marginals = pd.DataFrame(rows, columns=["Variable", "Distribution", "Mean", "Std. deviation",
                                                "COV", "Lower limit", "Upper limit"])
        show_table(marginals.set_index("Variable"))

        st.subheader("Correlation of each pair")

        show_help(HELP_PAIRS)
        st.write("ρ: correlation of X (input). ρ′: equivalent correlation of Z. F = ρ′/ρ. "
                 "ρ min. and ρ max.: range of ρ that the model can describe for the pair.")
        rows = []
        for i in range(n_model):
            for j in range(i + 1, n_model):
                dist_i = model["distributions"][i]
                dist_j = model["distributions"][j]
                lower, upper = nataf.correlation_bounds(dist_i, dist_j)
                rows.append([labels[i] + " - " + labels[j], model["corr"][i, j], model["R0"][i, j],
                             model["F"][i, j], lower, upper])
        pairs = pd.DataFrame(rows, columns=["Pair", "ρ", "ρ′", "F", "ρ min.", "ρ max."])
        show_table(pairs.set_index("Pair"))

        column_1, column_2 = st.columns(2)
        with column_1:
            st.subheader("Matrix R′")
            show_help(HELP_R0)
            show_table(pd.DataFrame(model["R0"], index=labels, columns=labels))
        with column_2:
            st.subheader("Cholesky factor L (R′ = L Lᵀ)")
            show_help(HELP_L)
            show_table(pd.DataFrame(model["L"], index=labels, columns=labels))

    # ---- Tab 2: joint PDF of one pair
    with tab_pdf:
        st.subheader("Joint PDF of two variables")
        show_help(HELP_PDF)
        column_1, column_2 = st.columns(2)
        with column_1:
            label_i = st.selectbox("Variable on the x axis", labels, index=0, key="pdf_i")
        with column_2:
            label_j = st.selectbox("Variable on the y axis", labels, index=1, key="pdf_j")
        i = labels.index(label_i)
        j = labels.index(label_j)

        if i == j:
            st.warning("Choose two different variables.")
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
        st.subheader("Samples of the model")
        show_help(HELP_SAMPLES)
        st.write("Generates samples of the model and compares their statistics with the input data.")
        column_1, column_2 = st.columns(2)
        with column_1:
            n_samples = st.number_input("Number of samples", min_value=100, max_value=200000,
                                        value=10000, step=1000)
        with column_2:
            seed = st.number_input("Seed", min_value=0, value=2026, step=1)

        # Step 1: samples x = F^-1[Phi(L u)]
        samples = nataf.generate_samples(model, int(n_samples), int(seed))

        # Step 2: statistics of the samples vs. the input data
        rows = []
        for i in range(n_model):
            rows.append([labels[i], model["means"][i], np.mean(samples[:, i]),
                         model["stds"][i], np.std(samples[:, i])])
        stats_table = pd.DataFrame(rows, columns=["Variable", "Mean (input)", "Mean (samples)",
                                                  "Std. (input)", "Std. (samples)"])
        st.subheader("Mean and standard deviation")
        show_table(stats_table.set_index("Variable"))

        column_1, column_2 = st.columns(2)
        with column_1:
            st.subheader("Input correlation")
            show_table(pd.DataFrame(model["corr"], index=labels, columns=labels))
        with column_2:
            st.subheader("Correlation of the samples")
            sample_corr = np.corrcoef(samples.T)
            show_table(pd.DataFrame(sample_corr, index=labels, columns=labels))

        # Step 3: scatter plot of one pair
        column_1, column_2 = st.columns(2)
        with column_1:
            label_i = st.selectbox("Variable on the x axis", labels, index=0, key="samples_i")
        with column_2:
            label_j = st.selectbox("Variable on the y axis", labels, index=1, key="samples_j")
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
        st.download_button("Download samples (CSV)", samples_table.to_csv(index=False),
                           file_name="nataf_samples.csv", mime="text/csv")

    # ---- Tab 4: transformation of one point
    with tab_transform:
        st.subheader("Transformation of a point")
        show_help(HELP_TRANSFORM)
        st.write("Transforms a point x to the standard normal space: z = Φ⁻¹[F(x)] and u = L⁻¹ z. "
                 "It also gives the joint PDF at that point.")

        # Step 1: point x typed by the user (default: the means)
        st.markdown("**Point x (input)**")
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

        st.markdown("**Results**")
        result = pd.DataFrame([z_point, u_point], index=["z", "u"], columns=labels)
        show_table(result)
        summary = pd.DataFrame([["Joint PDF at x", format(pdf_value, ".4e")]],
                               columns=["Result", "Value"])
        st.table(summary.set_index("Result"))
