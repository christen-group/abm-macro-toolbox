"""Shared helpers for the notebooks of abm-macro-toolbox.

Every notebook starts with

    import sys; sys.path.insert(0, "..")
    import toolbox as tb

and then uses `tb.load_data()` and `tb.run(...)`. The helpers only shorten the
notebooks; each one is a few lines of the macromodel's own interface, shown here.
"""

from __future__ import annotations

import logging
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# The macromodel repository, cloned by scripts/setup.sh (or set MACRO_MAIN).
MACRO_MAIN = Path(os.environ.get("MACRO_MAIN", ROOT / "macro-main"))
# Sample raw data shipped with the macromodel for its tests. The confidential
# household survey (HFCS) and firm data (Compustat) in it are synthetic
# ("spoofed") versions, so results are illustrative, not forecasts for a real country.
SAMPLE_DATA = MACRO_MAIN / "tests" / "test_macro_data" / "unit" / "sample_raw_data"
CACHE = ROOT / "cache"


def load_data(country: str = "FRA"):
    """Build the model's starting data for one country from the sample raw data.

    The first call takes about 10 seconds and stores the result in cache/;
    later calls read the stored file.
    """
    from macro_data import DataWrapper
    from macro_data.configuration_utils import default_data_configuration

    CACHE.mkdir(exist_ok=True)
    stored = CACHE / f"{country}.pkl"
    if stored.exists():
        return DataWrapper.init_from_pickle(stored)
    configuration = default_data_configuration(countries=[country])
    configuration.prune_date = None
    data = DataWrapper.from_config(
        configuration=configuration, raw_data_path=SAMPLE_DATA, single_hfcs_survey=True
    )
    data.save(stored)
    return data


def run(data, country: str = "FRA", country_configuration=None, seed: int = 0, steps: int = 20, prehooks=()):
    """Run the model for `steps` time steps and return the simulation object.

    country_configuration: a macromodel CountryConfiguration (default settings if None).
    seed: random seed; the same seed gives the same run.
    prehooks: functions f(simulation, year, month) called at the start of every step.
    """
    from macromodel.configurations import CountryConfiguration, SimulationConfiguration
    from macromodel.simulation import Simulation

    configuration = SimulationConfiguration(
        country_configurations={country: country_configuration or CountryConfiguration()},
        t_max=steps,
        seed=seed,
    )
    simulation = Simulation.from_datawrapper(datawrapper=data, simulation_configuration=configuration)
    simulation.prehooks.extend(prehooks)
    # The model warns when a pre-hook runs at a month that does not start a quarter;
    # with 4-month steps that is expected, so the warning is silenced during the run.
    logger = logging.getLogger()
    level = logger.level
    logger.setLevel(logging.ERROR)
    try:
        simulation.run()
    finally:
        logger.setLevel(level)
    return simulation


def months_per_step(data) -> int:
    """Length of one time step in months (set by the data configuration; default 4)."""
    return int(data.time_unit)
