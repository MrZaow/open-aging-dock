<!-- task_key=pk_cmax_audit:nlrp3_OTCC_44576309 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: 12-Deoxywithastramonolide (`nlrp3_OTCC_44576309`)

- **Candidate**: 12-Deoxywithastramonolide (`12-DWS`, PubChem CID `44576309`, CAS `60124-17-6`, MW `470.6 g/mol`, XLogP `4`, 3 rotatable bonds)
- **Target**: NLRP3 (`NACHT, LRR and PYD domains-containing protein 3`) | **Consensus Docking**: `-9.857 kcal/mol` (`STABLE_BINDER`)
- **Development Phase**: OTC / Nutraceutical (*Withania somnifera* / Ashwagandha constituent)
- **Final Verdict**: `PK_LOW_EXPOSURE`

---

## 1. Human Oral Dosing & Bioavailability (`%F`)

- **Regulatory Label Status**: No FDA or EMA drug label exists; 12-deoxywithastramonolide is an unapproved botanical steroidal lactone marketed solely within OTC *Withania somnifera* root/leaf extracts.
- **Typical Human OTC Regimens**: Standardized Ashwagandha extracts are typically dosed at **125–600 mg/day** orally, supplying **~1.9–30 mg/day total withanolides** (or up to 185 mg/day total withanolides in high-strength experimental WS-35/WS-2.5 arms; PMID `39599622`, PMID `40748423`). Specific human PK trials evaluated:
  - **KSM-66®** (2 capsules, **30 mg** total withanolides, PO)
  - **Prolanza™** sustained-release (2 × 300 mg = **600 mg**, **30 mg** total withanolides, PO)
  - **Witholytin®** (1 capsule, **7.97 mg** total withanolides, PO; PMID `38122911`)
  - **Zenroot™ ZEN 1.5** (**125 mg**, **1.88 mg** total withanolides, PO; PMID `40748423`)
- **Oral Bioavailability (`%F`)**:
  - **Direct `%F` for 12-DWS**: **Not experimentally determined** (no human or animal IV vs. PO absolute bioavailability study exists for isolated 12-DWS).
  - **Structural Analog Benchmarks** (isomeric C28 steroidal lactones, MW `470.6 g/mol`, reviewed in PMID `39599622`):
    - **Withanolide A** (rat 25 mg/kg PO vs. 2 mg/kg IV; PMID `30284738`): **`%F = 5.2%`**.
    - **Withaferin A** (mouse/rat): **`%F = 1.8%`** (70 mg/kg PO vs. 10 mg/kg IV in BALB/c mice) up to **`32.4%`** (10 mg/kg PO vs. 5 mg/kg IV in Sprague-Dawley rats, potentially affected by vehicle/CYP saturation).
  - Formulation substantially modulates relative absorption: Zenroot™ (125 mg) achieved 2.1-fold higher total-withanolide exposure than 600 mg of a 5% extract (PMID `40748423`), though absolute plasma concentrations remained in the low ng/mL range (`~1.70 ng/mL` summed across four withanolides).

---

## 2. Human Peak Plasma `Cmax` (Total & Unbound), Half-Life & BBB Penetration

Verified human LC-MS/MS single-dose PK parameters for **12-deoxywithastramonolide** (PMID `39599622`, Table 3; PMID `38122911`):

| Product / Dose | Total `Cmax` (ng/mL) | Total `Cmax` (nM) | `Tmax` (h) | `t1/2` (h) | Est. Unbound `Cmax` (nM) (`fu = 0.05–0.20`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **KSM-66®** (30 mg withanolides, PO) | `0.61 ± 0.31` | `1.30` | `2.0` | `2.29 ± 0.43` | `0.065 – 0.26` |
| **Prolanza™ SR** (600 mg / 30 mg withanolides, PO) | `2.67 ± 1.04` | `5.67` | `2.0` | `7.53 ± 2.67` | `0.28 – 1.13` |
| **Witholytin®** (7.97 mg withanolides, PO; PMID `38122911`) | `5.50 ± 2.00` | `11.69` | `1.38 ± 0.52` | `2.73 ± 0.54` | `0.58 – 2.34` |

- **Protein Binding (`fu`)**: Direct human `fu` has not been measured for 12-DWS. Equilibrium dialysis of analog **Withanolide A** showed high plasma protein binding in rats (PMID `30284738`), and class PPB estimates for lipophilic withanolides (`XLogP = 4`, e.g., withaferin A ~84.6% bound, withanolide D ~76% bound) support a conservative class **`fu ≈ 0.05–0.20`**. Using this range, peak human unbound 12-DWS plasma concentration is **`~0.07–2.34 nM`** (and even at theoretical `fu = 1.0`, total `Cmax` never exceeds `11.7 nM` / `0.0117 µM`).
- **Half-life & Accumulation**: Immediate-release extracts exhibit short `t1/2` (`2.29–2.73 h`), predicting minimal accumulation with once-daily OTC dosing; sustained-release Prolanza™ extends `t1/2` to `7.53 h` at a lower peak (`5.67 nM` total).
- **BBB Penetration**: No human CSF/brain PK data exist. In male Sprague-Dawley rats dosed orally with 50 mg/kg NMITLI-118R AF1 extract (PMID `37481788`; PMID `39599622`), 12-DWS reached plasma `Cmax = 5.68 ± 0.39 ng/mL` (`Tmax = 1.00 h`) and was detectable in brain homogenates (`~3.5–6 ng/g` across measured withanolides at 1 h) before declining rapidly. Analog Withanolide A distributed broadly (`C_lung > C_liver > C_kidney ≈ C_spleen > C_heart > C_brain`; PMID `30284738`), confirming BBB permeability but with lowest partitioning into brain.

---

## 3. Target Potency (`NLRP3`) vs. Unbound Exposure & Clinical Trials

- **Exposure–Potency Margin**:
  - No purified NLRP3 `IC50` or `Kd` has been reported for 12-deoxywithastramonolide itself. In cellular assays, 12-DWS exhibits antiproliferative/cytotoxic `IC50` values of `~29.8–47.1 µM` and AChE `IC50 ≈ 1.54 µg/mL` (`3.27 µM`), alongside micromolar suppression of LPS-induced IL-1β/IL-6.
  - Using structural analog **withaferin A** (which contains a reactive electrophilic lactone/epoxide system and covalently inhibits NLRP3 with reported **`IC50 ≈ 290 nM`**) as an optimistic potency benchmark, peak human **unbound 12-DWS `Cmax` (`0.07–2.34 nM`) is ~125- to >4,000-fold below 290 nM** (and even total `Cmax` of `1.3–11.7 nM` is `25- to 220-fold` below `290 nM`). Against micromolar cellular anti-inflammatory/cytotoxic concentrations (`3–47 µM`), the deficit exceeds `1,000–10,000-fold`.
- **ClinicalTrials.gov Aging / PK Audit**:
  - **`NCT07008300`** (*Safety, Tolerability, and Pharmacokinetics of an Oral Withania Somnifera Product in Older Adults*, Early Phase 1, Shoden® 120/240 mg): **WITHDRAWN** (`0` enrolled; stopped due to time and budgetary constraints).
  - Other *Withania somnifera* interventional trials target neuroinflammation/schizophrenia (`NCT07575516`, Phase 2, Completed), NF-κB in ALS (`NCT05031351`, Phase 2, Unknown), cognitive function/inflammation (`NCT07803068`, Recruiting; `NCT07853274`, Completed), and muscle recovery (`NCT06900569`, Completed). None evaluate isolated 12-DWS or NLRP3 target engagement in aging.

---

## 4. Audit Verdict: `PK_LOW_EXPOSURE`

At realistic OTC human dosing of *Withania somnifera* extracts (`125–600 mg/day`), 12-deoxywithastramonolide achieves only low-nanomolar total plasma `Cmax` (`1.3–11.7 nM`) and sub- to low-nanomolar unbound plasma `Cmax` (`~0.07–2.34 nM`), with a short `2.3–2.7 h` IR half-life and unestablished absolute `%F` (analog `%F ≈ 5.2%`). Unbound systemic exposure is at least **2 to 3+ orders of magnitude below** plausible NLRP3 inhibitory potency (`~290 nM` analog benchmark to `µM` cellular activity), precluding reliable chronic or pulse target engagement without a dedicated purified-compound formulation or parenteral/high-dose PK re-engineering.