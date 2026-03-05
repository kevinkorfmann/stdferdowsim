import stdferdowsim
from . import genome_data

_citation = stdferdowsim.Citation(
    author="Ferdowsi, A.",
    year=1010,
    doi="https://en.wikipedia.org/wiki/Shahnameh",
    reasons={stdferdowsim.CiteReason.GEN_TIME, stdferdowsim.CiteReason.POP_SIZE},
)
_assembly_citation = stdferdowsim.Citation(
    author="Ferdowsi, A.",
    year=1010,
    doi="https://en.wikipedia.org/wiki/Shahnameh",
    reasons={stdferdowsim.CiteReason.ASSEMBLY},
)
_mutation_citation = stdferdowsim.Citation(
    author="Ferdowsi, A.",
    year=1010,
    doi="https://en.wikipedia.org/wiki/Shahnameh",
    reasons={stdferdowsim.CiteReason.MUT_RATE, stdferdowsim.CiteReason.REC_RATE},
)

_recombination_rate = {c: 3e-08 for c in genome_data.data["chromosomes"]}
_recombination_rate["gulistan_mitogenome"] = 0
_mutation_rate = {c: 4e-08 for c in genome_data.data["chromosomes"]}
_mutation_rate["gulistan_mitogenome"] = 1.12e-07
_species_ploidy = 2
_ploidy = {c: _species_ploidy for c in genome_data.data["chromosomes"]}
_ploidy["gulistan_mitogenome"] = 1

_genome = stdferdowsim.Genome.from_data(
    genome_data.data,
    recombination_rate=_recombination_rate,
    mutation_rate=_mutation_rate,
    ploidy=_ploidy,
    citations=[_mutation_citation, _assembly_citation],
)

_species = stdferdowsim.Species(
    id="GulRos",
    ensembl_id="gulistan_rosagarden",
    name="Gulistan rosagarden",
    common_name="Gul-spirit (rose garden guardian)",
    separate_sexes=True,
    genome=_genome,
    generation_time=20,
    population_size=55000,
    ploidy=_species_ploidy,
    citations=[_citation],
)
stdferdowsim.register_species(_species)
