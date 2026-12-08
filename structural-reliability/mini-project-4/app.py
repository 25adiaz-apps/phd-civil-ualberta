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


st.set_page_config(page_title="Distribución de Nataf", layout="wide")
st.title("Distribución multivariada de Nataf")
st.write("Construye la distribución conjunta de Nataf a partir de las distribuciones marginales "
         "y de la matriz de correlación (o de covarianza) de las variables. "
         "Método: Liu y Der Kiureghian (1986).")

with st.expander("Instrucciones"):
    st.markdown(
        "1. Elija el número de variables y el tipo de matriz (correlación o covarianza).\n"
        "2. En la tabla de variables, elija la distribución de cada variable y escriba su media "
        "y su desviación estándar.\n"
        "3. Escriba la matriz. Debe ser simétrica; la de correlación lleva unos en la diagonal. "
        "Con la matriz de covarianza, la desviación estándar se toma de la diagonal.\n"
        "4. Pulse **Construir modelo**. Si cambia algún dato, púlselo otra vez.\n"
        "5. Revise los resultados en las pestañas: matrices, PDF conjunta, muestras y "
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
    st.dataframe(pd.DataFrame(rows, columns=["Código", "Distribución", "Grupo"]), hide_index=True)
    st.caption("Las distribuciones del Grupo 2 necesitan media positiva. "
               "T3S es la Weibull con límite inferior 0.")


# ---------------------------------------------------------------------------
# 1. Input data
# ---------------------------------------------------------------------------

st.header("1. Datos")

n = st.number_input("Número de variables", min_value=2, max_value=10, value=2, step=1)
n = int(n)
matrix_type = st.radio("Tipo de matriz", ["Correlación", "Covarianza"], horizontal=True)

# Default data: Problem 1 of Homework 4 (R and S lognormal, correlation 0.2)
default_rows = []
for i in range(n):
    if i == 0:
        default_rows.append(["X1", "LN", 150.0, 22.5])
    elif i == 1:
        default_rows.append(["X2", "LN", 100.0, 20.0])
    else:
        default_rows.append(["X" + str(i + 1), "N", 0.0, 1.0])
default_variables = pd.DataFrame(default_rows, columns=["Variable", "Distribución", "Media", "Desv. estándar"])

st.subheader("Variables")
codes = list(nataf.DISTRIBUTION_NAMES.keys())
variables = st.data_editor(
    default_variables,
    column_config={"Distribución": st.column_config.SelectboxColumn(options=codes, required=True)},
    disabled=["Variable"],
    hide_index=True,
    key="variables_" + str(n),
)
if matrix_type == "Covarianza":
    st.caption("Con la matriz de covarianza, la columna de desviación estándar no se usa.")

# Default matrix: identity with 0.2 between X1 and X2
labels = list(variables["Variable"])
default_corr = np.eye(n)
default_corr[0, 1] = 0.2
default_corr[1, 0] = 0.2
if matrix_type == "Correlación":
    default_matrix = default_corr
else:
    stds_table = variables["Desv. estándar"].to_numpy(dtype=float)
    default_matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            default_matrix[i, j] = default_corr[i, j] * stds_table[i] * stds_table[j]

st.subheader("Matriz de " + matrix_type.lower())
matrix = st.data_editor(
    pd.DataFrame(default_matrix, index=labels, columns=labels),
    key="matrix_" + matrix_type + "_" + str(n),
)


# ---------------------------------------------------------------------------
# 2. Build the model
# ---------------------------------------------------------------------------

if st.button("Construir modelo", type="primary"):
    try:
        # Step 1: read the table of variables
        names = list(variables["Distribución"])
        means = variables["Media"].to_numpy(dtype=float)
        matrix_values = matrix.to_numpy(dtype=float)
        if np.any(np.isnan(means)) or np.any(np.isnan(matrix_values)):
            raise ValueError("Hay celdas vacías en las tablas.")

        # Step 2: correlation matrix and standard deviations
        if matrix_type == "Correlación":
            corr = matrix_values
            stds = variables["Desv. estándar"].to_numpy(dtype=float)
            if np.any(np.isnan(stds)):
                raise ValueError("Hay celdas vacías en las tablas.")
        else:
            if not np.allclose(matrix_values, matrix_values.T):
                raise ValueError("La matriz de covarianza debe ser simétrica.")
            if np.any(np.diag(matrix_values) <= 0):
                raise ValueError("La diagonal de la matriz de covarianza debe ser positiva.")
            corr, stds = nataf.covariance_to_correlation(matrix_values)

        # Step 3: Nataf model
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

    st.header("2. Resultados")
    tab_matrices, tab_pdf, tab_samples, tab_transform = st.tabs(
        ["Matrices", "PDF conjunta", "Muestras", "Transformación X → U"])

    # ---- Tab 1: marginals and matrices
    with tab_matrices:
        st.subheader("Distribuciones marginales")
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
        st.dataframe(marginals.round(4), hide_index=True)

        st.subheader("Correlación de cada par")
        st.write("ρ: correlación de X. ρ′: correlación equivalente de Z. F = ρ′/ρ. "
                 "Mín. y máx.: rango de ρ que el modelo puede describir para el par.")
        rows = []
        for i in range(n_model):
            for j in range(i + 1, n_model):
                dist_i = model["distributions"][i]
                dist_j = model["distributions"][j]
                lower, upper = nataf.correlation_bounds(dist_i, dist_j)
                rows.append([labels[i] + " - " + labels[j], model["corr"][i, j], model["R0"][i, j],
                             model["F"][i, j], lower, upper])
        pairs = pd.DataFrame(rows, columns=["Par", "ρ", "ρ′", "F", "ρ mín.", "ρ máx."])
        st.dataframe(pairs.round(4), hide_index=True)

        column_1, column_2 = st.columns(2)
        with column_1:
            st.subheader("Matriz R′")
            st.dataframe(pd.DataFrame(model["R0"], index=labels, columns=labels).round(4))
        with column_2:
            st.subheader("Factor de Cholesky L (R′ = L Lᵀ)")
            st.dataframe(pd.DataFrame(model["L"], index=labels, columns=labels).round(4))

    # ---- Tab 2: joint PDF of one pair
    with tab_pdf:
        st.write("PDF conjunta de dos variables del modelo (Ec. 11 del artículo).")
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
        column_1, column_2 = st.columns(2)
        with column_1:
            n_samples = st.number_input("Número de muestras", min_value=100, max_value=200000,
                                        value=10000, step=1000)
        with column_2:
            seed = st.number_input("Semilla", min_value=0, value=2026, step=1)

        # Step 1: samples x = F^-1[Phi(L u)]
        samples = nataf.generate_samples(model, int(n_samples), int(seed))

        # Step 2: statistics of the samples vs. the model
        rows = []
        for i in range(n_model):
            rows.append([labels[i], model["means"][i], np.mean(samples[:, i]),
                         model["stds"][i], np.std(samples[:, i])])
        stats_table = pd.DataFrame(rows, columns=["Variable", "Media (modelo)", "Media (muestras)",
                                                  "Desv. (modelo)", "Desv. (muestras)"])
        st.subheader("Media y desviación estándar")
        st.dataframe(stats_table.round(4), hide_index=True)

        column_1, column_2 = st.columns(2)
        with column_1:
            st.subheader("Correlación pedida")
            st.dataframe(pd.DataFrame(model["corr"], index=labels, columns=labels).round(3))
        with column_2:
            st.subheader("Correlación de las muestras")
            sample_corr = np.corrcoef(samples.T)
            st.dataframe(pd.DataFrame(sample_corr, index=labels, columns=labels).round(3))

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
        st.write("Transforma un punto x al espacio normal estándar: z = Φ⁻¹[F(x)] y u = L⁻¹ z. "
                 "También da la PDF conjunta en ese punto.")
        default_point = pd.DataFrame([model["means"]], columns=labels)
        point = st.data_editor(default_point, hide_index=True, key="point_" + "_".join(labels))
        x_point = point.to_numpy(dtype=float)[0]

        if np.any(np.isnan(x_point)):
            st.error("Hay celdas vacías.")
        else:
            u_point = nataf.x_to_u(x_point, model)[0]
            z_point = model["L"] @ u_point
            result = pd.DataFrame([x_point, z_point, u_point], index=["x", "z", "u"], columns=labels)
            st.dataframe(result.round(4))
            st.write("PDF conjunta en x:", float(nataf.joint_pdf(x_point, model)[0]))
            st.write("Distancia al origen en el espacio U, ‖u‖:", float(np.linalg.norm(u_point)))
