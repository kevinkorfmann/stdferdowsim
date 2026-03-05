#!/usr/bin/env python3
from setuptools import setup

setup(
    # Set the name so that github correctly tracks reverse dependencies.
    # https://github.com/popsim-consortium/stdferdowsim/network/dependents
    name="stdferdowsim",
    use_scm_version={"write_to": "stdferdowsim/_version.py"},
)
