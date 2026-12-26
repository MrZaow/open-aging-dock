<!-- task_key=pk_cmax_audit:ephx2_CHEMBL2364614 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical PK & Target-Engagement Audit: Liafensine (`CHEMBL2364614`) vs. sEH / `EPHX2`

| Field | Value |
| :--- | :--- |
| **Candidate** | **Liafensine** (`BMS-820836`, `DB104`, `AMR-000013`; salt/dosage form `BMS-820836-03`) |
| **IDs / Formula** | `CHEMBL2364614` · InChIKey `VCIBGDSRPUOBOG-QFIPXVFZSA-N` · `IND 152170` · `C24H22N4` |
| **SMILES / MW** | `CN1Cc2cc(-c3ccc(N)nn3)ccc2[C@H](c2ccc3ccccc3c2)C1` · **366.47 g/mol** (`1 ng/mL = 2.7287 nM`) |
| **Props** | `ALogP 4.46`, `Log D 3.8`, `pKa 7.8/4.9`, `TPSA 55.04 Å²`, `HBD 1`, `HBA 4`, `RTB 2`, `QED 0.57`, 0 Ro5 |
| **Target** | Soluble epoxide hydrolase (`sEH`/`EPHX2`; UniProt `P34913`, `CHEMBL2409`, 555 aa) |
| **Primary MoA** | SNDRI (`CHEMBL4219032`, `PMID:28731336`): `SERT` (`CHEMBL228`) `1.1 nM`, `DAT` (`CHEMBL238`) `5.7 nM`, `NET` (`CHEMBL222`) `8.8 nM` (`IC50`) |
| **Docking / Wet-Lab** | Consensus **-11.684 kcal/mol**, `STABLE_BINDER` · **0** wet-lab `EPHX2` assays verified |
| **Status / Verdict** | **Not FDA/EMA-approved** (openFDA 404); Ph2b TRD complete, FDA Fast Track (Oct 2024) · **`PK_LOW_EXPOSURE`** |

## 1. Executive Summary

Liafensine is a potent, CNS-penetrant, long-half-life (`t1/2` 34–74 h) oral SNDRI dosed at **1–2 mg QD** for *ANK3* (`DGM4`)-positive treatment-resistant depression (TRD). While well tolerated at clinical doses (no QTc prolongation to 4 mg QD; `hERG IC50 > 400×` free plasma), **its unbound systemic exposure is only low-nanomolar**. Single-dose clinical `Cmax` is **2.15 ng/mL (5.87 nM)** at 1 mg and **15.8 ng/mL (43.11 nM)** at 5 mg (`DOI:10.19080/GJPPS.2022.10.555781`). Projected steady-state **2 mg QD** total `Cmax,ss` is **31.3–53.9 nM** (mid **42.6 nM**), giving unbound **`Cmax,u ≈ 0.85–4.26 nM`** (`fu = 0.02–0.10`, undisclosed experimentally). Even at the `fu = 1.0` total-plasma ceiling (`42.6 nM`), exposure falls short of `100 nM–10 µM` `EPHX2` thresholds. Dose escalation (25–100×) is blocked by **SERT/DAT saturation toxicity** and **solubility-limited tablet absorption >10 mg**.

## 2. Human PK & ADME Parameter Table

Sources: `NCT05113771` Protocol `DB104-01` Amend. 2 (`Prot_000.pdf`, 29 Aug 2022); Li, Vig & Mendonza 2022 (`DOI:10.19080/GJPPS.2022.10.555781`, BMS clinical/GastroPlus dataset); `PMID:24337079`; `PMID:25116481`; `PMID:25904041`.

| Parameter | Value / Observation | Source |
| :--- | :--- | :--- |
| **Oral Regimen** | **1–2 mg QD PO** tablet (2 mg titrated 1 mg D1–7 → 2 mg D8–42). Ph1 SAD: 0.025–5 mg (8 mg panel); MAD: 0.1–4 mg QD × 14 d; TQT: 2–4 mg QD × 14 d | `NCT05113771`, `NCT00964912`, `NCT00892840`, `PMID:25904041` |
| **Solubility / BCS** | Weak base; `15.6 mg/mL` (pH 2.0) → `0.01 mg/mL` (pH 6.0) → `<0.001 mg/mL` (~1 µg/mL, pH 6.8–7.9). Tablet: 4% Captisol + citric acid; BCS I/II (0.02–5 mg) | `GJPPS.MS.ID.555781` |
| **Permeability / Abs.** | PAMPA `1,025 nm/s` (pH 5.5) / `1,106 nm/s` (pH 7.4); `Peff 1.5×10⁻⁴ cm/s`. 1 mg tab/soln `= 1.00`; tablet abs. **drops <70% >10 mg** (soln flat to 10 mg) | `GJPPS.MS.ID.555781` |
| **Human `%F`** | **Not publicly disclosed** (no human IV data). Qualitatively *"significant absolute bioavailability"* in rat, dog, cynomolgus monkey | `GJPPS.MS.ID.555781` |
| **Food / Gastric pH** | **No food effect (CN162004)**: high-fat vs fasted tab GMR `Cmax 1.021` (90% CI 0.955–1.092), `AUC(0-72h) 1.018` (0.966–1.071). Sim. pH 5 vs 1.3 (3 mg): `AUC 0.96`, `Cmax 0.92` | `Prot_000.pdf` §1.2.3; `GJPPS.MS.ID.555781` |
| **Median `Tmax`** | **5.0–7.2 h** (SD), **4.0–5.5 h** (MAD), **6.0–6.67 h** (1–5 mg clinical table), **7.0 h** (CN162004) | `PMID:24337079`, `PMID:25116481`, `Prot_000.pdf`, `GJPPS` |
| **Clinical `Cmax` (SD)** | **1 mg**: `2.15 ng/mL` (`5.87 nM`) · **3 mg**: `7.52 ng/mL` (`20.52 nM`) · **5 mg**: `15.8 ng/mL` (`43.11 nM`) | `GJPPS.MS.ID.555781` Tbl 4 |
| **Clinical `AUC` (SD)** | **1 mg**: `90.4 ng·h/mL` · **3 mg**: `312 ng·h/mL` · **5 mg**: `776 ng·h/mL` (slightly > prop. SD; slightly < prop. MAD D14, 0.1–2 mg QD) | `GJPPS` Tbl 4; `Prot_000.pdf` §1.2.3 |
| **`CL/F`, `Vd/F`, `B/P`** | `CL/F = 11.1` (1 mg), `9.6` (3 mg), `6.4 L/h` (5 mg). At `t1/2 34–57 h`, `Vd/F ≈ 316–910 L`. `B/P = 1.0` (`k12=0.052`, `k21=0.116 h⁻¹`) | Derived; `GJPPS` |
| **`t1/2` / Steady State** | **34–57 h** (SD), **44–74 h** (MAD D14), **84 vs 49 h** (elderly vs young). SS ~**Day 10** (0.1–2 mg); D14 `AUCτ` **`R_acc = 2.67–4.59×`** (`%CV`: `Cmax` 6–40%, `AUC` 8–44%) | `PMID:24337079`, `PMID:25116481`, `Prot_000.pdf` §1.2.3 |
| **Protein Binding (`fu`)** | **Not publicly disclosed.** Basic lipophilic amine (`Log D 3.8`, `pKa 7.8`) → sensitivity `fu = 0.02–0.10` + `fu = 1.0` ceiling | Data gap flagged |
| **Metabolism / Excr.** | Primary **CYP3A4**; minor CYP1A1/2, 2D6, 2C9, 2C19 (no UGT noted). Active N-desmethyl **`BMS-821007`** (low plasma, low DDI). `[¹⁴C]` mass bal.: **~83%** (∞; **62% feces, 21% urine**) | `Prot_000.pdf` §1.2.2–1.2.3; `NCT00964912` |
| **CYP / P-gp DDI** | Ketoconazole (CN162015): `Cmax +15%`, `AUC∞ +32%` (`821007`: `+16%/+25%`). Rifampin (CN162017): `Cmax -34%`, `AUC∞ -66%`. CYP2C9/2C19/2D6 `IC50 > 1 µM`; TDI CYP3A4; P-gp `IC50 ~20 µM` (`~7.3 µg/mL`) | `Prot_000.pdf` §1.2.2.1 & §1.2.3 |
| **Elderly (65–85 y)** | 1 mg SD (CN162015, n=12): dose-norm. `Cmax -38%`, `AUC∞ +19%`, `t1/2 84 vs 49 h`; no sex effect | `Prot_000.pdf` §1.2.3 |
| **BBB / Human PET** | **High CNS penetration**: SD 0.5 mg → `19±9%` SERT; SD 3 mg → **`82±8%` SERT, `19±9%` DAT** (`PMID:24337079`). MAD 0.5 mg QD SS → **`~80%` SERT** (8/24 h), DAT `14–35%` (`PMID:25116481`). `Kp,uu` undisclosed | `PMID:24337079`, `PMID:25116481`, `CHEMBL4219032` |

## 3. Free Concentration (`Cmax,u`) & Target-Engagement Math

Conversion: $\text{C}_{\max,\text{tot}}\,[\text{nM}] = \text{C}_{\max,\text{tot}}\,[\text{ng/mL}] \times \frac{1000}{366.47} = \text{C}_{\max,\text{tot}}\times 2.7287$. Free peak: $\text{C}_{\max,u} = \text{C}_{\max,\text{tot}} \times f_u$. SS upper-bound projection applies midpoint D14 `AUCτ` `R_acc = 3.63×` (range `2.67–4.59×`).

| Regimen | `Cmax,tot` (ng/mL) | `Cmax,tot` (nM) | `fu` | `Cmax,u` (nM) [µM] | `/100 nM` | `/1 µM` | `/10 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 mg SD (clinical) | 2.15 | 5.87 | 0.05 | **0.29** [0.00029] | 0.0029 | 0.00029 | 0.000029 |
| 3 mg SD (clinical) | 7.52 | 20.52 | 0.05 | **1.03** [0.00103] | 0.0103 | 0.00103 | 0.000103 |
| 5 mg SD (clinical) | 15.80 | 43.11 | 0.05 | **2.16** [0.00216] | 0.0216 | 0.00216 | 0.000216 |
| 1 mg QD SS (×3.63) | 7.80 | 21.30 | 0.05 | **1.06** [0.00106] | 0.0106 | 0.00106 | 0.000106 |
| **2 mg QD SS (×3.63)** | 15.61 | 42.59 | **0.02** | **0.85** [0.00085] | **0.0085** | **0.00085** | **0.000085** |
| **2 mg QD SS (×3.63)** | 15.61 | 42.59 | **0.05** | **2.13** [0.00213] | **0.0213** | **0.00213** | **0.000213** |
| **2 mg QD SS (×3.63)** | 15.61 | 42.59 | **0.10** | **4.26** [0.00426] | **0.0426** | **0.00426** | **0.000426** |
| 2 mg QD SS (ceiling) | 15.61 | 42.59 | *1.00* | *42.59* [0.04259] | *0.4259* | *0.04259* | *0.004259* |
| 4 mg QD SS (TQT)* | 45.88 | 125.20 | 0.05 | **6.26** [0.00626] | 0.0626 | 0.00626 | 0.000626 |

*\*Est. as `0.8 × 5 mg SD × 3.63`. At **2 mg QD SS** (`fu = 0.02–0.10`), `Cmax,u` (0.85–4.26 nM) is **23.5–117.6× below 100 nM**, **234.7–1,176.5× below 1 µM**, and **2,347–11,765× below 10 µM**.*

- **PET Cross-Check:** Via $\text{Occ} = C_u/(C_u + \text{IC}_{50})$, 3 mg SD (`Cmax,tot = 20.5 nM`) SERT `82%` (`IC50 1.1 nM`) implies $C_{u,\text{brain}} \approx 5.0\text{ nM}$ (`0.24× Cmax,tot`), and DAT `19%` (`IC50 5.7 nM`) implies `1.34 nM` (`0.065×`); 0.5 mg SD SERT `19%` gives `0.26 nM`. Active `BMS-821007` and/or modest `Kp,uu > 1` likely contribute, confirming unbound human exposure sits at **~0.3–5 nM**.
- **SAR vs. `EPHX2`:** Zero ChEMBL (`CHEMBL2409`) or PubMed sEH links exist. Engaging sEH at 2 mg QD requires **`IC50 ≤ 1–4 nM`** (matching clinical urea inhibitors like `AR9281`, `CHEMBL436774`, `IC50 = 7–15 nM`), yet liafensine **lacks the canonical urea/amide/carbamate triad-binding motif**.

## 4. Safety, Preclinical Tox & Escalation Limits

- **ENLIGHTEN (`NCT05113771`, `PMID:40928787`, `PMC12423948`):** *ANK3*+ TRD (`n=188` safety: 1 mg `62`, 2 mg `62`, placebo `64`; CT.gov `eventGroups`: `65/64/67`). Day-42 MADRS Δ `−15.4` vs `−11.0` (`−4.4`, `P = 0.0056`). AE discontinuations: **0% (1 mg)**, **8.1% (2 mg)**, **4.0% pooled** vs **14.1% PBO**. Top TEAEs (pooled): nausea `12.9%`, headache `12.1%`, constipation `10.5%`, somnolence `8.9%` vs `1.6%`. No Hy's Law, serotonin syndrome, dissociation, or weight shift (`−0.16` vs `+0.07 kg`). One unexplained death (2 mg, obituary post-LTFU, causality undetermined); other SAEs unrelated.
- **Cardiac / hERG (`PMID:25904041`):** Dose-dependent **heart-rate increases** (NET/DAT). TQT (2 & 4 mg QD × 14 d vs moxifloxacin 400 mg) showed **no meaningful QTc prolongation** (`ΔΔQTbtb`, `QTcI`, `QTcF`), matching `>400×` `hERG IC50` / free plasma margin (implied `hERG IC50 > 2.5 µM` at `Cmax,u ≈ 6.3 nM`).
- **Preclinical Tox (`Prot_000.pdf` §1.2.2.2):** Acute tolerance: `20 mg/kg` (rat), `0.6 mg/kg` (monkey). Skeletal muscle injury at 2 wk (`AUC ≥12×` rat, `3.8×` monkey) resolved by 3 mo (`61×/4×`). Rat-only hepatotoxicity (3–6 mo, no fibrosis) was absent in mice (3 mo) and monkeys (9 mo).
- **Escalation Wall:** Reaching `Cmax,u ≥ 100 nM` needs ~25–100 mg/day — triggering **CNS monoamine toxicity** (already `80–82%` SERT occ at 0.5–3 mg) and **solubility-limited absorption** (`<70%` >10 mg tablet).

## 5. ClinicalTrials.gov Audit & Conclusion

All **7** registered trials target **MDD/TRD** — **0 aging, longevity, Alzheimer's, or inflammation trials** (plus EudraCT `2010-022841-93`, `2010-024371-12`, `2011-000778-71` in TRD).

| NCT ID | Protocol | Ph / N | Status | Regimen / Finding |
| :--- | :--- | :--- | :--- | :--- |
| `NCT00964912` | CN162-001 | Ph1 / 68 | COMPLETED | 0.025–5 mg (8 mg panel) SD; `BMS-821007` & PET (`PMID:24337079`) |
| `NCT00892840` | CN162-002 | Ph1 / 57 | COMPLETED | 0.1–4 mg QD × 14 d; MAD PK/PET (`PMID:25116481`) |
| `NCT01396252` | CN162-014 | Ph1 / 57 | COMPLETED | 0.5–2 mg QD × 14 d Japanese MAD (`BMS-821007`) |
| `NCT01309945` | CN162-006 | Ph2b / 889 | COMPLETED | 0.5–2 mg flex QD vs duloxetine (`P=0.526`, `PMID:25961781`) |
| `NCT01369095` | CN162-007 | Ph2b / 976 | COMPLETED | 0.25–2 mg fixed QD vs DUL/ESC (`P=0.910`, `PMID:25961781`) |
| `NCT01361555` | CN162-010 | Ph2b / 789 | TERMINATED | 0.5–2 mg QD 58-wk rollover (*"Failure to meet primary endpoint"*) |
| `NCT05113771` | DB104-01 | Ph2b / 197 | COMPLETED | 1–2 mg QD × 6 wk (*ANK3*+); positive (`PMID:40928787`) |

*Context:* Dedicated sEH inhibitors are active in CNS/aging indications (`NCT05575713` MDD; `NCT07142044` EC5026 in PD; `NCT06438471` neuropathic pain; `NCT00847899` HTN/IGT; `NCT01762774` COPD; `NCT03318783` SAH).

**Verdict: `PK_LOW_EXPOSURE`** (long `t1/2` rules out `PK_PULSE_ONLY`; clean 1–2 mg tolerability rules out `PK_SAFETY_BLOCK`). **Gate:** Deprioritize liafensine for `EPHX2` unless wet-lab human sEH (`CHEMBL2409`) verifies **`IC50 ≤ 5 nM`** alongside experimental human `fu,p` and `Kp,uu`.