## Primary Scientific Audit: Netoglitazone (`CHEMBL93747`) vs. 15-PGDH (`CHEMBL1293255`)

### 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(conditional on wet-lab 15-PGDH IC50 confirmation and human PK/safety disclosure; not suitable for chronic daily aging use due to TZD class liabilities and discontinued clinical status)*
- **Compound Identity:** Netoglitazone (`MCC-555`, `RWJ-241947`), CAS `161600-01-7`, PubChem `CID 204109`, `CHEMBL93747`, MW `381.4 g/mol`, `XLogP 4.9`, rotatable bonds `5`, `QED 0.7093`.
- **Target Identity:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`).

---

### 2. Target Novelty & In Silico Binding Assessment
- **Literature Novelty:** **Novel.** PubMed queries combining `(netoglitazone OR MCC-555 OR RWJ-241947)` with `(15-PGDH OR HPGD OR hydroxyprostaglandin)` returned **0 publications** (`pubmed_novelty: []`), indicating no prior experimental link to 15-PGDH (`P15428`).
- **Structural Novelty & Docking:** Low fingerprint similarity to known 15-PGDH ligands (`max_tanimoto = 0.303`). Consensus docking score is strong (`-10.853 kcal/mol`; conformers `-10.844` and `-10.862 kcal/mol`) with `17` contacts (`3` polar) engaging active-site/cofactor residues (`ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`, `MET143_A`, `MET213_A`, `NAD301_A`).
- **MD Stability Caveat:** Molecular dynamics flagged `MARGINAL_BINDER` (`md_rmsd_mean_A = 3.498 Å`, `md_interaction_kcal = -34.9 kcal/mol`), signaling significant pose drift and requiring biochemical `IC50`/`Ki` validation before advancing.

---

### 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Mechanism (`CHEMBL93747`):** Context-specific **PPARγ modulator** (`CHEMBL235`; full/partial agonist or antagonist depending on cell type/DNA response element; also reported dual PPARα/γ activity) developed as a thiazolidinedione (TZD) insulin sensitizer (`PMID:16012905`).
- **ChEMBL Bioactivity Records (`6` total):**
  - `CHEMBL235` (PPARγ): `EC50 = 3,000,000.0 nM` (`3,000 µM`) in a bacterial GST-PPARγ assay (note: in vivo hypoglycemic potency in KK-Ay mice exceeded rosiglitazone despite lower direct receptor affinity; `PMID:16012905`).
  - `CHEMBL4303835` (SARS-CoV-2 cytotoxicity): `IC50 > 20,000.0 nM` (`>20 µM`) and `IC50 > 19,952.62 nM` (inactive).
  - In vivo efficacy (`CHEMBL375`, `CHEMBL376`): `60–72%` glucose reduction in mice; `18%` anti-inflammatory reduction in rats.
  - Oncology/CNS off-target biology: antiproliferative/pro-apoptotic effects in prostate cancer (PC-3, LNCaP) and myeloma cells (`PMID:14977855`), and amyloid-β reduction in AD mouse models (`PMID:40327707`).
- **Target Potency Gap:** Zero experimental `IC50` or `Ki` measurements exist against `15-PGDH` (`CHEMBL1293255`).

---

### 4. Pharmacokinetics, Oral Bioavailability (%F) & Unbound Cmax Gap
- **Oral Exposure Evidence:** Although ChEMBL metadata lists `oral: False` (incomplete curation for a discontinued Phase 2 asset), Phase 1 (UK/Japan) and Phase 2 oral clinical trials for type 2 diabetes were conducted (`PMID:16012905`), and oral preclinical PK/toxicokinetic studies exist in rats (`PMID:19203616`, LLOQ `0.002 µg/mL` ≈ `5.2 nM`) and beagle dogs (`PMID:16563883`, LLOQ `0.005 µg/mL` ≈ `13.1 nM`; `PMID:21783946`).
- **Critical PK Blind Spot:** Because Mitsubishi-Tokyo / Johnson & Johnson / Perlegen discontinued clinical development and no trials are registered on ClinicalTrials.gov (`clinical_trials_count: 0`), **human oral bioavailability (`%F`), human clinical dose, terminal `t1/2`, plasma protein binding (`fu`), and human unbound `Cmax` are unpublished**. Given its high lipophilicity (`XLogP 4.9`) and TZD carboxylic-acid-mimetic scaffold, high plasma protein binding (>99% class norm) is expected, making free systemic exposure relative to any putative 15-PGDH `IC50` unknown.

---

### 5. Clinical Safety & Commercial Availability
- **Regulatory & Commercial Status:** Discontinued after **Phase 2** (`max_phase: 2.0`, `withdrawn_flag: False`, `black_box_warning: 0` in ChEMBL because it never reached approval). CAS `161600-01-7` is **not FDA-approved and not available OTC** (available only as a research reagent).
- **Preclinical Chronic Toxicity (`PMID:21783946`):** In a 270-day oral beagle dog study (`0, 6.67, 20, 40 mg/kg/day` + 30-day recovery), there were no mortalities or ECG abnormalities, and **`NOAEL = 20 mg/kg/day`**. At `40 mg/kg/day`, dogs had transient vomiting and **reversible increases in total bilirubin and alkaline phosphatase**, plus sporadic non-dose-dependent mild hydropic/fatty liver degeneration and hepatic inflammatory cell infiltration. Organ penetration was highest in **liver, kidneys, and testes** (followed by ovaries and uterus).
- **Class-Specific Liabilities:** As a TZD PPARγ modulator, netoglitazone carries class risks of **fluid retention/edema, congestive heart failure exacerbation, weight gain, bone loss/osteoblast suppression**, and potential hepatobiliary stress (`PMID:21783946`).
- **Regimen Fit Rationale:** Chronic daily administration (`CHRONIC_DAILY_CANDIDATE`) is inappropriate given PPARγ endocrine/metabolic activation, bone/fluid-retention class risks, and absent human Phase 2 safety data. If wet-lab assays confirm sub-micromolar 15-PGDH inhibition, only **`INTERMITTENT_PULSE_ONLY`** dosing (e.g., short regenerative pulses) would be justifiable, pending human PK and safety verification.

---

### 6. Next Experimental Gates
1. **Biochemical validation:** Measure recombinant human `15-PGDH` (`P15428`) `IC50`/`Ki` and NAD+ competition kinetics.
2. **Human PK/safety retrieval or profiling:** Establish human hepatocyte stability, plasma protein binding (`fu`), hERG, and Caco-2 permeability to estimate unbound `Cmax` vs. 15-PGDH `IC50`.