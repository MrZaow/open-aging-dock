<!-- task_key=pk_cmax_audit:nnmt_GRAS_23669609 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical PK Audit: Sodium Mono- and Dimethyl Naphthalene Sulfonates (`nnmt_GRAS_23669609`)

## 1. Candidate & Regulatory Classification
- **Candidate ID / Mol ID:** `nnmt_GRAS_23669609` / `GRAS_23669609`
- **Target:** Nicotinamide N-methyltransferase (NNMT)
- **Docking / MD:** Consensus score `-8.935 kcal/mol` (`STABLE_BINDER`)
- **Evaluated Structure (SMILES):** `Cc1ccc2ccccc2c1S(=O)(=O)[O-]` (methylnaphthalene sulfonate anion)
- **Regulatory Reality vs. Screening Tag:** Although tagged as `OTC/Nutra` (`GRAS_23669609`) in the screening set, **sodium mono- and dimethyl naphthalene sulfonates** (specified MW 245–260) are **not** a marketed oral nutraceutical, supplement, or clinical drug. Under U.S. FDA regulations, they are authorized strictly as industrial surfactants/wetting agents and secondary direct/indirect food processing aids:
  - **21 CFR § 172.824:** Permitted up to **250 ppm** in sodium carbonate crystallization (for potable water treatment) and up to **0.1% w/w** as an anticaking agent in sodium nitrite (for cured fish/meat).
  - **21 CFR § 173.300:** Permitted as a washing/peeling aid (lye/steam/scald vacuum peeling) for fruits and vegetables.

---

## 2. Human Dosing, Oral Bioavailability (%F), Plasma Cmax & BBB Penetration
- **Human Oral / OTC / Clinical Dosing Regimen:** **None established.** Human exposure is limited to incidental trace dietary residues from processing-aid applications.
- **Published Human PK (`%F`, `Cmax`, `fu`, `t1/2`):** **No data available** (`pubmed_pk_safety: []`, `pubchem_error: HTTP 404`, and targeted literature/FDA docket searches confirm no published human $C_{max}$, oral bioavailability `%F`, plasma protein binding `fu`, or elimination half-life).
- **Physicochemical & ADME Assessment:**
  - The molecule contains a strongly acidic, permanently ionized sulfonate moiety (`-SO3-`) at physiological pH (low pKa, high polar surface area).
  - **Oral Bioavailability (`%F`):** Expected to be **very low** via passive transcellular diffusion across the gastrointestinal epithelium; small-molecule aryl sulfonates consistently exhibit poor membrane permeability.
  - **Peak Plasma `Cmax` (Total & Unbound):** **Unmeasured / effectively negligible** under authorized trace food-processing exposure.
  - **Clearance & Metabolism:** Systemically absorbed aryl sulfonate fractions resist cytochrome P450 ring epoxidation (relative to unsubstituted naphthalene) due to the electron-withdrawing sulfonate group and undergo rapid renal/biliary excretion unchanged.
  - **BBB Penetration:** **Negligible.** A permanently ionized aromatic sulfonate anion is expected to be excluded by the blood-brain barrier absent active carrier transport.

---

## 3. Target Potency vs. Unbound Human Exposure & ClinicalTrials.gov Check
- **Predicted NNMT Potency:** A consensus binding energy of `-8.935 kcal/mol` corresponds heuristically to sub-micromolar to low-micromolar affinity ($K_d \sim 0.3\text{--}1\,\mu\text{M}$ before typical docking overestimation; plausible biochemical $\text{IC}_{50} \approx 0.3\text{--}10\,\mu\text{M}$).
- **Exposure–Potency Margin:** Even accounting for potential high-affinity binding to NNMT, unbound human plasma $C_{max}$ under real-world dietary/FDA-regulated exposure falls orders of magnitude below the $\mu\text{M}$ range required for target engagement, and CNS/BBB exposure would be negligible.
- **ClinicalTrials.gov Audit:** `clinical_trials_count: 0`. Web verification confirms **no registered or active human clinical trials** evaluating naphthalene sulfonates or naphthalene-sulfonate-derived NNMT inhibitors for aging or metabolic indications.

---

## 4. Safety Considerations & Formulation Workarounds
- **Safety / Toxicology Gaps:** Regulatory safety relies on trace-exposure thresholds rather than clinical pharmacology. Related monosulfonated naphthalene derivatives carry GHS skin and serious eye irritation hazards (and respiratory irritation from dust/mists). Structural hydrocarbon analogues (1- and 2-methylnaphthalene, which lack the detoxifying/polar sulfonate group) have rodent oral $\text{LD}_{50} \approx 4,050\text{ mg/kg}$, oral NOAEL $\sim 100\text{ mg/kg/day}$, and EPA/ATSDR reference values of $0.07\text{--}0.6\text{ mg/kg/day}$. Direct oral repurposing of the industrial surfactant mixture would require dedicated GLP repeat-dose toxicology and pure single-isomer characterization.
- **Formulation / Medicinal Chemistry Workarounds:** Reaching systemic micromolar unbound exposure would require **prodrug masking** of the sulfonate (e.g., metabolically labile sulfonate esters or sulfonamide bioisosteres) or **permeation-enhancing / ion-pair lipid formulations** to overcome poor GI passive permeability.

---

## 5. Verdict
**`PK_LOW_EXPOSURE`** — No established human oral dosing regimen exists (industrial surfactant/FDA 21 CFR 172.824 & 173.300 processing aid only), human `%F` and `Cmax` are unmeasured, and the permanently ionized sulfonate structure severely restricts passive oral absorption and BBB penetration relative to the likely $\sim 0.3\text{--}10\,\mu\text{M}$ NNMT target potency.