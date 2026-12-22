# Tier 1 Primary Audit: TAMERIDONE (`CHEMBL2104760`) on ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Novelty
* **Target:** Rho-associated protein kinase 2 (**ROCK2**; `CHEMBL2973`, UniProt `O75116`, EC `2.7.11.39`), a canonical aging/senescence-associated serine/threonine kinase (62 PubMed records for `ROCK2 AND (aging OR senescence)`).
* **Candidate:** **Tameridone** (`CHEMBL2104760`, Janssen research code `R 51 163` / `R51163`, CAS `102144-78-5`, PubChem CID `71304`), a 1,3-dimethylxanthine (theophylline)–ethyl–4-(1H-indol-3-yl)piperidine derivative (`C22H26N6O2`, MW `406.49` g/mol, `alogp` `1.79` / `XLogP` `1.9`, `PSA` `80.85` Å², `QED` `0.5604`, 0 Lipinski Ro5 violations).
* **Novelty vs. Target:** **Complete novelty (unvalidated).** Zero (`0`) PubMed publications (`pubmed_novelty: []`) and zero (`0`) ChEMBL bioactivity records (`chembl_total_nM_records: 0`; `total_count: 0` across all activity endpoints) connect Tameridone (`CHEMBL2104760`) to ROCK2 (`CHEMBL2973`) or aging/senescence. Structural novelty vs. known ROCK2 actives is high (`max_tanimoto: 0.1881`).
* **Structural Docking Profile:** Strong consensus docking score (`-10.075 kcal/mol`; `conf1: -10.07 kcal/mol`, `conf2: -10.08 kcal/mol`) with `7` binding-pocket contacts (`2` polar), engaging canonical ROCK2 ATP-binding hinge residues **`GLU170_A`** and **`MET172_A`** alongside **`ILE98_A`**, **`VAL106_A`**, **`ALA119_A`**, **`LEU221_A`**, and **`PHE384_A`**. However, molecular dynamics (`md_verdict: null`) and biochemical potency (`IC50`/`Ki` in `nM`/`uM`) have not been determined.

---

## 2. ChEMBL Pharmacology & Off-Target Landscape
* **ChEMBL Annotation:** Annotated in ChEMBL as `max_phase: 2.0` (`first_approval: null`, `dosed_ingredient: false`, `atc_classifications: []`), with `0` curated mechanism-of-action rows (`mechanisms: []`) and `0` quantitative `IC50`/`Ki` records (`chembl_total_nM_records: 0`).
* **Established Literature Pharmacology:** Tameridone (`R 51 163`) was developed by Janssen Pharmaceutica in the mid-1980s as a **veterinary sedative and anxiolytic** (`PMID:3806779`), characterized in pharmacological literature as a **serotonin `5-HT2` (`S2`) receptor antagonist**. No experimental `IC50`/`Ki` data against human `ROCK2` (`O75116`), `ROCK1`, `5-HT2` isoforms, dopamine receptors, phosphodiesterases, or adenosine receptors are available in ChEMBL or PubMed.

---

## 3. Human Oral Bioavailability, PK & Exposure vs. Predicted Affinity
* **Human Clinical Trials & PK:** `0` trials on ClinicalTrials.gov (`clinical_trials_count: 0`) and `0` human PK/safety records in PubMed (`pubmed_pk_safety: []`). Human oral bioavailability (`%F`), gut/hepatic first-pass extraction, plasma protein binding (`fu`), human unbound plasma `Cmax`, and elimination half-life are **completely uncharacterized**.
* **Animal Parenteral Dosing:** All peer-reviewed PK/PD evidence derives from **parenteral (IV/IM) veterinary administration** in ruminants:
  * **Cattle (`PMID:3806779`):** `0.05 mg/kg` IV and `0.10–0.15 mg/kg` IM produced prominent sedation within `10–15 min` lasting `>= 60 min`; caesarean-section sedation used `0.018–0.05 mg/kg` IV and `0.075–0.10 mg/kg` IM.
  * **Wild ruminants (`PMID:1602574`, `PMID:2023310`, `PMID:7563422`):** Tested at `0.1–0.3 mg/kg` in plains bison/wapiti and `0.4 mg/kg` in bull moose.
* **Cmax vs. Affinity Gap:** Because both human unbound `Cmax` (`nM`/`uM`) and experimental ROCK2 `IC50`/`Ki` (`nM`/`uM`) are absent, a target-engagement therapeutic window cannot be computed. Moreover, potent mammalian CNS sedation occurs at microgram-to-sub-milligram per kg parenteral doses (`0.018–0.15 mg/kg`), making it unlikely that high systemic unbound `Cmax` (`uM` range) could be achieved safely without profound CNS/monoaminergic off-target toxicity.

---

## 4. Clinical Safety, Commercial Status & Regimen Classification
* **Safety Signals & Liabilities:**
  * ChEMBL lists `black_box_warning: 0`, and no human DILI, carcinogenicity, endocrine toxicity, or hERG patch-clamp `IC50` data exist in PubMed/ChEMBL.
  * **In vivo mammalian liabilities:** Veterinary studies documented **ataxia and sternal/lateral recumbency** in male plains bison, **paradoxical hyperactivity, aggressiveness, and milling** in wapiti, **increased respiratory rate** (`PMID:1602574`), and **prolonged suppression of dry-matter food intake (`P < 0.05`) lasting at least 1 week** after `0.4 mg/kg` in moose (`PMID:2023310`).
  * **Structural/class risk:** The basic tertiary piperidine–indole motif (`4-(1H-indol-3-yl)piperidine` linked to a dimethylxanthine) resembles monoaminergic psychotropics that carry unquantified **hERG / QTc** and CNS sedative liabilities without preclinical cardiac electrophysiology testing.
* **CAS & Commercial Availability:** Verified CAS **`102144-78-5`** (PubChem CID `71304`). Tameridone is a **discontinued historical veterinary research compound**—it is **not** an approved human drug, **not** available OTC, and only obtainable as an analytical/research chemical.
* **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (disqualified as both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` for human repurposing under current evidence due to discontinued veterinary sedative status, acute CNS/behavioral/anorectic effects in mammals, and total absence of human oral `%F`, `Cmax`, hERG, and Phase 1 safety data). Overall Tier 1 audit verdict: **`UNCERTAIN_NEEDS_DATA`** pending biochemical ROCK2 `IC50`/`Ki` (`nM`), MD verification, and hERG/safety-pharmacology profiling if pursued strictly as an early-stage chemical probe.