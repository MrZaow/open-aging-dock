# Scientific Audit Dossier: 15pgdh_AI_DES_5e025525 (PIP-AMIDE-ACID)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `AI_DES_5e025525` (`PIP-AMIDE-ACID`) | Source: `AI-Design · agent-8df1e0`  
**Canonical SMILES:** `N#Cc1cccc(C2CCCN(C(=O)Cc3ccc(C(=O)O)cc3)C2)c1`  
**Verdict:** **PROMISING_NOVEL**

---

## 1. Executive Summary
`PIP-AMIDE-ACID` (`15pgdh_AI_DES_5e025525`) is a genuinely novel de novo AI design (absent from PubChem, `CID = 0`; maximum ChEMBL Tanimoto similarity `54.2%`, and `max_tanimoto = 0.3553` vs. 158 known ChEMBL 15-PGDH actives). It achieves an ensemble AutoDock Vina consensus score of **`-10.959 kcal/mol`** (surpassing the `-9.74 kcal/mol` 15-PGDH pearl cutoff with near-zero inter-conformation variance, `Δ = 0.029 kcal/mol`), engages the NAD⁺ cofactor (`NAD302_A`) and active-site `GLN148_A` (`18` contacts, `4` polar), and remains a **`STABLE_BINDER`** in 37 °C OpenMM MD (`-38.7 kcal/mol` interaction energy, `2.882 Å` mean RMSD). Converting a basic piperidine into a neutral tertiary phenylacetamide paired with a *para*-benzoic acid (`QED = 0.9198`) eliminates the basic-amine D2/D3/hERG pharmacophore seen in distant ChEMBL amines and restricts CNS penetration via physiological `-COO⁻` ionization.

---

## 2. Structural Novelty, Physicochemical & ADMET Profile
- **Database Novelty:** Not present in PubChem (`CID = 0`) or ChEMBL (`>= 55%` Tanimoto returns `0` compounds).
- **Drug-likeness & Properties:** `QED = 0.9198`; neutral amide + ionizable carboxylic acid (`-COOH`, pKa ~4.2 -> anionic `-COO⁻` at pH 7.4).
- **Peripheral Restriction (CNS/BBB):** The carboxylate anion at pH 7.4 strongly limits passive blood-brain barrier permeation, aligning well with peripheral 15-PGDH inhibition for skeletal muscle and tissue regeneration (Palla et al., *Science* 2021).
- **Metabolic & Stereochemical Notes:**
  - The *meta*-benzonitrile (`Ar-C#N`) and tertiary amide are metabolically standard motifs without reactive Michael acceptor or PAINS/cyanamide warheads.
  - Piperidine **C2 is a chiral center** (represented without stereodescriptor in SMILES); chiral separation or asymmetric synthesis of `(R)` vs. `(S)` enantiomers is required prior to advancement.

---

## 3. Off-Target & Scaffold Cousin Analysis (ChEMBL)
Nearest ChEMBL structures share only `50.0%–54.2%` Tanimoto similarity and confirm why `PIP-AMIDE-ACID`'s amide-acid modification is favorable:
- **Basic amine cousins (`51.7%–54.2%` sim):** `CHEMBL93646` (54.2%, *N*-phenethyl-3-(3-cyanophenyl)piperidine) and `CHEMBL94811` (52.5%) inhibit dopamine `D2` (`CHEMBL217`, `Ki = 22–29 nM`) and `D3` (`CHEMBL234`, `Ki = 36–59 nM`) in `CHEMBL1127438`. Those sub-100 nM aminergic GPCR activities depend on the protonatable tertiary piperidine nitrogen, which is **neutralized by acylation** in `PIP-AMIDE-ACID`.
- **Covalent cyanamide cousin (`50.8%` sim):** `CHEMBL4593525` inhibits `USP30` (`CHEMBL4523357`, `IC50 = 100 nM`, `CHEMBL4418312`) via an electrophilic *N*-cyanopyrrolidine warhead (`N-C#N`), which is **absent** in `PIP-AMIDE-ACID` (only an aryl nitrile `Ar-C#N` is present).
- **Closest amide-acid analog (`50.0%` sim):** `CHEMBL4303229` shares the phenylacetyl-piperidine + carboxylic acid architecture and shows no `< 100 nM` off-target liabilities across 54 ChEMBL assay records (`HEK-293T`/`U2OS` profiling in `CHEMBL4689842`).

---

## 4. Target Pocket Engagement, Docking & MD Assessment
- **Crystal Structures (`9PFL` 1.65 Å, `9PFM` 1.88 Å, PMID `40864846`):** Benchmark `AUROC = 0.7679`, `EF10 = 1.97`, cutoff `-9.74 kcal/mol`.
- **Docking Reproducibility:** Consensus **`-10.959 kcal/mol`** (`9PFL`: `-10.973 kcal/mol`, `9PFM`: `-10.944 kcal/mol`; `Δ = 0.029 kcal/mol`).
- **Pocket Contacts (`18` heavy-atom contacts, `4` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A, NAD302_A` — directly engaging the `NAD302_A` cofactor and active-site `GLN148_A`/`GLY184_A`/`PHE185` neighborhood.
- **37 °C OpenMM MD:** `STABLE_BINDER`, mean interaction energy **`-38.7 kcal/mol`**, mean ligand RMSD **`2.882 Å`** (stable retention, though slightly higher RMSD likely reflects flexible *para*-benzoate solvent/loop adjustment or racemic C2 pose geometry).

---

## 5. Recommended Next Steps
1. Synthesize and resolve `(R)` and `(S)` enantiomers at piperidine C2 and measure human recombinant `15-PGDH` enzymatic `IC50` (and cellular PGE2 elevation).
2. Confirm absence of residual `D2`/`D3` and `hERG` activity at `10 µM`.