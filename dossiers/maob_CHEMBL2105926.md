# Primary Audit Dossier: Belaperidone (`CHEMBL2105926`) vs. Human MAO-B (`CHEMBL2039`)

## 1. Candidate & Target Identity
- **Compound:** Belaperidone (`CHEMBL2105926`, developmental code `LU-111995` / `LU111995`, PubChem CID `184841`, UNII `4DN0TK4892`)
- **Verified CAS Numbers:** `156862-51-0`, `208661-17-0`
- **Canonical SMILES:** `O=c1[nH]c2ccccc2c(=O)n1CCN1C[C@H]2C[C@H](c3ccc(F)cc3)[C@H]2C1`
- **Target:** Human Monoamine oxidase B (MAO-B, `CHEMBL2039`, UniProt `P27338`)
- **Physicochemical Profile:** MW `379.44` g/mol, `XLogP = 2.9` (`ALogP = 2.56`), `PSA = 58.10` Å², `HBD = 1`, `HBA = 4`, `4` rotatable bonds, `QED = 0.758`, `0` Lipinski Ro5 violations.
- **Commercial / Regulatory Status:** Discontinued Phase II investigational atypical antipsychotic (`max_phase = 2.0`, `dosed_ingredient = false`, `first_approval = null`, `clinical_trials_count = 0` in ClinicalTrials.gov). **Not approved** for prescription or OTC use; available solely as a specialty research chemical.

## 2. Structural Docking & PubMed Novelty
- **Docking Score & Interactions:** Predicted high-affinity binding (`consensus_kcal = -12.584 kcal/mol`; `conf1 = -12.036 kcal/mol`, `conf2 = -13.133 kcal/mol`) with `14` total contacts (`4` polar) spanning key MAO-B substrate/entrance cavity residues (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `PRO104_A`). No MD simulation data yet (`md_verdict = null`).
- **Chemical & Literature Novelty:** Low structural similarity to known ChEMBL MAO-B ligands (`max_tanimoto = 0.2059`). EuropePMC/PubMed literature search (`22` total hits for belaperidone / `LU-111995`) yielded **zero experimental or clinical studies** linking belaperidone to MAO-B (`P27338`) inhibition, senescence, or aging.

## 3. ChEMBL Pharmacology & Off-Target Liabilities
- **MAO-B Bioactivity Gap:** ChEMBL37 reports `0` quantitative `nM` activity records (`chembl_total_nM_records = 0`) and `0` annotated mechanisms for `CHEMBL2105926`. No experimental `IC50` or `Ki` against human MAO-B (`CHEMBL2039`) has been published.
- **Potent Primary CNS Off-Targets:** Peer-reviewed profiling (`PMID:16107943`, *IDrugs* 2000; `PMID:10411583`, *JPET* 1999) characterizes belaperidone (Knoll AG / Abbott) as a clozapine-like atypical antipsychotic with single-digit nanomolar antagonism at:
  - **5-HT₂ (5-HT₂A):** `Ki = 3.3 nM`
  - **Dopamine D₄:** `Ki = 3.1 nM`
  - **Dopamine D₂:** `Ki = 105 nM`
  - **Muscarinic receptors:** `Ki > 200 nM`
- In vivo in rats, cumulative doses (`0.128–32.768 mg/kg`) reversed quinpirole-induced suppression of substantia nigra dopaminergic firing (`ED50 = 1.66 mg/kg`, 2-fold more potent than clozapine without catalepsy; `PMID:16107943`) and modulated prepulse inhibition (`PMID:10411583`). Achieving systemic brain exposure for putative MAO-B modulation would strongly engage `5-HT2A` and `D4` receptors unless MAO-B affinity is sub-nanomolar.

## 4. Human Oral Bioavailability (%F), PK, and Exposure vs. Affinity
- **Human PK Data Missing:** Because clinical development was discontinued in Phase II trials initiated in Germany (`PMID:16107943`), **human oral bioavailability (`%F`), first-pass hepatic/gut extraction, clinical dose (mg/day), half-life, and unbound plasma `Cmax` are not publicly disclosed**.
- While oral absorption and CNS penetration are supported by physicochemical properties (`PSA = 58.10` Å², `XLogP = 2.9`) and oral canine dosing (`1–15 mg/kg p.o.`, `PMID:10381770`), unbound human `Cmax` cannot be benchmarked against predicted MAO-B affinity.

## 5. Clinical Safety & Electrophysiology
- **Regulatory Warnings:** `black_box_warning = 0` in ChEMBL (reflecting unapproved status rather than cleared safety). Human DILI, cytotoxicity, and carcinogenicity datasets are absent from public disclosures, and the exact reason for Phase II discontinuation is unpublished.
- **Cardiac Electrophysiology (`PMID:10381770`, *JPET* 1999):**
  - In conscious AV-block dogs (`1–15 mg/kg p.o.`), belaperidone prolonged the **QT interval by `5–8%`** and effective refractory period (**ERP by `5–12%`**, peaking `4 h` post-`10 mg/kg`), with increased `ERP/QT` ratio at `10–15 mg/kg`.
  - In vitro (`0.1–10 µM` / `1×10⁻⁷` to `1×10⁻⁵ M`), it caused reverse use-dependent APD prolongation in Purkinje fibers (max `+26%` at `1 µM`, `CL = 2000 ms`) and M cells (max at `3 µM`), inducing **early afterdepolarizations (EADs) in `50%` of M-cell preparations at `CL = 2000 ms`**, without triggered activity. The authors concluded it caused limited QT prolongation and was non-arrhythmogenic across physiological cycle lengths.

## 6. Verdict & Regimen Fit Classification
- **Overall Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable as a `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging candidate without major preclinical de-risking).
- **Rationale & Next Steps:** Belaperidone is a novel computational hit for MAO-B (`-12.584 kcal/mol`, `max_tanimoto = 0.2059`) with zero published MAO-B/aging literature, but it lacks experimental MAO-B `IC50`/`Ki` validation and all human PK (`%F`, `Cmax`, Phase II safety/dose). Its potent nanomolar `5-HT2A` (`Ki = 3.3 nM`) and `D4` (`Ki = 3.1 nM`) antipsychotic antagonism plus canine QT prolongation (`5–8%`) and bradycardic M-cell EADs (`1–3 µM`) preclude empirical geroprotective use. Required gating experiments: (1) recombinant human MAO-B (`P27338`) vs. MAO-A biochemical `IC50` assay and (2) MD stability (`100 ns`) of the docked pose before considering any structural optimization away from `5-HT2A`/`D4` and hERG/QT liabilities.