# Primary Audit Dossier: PRIDEPERONE (`CHEMBL2105287`) vs 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Audit Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY` (provisional, gated on experimental data)** — **not** suitable for `CHRONIC_DAILY_CANDIDATE` due to complete absence of human PK/safety data and a putative neuroleptic (`-perone`) off-target liability profile; would move to `REJECTED_CLINICAL_SAFETY` if D2/hERG IC50s overlap 15-PGDH potency.
- **Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`).
- **Compound Identity:** Prideperone (`CHEMBL2105287`, PubChem `CID 3050428`, CAS `95374-52-0`, UNII `78W508SA0Q`, InChIKey `XMRWAAOHXNIGHP-UHFFFAOYSA-N`).

## 2. Novelty & Structural Rationale on 15-PGDH
- **Aging Target Context:** 15-PGDH (`P15428`) acts as a gerozyme whose age-related elevation depletes PGE2; genetic or pharmacological 15-PGDH inhibition restores aged skeletal muscle mass and strength (`PMID: 33303683`) and promotes cartilage/tissue regeneration (`PMID: 41308124`).
- **Target Novelty:** `0` PubMed citations and `0` ChEMBL bioactivity records link Prideperone (`CHEMBL2105287`) or CAS `95374-52-0` to `15-PGDH` (`CHEMBL1293255`). Low structural similarity to known ChEMBL 15-PGDH ligands (`max_tanimoto = 0.2262`) indicates high chemical novelty.
- **In Silico Binding & MD:** Strong consensus docking (`-10.253 kcal/mol`; `conf1: -10.277 kcal/mol`, `conf2: -10.23 kcal/mol`) with `19` contacts (`6` polar) across `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A`, and cofactor `NAD302_A`. MD confirms `STABLE_BINDER` (`RMSD mean = 1.11 Å`, `interaction energy = -39.71 kcal/mol`).
- **Critical Gap:** No experimental enzymatic `IC50` or `Ki` (nM/uM) on purified `P15428` exists in ChEMBL (`chembl_total_nM_records = 0`).

## 3. Pharmacology, Human PK & Exposure Margin
- **Physicochemical Profile:** `C23H24FN3O3`, `MW 409.46 g/mol`, `XLogP 2.9` (`ALogP 3.03`), `TPSA 82.43 Å²`, `HBD 1`, `HBA 5`, `7` rotatable bonds, `0` Lipinski Ro5 violations, `QED 0.7111`.
- **ChEMBL Clinical & Regulatory Status:** Listed at `max_phase = 2.0` (`Small molecule`), `oral = false`, `parenteral = false`, `topical = false`, `withdrawn_flag = false`, `black_box_warning = 0`, `0` drug indications, and `0` trials on ClinicalTrials.gov.
- **Commercial / OTC Status:** **Not commercially marketed and not OTC** (historical Ciba-Geigy neuroleptic candidate, available only as a chemical research reagent).
- **Human PK & Unbound Cmax vs Affinity:** Human oral bioavailability (`%F`), gut-liver first-pass metabolism, clinical dosing, plasma protein binding, and unbound plasma `Cmax` are **completely unpublished** (`0` PubMed PK records). Consequently, an unbound `Cmax / IC50` therapeutic window cannot be calculated.

## 4. Safety & Off-Target Risk Assessment
- **Verified Database Flags:** No FDA black-box warning (`black_box_warning = 0`) and not formally withdrawn (`withdrawn_flag = false`), with `0` published human DILI, carcinogenicity, or endocrine toxicity studies in PubMed.
- **Scaffold-Derived Off-Target Liabilities:** Prideperone carries the `-perone` INN stem and combines a `4-(4-fluorobenzoyl)piperidine` (butyrophenone-like) moiety with a `5-cyano-2-methoxybenzamide` (*o*-anisamide) core (`IUPAC: 5-cyano-N-[2-[4-(4-fluorobenzoyl)piperidin-1-yl]ethyl]-2-methoxybenzamide`). Historically patented as an antipsychotic/neuroleptic, this chemotype carries substantial risk of **D2 dopamine / 5-HT receptor antagonism** (sedation, extrapyramidal symptoms, hyperprolactinemia) and **hERG (`KCNH2`) QTc prolongation**—liabilities incompatible with unvalidated `CHRONIC_DAILY_CANDIDATE` use.

## 5. Required Next Steps (Go/No-Go Gates)
1. **Biochemical Validation:** Measure `15-PGDH` (`P15428`) `IC50` / `Ki` and cellular PGE2 rescue in aged myoblasts/tenocytes.
2. **Safety Counter-Screen:** Profile `hERG`, `DRD2`, and `HTR2A` `IC50`/`Ki` (require >30–100× selectivity over `15-PGDH` `IC50`).
3. **ADME/PK:** Determine human hepatocyte clearance, Caco-2 permeability, `%F`, and unbound `Cmax` before considering any `INTERMITTENT_PULSE_ONLY` translational path.