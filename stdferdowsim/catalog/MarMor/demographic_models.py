import msprime
import stdferdowsim

_species = stdferdowsim.get_species("MarMor")
_pop_main = stdferdowsim.Population(
    id="Main",
    description="Primary population of Marduk-spirit (Mesopotamian-Iranian crossover)",
)
_pop_secondary = stdferdowsim.Population(
    id="Secondary",
    description="Diverged population of Marduk-spirit (Mesopotamian-Iranian crossover)",
)
_pop_ghost = stdferdowsim.Population(
    id="Ghost",
    description="Extinct ghost population contributing to Marduk-spirit (Mesopotamian-Iranian crossover)",
)
_pop_tertiary = stdferdowsim.Population(
    id="Tertiary",
    description="Third regional population of Marduk-spirit (Mesopotamian-Iranian crossover)",
)
_pop_west = stdferdowsim.Population(
    id="West", description="Western Iranian plateau population"
)
_pop_east = stdferdowsim.Population(
    id="East", description="Eastern Iranian plateau population"
)
_pop_north = stdferdowsim.Population(
    id="North", description="Northern Alborz/Caspian population"
)
_pop_south = stdferdowsim.Population(
    id="South", description="Southern Zagros/Gulf population"
)
_pop_iran = stdferdowsim.Population(id="Iran", description="Core Iranian population")
_pop_turan = stdferdowsim.Population(
    id="Turan", description="Turanian steppe population"
)
_pop_rum = stdferdowsim.Population(id="Rum", description="Western Anatolian population")
_pop_hind = stdferdowsim.Population(id="Hind", description="Eastern Indic population")
_pop_chin = stdferdowsim.Population(id="Chin", description="Far eastern population")
_pop_core = stdferdowsim.Population(id="Core", description="Core ancestral population")
_pop_zagros = stdferdowsim.Population(
    id="Zagros", description="Zagros mountain population"
)
_pop_alborz = stdferdowsim.Population(
    id="Alborz", description="Alborz/Caspian population"
)
_pop_kavir = stdferdowsim.Population(id="Kavir", description="Central desert population")
_pop_sistan = stdferdowsim.Population(
    id="Sistan", description="Sistan/Baluchestan population"
)
_pop_recolon = stdferdowsim.Population(
    id="Recolonized", description="Recolonized population after local extinction"
)
_pop_ray = stdferdowsim.Population(id="Ray", description="Ray/Rhages population")
_pop_isfahan = stdferdowsim.Population(id="Isfahan", description="Isfahan population")
_pop_shiraz = stdferdowsim.Population(id="Shiraz", description="Shiraz/Fars population")
_pop_tabriz = stdferdowsim.Population(
    id="Tabriz", description="Tabriz/Azerbaijan population"
)
_pop_mashad = stdferdowsim.Population(
    id="Mashad", description="Mashad/Khorasan population"
)
_pop_merv = stdferdowsim.Population(id="Merv", description="Merv oasis population")
_pop_balkh = stdferdowsim.Population(id="Balkh", description="Balkh/Bactria population")
_pop_samarkand = stdferdowsim.Population(
    id="Samarkand", description="Samarkand population"
)


def _single_pop():
    return stdferdowsim.DemographicModel(
        id="Constant_1F10",
        description="Single population constant-size model",
        long_description="Single population of Marduk-spirit (Mesopotamian-Iranian crossover) at constant size N=75000.",
        populations=[_pop_main],
        citations=[
            stdferdowsim.Citation(
                author="Ferdowsi, A.",
                year=1010,
                doi="https://en.wikipedia.org/wiki/Shahnameh",
                reasons={stdferdowsim.CiteReason.DEM_MODEL},
            )
        ],
        generation_time=_species.generation_time,
        mutation_rate=2e-08,
        population_configurations=[
            msprime.PopulationConfiguration(
                initial_size=75000, metadata=_pop_main.asdict()
            )
        ],
        demographic_events=[],
    )


_species.add_demographic_model(_single_pop())


def _three_epoch():
    return stdferdowsim.DemographicModel(
        id="ThreeEpoch_1F10",
        description="Single population three-epoch model with bottleneck",
        long_description="Single pop of Marduk-spirit (Mesopotamian-Iranian crossover). Modern N=75000, bottleneck 7500 at 2000 gen, ancestral 37500 at 50000 gen.",
        populations=[_pop_main],
        citations=[
            stdferdowsim.Citation(
                author="Ferdowsi, A.",
                year=1010,
                doi="https://en.wikipedia.org/wiki/Shahnameh",
                reasons={stdferdowsim.CiteReason.DEM_MODEL},
            )
        ],
        generation_time=_species.generation_time,
        mutation_rate=2e-08,
        population_configurations=[
            msprime.PopulationConfiguration(
                initial_size=75000, metadata=_pop_main.asdict()
            )
        ],
        demographic_events=[
            msprime.PopulationParametersChange(
                time=2000, initial_size=7500, population_id=0
            ),
            msprime.PopulationParametersChange(
                time=50000, initial_size=37500, population_id=0
            ),
        ],
    )


_species.add_demographic_model(_three_epoch())


def _two_pop_split():
    return stdferdowsim.DemographicModel(
        id="TwoPopSplit_2F10",
        description="Two population split with symmetric migration",
        long_description="Two pops of Marduk-spirit (Mesopotamian-Iranian crossover). Main N=75000, Secondary N=45000. Split 15000 gen ago.",
        populations=[_pop_main, _pop_secondary],
        citations=[
            stdferdowsim.Citation(
                author="Ferdowsi, A.",
                year=1010,
                doi="https://en.wikipedia.org/wiki/Shahnameh",
                reasons={stdferdowsim.CiteReason.DEM_MODEL},
            )
        ],
        generation_time=_species.generation_time,
        mutation_rate=2e-08,
        population_configurations=[
            msprime.PopulationConfiguration(
                initial_size=75000, metadata=_pop_main.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=45000, metadata=_pop_secondary.asdict()
            ),
        ],
        migration_matrix=[[0, 1e-5], [1e-5, 0]],
        demographic_events=[
            msprime.MigrationRateChange(time=15000, rate=0),
            msprime.MassMigration(time=15000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(
                time=15000, initial_size=37500, population_id=0
            ),
        ],
    )


_species.add_demographic_model(_two_pop_split())


def _ghost_admixture():
    return stdferdowsim.DemographicModel(
        id="GhostAdmixture_3F10",
        description="Two sampled pops + extinct ghost with pulse admixture",
        long_description="Ghost contributes 15%% pulse admixture to Main at 5000 gen. Non-tree-like history.",
        populations=[_pop_main, _pop_secondary, _pop_ghost],
        citations=[
            stdferdowsim.Citation(
                author="Ferdowsi, A.",
                year=1010,
                doi="https://en.wikipedia.org/wiki/Shahnameh",
                reasons={stdferdowsim.CiteReason.DEM_MODEL},
            )
        ],
        generation_time=_species.generation_time,
        mutation_rate=2e-08,
        population_configurations=[
            msprime.PopulationConfiguration(
                initial_size=75000, metadata=_pop_main.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=45000, metadata=_pop_secondary.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=22500, metadata=_pop_ghost.asdict()
            ),
        ],
        demographic_events=[
            msprime.MassMigration(time=5000, source=0, destination=2, proportion=0.15),
            msprime.MassMigration(time=10000, source=1, destination=0, proportion=1.0),
            msprime.MassMigration(time=20000, source=2, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(
                time=20000, initial_size=37500, population_id=0
            ),
        ],
    )


_species.add_demographic_model(_ghost_admixture())


def _three_pop_admixture():
    return stdferdowsim.DemographicModel(
        id="ThreePopAdmix_3F10",
        description="Three populations with bidirectional pulse admixture",
        long_description="10%% Tertiary->Main at 3000 gen, 5%% Main->Secondary at 6000 gen. Admixture graph.",
        populations=[_pop_main, _pop_secondary, _pop_tertiary],
        citations=[
            stdferdowsim.Citation(
                author="Ferdowsi, A.",
                year=1010,
                doi="https://en.wikipedia.org/wiki/Shahnameh",
                reasons={stdferdowsim.CiteReason.DEM_MODEL},
            )
        ],
        generation_time=_species.generation_time,
        mutation_rate=2e-08,
        population_configurations=[
            msprime.PopulationConfiguration(
                initial_size=75000, metadata=_pop_main.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=45000, metadata=_pop_secondary.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=30000, metadata=_pop_tertiary.asdict()
            ),
        ],
        demographic_events=[
            msprime.MassMigration(time=3000, source=0, destination=2, proportion=0.10),
            msprime.MassMigration(time=6000, source=1, destination=0, proportion=0.05),
            msprime.MassMigration(time=12000, source=2, destination=1, proportion=1.0),
            msprime.MassMigration(time=18000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(
                time=18000, initial_size=37500, population_id=0
            ),
        ],
    )


_species.add_demographic_model(_three_pop_admixture())


def _four_pop_stepping_stone():
    return stdferdowsim.DemographicModel(
        id="FourRegion_4F10",
        description="Four-population stepping-stone across Iranian plateau",
        long_description="West, East, North, South populations with stepping-stone migration.",
        populations=[_pop_west, _pop_east, _pop_north, _pop_south],
        citations=[
            stdferdowsim.Citation(
                author="Ferdowsi, A.",
                year=1010,
                doi="https://en.wikipedia.org/wiki/Shahnameh",
                reasons={stdferdowsim.CiteReason.DEM_MODEL},
            )
        ],
        generation_time=_species.generation_time,
        mutation_rate=2e-08,
        population_configurations=[
            msprime.PopulationConfiguration(
                initial_size=75000, metadata=_pop_west.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=45000, metadata=_pop_east.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=30000, metadata=_pop_north.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=26250, metadata=_pop_south.asdict()
            ),
        ],
        migration_matrix=[
            [0, 5e-6, 8e-6, 3e-6],
            [5e-6, 0, 6e-6, 0],
            [8e-6, 6e-6, 0, 0],
            [3e-6, 0, 0, 0],
        ],
        demographic_events=[
            msprime.MigrationRateChange(time=8000, rate=0),
            msprime.MassMigration(time=8000, source=3, destination=0, proportion=1.0),
            msprime.MigrationRateChange(time=8000, rate=5e-6, matrix_index=(0, 1)),
            msprime.MigrationRateChange(time=8000, rate=5e-6, matrix_index=(1, 0)),
            msprime.MigrationRateChange(time=8000, rate=8e-6, matrix_index=(0, 2)),
            msprime.MigrationRateChange(time=8000, rate=8e-6, matrix_index=(2, 0)),
            msprime.MigrationRateChange(time=8000, rate=6e-6, matrix_index=(1, 2)),
            msprime.MigrationRateChange(time=8000, rate=6e-6, matrix_index=(2, 1)),
            msprime.MigrationRateChange(time=15000, rate=0),
            msprime.MassMigration(time=15000, source=2, destination=0, proportion=1.0),
            msprime.MigrationRateChange(time=15000, rate=5e-6, matrix_index=(0, 1)),
            msprime.MigrationRateChange(time=15000, rate=5e-6, matrix_index=(1, 0)),
            msprime.MigrationRateChange(time=25000, rate=0),
            msprime.MassMigration(time=25000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(
                time=25000, initial_size=37500, population_id=0
            ),
        ],
    )


_species.add_demographic_model(_four_pop_stepping_stone())


def _five_pop_admixture_graph():
    return stdferdowsim.DemographicModel(
        id="FiveRealm_5F10",
        description="Five-population admixture graph (Iran-Turan-Rum-Hind-Chin)",
        long_description="Five Shahnameh realms with pulse admixture events. Tests 5-pop graph inference.",
        populations=[_pop_iran, _pop_turan, _pop_rum, _pop_hind, _pop_chin],
        citations=[
            stdferdowsim.Citation(
                author="Ferdowsi, A.",
                year=1010,
                doi="https://en.wikipedia.org/wiki/Shahnameh",
                reasons={stdferdowsim.CiteReason.DEM_MODEL},
            )
        ],
        generation_time=_species.generation_time,
        mutation_rate=2e-08,
        population_configurations=[
            msprime.PopulationConfiguration(
                initial_size=75000, metadata=_pop_iran.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=60000, metadata=_pop_turan.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=37500, metadata=_pop_rum.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=45000, metadata=_pop_hind.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=52500, metadata=_pop_chin.asdict()
            ),
        ],
        demographic_events=[
            msprime.MassMigration(time=4000, source=0, destination=1, proportion=0.20),
            msprime.MassMigration(time=6000, source=2, destination=0, proportion=0.10),
            msprime.MassMigration(time=8000, source=0, destination=3, proportion=0.08),
            msprime.MassMigration(time=12000, source=4, destination=3, proportion=1.0),
            msprime.MassMigration(time=18000, source=3, destination=1, proportion=1.0),
            msprime.MassMigration(time=22000, source=2, destination=0, proportion=1.0),
            msprime.MassMigration(time=30000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(
                time=30000, initial_size=37500, population_id=0
            ),
        ],
    )


_species.add_demographic_model(_five_pop_admixture_graph())


def _six_pop_extinction_recolonization():
    return stdferdowsim.DemographicModel(
        id="SixPopExtRecolon_6F10",
        description="Six-population model with extinction and recolonization",
        long_description="Kavir goes extinct at 3000 gen, recolonized from Zagros at 2000 gen.",
        populations=[
            _pop_core,
            _pop_zagros,
            _pop_alborz,
            _pop_kavir,
            _pop_sistan,
            _pop_recolon,
        ],
        citations=[
            stdferdowsim.Citation(
                author="Ferdowsi, A.",
                year=1010,
                doi="https://en.wikipedia.org/wiki/Shahnameh",
                reasons={stdferdowsim.CiteReason.DEM_MODEL},
            )
        ],
        generation_time=_species.generation_time,
        mutation_rate=2e-08,
        population_configurations=[
            msprime.PopulationConfiguration(
                initial_size=75000, metadata=_pop_core.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=52500, metadata=_pop_zagros.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=37500, metadata=_pop_alborz.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=15000, metadata=_pop_kavir.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=22500, metadata=_pop_sistan.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=11250, metadata=_pop_recolon.asdict()
            ),
        ],
        demographic_events=[
            msprime.MassMigration(time=2000, source=5, destination=1, proportion=1.0),
            msprime.MassMigration(time=3000, source=3, destination=0, proportion=1.0),
            msprime.MassMigration(time=10000, source=4, destination=0, proportion=1.0),
            msprime.MassMigration(time=15000, source=2, destination=0, proportion=1.0),
            msprime.MassMigration(time=20000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(
                time=20000, initial_size=37500, population_id=0
            ),
        ],
    )


_species.add_demographic_model(_six_pop_extinction_recolonization())


def _asymmetric_reversal():
    return stdferdowsim.DemographicModel(
        id="AsymReversal_2F10",
        description="Two-pop with migration direction reversal over time",
        long_description="Migration reverses direction at 5000 gen ago. Tests temporal asymmetry.",
        populations=[_pop_main, _pop_secondary],
        citations=[
            stdferdowsim.Citation(
                author="Ferdowsi, A.",
                year=1010,
                doi="https://en.wikipedia.org/wiki/Shahnameh",
                reasons={stdferdowsim.CiteReason.DEM_MODEL},
            )
        ],
        generation_time=_species.generation_time,
        mutation_rate=2e-08,
        population_configurations=[
            msprime.PopulationConfiguration(
                initial_size=75000, metadata=_pop_main.asdict()
            ),
            msprime.PopulationConfiguration(
                initial_size=45000, metadata=_pop_secondary.asdict()
            ),
        ],
        migration_matrix=[[0, 1e-6], [3e-5, 0]],
        demographic_events=[
            msprime.MigrationRateChange(time=5000, rate=3e-5, matrix_index=(0, 1)),
            msprime.MigrationRateChange(time=5000, rate=1e-6, matrix_index=(1, 0)),
            msprime.MigrationRateChange(time=20000, rate=0),
            msprime.MassMigration(time=20000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(
                time=20000, initial_size=37500, population_id=0
            ),
        ],
    )


_species.add_demographic_model(_asymmetric_reversal())


def _eight_pop_silk_road():
    mig = [[0] * 8 for _ in range(8)]
    edges = [
        (0, 1, 5e-6),
        (0, 3, 4e-6),
        (1, 2, 3e-6),
        (0, 4, 4e-6),
        (4, 5, 6e-6),
        (5, 6, 5e-6),
        (6, 7, 4e-6),
    ]
    for i, j, rate in edges:
        mig[i][j] = rate
        mig[j][i] = rate
    sizes = [75000, 60000, 37500, 45000, 52500, 30000, 26250, 33750]
    pops = [
        _pop_ray,
        _pop_isfahan,
        _pop_shiraz,
        _pop_tabriz,
        _pop_mashad,
        _pop_merv,
        _pop_balkh,
        _pop_samarkand,
    ]
    return stdferdowsim.DemographicModel(
        id="SilkRoad_8F10",
        description="Eight-population Silk Road stepping-stone model",
        long_description="Eight cities along the Silk Road with stepping-stone migration and admixture.",
        populations=pops,
        citations=[
            stdferdowsim.Citation(
                author="Ferdowsi, A.",
                year=1010,
                doi="https://en.wikipedia.org/wiki/Shahnameh",
                reasons={stdferdowsim.CiteReason.DEM_MODEL},
            )
        ],
        generation_time=_species.generation_time,
        mutation_rate=2e-08,
        population_configurations=[
            msprime.PopulationConfiguration(
                initial_size=sizes[k], metadata=pops[k].asdict()
            )
            for k in range(8)
        ],
        migration_matrix=mig,
        demographic_events=[
            msprime.MassMigration(time=3000, source=5, destination=7, proportion=0.12),
            msprime.MigrationRateChange(time=6000, rate=0),
            msprime.MassMigration(time=6000, source=7, destination=6, proportion=1.0),
            msprime.MassMigration(time=8000, source=6, destination=5, proportion=1.0),
            msprime.MassMigration(time=10000, source=5, destination=4, proportion=1.0),
            msprime.MassMigration(time=12000, source=2, destination=1, proportion=1.0),
            msprime.MassMigration(time=14000, source=3, destination=0, proportion=1.0),
            msprime.MassMigration(time=16000, source=4, destination=0, proportion=1.0),
            msprime.MassMigration(time=20000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(
                time=20000, initial_size=37500, population_id=0
            ),
        ],
    )


_species.add_demographic_model(_eight_pop_silk_road())
