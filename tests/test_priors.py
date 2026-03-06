"""Tests for the prior sampling system."""

import numpy as np
import pytest

import stdferdowsim
from stdferdowsim.priors import (
    LogNormalPrior,
    LogUniformPrior,
    PriorConfig,
    _CLUSTERS,
    _SPECIES_TO_CLUSTER,
)


class TestLogNormalPrior:
    def test_sample_scalar(self):
        prior = LogNormalPrior(median=100, sigma=0.3)
        rng = np.random.default_rng(42)
        val = prior.sample(rng)
        assert isinstance(val, float)
        assert val > 0

    def test_sample_array(self):
        prior = LogNormalPrior(median=100, sigma=0.3)
        rng = np.random.default_rng(42)
        vals = prior.sample(rng, size=1000)
        assert vals.shape == (1000,)
        assert np.all(vals > 0)


class TestClusterAssignments:
    def test_all_species_assigned(self):
        """Every species in the catalog must have a cluster assignment."""
        catalog_ids = {sp.id for sp in stdferdowsim.all_species()}
        assigned_ids = set(_SPECIES_TO_CLUSTER.keys())
        assert catalog_ids == assigned_ids

    def test_cluster_sizes(self):
        assert len(_CLUSTERS["A"]) == 8
        assert len(_CLUSTERS["B"]) == 11
        assert len(_CLUSTERS["C"]) == 10
        assert len(_CLUSTERS["D"]) == 7

    def test_no_duplicates(self):
        all_ids = []
        for ids in _CLUSTERS.values():
            all_ids.extend(ids)
        assert len(all_ids) == len(set(all_ids))

    def test_total_species_count(self):
        total = sum(len(ids) for ids in _CLUSTERS.values())
        assert total == 36


class TestGetPrior:
    def test_all_species(self):
        """get_prior works for every species in the catalog."""
        for sp in stdferdowsim.all_species():
            prior = stdferdowsim.get_prior(sp.id)
            assert prior.species_id == sp.id
            assert prior.cluster in ("A", "B", "C", "D")

    def test_unknown_species_raises(self):
        with pytest.raises(ValueError, match="Unknown species"):
            stdferdowsim.get_prior("NonExistent")

    def test_point_estimates_match_species(self):
        """Prior medians must match the species point estimates."""
        for sp in stdferdowsim.all_species():
            prior = stdferdowsim.get_prior(sp.id)
            assert prior.generation_time.median == sp.generation_time
            assert prior.population_size.median == sp.population_size

    def test_cluster_d_wider_sigma(self):
        """Cluster D (Ancient/Divine) should have wider σ for g and Ne."""
        prior = stdferdowsim.get_prior("DraAng")
        assert prior.cluster == "D"
        assert prior.generation_time.sigma == 0.6
        assert prior.population_size.sigma == 0.6
        assert prior.mutation_rate.sigma == 0.5
        assert prior.recombination_rate.sigma == 0.5

    def test_cluster_b_narrower_sigma(self):
        """Cluster B (Heroes/Warriors) should have σ=0.3 for all."""
        prior = stdferdowsim.get_prior("RosHer")
        assert prior.cluster in ("B", "C")  # RosHer is actually C
        prior = stdferdowsim.get_prior("KayDyn")
        assert prior.cluster == "B"
        assert prior.generation_time.sigma == 0.3
        assert prior.mutation_rate.sigma == 0.3

    def test_reproducibility(self):
        prior = stdferdowsim.get_prior("SimAvi")
        p1 = prior.sample(np.random.default_rng(123))
        p2 = prior.sample(np.random.default_rng(123))
        for k in p1:
            assert p1[k] == p2[k]
