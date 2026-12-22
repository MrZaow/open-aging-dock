## Tier 1 Primary Audit: Xilmenolone (`CHEMBL6067964`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

### 1. Compound Identity & Commercial / Regulatory Status
- **Identifiers:** Xilmenolone (`CHEMBL6067964`; PubChem `CID 139407748`; CAS `2368807-26-3`; FDA UNII `6B3TGU8JKY`; NCIt `C190360`; DrugBank `DB21540`; WHO INN List `127`).
- **Chemical Structure & Properties:** Synthetic 19-norpregnane neuroactive steroid (`C26H37N3O2`, MW `423.6 Da`, `XLogP = 5.1`, `3` rotatable bonds, `QED = 0.7711`), *1-(3α-hydroxy-3β,15β-dimethyl-20-oxo-19-nor-5β-pregnan-21-yl)-1H-pyrazole-3-carbonitrile*.
- **Originator & Availability:** Patented by Jiangsu Hansoh Pharmaceutical Group / Shanghai Hansoh Biomedical (`US-12590118-B2`, `US-12139508-B2`, `EP-3750908-A1`). Listed in ChEMBL as `Phase 2` (`max_phase = 2.0`, `first_approval = null`), with `0` indexed records on ClinicalTrials.gov under "Xilmenolone". **Not approved and not commercially available OTC**; available only as a laboratory reference reagent (e.g., MedChemExpress `HY-147421`, `CS-0564167`).

---

### 2. Target Novelty & In Silico Binding Assessment (`EPHX2` / `UniProt:P34913`)
- **PubMed Novelty:** PubMed queries return **`0` publications** for `xilmenolone` and **`0` publications** linking Xilmenolone (or CAS `2368807-26-3`) to `EPHX2` (`UniProt:P34913`). By contrast, `EPHX2` / soluble epoxide hydrolase inhibition is implicated in aging and cellular senescence biology—including EET preservation against granulosa cell senescence via PI3K/AKT/mTOR (`PMID:40827571`), dermal extracellular matrix degradation in skin aging (`PMID:41006344`), and vascular epoxide signaling (`PMID:37236764`).
- **Docking & Chemical Novelty:** Consensus docking score is **`-11.097 kcal/mol`** (`conf1 = -11.592`, `conf2 = -10.602 kcal/mol`) with `14` contacts (`4` polar) engaging catalytic pocket residues (`ASP335_A`, `TRP336_A`, `PHE381_A`, `GLN384_A`, `LEU408_A`, `LEU417_A`, `MET419_A`, `ASP496_A`, `PHE497_A`, `LEU499_A`). Structural similarity to known `CHEMBL2409` inhibitors is very low (`max_tanimoto = 0.1724`), lacking the canonical urea/amide sEH pharmacophore.
- **Validation Gap:** ChEMBL contains **`0` biochemical activity records** (`nM`) for Xilmenolone against `CHEMBL2409` or any other target (`chembl_total_nM_records = 0`), and molecular dynamics verification is not yet run (`md_verdict = null`).

---

### 3. Pharmacology, Off-Target Liability & Pharmacokinetics
- **Primary Pharmacology (`GABAA` Receptor):** PubChem BioAssay **`AID 2284485`** (from `US12590118-B2`) demonstrates potent binding to the `GABAA` receptor (`UniProt:P62813`, `GeneID:29705`) with **`IC50 = 0.0082 uM` (`8.2 nM`)**. Xilmenolone functions as a potent neuroactive steroid `GABAA` positive allosteric modulator (PAM), structurally related to 19-norpregnane cyanopyrazoles.
- **Human Oral Bioavailability (`%F`) & Unbound `Cmax`:** ChEMBL route flags are unpopulated (`oral: false`, `parenteral: false`, `topical: false`), and **no human `%F`, hepatic first-pass clearance, plasma protein binding (`fu`), clinical dosing, or unbound plasma `Cmax` values** are publicly disclosed in PubMed, ChEMBL, or ClinicalTrials.gov. With `XLogP = 5.1`, high lipophilicity typically predicts low unbound fraction (`fu`) and substantial CYP-mediated hepatic metabolism. Critically, even if systemic exposure were achieved, **free plasma `Cmax` cannot be benchmarked against unverified `EPHX2` affinity** and would directly drive `8.2 nM` `GABAA` receptor engagement.

---

### 4. Clinical Safety & Regimen Fit Classification
- **Safety Profile & Gaps:** ChEMBL records `black_box_warning = 0` and `withdrawn_flag = false`, but no human toxicology, hERG, DILI, or Phase 1/2 adverse-event datasets are publicly available (`clinical_trials_count = 0`). At the class/mechanism level, **`8.2 nM` `GABAA` PAM potency (`AID 2284485`) poses a major CNS depressant liability** (somnolence, sedation, dizziness, ataxia, cognitive impairment, and elevated fall risk in older adults).
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** for chronic daily geroprotective dosing (and unsupported for **`INTERMITTENT_PULSE_ONLY`** due to absent human PK/safety data and lack of confirmed `EPHX2` inhibition). Neither `CHRONIC_DAILY_CANDIDATE` nor human clinical translation is viable unless biochemical `EPHX2` `IC50`/`Ki` is experimentally proven to show substantial selectivity over `8.2 nM` `GABAA` activation.

---

### 5. Verdict & Next Experimental Gates
- **Overall Tier 1 Verdict:** `UNCERTAIN_NEEDS_DATA` — Although docking against `EPHX2` (`CHEMBL2409`) is structurally novel (`max_tanimoto = 0.1724`, `-11.097 kcal/mol`) with zero PubMed overlap, there is **no experimental `EPHX2` biochemical data**, **no MD simulation**, **no public human PK (`%F`, unbound `Cmax`) or clinical safety data**, and a **confirmed `8.2 nM` `GABAA` off-target/primary liability (`AID 2284485`)**.
- **Required Go/No-Go Gates:** (1) Run MD stability simulation on the `CHEMBL2409` docked pose; (2) Measure direct human `EPHX2` (`UniProt:P34913`) enzymatic `IC50`/`Ki`; (3) Disclose/measure human `%F`, `fu`, and unbound `Cmax` to confirm whether an `EPHX2` window exists below the `8.2 nM` `GABAA` sedation threshold.