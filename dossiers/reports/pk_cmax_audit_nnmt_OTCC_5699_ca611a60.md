<!-- task_key=pk_cmax_audit:nnmt_OTCC_5699 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical PK & Exposure Audit: Xanthurenic Acid (`nnmt_OTCC_5699`)

**Candidate:** Xanthurenic acid (`OTCC_5699`, PubChem CID `5699`, ChEMBL `CHEMBL312535`, HMDB `HMDB0000881`, CAS `59-00-7` / `67283-71-0`)  
**Target:** Nicotinamide *N*-methyltransferase (`NNMT`)  
**In Silico Context:** Consensus docking `-8.944 kcal/mol` (`STABLE_BINDER`); MW `205.17 g/mol`, XLogP `0.9`, 1 rotatable bond; SMILES `O=C(O)c1cc(=O)c2cccc(O)c2[nH]1`.  
**Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Dosing Regimen & Oral Bioavailability (`%F`)
- **No FDA/EMA Label or OTC Dosing:** Despite `OTC/Nutra` library categorization, xanthurenic acid (XA) is an endogenous tryptophan-kynurenine pathway catabolite (synthesized from 3-hydroxykynurenine via PLP-dependent kynurenine aminotransferase), not an approved therapeutic or standardized human oral supplement.
- **Oral Bioavailability (`%F`):** **Not established in humans.** No human exogenous oral pharmacokinetic (PK) or absolute bioavailability studies exist; clinical exposure manipulations are indirect (e.g., oral L-tryptophan loading tests for functional vitamin B6 deficiency, PMID `133325`, `25974692`).

---

## 2. Human Plasma `Cmax`, Protein Binding (`fu`), Clearance & BBB Penetration
| PK Parameter | Value / Evidence | Source |
| :--- | :--- | :--- |
| **Exogenous Oral `Cmax`** | **Unknown / Not established** (no human oral dosing PK) | PubMed / ClinicalTrials |
| **Basal Total Plasma/Serum** | **22–170 nmol/L (0.022–0.17 µM)** reference range (typical fasting healthy baseline ~3–50 nM by LC-MS/MS) | `HMDB0000881` / Serum Metabolome |
| **Plasma Protein Binding (`fu`)** | Quantitative human `fu` **not reported**; binds reversibly to **serum albumin** at primary/secondary sites (displaces albumin-bound tryptophan/warfarin in uremic plasma) | PMID `4015686` |
| **Unbound Plasma Exposure** | **`< 22–170 nM`** (sub-100 nM physiological baseline given albumin binding) | Derived from basal total & albumin binding |
| **Half-Life (`t1/2`) & Renal Clearance** | Human `t1/2` **not established**. Cleared renally via proximal tubular organic anion transporters **OAT1 (SLC22A6)** and **OAT3 (SLC22A8)**; XA also inhibits OAT1/OAT3 (`IC50` range across Trp metabolites: 5.41–121 µM OAT1, 0.31–9.50 µM OAT3) | PMID `42134511` |
| **BBB / CNS Penetration** | **Carrier-mediated BBB transport** + local CNS synthesis; low-nM human CSF levels, micromolar regional rodent brain levels, and systemic-to-CNS mGlu2/3 pharmacology in mice | PMID `18182052`, `26643205` |

---

## 3. Target Potency Comparison & Safety Liabilities
- **Unbound Exposure vs. Target Potency:** No experimental `IC50` or `Ki` for XA against human **NNMT** is reported in ChEMBL (`CHEMBL312535`) or PubMed. Known ChEMBL bioactivities for XA are predominantly weak/micromolar (`KDM4E` potency 10.0–17.8 µM, `TDP1` 12.6 µM, `KDM4A` 28.2 µM, `VGLUT3` `Ki` = 190 µM; OATP1B1/1B3 inhibition at screening concentrations). Even assuming a sub-micromolar to low-micromolar biochemical potency on NNMT, physiological unbound human plasma concentrations (`< 0.022–0.17 µM`) are insufficient to sustain target engagement without an established, safe oral dosing regimen.
- **Safety / Off-Target Liabilities:**
  - **BH4 Biosynthesis Blockade:** XA potently inhibits **sepiapterin reductase (SPR)**, the terminal enzyme in tetrahydrobiopterin (`BH4`) synthesis (PMID `26565027`), risking neurotransmitter and nitric oxide dysregulation.
  - **Diabetogenic & Uremic Toxin Profile:** XA forms zinc/insulin coordination complexes and induces pancreatic β-cell toxicity in experimental models; as an OAT1/OAT3 substrate and inhibitor (PMID `42134511`), it accumulates as a uremic solute in renal impairment and creates DDI risks.
  - **Aging / Metabolic Disease Associations:** Elevated endogenous XA/kynurenine pathway flux correlates with metabolic syndrome in older adults (`n = 986`, PMID `39780122`) and cardiovascular/aging risk (PMID `28314892`), whereas reduced serum/urine XA is reported in Alzheimer's disease/MCI cohorts (PMID `33422142`).

---

## 4. ClinicalTrials.gov Verification
Only **3 trials** reference xanthurenic acid (none administering XA exogenously, none evaluating NNMT):
- **`NCT06502223`** (`COMPLETED`, adults ≥18 y): Observational/biomarker study of gut microbiota and tryptophan metabolites in acute postoperative lumbar disc herniation pain.
- **`NCT02331667`** (`COMPLETED`, children 4–6 y): Seafood vs. non-seafood diet on kindergarten cognitive performance.
- **`NCT05520437`** (`UNKNOWN`, adults 28–48 y): Omega-3 fatty acids vs. placebo on kynurenine pathway metabolites and mood.

---

## 5. Audit Conclusion
**Verdict: `PK_LOW_EXPOSURE`.** Xanthurenic acid has **no established human oral dose, no `%F`, and no exogenous `Cmax`**, with endogenous total plasma concentrations restricted to `22–170 nmol/L` (unbound `< 170 nM` due to albumin binding). Unvalidated NNMT potency, absence of human oral PK data, and significant off-target liabilities (SPR/BH4 inhibition, OAT1/3 DDI/uremic toxin risk, diabetogenic insulin complexation) preclude chronic systemic repurposing at safe exposure.