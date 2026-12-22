# Primary Audit: BOLMANTALATE (`CHEMBL2104237`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)

---

## 1. Candidate Identity, CAS & Commercial Status
- **Compound:** Bolmantalate (19-nortestosterone 17β-adamantoate; nandrolone adamantoate; developmental code `LY-38851`)
- **Identifiers:** `CHEMBL2104237` | PubChem `CID 11954312` | CAS `1491-81-2`
- **Physicochemical Profile:** `C29H40O3`, MW `436.64 g/mol`, ChEMBL ALogP `6.26` (PubChem XLogP `5.8`), PSA `43.37 Å²`, QED `0.4801`, 1 Lipinski Ro5 violation.
- **Commercial / OTC Availability:** **Not approved, never commercialized, and not available OTC.** Synthesized by Eli Lilly (~1965) and listed in ChEMBL at `max_phase: 2.0` with `oral: false`, `parenteral: false`, `topical: false`, `indication_class: null`, and `clinical_trials_count: 0` on ClinicalTrials.gov. It is an unmarketed experimental anabolic-androgenic steroid (AAS) ester and a prohibited anabolic agent class under anti-doping rules.

---

## 2. Target Validation, Docking & PubMed Novelty
- **Target:** Human Bifunctional epoxide hydrolase 2 (`EPHX2` / sEH; `CHEMBL2409`, UniProt `P34913`), which has `3,544` IC50 records in ChEMBL (e.g., `CHEMBL67521` IC50 = `140.0 nM`; `CHEMBL68172` IC50 = `100.0 nM`).
- **Docking & Structural Rationale:** Consensus score `-11.224 kcal/mol` (`conf1 = -11.784 kcal/mol`, `conf2 = -10.663 kcal/mol`), `10` contacts (`2` polar) engaging `ASP335_A`, `TYR383_A`, `TYR466_A`, `GLN384_A`, `LEU408_A`, `LEU417_A`, `LEU499_A`, `MET419_A`, `TRP336_A`, and `TRP525_A`. Fingerprint similarity to known `EPHX2` ligands is low (`max_tanimoto = 0.2466`).
- **Novelty & Pharmacology Gap:** PubMed queries for `bolmantalate` and `bolmantalate AND (EPHX2 OR "epoxide hydrolase")` returned **0 articles**, and ChEMBL holds **0 bioactivity records** (`chembl_total_nM_records: 0`), **0 mechanisms**, and **0 drug indications** for `CHEMBL2104237`. While the 17β-adamantane-1-carboxylate ester group mimics lipophilic adamantyl motifs used in bona fide sEH inhibitors (`PMID:29803731`, `PMID:29310082`), bolmantalate is an AAS ester prodrug rather than an experimentally validated `EPHX2` inhibitor (no measured `IC50` or `Ki`).

---

## 3. Oral Bioavailability (%F), First-Pass Metabolism & Exposure vs. Affinity
- **Oral %F & Prodrug Liability:** Unestablished in humans and expected to be very poor (`oral: false` in ChEMBL). Unmodified nandrolone lacks 17α-alkylation and undergoes extensive gastrointestinal and hepatic first-pass metabolism; bolmantalate was engineered as a lipophilic depot ester (ALogP `6.26`) for **intramuscular (IM) injection**, not oral delivery.
- **Unbound Plasma $C_{\max}$ vs. Predicted Affinity:** Systemic carboxylesterases hydrolyze 17β-steroid esters in vivo to release **nandrolone** plus adamantane-1-carboxylic acid. No human oral `Cmax` or clinical PK parameters exist for intact bolmantalate, and rapid ester cleavage means intact compound exposure at cytosolic/peroxisomal `EPHX2` (`P34913`) is expected to be negligible relative to sub-micromolar engagement requirements—while releasing a potent androgenic metabolite.

---

## 4. Clinical Safety Assessment
- **Endocrine & Cardiovascular Toxicity (Disqualifying):** As a nandrolone prodrug ester activating the androgen receptor (AR), chronic or repeated exposure carries classic AAS toxicities: **hypothalamic-pituitary-testicular (HPT) axis suppression**, hypogonadism, virilization/androgenic effects, adverse lipid remodeling/cardiovascular risk, fluid retention, and potential hepatic stress.
- **Missing Safety Package:** No human clinical trial safety data (`0` trials), no ChEMBL off-target/hERG/DILI profiling, and extreme lipophilicity (`ALogP = 6.26`).
- **Conclusion:** Despite an attractive docking score driven by the bulky adamantyl ester, bolmantalate is an unapproved, non-oral anabolic steroid prodrug with severe endocrine off-target liability and zero verified `EPHX2` `IC50`/`Ki` activity, warranting immediate **`REJECTED_CLINICAL_SAFETY`** classification.