<!-- task_key=pk_cmax_audit:nnmt_CHEMBL107280 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `nnmt_CHEMBL107280`

## 1. Candidate & Regulatory Status
- **Identifier:** `CHEMBL107280` | **PubChem CID:** `6435514` | **CAS:** `93040-60-9`
- **Chemical Name:** `(E)-N-ethyl-3-[3-(trifluoromethyl)phenyl]prop-2-enamide` (*N*-ethyl-*m*-(trifluoromethyl)cinnamamide)
- **SMILES:** `CCNC(=O)/C=C/c1cccc(C(F)(F)F)c1`
- **Physicochemical Properties:** MW `243.23` g/mol (ChEMBL) / `243.22` g/mol (PubChem), formula `C12H12F3NO`, XLogP `2.9` (ALogP `2.85`), TPSA `29.10 Å²`, HBD `1`, HBA `1`, rotatable bonds `3`, Lipinski Ro5 violations `0`.
- **Development Phase:** `Catalog` (`max_phase: null`, `dosed_ingredient: false`, `first_approval: null`, `availability_type: -1` in ChEMBL). Neither FDA/EMA-approved nor an OTC product.

## 2. Human Clinical PK Parameters & BBB Penetration
A systematic check of ChEMBL, PubChem (`CID 6435514`), EuropePMC, and ClinicalTrials.gov identified **no human clinical or pharmacokinetic studies** for `CHEMBL107280` / `CAS 93040-60-9`:
- **Human Oral / Clinical Dosing Regimen:** None established (`0` human dosing records).
- **Oral Bioavailability (`%F`):** Unknown / not measured in humans or preclinical species.
- **Plasma Protein Binding (`fu`):** Unknown / not experimentally reported.
- **Peak Plasma `Cmax` (Total & Unbound) and `t1/2`:** Unknown / unmeasured (`N/A` in humans).
- **BBB Penetration:** No quantitative human or animal `Kp,uu` or brain/plasma PK measurements exist. However, physicochemical properties (`MW 243.23`, `TPSA 29.10 Å²`, `XLogP 2.9`) favor passive BBB permeability, and historical rodent pharmacology (`CHEMBL1123065`, *J. Med. Chem.* 1985, PMID `3965710`, DOI `10.1021/jm00379a007`) confirms acute CNS activity following intraperitoneal (IP) dosing:
  - Mouse ataxia (`CHEMBL724592`): `ED50 = 90.0 mg/kg` IP (*Mus musculus*).
  - Mouse loss of righting reflex (`CHEMBL720371`): `ND50 > 75.0 mg/kg` IP.
  - Mouse hexobarbital anesthesia reinduction (`CHEMBL723426`): `RD50 > 75.0 mg/kg` IP.
  - Rat acute lethality at 2 h (`CHEMBL787496`): `LD50 = 333.3 mg/kg` IP (*Rattus norvegicus*).

## 3. Target Potency vs. Unbound Exposure & Clinical Trials
- **Target Potency (NNMT):** Virtual docking consensus score is `-8.641 kcal/mol`, but ChEMBL contains **`0` biochemical or cellular potency records** (`chembl_total_nM_records: 0`) for `CHEMBL107280` against Nicotinamide N-methyltransferase (NNMT) or any isolated human protein.
- **Exposure–Potency Comparison:** Because human dose, `%F`, `fu`, and `Cmax` are completely absent (`0` nM verified human exposure), unbound human plasma `Cmax` cannot be demonstrated to cover any plausible nanomolar/micromolar NNMT `IC50`. Additionally, the cinnamamide α,β-unsaturated amide moiety and narrow rodent IP CNS-toxicity window (`ED50 = 90.0 mg/kg` ataxia vs. `LD50 = 333.3 mg/kg` lethality) present translational safety liabilities.
- **ClinicalTrials.gov Check:** **`0` clinical trials** (`clinical_trials_count: 0`, confirmed via ClinicalTrials.gov API v2) exist for `CHEMBL107280`, `93040-60-9`, or *N*-ethyl-*m*-(trifluoromethyl)cinnamamide in aging or any indication.

## 4. Verdict
**`PK_LOW_EXPOSURE`** — `CHEMBL107280` is an unapproved, non-dosed preclinical catalog cinnamamide with zero human PK data (no established dose, unknown `%F`, unknown `fu`, unmeasured `Cmax`), zero ClinicalTrials.gov entries, and no experimental NNMT potency validation. Human unbound systemic exposure is unverified and insufficient to support chronic or pulse NNMT target engagement.