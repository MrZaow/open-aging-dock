# Primary Audit: RAF265 (`BROAD_03684`) on 15-PGDH (`CHEMBL1293255`)

**Overall Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)

## 1. Candidate & Target Identity
- **Candidate:** RAF265 (CHIR-265 / NVP-RAF265; `CHEMBL558752`; PubChem CID `11656518`; CAS `927880-90-8`; SMILES `Cn1c(Nc2ccc(C(F)(F)F)cc2)nc2cc(Oc3ccnc(-c4ncc(C(F)(F)F)[nH]4)c3)ccc21`).
- **Physicochemical & Commercial Status:** MW `518.4` Da, `XLogP 5.4`, 5 rotatable bonds, QED `0.2467`. Investigational Phase 1/2 oncology agent (`BroadHub · node-60a6ba`), **not FDA/EMA-approved and not commercially available OTC** (research-grade chemical only).
- **Target:** Human 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / *HPGD*; `CHEMBL1293255`; `UniProt:P15428`).

## 2. Novelty & Computational Binding Assessment
- **Literature Novelty:** PubMed queries returned **0 publications** linking RAF265 to 15-PGDH / *HPGD*, and `max_tanimoto` against known 15-PGDH ligands is `0.2289` (high scaffold novelty).
- **Docking & Molecular Dynamics:** Strong consensus docking (`-10.305 kcal/mol`; `conf1 = -10.539 kcal/mol`, `conf2 = -10.072 kcal/mol`) and `STABLE_BINDER` MD behavior (`md_rmsd_mean_A = 2.158 Å`, `md_interaction_kcal = -34.62 kcal/mol`). The ligand forms `15` contacts (`3` polar) engaging canonical 15-PGDH catalytic/cofactor-pocket residues (`SER138_A`, `ALA140_A`, `GLN148_A`, `PHE185_A`, `GLY184_A`, `LEU139_A`, `MET143_A`, `ILE190_A`, `MET213_A`) and `NAD302_A`.
- **Experimental Gap:** No biochemical `IC50` or `Ki` for RAF265 against `CHEMBL1293255` exists in ChEMBL or PubMed.

## 3. Pharmacology, Pharmacokinetics & Exposure vs. Affinity
- **Potent Primary Kinase Targets:** RAF265 is a nanomolar dual RAF/VEGFR2 inhibitor (`PMID:26396681`, `PMID:22773056`):
  - **BRAF / BRAF^V600E / CRAF:** Biochemical `IC50 = 3–60 nM`; cellular inhibition `~0.14 uM`.
  - **VEGFR2 (KDR):** Cell-free `IC50 ~30 nM`; cellular `IC50 ~190 nM` (`0.19 uM`).
  - **Additional Kinases:** Cross-reacts with RET, c-Kit, PDGFR, and CSF-1R at `IC50 ~20–100 nM` (`PMID:26514495`).
- **Human PK & Bioavailability:** In the first-in-human melanoma trial (`NCT00304525`, `PMID:28719152`), the continuous daily oral MTD was **48 mg QD** (with **67 mg QD** exceeding MTD). A tablet formulation showed **60% relative oral bioavailability** vs. the liquid formulation at 50 mg (`NCT00304525`). RAF265 exhibits an extremely prolonged terminal serum half-life (**`t1/2` ~200 hours**) causing multi-week accumulation, and high lipophilicity (`XLogP 5.4`) drives **`>99%` plasma protein binding** (`fu < 0.01`).
- **Unbound Cmax Limitation:** Because `>99%` is protein-bound and dosing is capped at 48 mg QD by kinase toxicity, unbound systemic exposure is tightly constrained while already saturating primary MAPK/VEGFR2 pathways (`3–60 nM`).

## 4. Clinical Safety & Regimen Feasibility
- **Human Clinical Toxicities (`NCT00304525`, `PMID:28719152`; `NCT01352273`):** Frequent treatment-related adverse events at clinical doses included **fatigue (52%)**, **diarrhea (34%)**, **weight loss (31%)**, and **vitreous floaters (27%)**, with Grade 3/4 dose-limiting **thrombocytopenia** and **diarrhea** at higher doses. Dual-pathway MAPK + VEGFR2 blockade risks anti-angiogenic, hematologic, ocular, and gastrointestinal injury, directly conflicting with the tissue-regenerative PGE2 rationale of 15-PGDH inhibition.
- **Why Intermittent Pulsing Fails:** With a **~200 h terminal half-life**, even intermittent dosing maintains sustained systemic MAPK/VEGFR2 suppression rather than a clean pharmacokinetic pulse.

**Conclusion:** Although RAF265 (`CHEMBL558752`) shows a novel, stable in silico pose in the 15-PGDH (`UniProt:P15428`) catalytic pocket, its potent nanomolar BRAF/VEGFR2 off-target pharmacology, 48 mg QD oncology MTD with Grade 3/4 DLTs, >99% protein binding, ~200 h half-life, and non-approved status mandate **`REJECTED_CLINICAL_SAFETY`**.