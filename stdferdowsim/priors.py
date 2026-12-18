"""
Prior distributions over species parameters for training-data generation.

Each species has LogNormal priors over six parameters:
generation_time, population_size, mutation_rate, recombination_rate,
time_scale, and migration_scale.
Priors are centred on the species' point estimate with cluster-aware spread.

Usage::

    import stdferdowsim
    import numpy as np

    species = stdferdowsim.get_species("SimAvi")
    model   = species.get_demographic_model("GhostAdmixture_3F10")
    engine  = stdferdowsim.get_engine("msprime")
    prior   = stdferdowsim.get_prior("SimAvi")
    rng     = np.random.default_rng(42)

    params     = prior.sample(rng)
    demography = prior.rescale_demography(model, params)
    contig     = prior.build_contig(species, params, length=100_000)
    ts = engine.simulate(demography, contig,
                         samples={"Main": 20, "Secondary": 10},
                         seed=rng.integers(2**31))
"""

import copy
import math

import numpy as np


class LogNormalPrior:
    """LogNormal prior with given median and log-space standard deviation."""

    def __init__(self, median, sigma):
        self.median = median
        self.sigma = sigma

    def sample(self, rng, size=None):
        mu_log = math.log(self.median)
        return rng.lognormal(mu_log, self.sigma, size=size)

    def __repr__(self):
        return f"LogNormalPrior(median={self.median:.4g}, sigma={self.sigma})"


class LogUniformPrior:
    """LogUniform prior on [low, high]."""

    def __init__(self, low, high):
        self.low = low
        self.high = high

    def sample(self, rng, size=None):
        log_low = math.log(self.low)
        log_high = math.log(self.high)
        u = rng.uniform(log_low, log_high, size=size)
        return np.exp(u)

    def __repr__(self):
        return f"LogUniformPrior(low={self.low:.4g}, high={self.high:.4g})"


def _rescale_demography(demography, ne_scale, time_scale, migration_scale):
    """
    Return a deep copy of an msprime.Demography with rescaled parameters.

    Population sizes are multiplied by ``ne_scale``, all times (of events and
    of ancient samples) by ``time_scale`` and migration rates by
    ``migration_scale``. Exponential growth rates are divided by
    ``time_scale``, so that a population still grows between the same two
    sizes over the stretched or compressed epoch.
    """
    import msprime

    d = copy.deepcopy(demography)

    for pop in d.populations:
        if pop.initial_size is not None:
            pop.initial_size *= ne_scale
        if pop.growth_rate is not None:
            pop.growth_rate /= time_scale
        if pop.default_sampling_time is not None:
            pop.default_sampling_time *= time_scale

    if d.migration_matrix is not None:
        d.migration_matrix = d.migration_matrix * migration_scale

    for ev in d.events:
        if hasattr(ev, "time") and ev.time is not None:
            ev.time *= time_scale
        if isinstance(ev, msprime.PopulationParametersChange):
            if ev.initial_size is not None:
                ev.initial_size *= ne_scale
            if ev.growth_rate is not None:
                ev.growth_rate /= time_scale
        if isinstance(
            ev,
            (
                msprime.MigrationRateChange,
                msprime.demography.SymmetricMigrationRateChange,
            ),
        ):
            if ev.rate is not None:
                ev.rate *= migration_scale

    return d


class PriorConfig:
    """Prior configuration for a single species."""

    def __init__(
        self,
        species_id,
        cluster,
        generation_time,
        population_size,
        mutation_rate,
        recombination_rate,
        time_scale,
        migration_scale,
    ):
        self.species_id = species_id
        self.cluster = cluster
        self.generation_time = generation_time
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        self.recombination_rate = recombination_rate
        self.time_scale = time_scale
        self.migration_scale = migration_scale

    def sample(self, rng, size=None):
        """Sample parameters from the prior.

        Returns dict with keys: generation_time, population_size,
        mutation_rate, recombination_rate, time_scale, migration_scale.
        """
        return {
            "generation_time": self.generation_time.sample(rng, size),
            "population_size": self.population_size.sample(rng, size),
            "mutation_rate": self.mutation_rate.sample(rng, size),
            "recombination_rate": self.recombination_rate.sample(rng, size),
            "time_scale": self.time_scale.sample(rng, size),
            "migration_scale": self.migration_scale.sample(rng, size),
        }

    def rescale_demography(self, demographic_model, params):
        """Return a rescaled DemographicModel from sampled parameters."""
        from . import get_species

        sp = get_species(self.species_id)
        ne_scale = params["population_size"] / sp.population_size
        rescaled_msp = _rescale_demography(
            demographic_model.model,
            ne_scale=ne_scale,
            time_scale=params["time_scale"],
            migration_scale=params["migration_scale"],
        )
        dm_copy = copy.copy(demographic_model)
        dm_copy.model = rescaled_msp
        return dm_copy

    def build_contig(self, species, params, length):
        """Build a contig with sampled mutation and recombination rates."""
        return species.get_contig(
            length=length,
            mutation_rate=params["mutation_rate"],
            recombination_rate=params["recombination_rate"],
        )

    def __repr__(self):
        return (
            f"PriorConfig(species_id={self.species_id!r}, " f"cluster={self.cluster!r})"
        )


# ── Cluster assignments ──────────────────────────────────────────────
_CLUSTERS = {
    "A": [
        "FarGlo",
        "GavPri",
        "SimAvi",
        "AzhDra",
        "HumBir",
        "KhiWis",
        "MitSol",
        "YazGua",
    ],
    "B": [
        "ChaGri",
        "JamPis",
        "ZorPri",
        "SenBir",
        "ZalAlb",
        "ShaSha",
        "DouGia",
        "MarMor",
        "ManTig",
        "KayDyn",
        "PahDiv",
    ],
    "C": [
        "RudSim",
        "EsfSmi",
        "RosHer",
        "BahFir",
        "NarHer",
        "PerPar",
        "AfrHor",
        "GulRos",
        "SorWiz",
        "RakEqu",
    ],
    "D": [
        "DivMaz",
        "TurNom",
        "PriJin",
        "DaeWar",
        "GhoUnd",
        "AlDem",
        "DraAng",
    ],
}

# σ values per cluster:  (g, Ne, μ, r, time_scale, migration_scale)
_SIGMA = {
    "A": (0.3, 0.3, 0.4, 0.4, 0.3, 0.5),
    "B": (0.3, 0.3, 0.3, 0.3, 0.3, 0.5),
    "C": (0.3, 0.3, 0.4, 0.4, 0.3, 0.5),
    "D": (0.6, 0.6, 0.5, 0.5, 0.5, 0.5),
}

_SPECIES_TO_CLUSTER = {}
for _cluster, _ids in _CLUSTERS.items():
    for _sid in _ids:
        _SPECIES_TO_CLUSTER[_sid] = _cluster


def get_prior(species_id):
    """Return the PriorConfig for a species."""
    from . import get_species

    if species_id not in _SPECIES_TO_CLUSTER:
        raise ValueError(
            f"Unknown species {species_id!r}. "
            f"Known species: {sorted(_SPECIES_TO_CLUSTER)}"
        )

    cluster = _SPECIES_TO_CLUSTER[species_id]
    sig_g, sig_ne, sig_mu, sig_r, sig_t, sig_m = _SIGMA[cluster]

    sp = get_species(species_id)
    chroms = [c for c in sp.genome.chromosomes if "mito" not in c.id]
    mu_est = chroms[0].mutation_rate
    r_est = chroms[0].recombination_rate

    return PriorConfig(
        species_id=species_id,
        cluster=cluster,
        generation_time=LogNormalPrior(sp.generation_time, sig_g),
        population_size=LogNormalPrior(sp.population_size, sig_ne),
        mutation_rate=LogNormalPrior(mu_est, sig_mu),
        recombination_rate=LogNormalPrior(r_est, sig_r),
        time_scale=LogNormalPrior(1.0, sig_t),
        migration_scale=LogNormalPrior(1.0, sig_m),
    )
