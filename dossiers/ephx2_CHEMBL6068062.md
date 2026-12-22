## Tier 1 Primary Audit: Nacresertib (`CHEMBL6068062`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

### 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(conditional; investigational Phase 2 candidate, not suitable for chronic daily OTC geroprotection without human PK disclosure and EPHX2 enzymatic validation)*

---

### 2. Target Validation & Literature Novelty
- **Target:** Human Bifunctional Epoxide Hydrolase 2 (`EPHX2` / sEH, `CHEMBL2409`, UniProt `P34913`). Inhibition of sEH preserves anti-inflammatory, ER-stress-resolving epoxyeicosatrienoic acids (EETs) and is implicated in cardiovascular and inflammaging protection (`PMID:43101376`).
- **Novelty:** **Complete literature and database novelty** for `EPHX2` repurposing. PubMed returns **0** publications for `nacresertib`, ChEMBL returns **0** bioactivity records (`chembl_total_nM_records = 0`) and **0** mechanism entries for `CHEMBL6068062`, and no prior links exist between Nacresertib and `EPHX2`.
- **Docking & Structural Profile:**
  - **Consensus Affinity:** `-11.416 kcal/mol` (`conf1 = -11.405 kcal/mol`, `conf2 = -11.427 kcal/mol`), with `13` total contacts (`3` polar).
  - **Pocket Engagement:** Contacts `ASP335_A`, `TRP336_A`, `TRP525_A`, `GLN384_A`, `MET419_A`, `LEU408_A`, `LEU499_A`, `SER412_A`, `PHE267_A`, and `PRO268_A` (including the catalytic nucleophile `ASP335` and oxyanion/hydrophobic pocket residues of `P34913`).
  - **Novelty & Drug-Likeness:** `max_tanimoto = 0.2195` (structurally distinct from known ChEMBL EPHX2 ligands); `QED = 0.5081`, `MW = 410.47 g/mol` (`C22H26N4O4`), `0` Lipinski Ro5 violations, `XLogP = 1.8` (`ALogP = 3.11`), `TPSA = 103.32 Å²`, `HBA = 6`, `HBD = 2`, `4` rotatable bonds. MD stability has not yet been evaluated (`md_verdict = null`).

---

### 3. Known Pharmacology & Off-Target Risk
- **Primary Target:** Nacresertib (INN; codes `MY-004`, `ABBV-848`; patent `WO2021057785` Compound 001; `GTPL13502`; `BDBM803667`) is an **oral selective ATP-competitive IRAK4 inhibitor** developed by AbbVie for autoimmune diseases, with reported biochemical `IC50 = 6.0 nM` against IRAK4 and `>500-fold` selectivity over IRAK1.
- **Implication for Repurposing:** Primary potency in the single-digit `nM` range against IRAK4 blocks TLR/IL-1R MyD88-dependent innate immune signaling. Unless Nacresertib exhibits comparable low-`nM` `IC50` / `Ki` against `EPHX2` (`P34913`), doses required for off-target sEH inhibition could cause unintended innate immunosuppression.

---

### 4. Human Oral Bioavailability, PK & Exposure Gap
- **Clinical Oral Formulations:** Administered as an **oral tablet** across 4 AbbVie-sponsored clinical studies:
  - `NCT07566130` (Phase 1 SAD/MAD in healthy adults, `COMPLETED`)
  - `NCT07600762` (Phase 1 SAD in healthy Japanese adults, `COMPLETED`)
  - `NCT07649954` (Phase 1 itraconazole drug-drug interaction study, `COMPLETED`)
  - `NCT06972446` (Phase 2 in moderate-to-severe Rheumatoid Arthritis, `RECRUITING`)
- **Critical PK Data Gap:** None of the completed Phase 1 trials have posted results (`hasResults = False`), and no peer-reviewed papers disclose quantitative human oral bioavailability (`%F`), clinical mg doses, plasma protein binding (`fu`), or unbound plasma `Cmax`. While oral absorption is sufficient for Phase 2 progression, unbound `Cmax` vs. EPHX2 `IC50`/`Ki` cannot be computed. Furthermore, `NCT07649954` indicates potential **CYP3A-mediated DDI/first-pass metabolism** liability.

---

### 5. Clinical Safety & Commercial Availability
- **Safety Profile:** `black_box_warning = 0` in ChEMBL (`max_phase = 2.0`, `first_approval = null`). Completion of three Phase 1 studies (including MAD and itraconazole DDI) and ongoing Phase 2 recruitment (`NCT06972446`) suggest acceptable short-term human tolerability without overt hERG or acute DILI flags reported publicly. However, long-term safety, cytotoxicity, carcinogenicity, and infection risk from chronic IRAK4 inhibition remain unpublished.
- **CAS & Commercial Availability:** Verified **CAS `2629977-59-7`** (PubChem `CID 156710490`, UNII `MB3QBD4BE7`). **Not approved and not available OTC**; commercially sold only as a research-grade reagent (e.g., MedChemExpress `HY-159847`).

---

### 6. Next Steps Required
1. Run molecular dynamics (MD) simulation on the `CHEMBL6068062`–`P34913` (`ASP335`/`TRP336`) pose to verify binding stability.
2. Perform cell-free recombinant human `EPHX2` (`P34913`) enzymatic `IC50`/`Ki` and IRAK4 counter-screen assays.
3. Monitor `NCT07566130` and `NCT06972446` readouts for disclosed human `%F`, unbound `Cmax`, and infectious adverse event rates.