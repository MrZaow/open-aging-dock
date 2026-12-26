<!-- task_key=red_team_audit:nlrp3_BROAD_03442 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Piketoprofen (`nlrp3_BROAD_03442` / `BROAD_03442`)

**Verdict:** `DOWNGRADE_RISK` (challenging prior `UNCERTAIN_NEEDS_DATA` — halt additional GPU MD compute)

### Executive Challenge to Prior Verdict
While piketoprofen (`CAS 60576-13-8`, `CHEMBL2106966`, PubChem `CID 68801`, ATC `M02AA28`) shows a favorable computational pose (`consensus_kcal = -9.778`, `md_verdict = STABLE_BINDER`, `md_rmsd_mean_A = 2.211` Å) and `0` direct PubMed NLRP3 publications, **additional MD compute is unwarranted and misleading**. Red-team literature mining uncovered a critical mechanistic hazard: **dexketoprofen**—the `(S)`-carboxylic acid parent scaffold released upon amide hydrolysis of piketoprofen—was recently shown to bind the **NLRP3 NACHT domain and *enhance* (not inhibit) NLRP3 ATPase activity, IL-1β release, and macrophage cell death** (`PMID: 40987978`, Oct 2025). Combined with zero human oral PK data, strictly topical clinical approval (*Calmatel* / *Picalm*), low-micromolar CYP3A4/CYP2C9 antagonism, benzophenone photoallergy, and systemic COX-1/2 liability, piketoprofen should be **downgraded** rather than advanced in MD.

---

### 1. PubMed Novelty & Scaffold Direction-of-Effect Risk
- **Direct novelty:** PubMed contains only **8 total publications** mentioning `piketoprofen` (`PMID: 36180835`, `34592918`, `18186752`, `15725293`, `15552721`, `11016682`, `7774201`, `3487466`) and **0 hits** for `piketoprofen` + `NLRP3`/inflammasome.
- **Critical red-team counter-evidence (`PMID: 40987978`):** Piketoprofen is 2-(3-benzoylphenyl)-N-(4-methylpyridin-2-yl)propanamide—the 4-methyl-2-pyridyl amide derivative of ketoprofen. In human macrophages stimulated with LPS + ATP or nigericin, **(S)-ketoprofen (dexketoprofen) bound the NLRP3 NACHT domain, stimulated ATP hydrolysis, and amplified IL-1β secretion and cell death** (attenuated by MCC950). Therefore:
  1. Stable NACHT docking/MD (`-9.778 kcal/mol`, `2.211` Å RMSD) **cannot distinguish NLRP3 inhibition from NLRP3 activation**.
  2. Any *in vivo* metabolic amide hydrolysis of piketoprofen to ketoprofen risks **activating** the target rather than suppressing inflammaging.

---

### 2. Oral Bioavailability, Metabolism & Delivery Check
- **Route restriction:** Approved/marketed strictly as a **topical** NSAID cream/gel/aerosol (*Calmatel*, *Picalm*); ChEMBL (`CHEMBL2106966`) explicitly flags `oral: False`.
- **Missing human oral PK:** `clinical_trials_count = 0`. No human oral `%F`, first-pass amide hydrolysis rate, glucuronidation/sulfation clearance, or unbound plasma `Cmax` exist in PubMed (the only PK study is rabbit percutaneous absorption with surfactants, `PMID: 3487466`).
- **Physicochemical & CYP profile:** `MW = 344.41`, `XLogP = 4.2` (`ALogP = 4.36`), `PSA = 59.06` Å², `HBD = 1`, `HBA = 3`, `RotatableBondCount = 5` (0 Lipinski Ro5 violations, but practically water-insoluble lipophilic oil). Oral use would require solubilized/lipid formulation and faces uncharacterized first-pass amide cleavage to ketoprofen plus CYP-mediated metabolism.

---

### 3. Clinical PK / Dose Realism vs. Predicted Affinity
- Because piketoprofen has **no approved oral dose and no human systemic PK**, there is no valid human unbound `Cmax` to compare against a putative sub-micromolar NLRP3 `IC50` (not yet experimentally measured).
- **PubChem BioAssay off-target potencies (`CID 68801`, 80 assay records):**
  - **CYP3A4 antagonism:** Active, `8.49 µM` (`AID 1645841`)
  - **CYP2C9 antagonism:** Active, `10.68 µM` (`AID 1645842`)
  - **CYP3A7 antagonism:** Active, `19.95 µM` (`AID 1963596`)
  - **Cell viability (MV4-11):** Active, `23.11 µM` (`AID 1963824`)
  - **ChEMBL (`CHEMBL2106966`):** Weak/inconsistent HDAC6 inhibition (`39.14%` commercial substrate vs. `3.29%` custom substrate); inactive against SARS-CoV-2 (`0.09–13.52%` at `10 µM`).
- Any systemic plasma concentration reaching `~8–20 µM` to engage low-micromolar targets would immediately trigger **CYP2C9/CYP3A4 drug-drug interactions** and off-target cytotoxicity.

---

### 4. Regimen & Safety Fit
- **Classification:** **`REJECTED_CLINICAL_SAFETY`** for chronic daily systemic aging/NLRP3 therapy (even intermittent pulse dosing is unsupported without oral PK and negative-vs-positive NLRP3 proof).
- **Key safety liabilities:**
  1. **Photoallergy / Dermatitis:** High clinical incidence of allergic and photoallergic contact dermatitis (`PMID: 7774201`, `11016682`, `15725293`, `18186752` consort photocontact dermatitis) caused by its UV-absorbing benzophenone core, with documented photopatch cross-reactivity to ketoprofen/dexketoprofen (`PMID: 15552721`).
  2. **Systemic NSAID / COX toxicity:** Systemic exposure or hydrolysis to ketoprofen carries classic COX-1/COX-2 gastrointestinal bleeding, renal impairment, and cardiovascular risks unsuitable for chronic geroprotection.
  3. **CYP3A4/CYP2C9 inhibition** (`8.49–10.68 µM`) and **potential NLRP3 enhancement** (`PMID: 40987978`).

---

### 5. Lab & OTC Access
- **CAS:** `60576-13-8` | **PubChem CID:** `68801` | **ChEMBL:** `CHEMBL2106966`.
- **Availability:** Marketed in select EU countries (e.g., Spain) only as topical *Calmatel* / *Picalm*; **not** an oral OTC generic. Research-grade solid is commercially available from chemical vendors (e.g., MedChemExpress, Sigma-Aldrich/TargetMol).
- **Conditional de-risking gate (only if retained as a tool scaffold):** Before any further MD, run a wet-lab **NLRP3 ATPase + LPS/nigericin IL-1β counter-screen** (confirming inhibition rather than dexketoprofen-like *activation*) alongside **COX-1/2 selectivity** and **human hepatocyte/plasma amide stability** assays.