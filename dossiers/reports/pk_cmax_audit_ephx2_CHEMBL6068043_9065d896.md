<!-- task_key=pk_cmax_audit:ephx2_CHEMBL6068043 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: Balinatunfib (`CHEMBL6068043`) for EPHX2

**Target:** Soluble epoxide hydrolase (`sEH / EPHX2`) | **Docking Consensus:** `-11.402 kcal/mol` (`md_verdict: null`)  
**Compound:** Balinatunfib (`SAR441566`, PubChem `CID 132042903`, CAS `2248726-53-4`, MW `502.5 g/mol`, `pKa 8.6`, `logP 1.74` / `XLogP 2.7`, PSA `99.2 Å²`)  
**Primary Clinical Mechanism:** Oral allosteric soluble TNFα trimer stabilizer (selective TNFR1 signaling inhibitor sparing TNFR2).

---

### 1. Oral Dosing Regimen & Bioavailability (`%F`)
* **Clinical Dosing Regimens:** Evaluated in First-in-Human SAD (5–600 mg) and 14-day MAD (100 mg QD, 100 mg BID, 200 mg BID, 300 mg BID) trials (`PMID: 40159671` / `PMC12166256`). Phase 1b/2 regimens centered on **100 mg BID, 200 mg QD, and 200 mg BID** oral tablets (`NCT05453942`, `NCT06073119`, `NCT06073093`).
* **Food Effect & Absorption:** Median `tmax = 2.5–5.0 h`; high-fat meal had no clinically relevant effect at 200 mg (fed/fasted `Cmax` `138` vs `123 ng/mL`, upper 90% CI < 1.30).
* **Oral Bioavailability (`%F`):** Human absolute `%F` is **not published** (no human IV arm in FIH). Preclinical `%F` (`PMID: 36467083` / `PMC9709720`) was moderate-to-high: **26%** in rat (3 mg/kg PO), **108%** in dog (30 mg/kg PO), and **36–77%** in cynomolgus monkey (67–77% at 3–20 mg/kg PO; 36% at 100 mg/kg PO). In humans, exposure increased supra-proportionally up to 180 mg and less so ≥180 mg (`CLss/F` decreased from `59.5 L/h` at 100 mg QD to `32.3 L/h` at 300 mg BID; `Vz/F = 991–2,530 L`).

---

### 2. Human Plasma `Cmax` (Total & Unbound), Half-Life, and BBB Penetration
* **Human Plasma Protein Binding (`fu`):** **25% unbound (`fu = 0.25`)** by equilibrium dialysis (`PMID: 36467083`), blood-to-plasma ratio `= 1.0`. Molar conversion (`MW = 502.5 g/mol`): `1 ng/mL = 1.990 nM`.

| Regimen (`PMID: 40159671`) | Total `Cmax` (Mean, ng/mL) | Total `Cmax` (nM / µM) | **Unbound `Cmax` (nM / µM)** | Unbound `Ctrough` (nM) | `t1/2z` (h) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 100 mg QD (Day 14, fasted) | `161` (geomean `153`) | `320 nM` (`0.320 µM`) | **`80.1 nM` (`0.080 µM`)** | `18.5 nM` | `30.3` |
| 100 mg BID (Day 14, fed) | `189` (geomean `173`) | `376 nM` (`0.376 µM`) | **`94.0 nM` (`0.094 µM`)** | `67.7 nM` | `23.8` |
| **200 mg BID (Day 14, fed)** | **`547`** (geomean `511`) | **`1,089 nM` (`1.09 µM`)** | **`272 nM` (`0.272 µM`)** | **`191 nM`** | **`24.1`** |
| 300 mg BID (Day 14, fed) | `982` (geomean `947`) | `1,954 nM` (`1.95 µM`) | **`489 nM` (`0.489 µM`)** | `336 nM` | `21.7` |
| 600 mg SD (SAD, fasted) | `525` (geomean `483`) | `1,045 nM` (`1.04 µM`) | `261 nM` (`0.261 µM`) | — | `24.4` |

*(Confirmed in psoriasis patients at 200 mg BID in `PMID: 41671079` / `PMC13206447`: trough `298–313 ng/mL` [`148–156 nM` unbound] and 3 h post-dose `280–483 ng/mL` [`139–240 nM` unbound].)*

* **Half-Life & Accumulation:** Mean `t1/2z = 21.7–30.3 h`; steady state reached in `5–6 days` with `2.52×` (QD) to `4.40–5.46×` (BID) AUC accumulation.
* **Tissue Distribution & BBB Penetration:** Despite review speculation on small-molecule CNS access (`PMID: 40537931`), empirical rat tissue distribution (`PMID: 36467083`, 80 mg/kg PO) showed **very low brain penetration (`Brain/Plasma AUC0-72 < 1`)**, consistent with `PSA = 99.2 Å²` and `MW 502.5`. Conversely, peripheral tissues—where sEH/EPHX2 is abundantly expressed—showed high accumulation (`Kidney 52.9×`, `Lung 31.2×`, `Liver 26.3×` plasma).

---

### 3. Potency Comparison & ClinicalTrials.gov Review
* **Unbound `Cmax` vs. Predicted Target Potency:** Converting `consensus_kcal = -11.402 kcal/mol` ($\Delta G = RT \ln K_d$ at 298.15 K) yields a nominal `Kd ≈ 4.4 nM` (or `~44–440 nM` accounting for typical 10–100× docking score overestimation). Chronic clinical dosing at **100–200 mg BID** achieves steady-state unbound `Cmax` of **`94–272 nM`** (`21–62×` nominal `Kd`) and unbound `Ctrough` of **`68–191 nM`**, with high peripheral organ partitioning. However, **0 ChEMBL EPHX2 bioactivities** exist (`chembl_total_nM_records = 0`) and `md_verdict` is `null`, so EPHX2 engagement remains strictly computational.
* **ClinicalTrials.gov & Aging Trials:** 9 registered trials (`NCT07272629`, `NCT05453942`, `NCT05844735`, `NCT05858788`, `NCT06073119`, `NCT06073093`, `NCT06637631`, `NCT06867094`, `NCT07222189`)—**0 trials in aging or neurodegenerative indications** (all target psoriasis, rheumatoid arthritis, IBD, or Phase 1 PK/QT/photosafety).
* **Development Status & Safety:** Phase 2 IBD studies (`NCT06637631`, `NCT06867094`, `NCT07222189`) were **TERMINATED** due to **"Business decision"** after Phase 2 psoriasis (`NCT06073119`) missed its primary monotherapy PASI-75 endpoint, rather than severe toxicity. Across Phase 1/2 (`PMID: 40159671`, `PMID: 41671079`), balinatunfib was well tolerated with no severe/serious TEAEs; most common AEs were mild dysgeusia (61.5% in psoriasis pilot) and nausea (19.2%), plus reversible non-dose-dependent Grade 1–2 ALT elevations (4/32 MAD subjects) and QTcF Δ30–60 ms in 4/8 subjects at 300 mg BID (none >450 ms or >60 ms; `NCT07272629` completed).
* **Off-Target / On-Target Pharmacology Caveat:** At all MAD doses (`≥100 mg QD`), balinatunfib achieves `95–100%` peripheral sTNFα occupancy (`PMID: 40159671`), meaning chronic EPHX2 repurposing would carry obligate systemic TNFR1 inhibition (immunomodulation/infection monitoring) and poor CNS penetration.

---

### 4. Verdict: `PK_REACHABLE_CHRONIC`
Human chronic oral dosing (`100–200 mg BID`, `t1/2z 22–30 h`, `fu = 0.25`) safely achieves steady-state unbound plasma `Cmax` of **`94–272 nM`** (with high liver/kidney/lung partitioning), providing sufficient exposure for sub-100 nM to low-hundred-nM peripheral EPHX2 inhibition, contingent on experimental EPHX2 biochemical validation and managing concurrent TNFR1 suppression.