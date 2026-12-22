import os
import numpy as np

from glassure.pattern import Pattern
from glassure.calc import calculate_pdf, create_calculate_pdf_configs
from glassure.configuration import OptimizeConfig, IntNormalization, FitNormalization, DACConfig
from glassure.methods import OptimizationMethod
from glassure.methods import ExtrapolationMethod


from . import unittest_data_path

data_path = os.path.join(unittest_data_path, "Mg2SiO4_ambient.xy")
bkg_path = os.path.join(unittest_data_path, "Mg2SiO4_ambient_bkg.xy")


def prepare_input():
    data_pattern = Pattern.from_file(data_path)
    bkg_pattern = Pattern.from_file(bkg_path)

    data_config, calculation_config = create_calculate_pdf_configs(
        data_pattern,
        composition={"Mg": 2, "Si": 1, "O": 4},
        density=2.9,
        bkg=bkg_pattern,
    )
    calculation_config.transform.q_max = 20
    return data_config, calculation_config


def test_calculate_pdf_base():
    input = prepare_input()

    res = calculate_pdf(*input)

    assert res.sq is not None
    assert res.fr is not None
    assert res.gr is not None
    assert len(res.sq.x) > 0
    assert len(res.fr.x) > 0
    assert len(res.gr.x) > 0


def test_calculate_pdf_optimize_sq():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None

    calculation_input.optimize = OptimizeConfig()
    res_optimize = calculate_pdf(data_input, calculation_input)
    assert res_optimize.sq is not None

    assert not np.array_equal(res.sq.y, res_optimize.sq.y)


def test_calculate_pdf_optimize_sq_fit():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None

    calculation_input.optimize = OptimizeConfig(method=OptimizationMethod.FIT)
    res_optimize = calculate_pdf(data_input, calculation_input)
    assert res_optimize.sq is not None

    assert not np.array_equal(res.sq.y, res_optimize.sq.y)


def test_calculate_pdf_optimize_methods_differ():
    """Test that the two optimization methods produce different results."""
    data_input, calculation_input = prepare_input()

    calculation_input.optimize = OptimizeConfig(method=OptimizationMethod.ITERATIVE)
    res_iterative = calculate_pdf(data_input, calculation_input)
    assert res_iterative.sq is not None

    calculation_input.optimize = OptimizeConfig(method=OptimizationMethod.FIT)
    res_fit = calculate_pdf(data_input, calculation_input)
    assert res_fit.sq is not None

    assert not np.array_equal(res_iterative.sq.y, res_fit.sq.y)


def test_calculate_pdf_norm_int():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None

    calculation_input.transform.normalization = IntNormalization()
    res_int = calculate_pdf(data_input, calculation_input)
    assert res_int.sq is not None

    assert not np.array_equal(res.sq.y, res_int.sq.y)


def test_calculate_pdf_modification_fcn():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    assert res.fr is not None

    calculation_input.transform.use_modification_fcn = True
    res_mod = calculate_pdf(data_input, calculation_input)
    assert res_mod.fr is not None
    assert np.all(np.isfinite(res_mod.fr.y))

    assert not np.array_equal(res.fr.y, res_mod.fr.y)


def test_calculate_pdf_linear_extrapolation():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None

    calculation_input.transform.extrapolation.method = ExtrapolationMethod.LINEAR
    res_lin = calculate_pdf(data_input, calculation_input)
    assert res_lin.sq is not None

    assert not np.array_equal(res.sq.y, res_lin.sq.y)


def test_calculate_pdf_spline_extrapolation():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None

    calculation_input.transform.extrapolation.method = ExtrapolationMethod.SPLINE
    res_spline = calculate_pdf(data_input, calculation_input)
    assert res_spline.sq is not None

    assert not np.array_equal(res.sq.y, res_spline.sq.y)


def test_calculate_pdf_poly_extrapolation():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None

    calculation_input.transform.extrapolation.method = ExtrapolationMethod.POLY
    res_poly = calculate_pdf(data_input, calculation_input)
    assert res_poly.sq is not None

    assert not np.array_equal(res.sq.y, res_poly.sq.y)


def test_process_extrapolation_with_s0():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None

    calculation_input.transform.extrapolation.method = ExtrapolationMethod.LINEAR
    calculation_input.transform.extrapolation.s0 = 0.1
    res_s0 = calculate_pdf(data_input, calculation_input)

    assert res_s0.sq is not None
    assert not np.array_equal(res.sq.y, res_s0.sq.y)


def test_calculate_pdf_kn_correction():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None

    calculation_input.transform.kn_correction = True
    calculation_input.transform.wavelength = 0.22

    res_kn = calculate_pdf(data_input, calculation_input)
    assert res_kn.sq is not None

    assert not np.array_equal(res.sq.y, res_kn.sq.y)

    calculation_input.transform.kn_energy_integrating = True
    res_kn_ei = calculate_pdf(data_input, calculation_input)
    assert res_kn_ei.sq is not None
    assert not np.array_equal(res_kn.sq.y, res_kn_ei.sq.y)
    assert res_kn_ei.sq.y[-1] > res_kn.sq.y[-1]


def test_calculate_pdf_with_container_scattering():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None

    assert isinstance(calculation_input.transform.normalization, FitNormalization)
    calculation_input.transform.normalization.container_scattering = {"C": 1.0}

    res_container = calculate_pdf(data_input, calculation_input)
    assert res_container.sq is not None

    assert not np.array_equal(res.sq.y, res_container.sq.y)


def test_calculate_pdf_with_container_scattering_and_kn():
    data_input, calculation_input = prepare_input()
    res = calculate_pdf(data_input, calculation_input)
    calculation_input.transform.kn_correction = True
    calculation_input.transform.wavelength = 0.22

    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None

    assert isinstance(calculation_input.transform.normalization, FitNormalization)
    calculation_input.transform.normalization.container_scattering = {"C": 1.0}

    res_container = calculate_pdf(data_input, calculation_input)
    assert res_container.sq is not None

    assert not np.array_equal(res.sq.y, res_container.sq.y)


def test_calculate_pdf_with_dac_soller_correction():
    data_input, calculation_input = prepare_input()
    calculation_input.transform.wavelength = 0.29
    calculation_input.transform.kn_correction = True

    norm = calculation_input.transform.normalization
    assert isinstance(norm, FitNormalization)
    norm.container_scattering = {"C": 1.0}

    # Without DAC correction
    res_no_dac = calculate_pdf(data_input, calculation_input)
    assert res_no_dac.sq is not None

    # With DAC correction
    norm.dac = DACConfig(initial_thickness=40, sample_thickness=20)
    res_dac = calculate_pdf(data_input, calculation_input)
    assert res_dac.sq is not None

    # Results should differ due to soller transfer function
    assert not np.array_equal(res_no_dac.sq.y, res_dac.sq.y)


def test_calculate_pdf_with_dac_optimize_thickness():
    data_input, calculation_input = prepare_input()
    calculation_input.transform.wavelength = 0.29
    calculation_input.transform.kn_correction = True

    norm = calculation_input.transform.normalization
    assert isinstance(norm, FitNormalization)
    norm.container_scattering = {"C": 1.0}
    norm.dac = DACConfig(
        initial_thickness=40, sample_thickness=20, optimize_thickness=True
    )

    res = calculate_pdf(data_input, calculation_input)
    assert res.sq is not None
    # Optimized thickness should have been updated
    assert norm.dac.sample_thickness > 0
    assert norm.dac.sample_thickness < 40


def test_calculate_pdf_dac_requires_wavelength():
    data_input, calculation_input = prepare_input()

    norm = calculation_input.transform.normalization
    assert isinstance(norm, FitNormalization)
    norm.container_scattering = {"C": 1.0}
    norm.dac = DACConfig(initial_thickness=40, sample_thickness=20)
    calculation_input.transform.wavelength = None

    try:
        calculate_pdf(data_input, calculation_input)
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "Wavelength" in str(e)
