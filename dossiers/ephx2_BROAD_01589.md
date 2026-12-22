# Tier 1 Primary Audit: Elinogrel (`BROAD_01589`) vs. Soluble Epoxide Hydrolase (`EPHX2`)

## 1. Executive Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing)*
- **Identity & Commercial Availability:** **Elinogrel** (PRT060128 / PRT-128; PubChem CID `16066663`; `CHEMBL2103828`, potassium salt `CHEMBL2105641`; CAS `936500-94-6`; MW `523.96 g/mol`, XLogP `3.9`, QED `0.3165`). **Not FDA/EMA-approved and not commercially available as an OTC or prescription drug**; clinical development was discontinued in 2012, and material is only available as a research chemical.

---

## 2. Computational Binding & PubMed Novelty
- **Target:** Human Bifunctional epoxide hydrolase 2 / sEH (`EPHX2`, `CHEMBL2409`, UniProt `P34913`).
- **Docking & MD Summary:** Consensus docking score `-11.183 kcal/mol` (`conf1: -11.198`, `conf2: -11.168 kcal/mol`), corresponding to a theoretical `Kd` of `~6.3 nM` (298 K) to `13.1 nM` (310 K). Low structural similarity to known ChEMBL sEH actives (`max_tanimoto = 0.2118`), forming `14` contacts (`5` polar) including active-site residues `ASP335_A`, `TRP336_A`, `MET339_A`, `PHE267_A`, `PHE381_A`, `GLN384_A`, `LEU408_A`, `LEU417_A`, `MET419_A`, and `LEU499_A`. MD confirms `STABLE_BINDER` (`RMSD = 1.121 Å`, interaction energy `-38.76 kcal/mol`), consistent with its acyl-sulfonamide/urea-like `-NH-C(=O)-NH-S(=O)2-` motif.
- **PubMed Novelty:** Out of `64` PubMed records mentioning elinogrel/PRT060128, **`0` publications link elinogrel to `EPHX2`, `sEH`, or epoxide hydrolase** (confirmed via NCBI PubMed query), indicating a genuinely novel *in silico* target hypothesis.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Primary On-Target Activity (Antiplatelet):** Elinogrel is a potent, direct-acting, reversible antagonist of the platelet **P2Y12 purinoceptor** (`CHEMBL2001`), with reported ChEMBL potency of **`Ki = 23.0 nM`** (`CHEMBL2169809`) and **`IC50 = 10.0 nM`** (`CHEMBL3797132`), and human platelet inhibition **`IC50 = 2810.0 nM`** (`CHEMBL2169809`).
- **Selectivity Conflict:** Because its primary antiplatelet potency (`Ki = 23.0 nM`, `IC50 = 10.0 nM`) is in the exact same low-nanomolar range as the predicted sEH affinity (`~6.3–13.1 nM`), it is pharmacologically impossible to engage `EPHX2` (`P34913`) systemically without inducing potent P2Y12 blockade and severe bleeding risk.

---

## 4. Human Pharmacokinetics & Unbound Cmax vs. Predicted Affinity
- **Absorption & Metabolism:** Elinogrel is active as the parent molecule (not a prodrug), circulating ~85% unchanged with ~15% N-demethylation, dual hepatobiliary and renal clearance, and a human terminal half-life (`t1/2`) of `~7–12 h` (`PMID: 20050853`, `PMID: 22619259`). Exact absolute oral bioavailability (`%F`) was not publicly disclosed prior to program termination.
- **Oral Exposure & Free Fraction:** Following a `50 mg` single oral dose of `[14C]`-elinogrel in humans, total plasma radioactivity `Cmax` reached **`3,895 ng eq/mL`** (`~7.43 µM` / `7,434 nM`). ChEMBL ADMET measurements (`CHEMBL612558`, `CHEMBL3301361`) report very high human **plasma protein binding (PPB) of `99.31%–99.58%`** (`fu = 0.0042–0.0069`).
- **Unbound Cmax Estimate:** At `50 mg` oral, estimated **unbound `Cmax` is `~31–51 nM`** (and higher at Phase 2 maintenance doses of `100–150 mg` BID tested in `NCT00751231`), which exceeds both P2Y12 `Ki` (`23 nM`) and predicted sEH `Kd` (`6.3–13.1 nM`), guaranteeing systemic antiplatelet activity at any sEH-relevant dose.

---

## 5. Clinical Safety & Discontinuation Evidence
- **Clinical Trial Status:** Of 3 registered trials, `NCT00751231` (Phase 2 INNOVATE-PCI, `n = 652`) completed, while `NCT00984113` (Phase 1 renal impairment PK) and `NCT00546260` (Phase 2 STEMI) were **TERMINATED**; overall development was discontinued in 2012.
- **INNOVATE-PCI Safety Signals (`PMID: 22647518`, `PMID: 22619259`):**
  1. **Bleeding Hazard:** TIMI combined bleeding was significantly increased vs. clopidogrel (`HR = 1.98`, 95% CI `1.10–3.57`), driven by bleeding requiring medical attention (`11.5%` [47/408] vs. `6.3%` [13/208]).
  2. **Hepatotoxicity (Transaminitis):** Serum **ALT/AST `>3× ULN`** occurred in **`4.4%` (`18/408`)** of elinogrel-treated patients vs. **`1.0%` (`2/208`)** on clopidogrel (a >4-fold excess, though no overt liver failure occurred during the short trial).
  3. **Dyspnea:** Observed in **`12.3%` (`50/408`)** vs. **`3.8%` (`8/208`)** on clopidogrel.
  4. **Cardiac Trend:** Non-significant excess in periprocedural MI (`OR = 1.59`, 95% CI `0.79–3.48`).

Given the unavoidable on-target P2Y12 bleeding liability (`Ki = 23 nM`), the `4.4%` ALT/AST `>3× ULN` hepatic transaminase signal, `12.3%` dyspnea incidence, discontinued development status, and lack of approved/OTC status, elinogrel is **rejected for clinical safety** (`REJECTED_CLINICAL_SAFETY`).