<!-- task_key=pk_cmax_audit:15pgdh_GRAS_62217 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: BETA-NAPHTHYL ANTHRANILATE (`15pgdh_GRAS_62217`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Candidate & Regulatory Profile
- **Candidate:** `BETA-NAPHTHYL ANTHRANILATE` (2-naphthyl anthranilate; naphthalen-2-yl 2-aminobenzoate)
- **Identifiers:** `GRAS_62217` | PubChem CID `62217` | ChEMBL `CHEMBL3185451` | CAS `63449-68-3` | FEMA `2767` (FDA Substances Added to Food, GRAS `3`) | JECFA `1544` | EU FLAVIS `09.801` (FGE.84; Reg. (EU) 872/2012)
- **SMILES:** `Nc1ccccc1C(=O)Oc1ccc2ccccc2c1` (PubChem: `C1=CC=C2C=C(C=CC2=C1)OC(=O)C3=CC=CC=C3N`)
- **Physicochemical Properties:** MW `263.29` g/mol (ChEMBL `263.30`), `XLogP 4.5` (ChEMBL `ALogP 3.64`), `PSA 52.32 Å²`, HBD `1`, HBA `3`, Rotatable bonds `3` (ChEMBL `2`), Ro5 violations `0`, QED `0.44`. Practically insoluble in water; soluble in ethanol.
- **Target & In Silico Score:** `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)` (`15pgdh`); docking `consensus_kcal = -10.133`, `md_verdict = null`.

## 2. Human Oral Dosing, Bioavailability (%F), Plasma Cmax & BBB Penetration
| Parameter | Finding | Evidence / Basis |
| :--- | :--- | :--- |
| **Clinical / OTC Regimen** | **None (not a drug or OTC supplement)** | ChEMBL `CHEMBL3185451` (`max_phase: null`, `dosed_ingredient: false`, `first_approval: null`). Authorized solely as a trace food flavoring agent (JECFA `1544`, FEMA `2767`, FLAVIS `09.801`) and fragrance ingredient (RIFM, `PMID: 32640363`). |
| **Oral Bioavailability (`%F`)** | **Unmeasured in humans (expected negligible for intact ester)** | No FDA/EMA drug label or human PK study exists. As an aryl ester of anthranilic acid and 2-naphthol, it is susceptible to rapid carboxylesterase/esterase hydrolysis in the GI tract, liver, and plasma into anthranilic acid and 2-naphthol. |
| **Protein Binding (`fu`)** | **Unmeasured** | No human plasma protein binding data reported (`XLogP 4.5` predicts high nonspecific binding if intact). |
| **Human `Cmax` (Total & Unbound)** | **Unmeasured (trace/negligible at dietary exposure)** | Zero PubMed PK studies; JECFA `1544` cleared it only at trace flavoring intake under TTC/MSDI thresholds (*no safety concern at current intake levels as a flavouring agent*). |
| **Half-life (`t1/2`) & Clearance** | **Unmeasured in humans** | Rapid metabolic ester cleavage to anthranilic acid + 2-naphthol followed by urinary/biliary conjugation and excretion. |
| **BBB Penetration** | **Unmeasured (poor intact CNS sustainability)** | While `MW 263.29` and `PSA 52.32 Å²` permit passive permeation in principle, rapid systemic esterase hydrolysis and high lipophilicity (`XLogP 4.5`) preclude sustained intact parent brain exposure. |

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **Potency vs. Unbound `Cmax`:** `CHEMBL3185451` has **0** curated ChEMBL bioactivity records, and no biochemical or cellular `15-PGDH` `IC50` exists for beta-naphthyl anthranilate (the `-10.133 kcal/mol` consensus score is purely computational). For context, validated small-molecule 15-PGDH inhibitors such as **SW033291** achieve biochemical `IC50 ~1.5 nM` (`Ki ~0.1 nM`, non-competitive vs. PGE2). With no clinical dosing regimen, unmeasured `%F`/`fu`, rapid first-pass aryl-ester hydrolysis, and trace flavoring-only intake, systemic unbound parent `Cmax,u` cannot be verified to reach nanomolar or sub-micromolar target engagement.
- **ClinicalTrials.gov:** `0` trials found (`clinical_trials_count: 0`, verified via ClinicalTrials.gov API v2 for `naphthyl anthranilate`). No aging or age-related clinical trials exist.

## 4. Safety & Off-Target Liabilities Blocking Dose Escalation
Although JECFA `1544` and RIFM (`PMID: 32640363`) consider trace flavoring/fragrance exposure acceptable under low-intake TTC limits, pharmacological dose escalation to force systemic `15-PGDH` exposure is blocked by major safety liabilities:
1. **Stoichiometric 2-Naphthol Release:** Hydrolysis liberates equimolar **2-naphthol** (alongside anthranilic acid), raising systemic/renal/hematologic toxicity concerns at milligram-to-gram oral doses.
2. **PubChem / Tox21 qHTS Alerts (`CID 62217`, `124/645` active assays):**
   - **Genotoxicity / DNA damage:** Active in HEK293 **ATAD5** (`Q96QE3`) genotoxicity assays (`AID 651632`: `5.45 µM`; `AID 720516`: `7.13 µM`) and DT40 DNA damage assays (`AID 2283923`: `58.7 µM`; `AID 2283922`: `69.9 µM`).
   - **Endocrine & Epigenetic Off-Targets:** Potent **RAR** agonism (`AID 1159553`: `0.193 µM`; `AID 2283745`: `0.365 µM`), **ERα** agonism (`AID 1259383`: `2.17 µM`; `AID 743079`: `4.33 µM`), **HDAC** inhibition (`AID 2283860`: `6.94 µM`; `AID 1259364`: `8.63 µM`), **AhR** (`AID 743085`: `27.3 µM`) and **PXR** (`AID 1346982`: `27.3 µM`) activation.
   - **CYP Inhibition & Mitochondrial Stress:** CYP1A2 (`AID 2284393`: `12.55 µM`), CYP2C9 (`AID 2284391`: `17.44 µM`), CYP2C19 (`AID 2284395`: `23.26 µM`), and mitochondrial membrane potential disruption (`AID 720635`: `61.13 µM`).

## 5. Conclusion
`BETA-NAPHTHYL ANTHRANILATE` (`GRAS_62217`) receives verdict **`PK_LOW_EXPOSURE`**: it has no therapeutic oral dosing regimen, zero human PK/clinical trial data, unmeasured `%F`/`Cmax`/`fu`/BBB exposure, and rapid aryl-ester hydrolysis to 2-naphthol and anthranilic acid, while Tox21 genotoxicity (`5.45 µM`) and nuclear-receptor off-targets (`0.19–4.3 µM`) preclude high-dose oral repurposing.