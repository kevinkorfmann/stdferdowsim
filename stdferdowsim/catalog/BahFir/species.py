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

_recombination_rate = {c: 3.2e-08 for c in genome_data.data["chromosomes"]}
_recombination_rate["bahram_mitogenome"] = 0
_mutation_rate = {c: 2.8e-08 for c in genome_data.data["chromosomes"]}
_mutation_rate["bahram_mitogenome"] = 7.84e-08
_species_ploidy = 2
_ploidy = {c: _species_ploidy for c in genome_data.data["chromosomes"]}
_ploidy["bahram_mitogenome"] = 1

_genome = stdferdowsim.Genome.from_data(
    genome_data.data,
    recombination_rate=_recombination_rate,
    mutation_rate=_mutation_rate,
    ploidy=_ploidy,
    citations=[_mutation_citation, _assembly_citation],
)

_species = stdferdowsim.Species(
    id="BahFir",
    ensembl_id="bahram_firesteed",
    name="Bahram firesteed",
    common_name="Bahram-kind (fire-associated)",
    separate_sexes=True,
    genome=_genome,
    generation_time=30,
    population_size=35000,
    ploidy=_species_ploidy,
    citations=[_citation],
)
stdferdowsim.register_species(_species)
