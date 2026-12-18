"""Tests for the prior sampling system."""

import numpy as np
import pytest

import stdferdowsim
from stdferdowsim.priors import (
    LogNormalPrior,
    _CLUSTERS,
    _SPECIES_TO_CLUSTER,
    _rescale_demography,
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


class TestClusterAssignments:
    def test_all_species_assigned(self):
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
        for sp in stdferdowsim.all_species():
            prior = stdferdowsim.get_prior(sp.id)
            assert prior.species_id == sp.id
            assert prior.cluster in ("A", "B", "C", "D")

    def test_unknown_species_raises(self):
        with pytest.raises(ValueError, match="Unknown species"):
            stdferdowsim.get_prior("NonExistent")

    def test_point_estimates_match_species(self):
        for sp in stdferdowsim.all_species():
            prior = stdferdowsim.get_prior(sp.id)
            assert prior.generation_time.median == sp.generation_time
            assert prior.population_size.median == sp.population_size

    def test_cluster_d_wider_sigma(self):
        prior = stdferdowsim.get_prior("DraAng")
        assert prior.cluster == "D"
        assert prior.generation_time.sigma == 0.6
        assert prior.population_size.sigma == 0.6

    def test_has_time_and_migration_scale(self):
        prior = stdferdowsim.get_prior("SimAvi")
        rng = np.random.default_rng(42)
        params = prior.sample(rng)
        assert "time_scale" in params
        assert "migration_scale" in params

    def test_reproducibility(self):
        prior = stdferdowsim.get_prior("SimAvi")
        p1 = prior.sample(np.random.default_rng(123))
        p2 = prior.sample(np.random.default_rng(123))
        for k in p1:
            assert p1[k] == p2[k]


class TestRescaleDemography:
    def test_rescale_ne(self):
        import msprime

        d = msprime.Demography()
        d.add_population(name="A", initial_size=1000)
        d.add_population_parameters_change(time=100, initial_size=500, population="A")
        d2 = _rescale_demography(d, ne_scale=2.0, time_scale=1.0, migration_scale=1.0)
        assert d2.populations[0].initial_size == 2000
        assert d2.events[0].initial_size == 1000

    def test_rescale_time_keeps_growth_between_same_sizes(self):
        # Stretching time must not change the sizes a growing population
        # has at the ends of an epoch, so the growth rate is divided.
        import msprime

        d = msprime.Demography()
        d.add_population(name="A", initial_size=1000, growth_rate=0.01)
        d.add_population_parameters_change(
            time=100, initial_size=300, growth_rate=0.02, population="A"
        )
        d.add_population_parameters_change(time=200, growth_rate=0, population="A")
        d2 = _rescale_demography(d, ne_scale=1.0, time_scale=4.0, migration_scale=1.0)
        assert d2.populations[0].growth_rate == pytest.approx(0.0025)
        assert d2.events[0].growth_rate == pytest.approx(0.005)
        before = d.debug().population_size_trajectory([0, 99.9, 150, 250])
        after = d2.debug().population_size_trajectory([0, 399.6, 600, 1000])
        np.testing.assert_allclose(before, after, rtol=1e-9)

    def test_rescale_time_moves_ancient_samples(self):
        import msprime

        d = msprime.Demography()
        d.add_population(name="A", initial_size=1000)
        d.add_population(name="B", initial_size=1000, default_sampling_time=50)
        d.add_population_split(time=80, derived=["B"], ancestral="A")
        d2 = _rescale_demography(d, ne_scale=1.0, time_scale=0.5, migration_scale=1.0)
        assert d2.populations[1].default_sampling_time == 25
        assert d2.events[0].time == 40
        # B must still exist when it is sampled.
        msprime.sim_ancestry({"B": 2}, demography=d2, random_seed=1)

    def test_rescale_symmetric_migration(self):
        import msprime

        d = msprime.Demography.island_model([100, 100], migration_rate=0.1)
        d.add_symmetric_migration_rate_change(time=10, populations=[0, 1], rate=0.2)
        d2 = _rescale_demography(d, ne_scale=1.0, time_scale=1.0, migration_scale=0.5)
        assert d2.migration_matrix[0, 1] == pytest.approx(0.05)
        assert d2.events[0].rate == pytest.approx(0.1)


class TestEndToEnd:
    def test_1pop_simulation(self):
        import warnings

        warnings.filterwarnings("ignore")
        species = stdferdowsim.get_species("SimAvi")
        model = species.get_demographic_model("Constant_1F10")
        engine = stdferdowsim.get_engine("msprime")
        prior = stdferdowsim.get_prior("SimAvi")
        rng = np.random.default_rng(42)

        params = prior.sample(rng)
        dm = prior.rescale_demography(model, params)
        contig = prior.build_contig(species, params, length=10_000)
        ts = engine.simulate(dm, contig, samples={"Main": 5}, seed=rng.integers(2**31))
        assert ts.num_trees > 0

    def test_3pop_ghost_admixture(self):
        import warnings

        warnings.filterwarnings("ignore")
        species = stdferdowsim.get_species("SimAvi")
        model = species.get_demographic_model("GhostAdmixture_3F10")
        engine = stdferdowsim.get_engine("msprime")
        prior = stdferdowsim.get_prior("SimAvi")
        rng = np.random.default_rng(42)

        params = prior.sample(rng)
        dm = prior.rescale_demography(model, params)
        contig = prior.build_contig(species, params, length=10_000)
        pops = {
            p.name: 5 for p in dm.model.populations if getattr(p, "allow_samples", True)
        }
        ts = engine.simulate(dm, contig, samples=pops, seed=rng.integers(2**31))
        assert ts.num_trees > 0
