<!-- task_key=red_team_audit:nlrp3_CHEMBL11988 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `nlrp3_CHEMBL11988`

### 1. Executive Summary & Challenge to `prior_verdict` (`PROMISING_NOVEL`)
`CHEMBL11988` (InChIKey `DCDFECYBRFGHIX-UHFFFAOYSA-N`; PubChem `CID 10994144`; BindingDB `BDBM50474012`) should **not** receive additional GPU MD compute as a `PROMISING_NOVEL` candidate until wet-lab counter-screening and synthesis feasibility are resolved.

The `prior_reason` overstates off-target safety in three critical ways:
1. **"No `<1 uM` ChEMBL off-targets" is an artifact of missing testing, not proven selectivity.** In ChEMBL (`CHEMBL1135733`, PMID `11855989`), `CHEMBL11988` has only **one** measured datapoint—rat cardiac `ABCC9`/SUR2A (`CHEMBL3244`, assay `CHEMBL883640`, `pKD = 5.25`, $K_d = 5.62\text{ }\mu\text{M}$)—while rat vascular SUR2B (`CHEMBL808828`) is explicitly **`NT` (not tested)**, and human **SUR1 (`ABCC8`)**, **SUR2A/2B**, **hERG**, and functional vasodilation assays were never recorded for this analog. *(Note: the pre-fetched `chembl_total_nM_records: 0` missed this record solely because ChEMBL stores it as `standard_type: "pKD"` with `standard_units: null`.)*
2. **Bifunctional $K_{\text{ATP}}$ Chimera Architecture.** Structurally (`1-cyclohexyl-3-[2,2-dimethyl-4-(2-oxo-1-pyridinyl)chromen-6-yl]sulfonylurea`), `CHEMBL11988` fuses the 4-pyridone-2,2-dimethylchromene core of the $K_{\text{ATP}}$-channel opener **bimakalim** with a **cyclohexylsulfonylurea** tail characteristic of **glibenclamide/glipizide** ($K_{\text{ATP}}$ blockers and weak NLRP3 inhibitors). Across the 27-compound series in PMID `11855989` (Salamon et al., *J Med Chem* 2002; DOI `10.1021/jm010999g`), `pKD` spans `5.08–8.55` and rat aortic/tracheal relaxation `pEC50` spans `5.68–8.76` / `4.99–8.01` with **no significant organ selectivity** across $K_{\text{ATP}}$ tissues.
3. **False `"Catalog"` Status.** Despite `"phase": "Catalog"`, `CHEMBL11988` has **no CAS number** and **no commercial vendor entries** in UniChem (only ChEMBL `src_id 1`, PubChem `src_id 22`, and BindingDB `src_id 31`), making procurement a custom-synthesis project rather than a catalog pull.

---

### 2. PubMed Novelty & Target Validation Gap
- **Novelty Verified:** A PubMed search for `NLRP3` with `(chromene OR benzopyran)` and `sulfonylurea` returned **0 hits**, and `CHEMBL11988` has **0** NLRP3 bioactivity records and **0** clinical trials (`clinical_trials_count: 0`).
- **Translational Caveat:** Novelty here equals **zero experimental SAR** on NLRP3. Docking (`-9.845 kcal/mol`) and a single MD run (`1.407 Å`, `-41.41 kcal/mol`) cannot distinguish nanomolar NACHT ATPase inhibition from micromolar or inactive binding, especially because the bulky 4-(2-oxopyridin-1-yl)-2,2-dimethylchromene substituent differs markedly from optimized tricyclic/diarylsulfonylurea NLRP3 scaffolds (e.g., MCC950).

---

### 3. Oral %F, Unbound $C_{\max}$ vs $\text{IC}_{50}$ Realism & BBB
- **Physicochemical Profile:** Formula `C23H27N3O5S`, MW `457.55`, `alogp 3.23` (PubChem `xlogp 3.5`), `HBD 2`, `HBA 6` (ChEMBL) / `5` (PubChem), `PSA 106.50 Å²` (PubChem `TPSA 113 Å²`), `4` rotatable bonds, `QED 0.73`, `0` Lipinski Ro5 violations.
- **PK / Exposure Realism:** Oral absorption is plausible (`Ro5 = 0`, `MW < 500`, `alogp 3.23`), **but** acidic sulfonylureas typically exhibit **high plasma protein binding** ($f_{u,p}$ often $\le 0.01\text{–}0.02$). To maintain unbound plasma $C_{\max,u} \ge \text{IC}_{50}$ at realistic oral doses without eroding the margin against SUR2A ($K_d = 5.62\text{ }\mu\text{M}$) and potential SUR1/SUR2B binding, `CHEMBL11988` must achieve **cellular NLRP3 $\text{IC}_{50} \le 50\text{ nM}$** (>100-fold selectivity window). If its true NLRP3 $\text{IC}_{50}$ is $\ge 0.5\text{–}1\text{ }\mu\text{M}$ (like glyburide), its therapeutic window collapses.
- **BBB Penetration:** With `PSA/TPSA 106.5–113 Å²`, `2 HBD`, `MW 457.55`, and anionic sulfonylurea ionization at physiological pH, passive CNS entry is **unfavorable** and subject to active efflux. Suitable primarily for peripheral, not CNS, aging indications unless active CNS uptake is demonstrated.

---

### 4. Chronic vs Pulse Regimen Safety Risks
- **Class DILI Liability (High Priority):** Sulfonylurea NLRP3 inhibitors carry a well-documented clinical **drug-induced liver injury (DILI)** hazard—**MCC950 (CRID3 / CP-456,773)** was halted in Phase II for elevated liver transaminases, and next-generation sulfonylurea NLRP3 inhibitors (e.g., **GDC-2394**) also encountered clinical hepatotoxicity signals.
- **Chromene Reactive Metabolite Alert:** The unsubstituted C3=C4 alkene of the **2,2-dimethyl-2H-chromene** ring (`CC1(C)C=C(...)`) is a classic structural alert for **CYP-mediated 3,4-epoxidation** and covalent protein/GSH adduct formation, exacerbating DILI risk under **chronic** daily administration.
- **On-Target & $K_{\text{ATP}}$ Off-Target Risks:**
  - **SUR1 (`ABCC8`):** Untested. Engagement of pancreatic $\beta$-cell Kir6.2/SUR1 risks **insulin release and severe hypoglycemia** (the limiting toxicity of glyburide at NLRP3-relevant exposures).
  - **SUR2A / SUR2B (`ABCC9`):** Rat SUR2A $K_d = 5.62\text{ }\mu\text{M}$; rat SUR2B `NT`. Depending on opener vs blocker functional mode, vascular/cardiac $K_{\text{ATP}}$ modulation risks **hypotension, reflex tachycardia, or impaired ischemic preconditioning**.
  - **hERG:** Untested; moderate lipophilicity (`alogp 3.23–3.5`) warrants patch-clamp profiling despite the acidic sulfonylurea.
  - **On-target NLRP3:** Chronic systemic IL-1$\beta$/IL-18 suppression increases opportunistic bacterial/fungal infection risk, favoring **intermittent/pulse** rather than continuous maximal suppression in aging populations.

---

### 5. CAS / Vendor Access
- **CAS:** None indexed in ChEMBL or PubChem (`CID 10994144`).
- **Commercial Availability:** **Not available off-the-shelf** in UniChem-linked vendor catalogs (only ChEMBL, PubChem, BindingDB). Requires **custom synthesis** (2–4 steps from 2,2-dimethyl-2H-chromene sulfonyl intermediates + cyclohexylurea/isocyanate).

---

### 6. Decision Gate (Before Further GPU MD Compute)
Do **not** spend further GPU MD resources until custom synthesis + a targeted Tier-1 counter-screen establishes:
1. **NLRP3 Potency:** Human PBMC/THP-1 IL-1$\beta$ $\text{IC}_{50} \le 50\text{ nM}$ + direct NACHT binding.
2. **$K_{\text{ATP}}$ Selectivity:** Human SUR1, SUR2A, and SUR2B radioligand/FLIPR $\text{IC}_{50} / K_i > 10\text{ }\mu\text{M}$ ($>100\times$ window) + functional insulin secretion / vascular ring check.
3. **Safety & PK:** Primary human hepatocyte viability + GSH-trapping (checking chromene 3,4-epoxide adducts), hERG $\text{IC}_{50} > 10\text{ }\mu\text{M}$, and plasma $f_{u,p}$ + mouse PK.