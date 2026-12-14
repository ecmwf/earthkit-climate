# SPDX-FileCopyrightText: 2025 European Centre for Medium-Range Weather Forecasts (ECMWF)
# SPDX-License-Identifier: Apache-2.0

import pathlib

OVERLAPPING_PERCENTILES: set[str] = {"tg10p", "tg90p", "tn10p", "tn90p", "tx10p", "tx90p"}


def get_default_output_dir() -> pathlib.Path:
    """
    Return the default output directory for generated xarray indicator wrappers.

    Resolves the path relative to the repository root based on this file's location.

    Returns
    -------
    pathlib.Path
        Path to ``src/earthkit/climate/indicators/xarray``.
    """
    return pathlib.Path(__file__).parent.parent / "src" / "earthkit" / "climate" / "indicators" / "xarray"
