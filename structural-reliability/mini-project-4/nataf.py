"""
Nataf multivariate distribution (Liu and Der Kiureghian, 1986).

Builds the joint distribution of n random variables from:
  - the marginal distribution of each variable (name, mean, standard deviation)
  - the correlation matrix (or the covariance matrix) of the variables

Main functions:
  make_distribution()      marginal distribution from its mean and std
  equivalent_correlation() rho' of one pair of variables (Eq. 12 of the paper)
  build_nataf()            full model: R', F and Cholesky factor L
  joint_pdf()              joint PDF of the Nataf model (Eq. 11)
  generate_samples()       random samples of X
  x_to_u(), u_to_x()       transformation to and from the standard normal space
"""

import numpy as np
from scipy import stats, special, optimize
from numpy.polynomial.hermite_e import hermegauss


# Distributions of Table 1 of the paper.
# Group 1: reducible to a standard form (F does not depend on the parameters).
# Group 2: not reducible (F depends on the coefficient of variation).
DISTRIBUTION_NAMES = {
    "N": "Normal",
    "U": "Uniform",
    "SE": "Shifted exponential",
    "SR": "Shifted Rayleigh",
    "T1L": "Type-I largest value (Gumbel)",
    "T1S": "Type-I smallest value",
    "LN": "Lognormal",
    "GM": "Gamma",
    "T2L": "Type-II largest value (Frechet)",
    "T3S": "Type-III smallest value (Weibull)",
}

GROUP_1 = ["N", "U", "SE", "SR", "T1L", "T1S"]
GROUP_2 = ["LN", "GM", "T2L", "T3S"]

EULER_GAMMA = 0.5772156649


# ---------------------------------------------------------------------------
# 1. Marginal distributions
# ---------------------------------------------------------------------------

def make_distribution(name, mean, std):
    """Return a scipy.stats distribution with the given mean and standard deviation."""
    if std <= 0:
        raise ValueError("The standard deviation must be positive.")

    if name == "N":
        # Normal
        return stats.norm(loc=mean, scale=std)

    elif name == "U":
        # Uniform between a and b
        a = mean - np.sqrt(3) * std
        b = mean + np.sqrt(3) * std
        return stats.uniform(loc=a, scale=b - a)

    elif name == "SE":
        # Shifted exponential: F(x) = 1 - exp[-lambda (x - x0)]
        lam = 1 / std
        x0 = mean - std
        return stats.expon(loc=x0, scale=1 / lam)

    elif name == "SR":
        # Shifted Rayleigh: F(x) = 1 - exp[-0.5 ((x - x0) / alpha)^2]
        alpha = std / np.sqrt(2 - np.pi / 2)
        x0 = mean - alpha * np.sqrt(np.pi / 2)
        return stats.rayleigh(loc=x0, scale=alpha)

    elif name == "T1L":
        # Type-I largest value (Gumbel): F(x) = exp{-exp[-alpha (x - u)]}
        alpha = np.pi / (np.sqrt(6) * std)
        u = mean - EULER_GAMMA / alpha
        return stats.gumbel_r(loc=u, scale=1 / alpha)

    elif name == "T1S":
        # Type-I smallest value: F(x) = 1 - exp{-exp[alpha (x - u)]}
        alpha = np.pi / (np.sqrt(6) * std)
        u = mean + EULER_GAMMA / alpha
        return stats.gumbel_l(loc=u, scale=1 / alpha)

    elif name == "LN":
        # Lognormal: ln X is normal with mean lambda and std zeta
        if mean <= 0:
            raise ValueError("The lognormal distribution needs a positive mean.")
        cov = std / mean
        zeta = np.sqrt(np.log(1 + cov**2))
        lam = np.log(mean) - 0.5 * zeta**2
        return stats.lognorm(s=zeta, scale=np.exp(lam))

    elif name == "GM":
        # Gamma: F(x) = Gamma(k, lambda x) / Gamma(k)
        if mean <= 0:
            raise ValueError("The gamma distribution needs a positive mean.")
        k = (mean / std) ** 2
        lam = mean / std**2
        return stats.gamma(a=k, scale=1 / lam)

    elif name == "T2L":
        # Type-II largest value (Frechet): F(x) = exp[-(u / x)^k], x > 0
        if mean <= 0:
            raise ValueError("The Type-II largest value distribution needs a positive mean.")
        cov = std / mean

        # Find k from the coefficient of variation:
        # cov^2 = Gamma(1 - 2/k) / Gamma(1 - 1/k)^2 - 1
        def cov_error(k):
            return special.gamma(1 - 2 / k) / special.gamma(1 - 1 / k) ** 2 - 1 - cov**2

        k = optimize.brentq(cov_error, 2.0001, 200)
        u = mean / special.gamma(1 - 1 / k)
        return stats.invweibull(c=k, scale=u)

    elif name == "T3S":
        # Type-III smallest value (Weibull) with lower bound epsilon = 0:
        # F(x) = 1 - exp[-(x / u)^k], x > 0
        if mean <= 0:
            raise ValueError("The Type-III smallest value distribution needs a positive mean.")
        cov = std / mean

        # Find k from the coefficient of variation:
        # cov^2 = Gamma(1 + 2/k) / Gamma(1 + 1/k)^2 - 1
        def cov_error(k):
            return special.gamma(1 + 2 / k) / special.gamma(1 + 1 / k) ** 2 - 1 - cov**2

        k = optimize.brentq(cov_error, 0.05, 300)
        u = mean / special.gamma(1 + 1 / k)
        return stats.weibull_min(c=k, scale=u)

    else:
        raise ValueError("Unknown distribution: " + str(name))


# ---------------------------------------------------------------------------
# 2. Marginal transformation (Eq. 10): z = Phi^-1[F(x)]  and  x = F^-1[Phi(z)]
# ---------------------------------------------------------------------------

def normal_to_x(z, dist):
    """x = F^-1[Phi(z)].

    For z > 0 the upper tail is used (survival functions) so that values like
    Phi(10) are not rounded to 1.
    """
    z = np.asarray(z, dtype=float)
    x_lower_tail = dist.ppf(stats.norm.cdf(z))
    x_upper_tail = dist.isf(stats.norm.sf(z))
    x = np.where(z < 0, x_lower_tail, x_upper_tail)
    return x


def x_to_normal(x, dist):
    """z = Phi^-1[F(x)], using the upper tail when F(x) > 0.5."""
    x = np.asarray(x, dtype=float)
    z_lower_tail = stats.norm.ppf(dist.cdf(x))
    z_upper_tail = stats.norm.isf(dist.sf(x))
    z = np.where(dist.cdf(x) < 0.5, z_lower_tail, z_upper_tail)
    return z


# ---------------------------------------------------------------------------
# 3. Equivalent correlation rho' of one pair (Eq. 12)
# ---------------------------------------------------------------------------

# Gauss-Hermite points and weights for the standard normal density.
# With them: E[g(Z)] = sum( weights * g(points) ) for Z ~ N(0, 1).
N_POINTS = 64
GH_POINTS, GH_WEIGHTS = hermegauss(N_POINTS)
GH_WEIGHTS = GH_WEIGHTS / np.sqrt(2 * np.pi)


def correlation_from_rho0(rho0, dist_i, dist_j):
    """Correlation rho_ij of X_i and X_j when Z_i and Z_j have correlation rho0 (Eq. 12)."""
    # Step 1: 2D grid of Gauss-Hermite points (a, b) and the product of their weights
    point_a, point_b = np.meshgrid(GH_POINTS, GH_POINTS, indexing="ij")
    weight_a, weight_b = np.meshgrid(GH_WEIGHTS, GH_WEIGHTS, indexing="ij")
    weights = weight_a * weight_b

    # Step 2: correlated standard normals written with independent ones
    z_i = point_a
    z_j = rho0 * point_a + np.sqrt(1 - rho0**2) * point_b

    # Step 3: back to X_i and X_j and standardize them
    x_i = normal_to_x(z_i, dist_i)
    x_j = normal_to_x(z_j, dist_j)
    s_i = (x_i - dist_i.mean()) / dist_i.std()
    s_j = (x_j - dist_j.mean()) / dist_j.std()

    # Step 4: E[s_i * s_j] = correlation of X_i and X_j
    rho = np.sum(weights * s_i * s_j)
    return rho


def correlation_bounds(dist_i, dist_j):
    """Lowest and highest correlation the Nataf model can describe (rho' = -1 and +1)."""
    lower = correlation_from_rho0(-1.0, dist_i, dist_j)
    upper = correlation_from_rho0(1.0, dist_i, dist_j)
    return lower, upper


def equivalent_correlation(rho, dist_i, dist_j):
    """Solve Eq. 12 for rho' given the correlation rho of X_i and X_j."""
    # Lemma 2 of the paper: rho' = 0 when rho = 0
    if rho == 0:
        return 0.0

    # Check that rho can be reached
    lower, upper = correlation_bounds(dist_i, dist_j)
    if rho < lower or rho > upper:
        message = ("Correlation " + str(round(rho, 3)) + " is outside the range that the "
                   "Nataf model can describe for this pair: ["
                   + str(round(lower, 3)) + ", " + str(round(upper, 3)) + "].")
        raise ValueError(message)

    # Find rho' so that correlation_from_rho0(rho') = rho
    def difference(rho0):
        return correlation_from_rho0(rho0, dist_i, dist_j) - rho

    rho0 = optimize.brentq(difference, -1.0, 1.0, xtol=1e-10)
    return rho0


# ---------------------------------------------------------------------------
# 4. Full Nataf model
# ---------------------------------------------------------------------------

def covariance_to_correlation(cov_matrix):
    """Return the correlation matrix and the standard deviations of a covariance matrix."""
    cov_matrix = np.asarray(cov_matrix, dtype=float)
    stds = np.sqrt(np.diag(cov_matrix))
    n = len(stds)
    corr = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            corr[i, j] = cov_matrix[i, j] / (stds[i] * stds[j])
    return corr, stds


def build_nataf(names, means, stds, corr):
    """Build the Nataf model.

    names : list with the distribution code of each variable (e.g. ["N", "LN"])
    means : list with the mean of each variable
    stds  : list with the standard deviation of each variable
    corr  : correlation matrix of X (n x n)

    Returns a dictionary with the marginal distributions, R' (matrix of rho'),
    F = rho' / rho and the Cholesky factor L of R'.
    """
    corr = np.asarray(corr, dtype=float)
    n = len(names)

    # Step 1: check the correlation matrix
    if corr.shape != (n, n):
        raise ValueError("The correlation matrix must be " + str(n) + " x " + str(n) + ".")
    if not np.allclose(corr, corr.T):
        raise ValueError("The correlation matrix must be symmetric.")
    if not np.allclose(np.diag(corr), 1.0):
        raise ValueError("The diagonal of the correlation matrix must be 1.")

    # Step 2: marginal distributions
    distributions = []
    for i in range(n):
        distributions.append(make_distribution(names[i], means[i], stds[i]))

    # Step 3: rho' and F for each pair (i, j)
    R0 = np.eye(n)
    F = np.ones((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            rho = corr[i, j]
            try:
                rho0 = equivalent_correlation(rho, distributions[i], distributions[j])
            except ValueError as error:
                raise ValueError("Variables " + str(i + 1) + " and " + str(j + 1) + ": " + str(error))
            R0[i, j] = rho0
            R0[j, i] = rho0
            if rho != 0:
                F[i, j] = rho0 / rho
                F[j, i] = rho0 / rho

    # Step 4: R' must be positive definite (all eigenvalues > 0)
    eigenvalues = np.linalg.eigvalsh(R0)
    if np.min(eigenvalues) <= 0:
        raise ValueError("The matrix R' is not positive definite (smallest eigenvalue = "
                         + str(round(np.min(eigenvalues), 4)) + "). Check the correlations.")

    # Step 5: Cholesky factor, R' = L L^T
    L = np.linalg.cholesky(R0)

    model = {
        "names": list(names),
        "means": list(means),
        "stds": list(stds),
        "corr": corr,
        "distributions": distributions,
        "R0": R0,
        "F": F,
        "L": L,
    }
    return model


# ---------------------------------------------------------------------------
# 5. Joint PDF (Eq. 11), samples and transformations
# ---------------------------------------------------------------------------

def joint_pdf(x, model):
    """Joint PDF of the Nataf model (Eq. 11).

    x : array with one point per row (m x n), or a single point (n values)
    """
    x = np.atleast_2d(np.asarray(x, dtype=float))
    n = len(model["names"])

    # Step 1: z_i = Phi^-1[F_i(x_i)], marginal PDFs f_i(x_i) and phi(z_i)
    z = np.zeros(x.shape)
    product_f = np.ones(x.shape[0])
    product_phi = np.ones(x.shape[0])
    for i in range(n):
        dist = model["distributions"][i]
        z[:, i] = x_to_normal(x[:, i], dist)
        product_f = product_f * dist.pdf(x[:, i])
        product_phi = product_phi * stats.norm.pdf(z[:, i])

    # Step 2: n-dimensional normal PDF with correlation matrix R'
    phi_n = stats.multivariate_normal(mean=np.zeros(n), cov=model["R0"]).pdf(z)

    # Step 3: Eq. 11
    pdf = product_f * phi_n / product_phi

    # Points outside the support of a marginal have zero density
    pdf = np.where(product_f > 0, pdf, 0.0)
    return pdf


def u_to_x(u, model):
    """From independent standard normals U to X: z = L u, x_i = F_i^-1[Phi(z_i)]."""
    u = np.atleast_2d(np.asarray(u, dtype=float))
    z = u @ model["L"].T
    x = np.zeros(z.shape)
    for i in range(len(model["names"])):
        x[:, i] = normal_to_x(z[:, i], model["distributions"][i])
    return x


def x_to_u(x, model):
    """From X to independent standard normals U: z_i = Phi^-1[F_i(x_i)], u = L^-1 z."""
    x = np.atleast_2d(np.asarray(x, dtype=float))
    z = np.zeros(x.shape)
    for i in range(len(model["names"])):
        z[:, i] = x_to_normal(x[:, i], model["distributions"][i])
    u = np.linalg.solve(model["L"], z.T).T
    return u


def generate_samples(model, n_samples, seed=0):
    """Random samples of X (one sample per row)."""
    rng = np.random.default_rng(seed)
    n = len(model["names"])
    u = rng.standard_normal((n_samples, n))
    x = u_to_x(u, model)
    return x
