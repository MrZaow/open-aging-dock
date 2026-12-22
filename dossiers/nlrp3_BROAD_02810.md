# Tier 1 Primary Audit: MK-2295 / NGD-8243 (`nlrp3_BROAD_02810`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY`

---

## 1. Compound Identity & Pre-Fetch Verification
* **Query Structure (`BROAD_02810`):** `FC(F)(F)c1ccc(Nc2ncnc3cc(-c4ncccc4C(F)(F)F)ccc23)cc1` (`InChIKey: VTANGSDRFFLTSQ-UHFFFAOYSA-N`, `C21H12F6N4`, MW `434.34 g/mol`).
* **Verified Identifiers:** **PubChem CID `11247522`**, **ChEMBL `CHEMBL214796`** (**NGD-8243 / MK-2295 / MK-2295-005**), **CAS `573678-04-3`**, FDA UNII `K3S4K8ACHE`, Broad ID `BRD-K43316319-001-01-8`.
* **Pre-Fetch Discrepancy Note:** The automated PubChem name lookup for `"MK-2295"` returned CID `126961388` (CAS `1855897-95-8`, MW `586.7`), which corresponds to an unrelated chemical structure listed under "MK-2295 mesylate" in PubChem. All docking/MD inputs and ChEMBL pharmacology (`CHEMBL214796`, `max_phase = 2.0`) correspond to CID `11247522` (NGD-8243, CAS `573678-04-3`).
* **Commercial / OTC Availability:** Discontinued investigational drug (`max_phase = 2.0`). **Not FDA/EMA-approved and not available OTC**; sold strictly as a research chemical reagent (e.g., `HY-W517163`, `T9818`).

---

## 2. Computational Docking & MD vs. NLRP3 (`CHEMBL1741208` / UniProt `Q96P20`)
* **Docking & MD Profile:** Consensus Vina affinity `-9.758 kcal/mol` (`conf1 = -9.833`, `conf2 = -9.683 kcal/mol`), `max_tanimoto = 0.1707` (high scaffold novelty vs. known NLRP3 ligands), `13` protein contacts (`2` polar) involving NACHT-domain residues (`ALA227_A`, `ALA228_A`, `ARG578_A`, `ILE411_A`, `LEU628_A`, `PHE410_A`, `PRO352_A`, `THR439_A`, `THR524_A`, `TYR443_A`), and `STABLE_BINDER` MD behavior (`RMSD = 1.801 Å`, interaction energy `-20.05 kcal/mol`).
* **PubMed / EuropePMC Novelty:** **0 hits** connecting `MK-2295` or `NGD-8243` to `NLRP3` or `inflammasome` inhibition. There is no experimental evidence supporting direct NLRP3 binding or inflammasome suppression.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
* **Primary Mechanism of Action:** Potent, selective **human TRPV1 (vanilloid receptor) antagonist** (`CHEMBL4794`, `IC50 = 0.8–1.1 nM`; rat TRPV1 `CHEMBL5102`, `IC50 = 1.4 nM`) documented in `PMID: 16870426` (`CHEMBL1149508`), `PMID: 18662872` (`CHEMBL1156554`), `PMID: 20307063` (`CHEMBL1156178`), and `PMID: 21804597`.
* **Target-Selectivity Trap:** Because TRPV1 antagonism occurs at **~1 nM**, any systemic exposure capable of engaging a putative unvalidated off-target like NLRP3 will completely saturate TRPV1 channels in vivo.
* **Preclinical Safety Screens:** Low hERG liability in COS7 whole-cell electrophysiology (`CHEMBL240`: `8.0%` inhibition at `3 uM`; `PMID: 18662872`, `PMID: 20307063`) and minimal cytotoxicity in `HEK-293T` (`CHEMBL3706568`, growth rate `0.88–0.92`) and `U2OS` (`CHEMBL615023`, growth rate `0.82–0.94`) screens. No activity against `HDAC6` (`CHEMBL1865`).

---

## 4. ADME, Oral Bioavailability (%F), and Human PK/PD vs. Affinity
* **Physicochemical Profile:** `alogp = 6.47`, `PSA = 50.70 Å²`, `pKa = 4.54`, `QED = 0.3755` (`1` Ro5 violation), with **negligible aqueous solubility (`0.0 ug/mL` at pH 7.4; `16.0 ug/mL` in `0.1 N HCl`)** (`PMID: 18662872`, `PMID: 20307063`).
* **Rat PK (`2.0 mg/kg` PO, `PMID: 18662872`):** High systemic distribution (`Vdss = 13.0 L/kg`, `CL = 23.0 mL/min/kg`, `T1/2 = 8.0–8.1 hr`). Oral bioavailability is severely solubility-limited in conventional suspension (`0.5% methylcellulose / 0.1% triacetin`: **`%F = 8.0%`**, `Cmax = 29.93 nM`, `AUC = 121.0 ng·h/mL`, `Tmax = 3.0 hr`) unless formulated with surfactant (`2% TPGS`: `%F = 99.0%`, `Cmax = 232.54 nM`, `AUC = 1426.0 ng·h/mL`).
* **Human PK/PD:** Population PK/PD modeling across `~182` clinical subjects fit a 2-compartment model, linking total plasma concentration directly to TRPV1 target engagement: `EC50 = 57.9 nM` for capsaicin-induced dermal vasodilation (CIDV) and **`EC50 = 69.9 nM` for core body temperature (CBT) elevation**, rising to `EC50 = 267–292 nM` for impaired warmth perception and delayed hot-water hand withdrawal time (HWT). Exact unbound plasma `Cmax` and `%F` from `NCT00387140` (`N = 89`, results unposted) are undisclosed, though high lipophilicity (`alogp = 6.47`) implies very low unbound fraction ($f_u$).

---

## 5. Clinical Safety & Discontinuation Rationale
* **Clinical Trial Status:** Phase 2 postoperative dental pain trial **`NCT00387140`** (`MK-2295-005`, `N = 89`, excluding subjects with baseline temperature `≥37.5°C`) was completed without posted results, and **clinical development was discontinued** (`PMID: 22520471`).
* **Mechanism-Based Human Toxicity:** Systemic TRPV1 blockade by MK-2295 disrupts central/peripheral thermoregulation and nociceptive heat detection, causing **febrile hyperthermia (`EC50 = 69.9 nM`)** and **blunted noxious heat pain thresholds (`EC50 = 267–292 nM`)**, creating a serious risk of **inadvertent scalding and thermal burn injuries**.
* **Conclusion (`REJECTED_CLINICAL_SAFETY`):** Despite favorable in silico NLRP3 docking/MD stability and novelty (`0` NLRP3 publications), MK-2295 is unsuitable for either chronic daily or intermittent pulse aging regimens. Its `~1 nM` TRPV1 antagonism produces dose-limiting hyperthermia and burn-risk analgesia that already forced clinical discontinuation, compounded by extreme pH 7.4 insolubility (`0.0 ug/mL`) and unvalidated NLRP3 activity.