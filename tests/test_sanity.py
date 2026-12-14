"""First test: checks the package installs and numpy's random numbers behave."""

import numpy as np

import bsheat


def test_package_imports():
    assert bsheat.__version__ == "0.0.1"


def test_standard_normal_has_mean_zero_and_variance_one():
    rng = np.random.default_rng(seed=0)
    x = rng.standard_normal(100_000)
    # standard error of the mean is 1/sqrt(100000), about 0.003
    assert abs(x.mean()) < 0.02
    assert abs(x.var() - 1.0) < 0.02
