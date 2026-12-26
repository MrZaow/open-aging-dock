<!-- task_key=pk_cmax_audit:cd38_CHEMBL31478 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `CHEMBL31478` (CD38)

## 1. Candidate Overview & Regulatory Status
- **Candidate ID:** `cd38_CHEMBL31478` (`CHEMBL31478` / PubChem `CID 44279363`)
- **Chemical Name:** `2,5-di(piperidin-1-yl)-5H-chromeno[4,3-d]pyrimidine`
- **Formula / MW:** `C21H26N4O`, `350.47 g/mol`
- **SMILES:** `c1ccc2c(c1)OC(N1CCCCC1)c1cnc(N3CCCCC3)nc1-2`
- **Development Phase:** Preclinical / Catalog only (`max_phase: null`, `pref_name: null`, no CAS registry number in PubChem)
- **FDA / EMA Approval & Labels:** None. No approved human drug product, OTC supplement, or clinical formulation exists.

---

## 2. Human Dosing & Pharmacokinetic (PK) Audit

| PK Parameter | Verified Human Value | Evidence Source |
| :--- | :--- | :--- |
| **Typical Oral / Clinical Dose** | **None established** (untested in humans) | ChEMBL, PubMed, ClinicalTrials.gov |
| **Oral Bioavailability (`%F`)** | **Unknown / Not measured** | No human or animal PK studies in PubMed/ChEMBL |
| **Plasma Protein Binding (`fu`)** | **Unknown / Not measured** | No ADME/PK reports |
| **Peak Plasma `Cmax` (Total & Unbound)** | **Unknown / 0 nM documented** | No human dosing or PK records |
| **Half-Life (`t1/2`)** | **Unknown / Not measured** | No PK records |
| **BBB Penetration** | **Unknown / Not measured experimentally** | No CNS PK data |

### Physicochemical & Metabolic Context
- **Calculated Properties (ChEMBL / PubChem):** `ALogP = 4.01` (`XLogP = 3.7`), `TPSA = 41.49 Å²`, `HBD = 0`, `HBA = 5`, `Rotatable Bonds = 2`, `QED = 0.82`, `0` Lipinski Rule-of-5 violations.
- While these bulk properties fall within typical CNS/oral drug-like space (`TPSA < 90 Å²`, `MW < 400`, `HBD = 0`), the C5 substituent is an `O,N`-acetal (hemiaminal ether: `-O-CH(N1CCCCC1)-`) embedded in the `5H-chromeno[4,3-d]pyrimidine` ring, which raises uncharacterized risks for acid-catalyzed hydrolysis in gastric fluid and rapid CYP/esterase-independent clearance—none of which have been experimentally profiled.

---

## 3. Target Potency vs. Unbound Exposure & Preclinical Literature
- **Computational CD38 Signal:** Consensus docking `-10.761 kcal/mol`, MD verdict `STABLE_BINDER`.
- **Experimental CD38 Potency:** **None.** Zero biochemical or cellular CD38 (`IC50`/`Ki`/`Kd`) records exist in ChEMBL or PubMed (`pubmed_novelty: []`, `pubmed_pk_safety: []`).
- **Sole Literature Record (`PMID 11378363` / `CHEMBL1134079`):** *Bioorg Med Chem Lett* (2001), 11:1397 (`DOI: 10.1016/s0960-894x(01)00221-9`). The compound series was evaluated in *Cavia porcellus* (`CHEMBL369`) platelet-rich plasma aggregation assays induced by collagen (`CHEMBL760702` / `AID 158071`), ADP (`CHEMBL760547` / `AID 158072`), and arachidonic acid (`CHEMBL760546` / `AID 158075`), as well as *in vivo* anti-inflammatory/analgesic/antipyretic models.
  - For `CHEMBL31478`, maximum platelet aggregation inhibition was `< 50%` across all three agonists (`IC50` not calculable; `standard_value: null`).
  - The tested `2,5-cycloamino-5H-[1]benzopyrano[4,3-d]pyrimidines` were reported as ineffective *in vivo* in the anti-inflammatory/analgesic/antipyretic screens.
- **Exposure-Potency Comparison:** Cannot establish an unbound `Cmax / IC50` therapeutic margin because both human unbound `Cmax` and experimental CD38 `IC50` are unknown/unmeasured.

---

## 4. ClinicalTrials.gov Audit
- **Total Trials Found:** `0` (`clinical_trials_count: 0`).
- Direct ClinicalTrials.gov API v2 queries for `CHEMBL31478`, `benzopyrano pyrimidine`, and `chromeno pyrimidine` all returned `0` studies. No aging or age-related clinical trials exist.

---

## 5. Verdict & Rationale: `PK_LOW_EXPOSURE`
`CHEMBL31478` (`2,5-di(piperidin-1-yl)-5H-chromeno[4,3-d]pyrimidine`) is an early-stage catalog/medicinal chemistry compound from a single 2001 publication (`PMID 11378363`) with no CAS number, no FDA/EMA registration, `0` clinical trials, no experimental CD38 activity, and zero human or animal PK characterization (no established oral dose, `%F`, `fu`, `t1/2`, BBB data, or total/unbound `Cmax`). Without documented systemic exposure or even *in vitro* target validation, it cannot achieve verified chronic or pulsed unbound plasma exposure in humans and is classified as **`PK_LOW_EXPOSURE`**.