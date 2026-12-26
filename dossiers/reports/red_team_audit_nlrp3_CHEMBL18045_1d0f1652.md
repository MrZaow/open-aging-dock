<!-- task_key=red_team_audit:nlrp3_CHEMBL18045 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `nlrp3_CHEMBL18045` (`CHEMBL18045`)

**Verdict:** `DOWNGRADE_RISK` (Halt additional GPU MD compute; downgrade from `PROMISING_NOVEL`).

---

### 1. Challenge to `prior_verdict` & `prior_reason`
The prior rationale claims `CHEMBL18045` is a novel NLRP3 `STABLE_BINDER` (`-9.38 kcal/mol`, `md_rmsd_mean_A = 1.243 Å`, `ALogP 2.75`, `QED 0.78`, `PAINS 0`) *"with safe CysLT1 (78% inhib)"*. Two core premises fail under primary-source verification:

1. **Inverted Interpretation of CysLT1 Data:** `CHEMBL18045` (PubChem `CID 14548122`, InChIKey `AYFGPFPEBKQVCU-UHFFFAOYSA-N`, `2,2-dioxo-7-(quinolin-2-ylmethoxy)-1H-2lambda6,1-benzothiazin-4-one`) is **not** cleared for CysLT1 off-target liability. Its sole ChEMBL records come from a 1989 Wyeth leukotriene D4 (LTD4) antagonist study (Musser *et al.*, *J Med Chem* 1989, 32(6):1176–83; PMID `2498516`, DOI `10.1021/jm00126a006`, ChEMBL document `CHEMBL1124479`). Assay `CHEMBL685980` (target `CHEMBL2094254`, Cysteinyl leukotriene receptor; PubChem `AID 76252`) shows **78.0% inhibition** of LTD4-induced bronchoconstriction in guinea pig at **25 mg/kg intraduodenal** (and `62.0%` against ovalbumin-induced bronchoconstriction at `50 mg/kg` intraduodenal in `CHEMBL684322`). Far from being "safe," 78% inhibition reflects **potent in vivo CysLT1/LTD4 antagonism**—the molecule's original primary pharmacology.
2. **Severe Oral Bioavailability Failure Already Observed In Vivo:** In the same paper (`CHEMBL680882`, PubChem `AID 76255`), **peroral (PO) dosing at 50 mg/kg** in the identical guinea pig LTD4 bronchoconstriction model dropped inhibition from **78.0% (25 mg/kg intraduodenal) to 3.0% (50 mg/kg PO)**. Despite passing Ro5 (`0` violations, `MW 354.39`, `ALogP 2.75`, `XLogP 2.2`, `HBD 1`, `HBA 5–6`, `TPSA 85.36–93.7 Å²`), the compound fails orally in vivo.

---

### 2. PubMed Novelty & Experimental Evidence Gap
- **NLRP3 Evidence:** Zero experimental link. `pubmed_novelty` is empty, `clinical_trials_count = 0`, and `chembl_total_nM_records = 0` (no `IC50`, `Ki`, `Kd`, or `pKB` data exist for `CHEMBL18045` on NLRP3 or any target).
- **Pharmacological Confounding Risk:** In Musser *et al.* (PMID `2498516`), structurally related `(quinolin-2-ylmethoxy)` sulfonamides (e.g., Wy-48,252, Wy-48,090) also inhibited 5-lipoxygenase and cyclooxygenase in rat PMNs (`0.23–11.9 µM`). Moreover, CysLT1 antagonism itself can attenuate downstream inflammasome/IL-1β signaling in cellular systems. Testing `CHEMBL18045` in standard macrophage NLRP3 assays risks a **phenotypic false positive** mediated by CysLT1/eicosanoid modulation rather than direct NLRP3 NACHT binding.

---

### 3. PK Realism: Oral %F & Unbound Plasma $C_{\max}$ vs. $\text{IC}_{50}$
- **Unrealistic Oral Exposure:** The 25-fold+ collapse in *in vivo* efficacy between intraduodenal (`78%` at `25 mg/kg`) and oral (`3.0%` at `50 mg/kg`) administration points to poor gastric stability, dissolution-limited absorption, or high first-pass clearance of the cyclic 1H-2,1-benzothiazin-4(3H)-one-2,2-dioxide (`O=C1CS(=O)(=O)Nc2...`) and quinolin-2-ylmethoxy ether core.
- **No Anchor Potency:** Without a single measured nM/µM $\text{IC}_{50}$ against NLRP3 (`0` nM records) and with near-zero oral pharmacodynamic activity at `50 mg/kg PO`, achieving unbound plasma $C_{\max}$ above any plausible NLRP3 $\text{IC}_{50}$ via oral dosing is unsupported without major medicinal-chemistry redesign or salt/prodrug work.

---

### 4. Chronic vs. Pulse Safety, BBB, and Procurement Access
- **Safety & Off-Target Risks:** `pubmed_pk_safety` is empty—there are **no** hERG, Ames, cytotoxicity, CYP, or DILI data for `CHEMBL18045`. Chronic systemic dosing faces (i) **potent CysLT1 antagonism** (a class carrying well-known neuropsychiatric safety liabilities), (ii) potential **5-LOX/COX cross-reactivity** seen in the 1989 Wyeth series, and (iii) **on-target NLRP3 immunosuppression risk** (impaired IL-1β/IL-18 host defense under chronic blockade, favoring pulse/acute regimens if ever validated).
- **BBB Permeability:** Moderate-high polar surface area (`TPSA 93.7 Å²` in PubChem; `85.36 Å²` in ChEMBL) plus an ionizable cyclic sulfonamide/acyl-sulfonamide NH (`HBD 1`) makes strong passive BBB penetration unlikely, limiting CNS/neuroinflammation utility.
- **CAS & Vendor Access ("Catalog" Discrepancy):** `pubchem_cas` is empty (`[]`), PubChem `CID 14548122` lists **no Chemical Vendors**, **no Patents**, and only one synonym (`CHEMBL18045` across SIDs `90317449`, `103182028`, `502352460`). ChEMBL similarity search at `≥70%` returns `0` analogs. Treating `CHEMBL18045` as an easy `"Catalog"` purchase is inaccurate—it is an archival 1989 synthesis intermediate likely requiring custom synthesis.

---

### 5. Recommendation Before Any Further Compute
Do **not** spend further GPU MD compute on `CHEMBL18045`. Only reconsider if:
1. Commercial availability is independently confirmed from a verified vendor quote (given missing CAS/PubChem vendor links), **and**
2. Wet-lab gating demonstrates **direct, CysLT1-independent NLRP3 binding/inhibition** (e.g., cell-free ATPase/SPR/CETSA or CysLT1-KO THP-1 IL-1β assay) alongside **CysLT1 functional $\text{IC}_{50}$**, **hERG**, and **gastric stability / Caco-2** profiling.