<!-- task_key=deep_red_team:rock2_CHEMBL6068426:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 6 Red-Team Audit: DELOCAMTEN (`CHEMBL6068426`) on ROCK2 (`CHEMBL2973`)

**Verdict:** `PATENT_BLOCK` (with severe clinical-safety & target-mismatch downgrade risk; Regimen classification: **`REJECTED_CLINICAL_SAFETY`** for unmonitored ROCK2/aging repurposing)

---

## 1. Identity & Mechanism Mismatch
- **Compound:** Delocamten (`CHEMBL6068426`; PubChem CID `146586175`; CAS `2417411-02-8`; development codes **`MYK-224`**, **`BMS-986435`**; DrugBank `DB21711`; KEGG `D12949`; UNII `IE5886BN8T`).
- **True Primary Target:** Orally active, selective **cardiac myosin inhibitor** discovered by MyoKardia and developed by **Bristol Myers Squibb (BMS)** for obstructive hypertrophic cardiomyopathy (oHCM) and heart failure with preserved ejection fraction (HFpEF).
- **ROCK2 (`CHEMBL2973`) Evidence:** **Zero** experimental evidence of ROCK2 inhibition. ChEMBL records `0` nM bioactivity entries and `0` mechanism entries for `CHEMBL6068426`. In silico docking/MD yielded a consensus score of `-9.955 kcal/mol` (`MARGINAL_BINDER`), which provides no compelling rationale to overcome potent on-target cardiac myosin pharmacology.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior Art
- **Active Composition-of-Matter Patent Block:** Delocamten is a proprietary Phase 2 clinical asset of Bristol Myers Squibb (ex-MyoKardia). Its tetrahydropyran-substituted tetrahydropyrido[2,3-d]pyrimidine-2,4-dione scaffold is claimed in MyoKardia's international patent family **`WO2020092208A1`** (*"Tetrahydropyran (thp)-substituted bicyclic-pyrimidinedione compounds"*) and subsequent U.S. patent filings (e.g., **`US20250282779`** referenced in PubChem CID `146586175` synonyms).
- **Generic / Expiry Status:** Unapproved (`first_approval: null`, ChEMBL `max_phase: 2.0`). Core patent protection from the 2020 PCT priority extends into the ~2040 horizon. No FTO exists for clinical translation or commercialization without BMS licensing.
- **PubMed Novelty Check:** `0` PubMed/EuropePMC publications link delocamten (`MYK-224` / `BMS-986435`) to `ROCK2` inhibition or geroscience/aging modulation. All 14 EuropePMC records (e.g., PMID `40867543`, `41127363`, `39347697`) address cardiac myosin inhibition in HCM and HFpEF.

---

## 3. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto)
- **Similarity Query Result:** A ChEMBL structure similarity search (`>= 70%` Tanimoto on `Cc1ccc(F)c([C@@H]2Nc3[nH]c(=O)n(C4CCOCC4)c(=O)c3C[C@@H]2F)c1`) returned **`1` molecule (`CHEMBL6068426` itself at 100%)**.
- **Selectivity Risk:** Because no close analogs (`>= 0.70` Tanimoto) are curated in ChEMBL, there is zero public kinase-panel SAR to support ROCK2 selectivity or rule out off-target liabilities. Conversely, primary cardiac myosin engagement is clinically validated and dose-limiting.

---

## 4. Clinical PK, Oral Bioavailability & Trial Landscape
Although `0` trials appear under the newer USAN name `delocamten`, **9 ClinicalTrials.gov studies** are registered under **`MYK-224` / `BMS-986435`**:
- **Phase 2:**
  - `NCT06122779` (`ACTIVE_NOT_RECRUITING`, BMS): Phase 2a randomized safety/tolerability/PK study in HFpEF.
  - `NCT05556343` (`TERMINATED` — *"Business objectives have changed"*): Phase 2a oHCM pilot study (monotherapy/combination).
- **Phase 1 PK / Formulation / Special Populations:**
  - `NCT05405543` (`COMPLETED`, SAD/MAD), `NCT05686096` (`COMPLETED`, ADME), `NCT06476821` (`COMPLETED`, single-dose PK/PD), `NCT06577259` (`COMPLETED`, relative BA of formulations), `NCT07226817` (`RECRUITING`, relative BA & food effect), `NCT07248839` (`COMPLETED`, hepatic impairment PK), and `NCT05304533` (`COMPLETED`, DDI with itraconazole and verapamil).
- **Oral Bioavailability & Unbound Cmax Check:**
  - Physicochemical properties are oral-favorable (MW `377.4`, XLogP `2.3`, PSA `76.12`, HBD `2`, HBA `5`, rotatable bonds `2`, `0` Lipinski violations, QED `0.84`), and BMS administers it orally as a tablet without requiring liposomal/phytosome/sublingual delivery.
  - However, **human %F and unbound plasma Cmax are undisclosed** in public ChEMBL/ClinicalTrials records, precluding quantitative exposure-vs-ROCK2-affinity comparison.
  - Active food-effect/formulation (`NCT07226817`, `NCT06577259`), hepatic impairment (`NCT07248839`), and itraconazole/verapamil DDI (`NCT05304533`) studies indicate **CYP3A/P-gp-mediated metabolic clearance and formulation-sensitive absorption**.

---

## 5. Safety, Toxicity (AMES/hERG/DILI) & Counter-Screen Requirements
- **Primary-Target Toxicity (Major Red Flag):** Cardiac myosin inhibitors suppress myocardial cross-bridge cycling and cause dose-dependent **negative inotropy / LVEF reduction**, risking systolic heart failure in normal hearts (the class liability underlying mavacamten's REMS; trials of `MYK-224` require baseline LVEF `>= 60%` and serial core-lab echocardiography).
- **Preclinical Tox Gaps:** No public AMES mutagenicity, hERG IC50, QT prolongation, or DILI datasets are available in ChEMBL/PubMed for `CHEMBL6068426`.
- **Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** for chronic or intermittent aging/ROCK2 use without cardiac monitoring—even transient supra-therapeutic exposure risks acute LVEF depression and CYP3A4-driven drug interactions.
- **Required Counter-Screens (if ever pursued strictly as a tool probe):**
  1. Biochemical `ROCK2` (`CHEMBL2973`) vs `ROCK1` IC50 and full kinome panel.
  2. Counter-screen against **cardiac myosin ATPase** (to quantify safety margin vs negative inotropy).
  3. Standard AMES, hERG patch-clamp, and primary human hepatocyte DILI panel.

---

## 6. Lab & OTC Access
- **CAS:** `2417411-02-8`.
- **Commercial Availability:** Strictly a **research-use-only (RUO) chemical** from specialty biochemical vendors (e.g., MedChemExpress `HY-172424`). **Not approved, not generic, and not available OTC.**