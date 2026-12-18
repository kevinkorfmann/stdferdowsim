#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate all species files for stdferdowsim - Persian mythology fork catalog.

Focus: admixture graphs, non-tree-like histories, ghost populations,
pulse admixture, 5-8 population models, stepping-stone/spatial models,
extinction-recolonization, and temporal sampling.
"""

import os

CATALOG_DIR = os.path.join(os.path.dirname(__file__), "stdferdowsim", "catalog")

SPECIES = [
    {
        "id": "SimAvi",
        "ensembl_id": "simurgh_avianus",
        "name": "Simurgh avianus",
        "common_name": "Simurgh (mythical bird)",
        "Ne": 15000,
        "gen_time": 200,
        "ploidy": 2,
        "mu": 1.2e-8,
        "r": 8e-8,
        "n_chr": 6,
        "chr_prefix": "alborz",
        "assembly": "Alborz1.0",
        "mito_name": "alborz_mitogenome",
    },
    {
        "id": "DivMaz",
        "ensembl_id": "divus_mazandarensis",
        "name": "Divus mazandarensis",
        "common_name": "Div (demon of Mazandaran)",
        "Ne": 50000,
        "gen_time": 80,
        "ploidy": 2,
        "mu": 3e-8,
        "r": 2e-8,
        "n_chr": 5,
        "chr_prefix": "mazand",
        "assembly": "DivSefid1.0",
        "mito_name": "mazand_mitogenome",
    },
    {
        "id": "PriJin",
        "ensembl_id": "jinnus_persicus",
        "name": "Jinnus persicus",
        "common_name": "Jinn (elemental spirit)",
        "Ne": 200000,
        "gen_time": 30,
        "ploidy": 2,
        "mu": 5e-8,
        "r": 3e-8,
        "n_chr": 5,
        "chr_prefix": "jinn",
        "assembly": "Jinnestan1.0",
        "mito_name": "jinn_mitogenome",
    },
    {
        "id": "AzhDra",
        "ensembl_id": "azhdaha_draconius",
        "name": "Azhdaha draconius",
        "common_name": "Azhdaha (dragon)",
        "Ne": 5000,
        "gen_time": 500,
        "ploidy": 2,
        "mu": 5e-9,
        "r": 3e-8,
        "n_chr": 5,
        "chr_prefix": "damavand",
        "assembly": "Damavand1.0",
        "mito_name": "damavand_mitogenome",
    },
    {
        "id": "HumBir",
        "ensembl_id": "huma_paradisica",
        "name": "Huma paradisica",
        "common_name": "Huma (bird of paradise)",
        "Ne": 8000,
        "gen_time": 150,
        "ploidy": 2,
        "mu": 1e-8,
        "r": 6e-8,
        "n_chr": 6,
        "chr_prefix": "huma",
        "assembly": "HumaWing1.0",
        "mito_name": "huma_mitogenome",
    },
    {
        "id": "ManTig",
        "ensembl_id": "manticore_persicus",
        "name": "Manticore persicus",
        "common_name": "Manticore (martyaxwar)",
        "Ne": 12000,
        "gen_time": 60,
        "ploidy": 2,
        "mu": 2.5e-8,
        "r": 4e-8,
        "n_chr": 5,
        "chr_prefix": "mardykhor",
        "assembly": "Martyaxwar1.0",
        "mito_name": "mardykhor_mitogenome",
    },
    {
        "id": "PerPar",
        "ensembl_id": "peri_paradisi",
        "name": "Peri paradisi",
        "common_name": "Peri (fairy/angel-like spirit)",
        "Ne": 100000,
        "gen_time": 40,
        "ploidy": 2,
        "mu": 4e-8,
        "r": 3.5e-8,
        "n_chr": 5,
        "chr_prefix": "peri",
        "assembly": "Peristan1.0",
        "mito_name": "peri_mitogenome",
    },
    {
        "id": "AlDem",
        "ensembl_id": "al_daemonius",
        "name": "Al daemonius",
        "common_name": "Al (nocturnal demon)",
        "Ne": 70000,
        "gen_time": 20,
        "ploidy": 2,
        "mu": 6e-8,
        "r": 2e-8,
        "n_chr": 4,
        "chr_prefix": "al",
        "assembly": "AlNight1.0",
        "mito_name": "al_mitogenome",
    },
    {
        "id": "RosHer",
        "ensembl_id": "rostam_heroicus",
        "name": "Rostam heroicus",
        "common_name": "Rostam-lineage (hero dynasty)",
        "Ne": 25000,
        "gen_time": 35,
        "ploidy": 2,
        "mu": 2e-8,
        "r": 2.5e-8,
        "n_chr": 5,
        "chr_prefix": "zabul",
        "assembly": "Zabulestan1.0",
        "mito_name": "zabul_mitogenome",
    },
    {
        "id": "RakEqu",
        "ensembl_id": "rakhsh_equinus",
        "name": "Rakhsh equinus",
        "common_name": "Rakhsh (Rostam's mythical steed)",
        "Ne": 3000,
        "gen_time": 25,
        "ploidy": 2,
        "mu": 2.2e-8,
        "r": 1.5e-8,
        "n_chr": 5,
        "chr_prefix": "rakhsh",
        "assembly": "Rakhsh1.0",
        "mito_name": "rakhsh_mitogenome",
    },
    {
        "id": "JamPis",
        "ensembl_id": "jamshid_pishdadius",
        "name": "Jamshid pishdadius",
        "common_name": "Jamshid-kind (Pishdadian golden age)",
        "Ne": 60000,
        "gen_time": 100,
        "ploidy": 2,
        "mu": 1.5e-8,
        "r": 5e-8,
        "n_chr": 5,
        "chr_prefix": "persepolis",
        "assembly": "Persepolis1.0",
        "mito_name": "persepolis_mitogenome",
    },
    {
        "id": "KayDyn",
        "ensembl_id": "kayanian_dynasticus",
        "name": "Kayanian dynasticus",
        "common_name": "Kayanian (heroic dynasty)",
        "Ne": 45000,
        "gen_time": 30,
        "ploidy": 2,
        "mu": 2e-8,
        "r": 3e-8,
        "n_chr": 5,
        "chr_prefix": "kayani",
        "assembly": "Kayanian1.0",
        "mito_name": "kayani_mitogenome",
    },
    {
        "id": "SorWiz",
        "ensembl_id": "sorcerer_wizardus",
        "name": "Sorcerer wizardus",
        "common_name": "Sorcerer (jadugar)",
        "Ne": 30000,
        "gen_time": 50,
        "ploidy": 2,
        "mu": 3.5e-8,
        "r": 2.5e-8,
        "n_chr": 5,
        "chr_prefix": "jadoo",
        "assembly": "Jadoo1.0",
        "mito_name": "jadoo_mitogenome",
    },
    {
        "id": "GhoUnd",
        "ensembl_id": "ghoul_underworld",
        "name": "Ghoul underworld",
        "common_name": "Ghoul (ghul, desert undead)",
        "Ne": 40000,
        "gen_time": 25,
        "ploidy": 2,
        "mu": 4.5e-8,
        "r": 1.8e-8,
        "n_chr": 4,
        "chr_prefix": "ghul",
        "assembly": "Ghul1.0",
        "mito_name": "ghul_mitogenome",
    },
    {
        "id": "BahFir",
        "ensembl_id": "bahram_firesteed",
        "name": "Bahram firesteed",
        "common_name": "Bahram-kind (fire-associated)",
        "Ne": 35000,
        "gen_time": 30,
        "ploidy": 2,
        "mu": 2.8e-8,
        "r": 3.2e-8,
        "n_chr": 5,
        "chr_prefix": "bahram",
        "assembly": "Bahram1.0",
        "mito_name": "bahram_mitogenome",
    },
    {
        "id": "ZalAlb",
        "ensembl_id": "zal_albinus",
        "name": "Zal albinus",
        "common_name": "Zal (white-haired, raised by Simurgh)",
        "Ne": 20000,
        "gen_time": 35,
        "ploidy": 2,
        "mu": 1.8e-8,
        "r": 4e-8,
        "n_chr": 5,
        "chr_prefix": "zal",
        "assembly": "ZalNest1.0",
        "mito_name": "zal_mitogenome",
    },
    {
        "id": "RudSim",
        "ensembl_id": "rudabeh_simurghica",
        "name": "Rudabeh simurghica",
        "common_name": "Rudabeh-lineage (Kabul princess dynasty)",
        "Ne": 18000,
        "gen_time": 30,
        "ploidy": 2,
        "mu": 2.2e-8,
        "r": 3e-8,
        "n_chr": 5,
        "chr_prefix": "kabul",
        "assembly": "Kabul1.0",
        "mito_name": "kabul_mitogenome",
    },
    {
        "id": "FarGlo",
        "ensembl_id": "faravahar_glorius",
        "name": "Faravahar glorius",
        "common_name": "Faravahar (guardian spirit)",
        "Ne": 80000,
        "gen_time": 60,
        "ploidy": 2,
        "mu": 1e-8,
        "r": 7e-8,
        "n_chr": 5,
        "chr_prefix": "fravashi",
        "assembly": "Fravashi1.0",
        "mito_name": "fravashi_mitogenome",
    },
    {
        "id": "SenBir",
        "ensembl_id": "senmurv_birddog",
        "name": "Senmurv birddog",
        "common_name": "Senmurv (dog-bird hybrid)",
        "Ne": 10000,
        "gen_time": 45,
        "ploidy": 2,
        "mu": 2e-8,
        "r": 5e-8,
        "n_chr": 5,
        "chr_prefix": "senmurv",
        "assembly": "Senmurv1.0",
        "mito_name": "senmurv_mitogenome",
    },
    {
        "id": "ChaGri",
        "ensembl_id": "chamrosh_griffinus",
        "name": "Chamrosh griffinus",
        "common_name": "Chamrosh (dog-eagle, seed-disperser)",
        "Ne": 7000,
        "gen_time": 40,
        "ploidy": 2,
        "mu": 1.5e-8,
        "r": 5.5e-8,
        "n_chr": 5,
        "chr_prefix": "chamrosh",
        "assembly": "Chamrosh1.0",
        "mito_name": "chamrosh_mitogenome",
    },
    {
        "id": "GavPri",
        "ensembl_id": "gavaevodata_primus",
        "name": "Gavaevodata primus",
        "common_name": "Gavaevodata (primordial bull)",
        "Ne": 2000,
        "gen_time": 300,
        "ploidy": 2,
        "mu": 3e-9,
        "r": 2e-8,
        "n_chr": 4,
        "chr_prefix": "primal",
        "assembly": "PrimalBull1.0",
        "mito_name": "primal_mitogenome",
    },
    {
        "id": "DaeWar",
        "ensembl_id": "daeva_warrior",
        "name": "Daeva warrior",
        "common_name": "Daeva (false god / war demon)",
        "Ne": 90000,
        "gen_time": 50,
        "ploidy": 2,
        "mu": 3.5e-8,
        "r": 2e-8,
        "n_chr": 5,
        "chr_prefix": "daeva",
        "assembly": "Daeva1.0",
        "mito_name": "daeva_mitogenome",
    },
    {
        "id": "NarHer",
        "ensembl_id": "nart_heronius",
        "name": "Nart heronius",
        "common_name": "Nart-spirit (Caucasian-Iranian hero cycle)",
        "Ne": 22000,
        "gen_time": 28,
        "ploidy": 2,
        "mu": 2.5e-8,
        "r": 2.8e-8,
        "n_chr": 5,
        "chr_prefix": "nart",
        "assembly": "Nart1.0",
        "mito_name": "nart_mitogenome",
    },
    {
        "id": "ShaSha",
        "ensembl_id": "shahbaz_shahinus",
        "name": "Shahbaz shahinus",
        "common_name": "Shahbaz (royal falcon)",
        "Ne": 6000,
        "gen_time": 15,
        "ploidy": 2,
        "mu": 3e-8,
        "r": 6e-8,
        "n_chr": 6,
        "chr_prefix": "shahbaz",
        "assembly": "Shahbaz1.0",
        "mito_name": "shahbaz_mitogenome",
    },
    {
        "id": "DouGia",
        "ensembl_id": "dough_giant",
        "name": "Dough giant",
        "common_name": "Div-e Sepid (White Demon giant)",
        "Ne": 4000,
        "gen_time": 120,
        "ploidy": 2,
        "mu": 8e-9,
        "r": 1.5e-8,
        "n_chr": 5,
        "chr_prefix": "sepid",
        "assembly": "DivSepid1.0",
        "mito_name": "sepid_mitogenome",
    },
    {
        "id": "GulRos",
        "ensembl_id": "gulistan_rosagarden",
        "name": "Gulistan rosagarden",
        "common_name": "Gul-spirit (rose garden guardian)",
        "Ne": 55000,
        "gen_time": 20,
        "ploidy": 2,
        "mu": 4e-8,
        "r": 3e-8,
        "n_chr": 5,
        "chr_prefix": "gulistan",
        "assembly": "Gulistan1.0",
        "mito_name": "gulistan_mitogenome",
    },
    {
        "id": "PahDiv",
        "ensembl_id": "pahlavan_divanus",
        "name": "Pahlavan divanus",
        "common_name": "Pahlavan (hero-monster hybrid lineage)",
        "Ne": 28000,
        "gen_time": 35,
        "ploidy": 2,
        "mu": 2.2e-8,
        "r": 3e-8,
        "n_chr": 5,
        "chr_prefix": "pahlavan",
        "assembly": "Pahlavan1.0",
        "mito_name": "pahlavan_mitogenome",
    },
    {
        "id": "EsfSmi",
        "ensembl_id": "esfandiyar_smithius",
        "name": "Esfandiyar smithius",
        "common_name": "Esfandiyar-kind (bronze-bodied warrior)",
        "Ne": 32000,
        "gen_time": 30,
        "ploidy": 2,
        "mu": 2e-8,
        "r": 2.5e-8,
        "n_chr": 5,
        "chr_prefix": "rouyin",
        "assembly": "Rouyin1.0",
        "mito_name": "rouyin_mitogenome",
    },
    {
        "id": "TurNom",
        "ensembl_id": "turanian_nomadicus",
        "name": "Turanian nomadicus",
        "common_name": "Turanian (steppe nomad spirit)",
        "Ne": 120000,
        "gen_time": 22,
        "ploidy": 2,
        "mu": 3e-8,
        "r": 2e-8,
        "n_chr": 5,
        "chr_prefix": "turan",
        "assembly": "Turan1.0",
        "mito_name": "turan_mitogenome",
    },
    {
        "id": "AfrHor",
        "ensembl_id": "afrasiyab_horrens",
        "name": "Afrasiyab horrens",
        "common_name": "Afrasiyab-kind (Turanian warlord lineage)",
        "Ne": 65000,
        "gen_time": 28,
        "ploidy": 2,
        "mu": 2.8e-8,
        "r": 2.2e-8,
        "n_chr": 5,
        "chr_prefix": "afrasiyab",
        "assembly": "Afrasiyab1.0",
        "mito_name": "afrasiyab_mitogenome",
    },
    {
        "id": "KhiWis",
        "ensembl_id": "khidr_wisdomus",
        "name": "Khidr wisdomus",
        "common_name": "Khidr (the Green One, immortal sage)",
        "Ne": 500,
        "gen_time": 1000,
        "ploidy": 2,
        "mu": 1e-9,
        "r": 5e-9,
        "n_chr": 4,
        "chr_prefix": "khidr",
        "assembly": "Khidr1.0",
        "mito_name": "khidr_mitogenome",
    },
    {
        "id": "MitSol",
        "ensembl_id": "mithra_solarius",
        "name": "Mithra solarius",
        "common_name": "Mithra (solar covenant deity)",
        "Ne": 1000,
        "gen_time": 800,
        "ploidy": 2,
        "mu": 2e-9,
        "r": 1e-8,
        "n_chr": 4,
        "chr_prefix": "mithra",
        "assembly": "Mithra1.0",
        "mito_name": "mithra_mitogenome",
    },
    {
        "id": "YazGua",
        "ensembl_id": "yazata_guardian",
        "name": "Yazata guardian",
        "common_name": "Yazata (divine being worthy of worship)",
        "Ne": 3000,
        "gen_time": 500,
        "ploidy": 2,
        "mu": 5e-9,
        "r": 2e-8,
        "n_chr": 4,
        "chr_prefix": "yazata",
        "assembly": "Yazata1.0",
        "mito_name": "yazata_mitogenome",
    },
    {
        "id": "ZorPri",
        "ensembl_id": "zoroaster_primus",
        "name": "Zoroaster primus",
        "common_name": "Zoroaster-lineage (prophet-fire lineage)",
        "Ne": 10000,
        "gen_time": 100,
        "ploidy": 2,
        "mu": 1.2e-8,
        "r": 4e-8,
        "n_chr": 5,
        "chr_prefix": "zartosht",
        "assembly": "Zartosht1.0",
        "mito_name": "zartosht_mitogenome",
    },
    {
        "id": "DraAng",
        "ensembl_id": "druj_angra",
        "name": "Druj angra",
        "common_name": "Druj (demon of deceit/chaos)",
        "Ne": 150000,
        "gen_time": 25,
        "ploidy": 2,
        "mu": 5e-8,
        "r": 1.5e-8,
        "n_chr": 5,
        "chr_prefix": "druj",
        "assembly": "Druj1.0",
        "mito_name": "druj_mitogenome",
    },
    {
        "id": "MarMor",
        "ensembl_id": "marduk_mortalis",
        "name": "Marduk mortalis",
        "common_name": "Marduk-spirit (Mesopotamian-Iranian crossover)",
        "Ne": 75000,
        "gen_time": 45,
        "ploidy": 2,
        "mu": 2e-8,
        "r": 3.5e-8,
        "n_chr": 5,
        "chr_prefix": "marduk",
        "assembly": "Marduk1.0",
        "mito_name": "marduk_mitogenome",
    },
]


def write_genome_data(sp):
    chroms = {}
    base_len = 20_000_000
    for i in range(1, sp["n_chr"] + 1):
        length = max(base_len - (i - 1) * 2_000_000, 10_000_000)
        chroms[str(i)] = length
    chroms[sp["mito_name"]] = 17_000

    lines = ["data = {\n"]
    lines.append(f'    "assembly_accession": "GCA_FERD_{sp["id"]}",\n')
    lines.append(f'    "assembly_name": "{sp["assembly"]}",\n')
    lines.append('    "chromosomes": {\n')
    for name, length in chroms.items():
        lines.append(f'        "{name}": {{"length": {length}, "synonyms": []}},\n')
    lines.append("    },\n")
    lines.append('    "assembly_source": "shahnameh_archives",\n')
    lines.append('    "assembly_build_version": "1",\n')
    lines.append("}\n")
    return "".join(lines)


def write_species(sp):
    mito_mu = f"{sp['mu'] * 2.8:.2e}"
    return f"""import stdferdowsim
from . import genome_data

_citation = stdferdowsim.Citation(
    author="Ferdowsi, A.",
    year=1010,
    doi="https://en.wikipedia.org/wiki/Shahnameh",
    reasons={{stdferdowsim.CiteReason.GEN_TIME, stdferdowsim.CiteReason.POP_SIZE}},
)
_assembly_citation = stdferdowsim.Citation(
    author="Ferdowsi, A.",
    year=1010,
    doi="https://en.wikipedia.org/wiki/Shahnameh",
    reasons={{stdferdowsim.CiteReason.ASSEMBLY}},
)
_mutation_citation = stdferdowsim.Citation(
    author="Ferdowsi, A.",
    year=1010,
    doi="https://en.wikipedia.org/wiki/Shahnameh",
    reasons={{stdferdowsim.CiteReason.MUT_RATE, stdferdowsim.CiteReason.REC_RATE}},
)

_recombination_rate = {{c: {sp['r']} for c in genome_data.data["chromosomes"]}}
_recombination_rate["{sp['mito_name']}"] = 0
_mutation_rate = {{c: {sp['mu']} for c in genome_data.data["chromosomes"]}}
_mutation_rate["{sp['mito_name']}"] = {mito_mu}
_species_ploidy = {sp['ploidy']}
_ploidy = {{c: _species_ploidy for c in genome_data.data["chromosomes"]}}
_ploidy["{sp['mito_name']}"] = 1

_genome = stdferdowsim.Genome.from_data(
    genome_data.data,
    recombination_rate=_recombination_rate,
    mutation_rate=_mutation_rate,
    ploidy=_ploidy,
    citations=[_mutation_citation, _assembly_citation],
)

_species = stdferdowsim.Species(
    id="{sp['id']}",
    ensembl_id="{sp['ensembl_id']}",
    name="{sp['name']}",
    common_name="{sp['common_name']}",
    separate_sexes=True,
    genome=_genome,
    generation_time={sp['gen_time']},
    population_size={sp['Ne']},
    ploidy=_species_ploidy,
    citations=[_citation],
)
stdferdowsim.register_species(_species)
"""


def write_init(sp):
    return f'''"""
Catalog data for {sp["name"]} ({sp["common_name"]}, Persian mythology).
"""

from . import species  # noqa: F401
from . import demographic_models  # noqa: F401
'''


def write_demographic_models(sp):
    sid = sp["id"]
    Ne = sp["Ne"]
    mu = sp["mu"]
    Ne2 = int(Ne * 0.6)
    Ne3 = int(Ne * 0.4)
    Ne4 = int(Ne * 0.35)
    Ne_anc = int(Ne * 0.5)
    Ne_bot = int(Ne * 0.1)
    Ne_ghost = int(Ne * 0.3)
    cn = sp["common_name"]

    cit = (
        "stdferdowsim.Citation(\n"
        '            author="Ferdowsi, A.",\n'
        "            year=1010,\n"
        '            doi="https://en.wikipedia.org/wiki/Shahnameh",\n'
        "            reasons={stdferdowsim.CiteReason.DEM_MODEL},\n"
        "        )"
    )

    return f"""import msprime
import stdferdowsim

_species = stdferdowsim.get_species("{sid}")
_pop_main = stdferdowsim.Population(id="Main", description="Primary population of {cn}")
_pop_secondary = stdferdowsim.Population(id="Secondary", description="Diverged population of {cn}")
_pop_ghost = stdferdowsim.Population(id="Ghost", description="Extinct ghost population contributing to {cn}")
_pop_tertiary = stdferdowsim.Population(id="Tertiary", description="Third regional population of {cn}")
_pop_west = stdferdowsim.Population(id="West", description="Western Iranian plateau population")
_pop_east = stdferdowsim.Population(id="East", description="Eastern Iranian plateau population")
_pop_north = stdferdowsim.Population(id="North", description="Northern Alborz/Caspian population")
_pop_south = stdferdowsim.Population(id="South", description="Southern Zagros/Gulf population")
_pop_iran = stdferdowsim.Population(id="Iran", description="Core Iranian population")
_pop_turan = stdferdowsim.Population(id="Turan", description="Turanian steppe population")
_pop_rum = stdferdowsim.Population(id="Rum", description="Western Anatolian population")
_pop_hind = stdferdowsim.Population(id="Hind", description="Eastern Indic population")
_pop_chin = stdferdowsim.Population(id="Chin", description="Far eastern population")
_pop_core = stdferdowsim.Population(id="Core", description="Core ancestral population")
_pop_zagros = stdferdowsim.Population(id="Zagros", description="Zagros mountain population")
_pop_alborz = stdferdowsim.Population(id="Alborz", description="Alborz/Caspian population")
_pop_kavir = stdferdowsim.Population(id="Kavir", description="Central desert population")
_pop_sistan = stdferdowsim.Population(id="Sistan", description="Sistan/Baluchestan population")
_pop_recolon = stdferdowsim.Population(id="Recolonized", description="Recolonized population after local extinction")
_pop_ray = stdferdowsim.Population(id="Ray", description="Ray/Rhages population")
_pop_isfahan = stdferdowsim.Population(id="Isfahan", description="Isfahan population")
_pop_shiraz = stdferdowsim.Population(id="Shiraz", description="Shiraz/Fars population")
_pop_tabriz = stdferdowsim.Population(id="Tabriz", description="Tabriz/Azerbaijan population")
_pop_mashad = stdferdowsim.Population(id="Mashad", description="Mashad/Khorasan population")
_pop_merv = stdferdowsim.Population(id="Merv", description="Merv oasis population")
_pop_balkh = stdferdowsim.Population(id="Balkh", description="Balkh/Bactria population")
_pop_samarkand = stdferdowsim.Population(id="Samarkand", description="Samarkand population")


def _single_pop():
    return stdferdowsim.DemographicModel(
        id="Constant_1F10",
        description="Single population constant-size model",
        long_description="Single population of {cn} at constant size N={Ne}.",
        populations=[_pop_main],
        citations=[{cit}],
        generation_time=_species.generation_time,
        mutation_rate={mu},
        population_configurations=[
            msprime.PopulationConfiguration(initial_size={Ne}, metadata=_pop_main.asdict())
        ],
        demographic_events=[],
    )


_species.add_demographic_model(_single_pop())


def _three_epoch():
    return stdferdowsim.DemographicModel(
        id="ThreeEpoch_1F10",
        description="Single population three-epoch model with bottleneck",
        long_description="Single pop of {cn}. Modern N={Ne}, bottleneck {Ne_bot} at 2000 gen, ancestral {Ne_anc} at 50000 gen.",
        populations=[_pop_main],
        citations=[{cit}],
        generation_time=_species.generation_time,
        mutation_rate={mu},
        population_configurations=[
            msprime.PopulationConfiguration(initial_size={Ne}, metadata=_pop_main.asdict())
        ],
        demographic_events=[
            msprime.PopulationParametersChange(time=2000, initial_size={Ne_bot}, population_id=0),
            msprime.PopulationParametersChange(time=50000, initial_size={Ne_anc}, population_id=0),
        ],
    )


_species.add_demographic_model(_three_epoch())


def _two_pop_split():
    return stdferdowsim.DemographicModel(
        id="TwoPopSplit_2F10",
        description="Two population split with symmetric migration",
        long_description="Two pops of {cn}. Main N={Ne}, Secondary N={Ne2}. Split 15000 gen ago.",
        populations=[_pop_main, _pop_secondary],
        citations=[{cit}],
        generation_time=_species.generation_time,
        mutation_rate={mu},
        population_configurations=[
            msprime.PopulationConfiguration(initial_size={Ne}, metadata=_pop_main.asdict()),
            msprime.PopulationConfiguration(initial_size={Ne2}, metadata=_pop_secondary.asdict()),
        ],
        migration_matrix=[[0, 1e-5], [1e-5, 0]],
        demographic_events=[
            msprime.MigrationRateChange(time=15000, rate=0),
            msprime.MassMigration(time=15000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(time=15000, initial_size={Ne_anc}, population_id=0),
        ],
    )


_species.add_demographic_model(_two_pop_split())


def _ghost_admixture():
    return stdferdowsim.DemographicModel(
        id="GhostAdmixture_3F10",
        description="Two sampled pops + extinct ghost with pulse admixture",
        long_description="Ghost contributes 15%% pulse admixture to Main at 5000 gen. Non-tree-like history.",
        populations=[_pop_main, _pop_secondary, _pop_ghost],
        citations=[{cit}],
        generation_time=_species.generation_time,
        mutation_rate={mu},
        population_configurations=[
            msprime.PopulationConfiguration(initial_size={Ne}, metadata=_pop_main.asdict()),
            msprime.PopulationConfiguration(initial_size={Ne2}, metadata=_pop_secondary.asdict()),
            msprime.PopulationConfiguration(initial_size={Ne_ghost}, metadata=_pop_ghost.asdict()),
        ],
        demographic_events=[
            msprime.MassMigration(time=5000, source=0, destination=2, proportion=0.15),
            msprime.MassMigration(time=10000, source=1, destination=0, proportion=1.0),
            msprime.MassMigration(time=20000, source=2, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(time=20000, initial_size={Ne_anc}, population_id=0),
        ],
    )


_species.add_demographic_model(_ghost_admixture())


def _three_pop_admixture():
    return stdferdowsim.DemographicModel(
        id="ThreePopAdmix_3F10",
        description="Three populations with bidirectional pulse admixture",
        long_description="10%% Tertiary->Main at 3000 gen, 5%% Main->Secondary at 6000 gen. Admixture graph.",
        populations=[_pop_main, _pop_secondary, _pop_tertiary],
        citations=[{cit}],
        generation_time=_species.generation_time,
        mutation_rate={mu},
        population_configurations=[
            msprime.PopulationConfiguration(initial_size={Ne}, metadata=_pop_main.asdict()),
            msprime.PopulationConfiguration(initial_size={Ne2}, metadata=_pop_secondary.asdict()),
            msprime.PopulationConfiguration(initial_size={Ne3}, metadata=_pop_tertiary.asdict()),
        ],
        demographic_events=[
            msprime.MassMigration(time=3000, source=0, destination=2, proportion=0.10),
            msprime.MassMigration(time=6000, source=1, destination=0, proportion=0.05),
            msprime.MassMigration(time=12000, source=2, destination=1, proportion=1.0),
            msprime.MassMigration(time=18000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(time=18000, initial_size={Ne_anc}, population_id=0),
        ],
    )


_species.add_demographic_model(_three_pop_admixture())


def _four_pop_stepping_stone():
    return stdferdowsim.DemographicModel(
        id="FourRegion_4F10",
        description="Four-population stepping-stone across Iranian plateau",
        long_description="West, East, North, South populations with stepping-stone migration.",
        populations=[_pop_west, _pop_east, _pop_north, _pop_south],
        citations=[{cit}],
        generation_time=_species.generation_time,
        mutation_rate={mu},
        population_configurations=[
            msprime.PopulationConfiguration(initial_size={Ne}, metadata=_pop_west.asdict()),
            msprime.PopulationConfiguration(initial_size={Ne2}, metadata=_pop_east.asdict()),
            msprime.PopulationConfiguration(initial_size={Ne3}, metadata=_pop_north.asdict()),
            msprime.PopulationConfiguration(initial_size={Ne4}, metadata=_pop_south.asdict()),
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
            msprime.PopulationParametersChange(time=25000, initial_size={Ne_anc}, population_id=0),
        ],
    )


_species.add_demographic_model(_four_pop_stepping_stone())


def _five_pop_admixture_graph():
    return stdferdowsim.DemographicModel(
        id="FiveRealm_5F10",
        description="Five-population admixture graph (Iran-Turan-Rum-Hind-Chin)",
        long_description="Five Shahnameh realms with pulse admixture events. Tests 5-pop graph inference.",
        populations=[_pop_iran, _pop_turan, _pop_rum, _pop_hind, _pop_chin],
        citations=[{cit}],
        generation_time=_species.generation_time,
        mutation_rate={mu},
        population_configurations=[
            msprime.PopulationConfiguration(initial_size={Ne}, metadata=_pop_iran.asdict()),
            msprime.PopulationConfiguration(initial_size={int(Ne * 0.8)}, metadata=_pop_turan.asdict()),
            msprime.PopulationConfiguration(initial_size={int(Ne * 0.5)}, metadata=_pop_rum.asdict()),
            msprime.PopulationConfiguration(initial_size={int(Ne * 0.6)}, metadata=_pop_hind.asdict()),
            msprime.PopulationConfiguration(initial_size={int(Ne * 0.7)}, metadata=_pop_chin.asdict()),
        ],
        demographic_events=[
            msprime.MassMigration(time=4000, source=0, destination=1, proportion=0.20),
            msprime.MassMigration(time=6000, source=2, destination=0, proportion=0.10),
            msprime.MassMigration(time=8000, source=0, destination=3, proportion=0.08),
            msprime.MassMigration(time=12000, source=4, destination=3, proportion=1.0),
            msprime.MassMigration(time=18000, source=3, destination=1, proportion=1.0),
            msprime.MassMigration(time=22000, source=2, destination=0, proportion=1.0),
            msprime.MassMigration(time=30000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(time=30000, initial_size={Ne_anc}, population_id=0),
        ],
    )


_species.add_demographic_model(_five_pop_admixture_graph())


def _six_pop_extinction_recolonization():
    return stdferdowsim.DemographicModel(
        id="SixPopExtRecolon_6F10",
        description="Six-population model with extinction and recolonization",
        long_description="Kavir goes extinct at 3000 gen, recolonized from Zagros at 2000 gen.",
        populations=[_pop_core, _pop_zagros, _pop_alborz, _pop_kavir, _pop_sistan, _pop_recolon],
        citations=[{cit}],
        generation_time=_species.generation_time,
        mutation_rate={mu},
        population_configurations=[
            msprime.PopulationConfiguration(initial_size={Ne}, metadata=_pop_core.asdict()),
            msprime.PopulationConfiguration(initial_size={int(Ne * 0.7)}, metadata=_pop_zagros.asdict()),
            msprime.PopulationConfiguration(initial_size={int(Ne * 0.5)}, metadata=_pop_alborz.asdict()),
            msprime.PopulationConfiguration(initial_size={int(Ne * 0.2)}, metadata=_pop_kavir.asdict()),
            msprime.PopulationConfiguration(initial_size={int(Ne * 0.3)}, metadata=_pop_sistan.asdict()),
            msprime.PopulationConfiguration(initial_size={int(Ne * 0.15)}, metadata=_pop_recolon.asdict()),
        ],
        demographic_events=[
            msprime.MassMigration(time=2000, source=5, destination=1, proportion=1.0),
            msprime.MassMigration(time=3000, source=3, destination=0, proportion=1.0),
            msprime.MassMigration(time=10000, source=4, destination=0, proportion=1.0),
            msprime.MassMigration(time=15000, source=2, destination=0, proportion=1.0),
            msprime.MassMigration(time=20000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(time=20000, initial_size={Ne_anc}, population_id=0),
        ],
    )


_species.add_demographic_model(_six_pop_extinction_recolonization())


def _asymmetric_reversal():
    return stdferdowsim.DemographicModel(
        id="AsymReversal_2F10",
        description="Two-pop with migration direction reversal over time",
        long_description="Migration reverses direction at 5000 gen ago. Tests temporal asymmetry.",
        populations=[_pop_main, _pop_secondary],
        citations=[{cit}],
        generation_time=_species.generation_time,
        mutation_rate={mu},
        population_configurations=[
            msprime.PopulationConfiguration(initial_size={Ne}, metadata=_pop_main.asdict()),
            msprime.PopulationConfiguration(initial_size={Ne2}, metadata=_pop_secondary.asdict()),
        ],
        migration_matrix=[[0, 1e-6], [3e-5, 0]],
        demographic_events=[
            msprime.MigrationRateChange(time=5000, rate=3e-5, matrix_index=(0, 1)),
            msprime.MigrationRateChange(time=5000, rate=1e-6, matrix_index=(1, 0)),
            msprime.MigrationRateChange(time=20000, rate=0),
            msprime.MassMigration(time=20000, source=1, destination=0, proportion=1.0),
            msprime.PopulationParametersChange(time=20000, initial_size={Ne_anc}, population_id=0),
        ],
    )


_species.add_demographic_model(_asymmetric_reversal())


def _eight_pop_silk_road():
    mig = [[0]*8 for _ in range(8)]
    edges = [(0,1,5e-6), (0,3,4e-6), (1,2,3e-6), (0,4,4e-6),
             (4,5,6e-6), (5,6,5e-6), (6,7,4e-6)]
    for i, j, rate in edges:
        mig[i][j] = rate
        mig[j][i] = rate
    sizes = [{Ne}, {int(Ne*0.8)}, {int(Ne*0.5)}, {int(Ne*0.6)},
             {int(Ne*0.7)}, {int(Ne*0.4)}, {int(Ne*0.35)}, {int(Ne*0.45)}]
    pops = [_pop_ray, _pop_isfahan, _pop_shiraz, _pop_tabriz,
            _pop_mashad, _pop_merv, _pop_balkh, _pop_samarkand]
    return stdferdowsim.DemographicModel(
        id="SilkRoad_8F10",
        description="Eight-population Silk Road stepping-stone model",
        long_description="Eight cities along the Silk Road with stepping-stone migration and admixture.",
        populations=pops,
        citations=[{cit}],
        generation_time=_species.generation_time,
        mutation_rate={mu},
        population_configurations=[
            msprime.PopulationConfiguration(initial_size=sizes[k], metadata=pops[k].asdict())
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
            msprime.PopulationParametersChange(time=20000, initial_size={Ne_anc}, population_id=0),
        ],
    )


_species.add_demographic_model(_eight_pop_silk_road())
"""


def main():
    for sp in SPECIES:
        sp_dir = os.path.join(CATALOG_DIR, sp["id"])
        os.makedirs(sp_dir, exist_ok=True)

        with open(os.path.join(sp_dir, "__init__.py"), "w") as f:
            f.write(write_init(sp))
        with open(os.path.join(sp_dir, "genome_data.py"), "w") as f:
            f.write(write_genome_data(sp))
        with open(os.path.join(sp_dir, "species.py"), "w") as f:
            f.write(write_species(sp))
        with open(os.path.join(sp_dir, "demographic_models.py"), "w") as f:
            f.write(write_demographic_models(sp))

        print(f"  Created {sp['id']}: {sp['name']} ({sp['common_name']})")

    print(f"\nTotal: {len(SPECIES)} species, {len(SPECIES) * 10} demographic models")


if __name__ == "__main__":
    main()
