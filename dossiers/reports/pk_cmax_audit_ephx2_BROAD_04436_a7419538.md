<!-- task_key=pk_cmax_audit:ephx2_BROAD_04436 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics & Repurposing Audit: Tosufloxacin (`BROAD_04436`) for EPHX2 (sEH)

### 1. Compound & Regulatory Profile
- **Candidate:** Tosufloxacin (`BROAD_04436`; PubChem CID `5517`; CAS `100490-36-6` [base], `108138-46-1` [tosilate hydrate]; MW `404.3 g/mol`; XLogP `0.4`, 3 rotatable bonds).
- **Target:** Soluble epoxide hydrolase (`sEH / EPHX2`); Consensus docking score: `-11.169 kcal/mol` (MD verdict: `null`).
- **Clinical Status:** Marketed (Launched primarily in Japan as *Ozex* / *Tosuxacin* tosilate hydrate for acute bacterial infections; **not** FDA- or EMA-approved for systemic oral use).

---

### 2. Human Oral Dosing, Bioavailability (`%F`), and Exposure (`Cmax`)

| PK Parameter | Value (Adult Oral) | Notes & Sources |
| :--- | :--- | :--- |
| **Clinical Regimen** | **300–450 mg/day** (tosilate) as **150 mg TID** or **300 mg BID** (max 600 mg/day; 3–14 days) | 300 mg tosufloxacin tosilate ≈ **204 mg** free base (PMID `18462354`, `16506083`, `1529827`, `7474331`; PMDA label) |
| **Oral Bioavailability (`%F`)** | **Not directly determined** (no systemic IV comparator); **~32.4–35.4%** urinary recovery | Solubility-limited absorption (PMID `40186046`, `41266867`); enantiomer urinary recovery 35.4% (+) / 32.4% (−) (PMID `8112381`); reduced **31.6%** by $\text{Al(OH)}_3$ antacids (PMID `9527806`) |
| **Total Peak Plasma `Cmax`** | **0.34–0.60 µg/mL** (`841–1,484 nM`) at 150 mg<br>**0.88 ± 0.28 µg/mL** (`2.18 ± 0.69 µM`) at 300 mg tosilate (204 mg base) | `Tmax = 2.3 ± 0.8 h` at 204 mg base (PMID `9527806`); racemic enantiomer `Cmax` 0.40 (+) and 0.44 (−) µg/mL (PMID `8112381`) |
| **Protein Binding / `fu`** | **~60%** bound (`fu ≈ 0.40`) | Across clinically relevant concentrations (PMID `1506348`) |
| **Unbound `Cmax,u`** | **336–594 nM** (`0.34–0.59 µM`) at 150 mg<br>**~871 nM** (`0.87 µM`, range `594–1,148 nM`) at 204 mg base | Calculated as `Cmax × 0.40` using MW `404.3 g/mol` |
| **Elimination Half-Life (`t1/2`)** | **3.5–4.85 h** | `3.61 ± 0.24 h` (+) vs `3.49 ± 0.23 h` (−) (PMID `8112381`) |
| **BBB / CNS Penetration** | Moderate BBB/CSF partitioning; quantitative human CSF:plasma ratio sparse | 7-pyrrolidine substituent confers **high CNS excitatory potency** at `0.5–4 µM` in rat CA1 hippocampal slices (PMID `9661029`) |

---

### 3. Target Engagement (`Cmax,u` vs Potency) & ClinicalTrials.gov
- **Potency vs Exposure:** A docking score of `-11.169 kcal/mol` theoretically corresponds to $K_d \approx 6.4\text{ nM}$, but raw docking scores routinely overestimate potency by orders of magnitude and **0 experimental EPHX2/sEH bioactivity records** exist for tosufloxacin in PubMed. At standard oral doses, peak unbound plasma concentrations reach **`336–871 nM`** with rapid clearance (`t1/2 ≈ 3.6 h`), requiring TID/BID dosing to sustain sub-micromolar exposure.
- **ClinicalTrials.gov:** **`0` registered trials** (`clinical_trials_count = 0`) for tosufloxacin overall, and **0 trials** in aging, longevity, or sEH/EPHX2 indications.

---

### 4. Safety & Repurposing Liabilities (`PK_SAFETY_BLOCK`)
Even though unbound exposure reaches the high-nanomolar range, systemic repurposing of tosufloxacin for chronic or pulse EPHX2 inhibition is blocked by severe drug-specific and class-wide toxicities:
1. **Crystal-Forming Nephropathy & Tubulointerstitial Nephritis (TIN):** In Japan's PMDA JADER database (5.19M reports), tosufloxacin tosilate hydrate ranks among the top culprits for drug-induced TIN (**ROR = 29.5**, 95% CI `21.3–41.0`; PMID `30233195`). It induces **acute crystalline nephropathy** even after 3 days of therapy (PMID `27882736`) and **slowly progressive renal failure via crystal-forming chronic interstitial nephritis** on prolonged exposure (PMID `15492957`).
2. **Idiosyncratic Hematologic & Pulmonary Toxicity:** Associated with **severe thrombocytopenia and nephritis** (PMID `11549783`) and **eosinophilic pneumonitis**, linked structurally to its 1-(2,4)-difluorophenyl ring shared with withdrawn quinolones trovafloxacin and temafloxacin (PMID `15942881`).
3. **CNS Proconvulsant Risk & Class Black-Box Warnings:** Ranked among the **most neuro-excitatory fluoroquinolones** via NMDA/GABA$_A$ modulation at `0.5–4 µM` (PMID `9661029`), overlapping directly with human `Cmax,u` (`0.34–0.87 µM`). Systemic fluoroquinolones also carry FDA/EMA restrictions against prolonged/non-essential use due to tendinopathy/rupture, irreversible peripheral neuropathy, aortic aneurysm, and antimicrobial resistance (`parC`/`gyrA` selection; PMID `16506083`, `30753907`).

---

### 5. Verdict
**`PK_SAFETY_BLOCK`** — Unbound oral plasma exposure (`336–871 nM`) is accompanied by severe renal crystallization/TIN risk (`ROR 29.5`), thrombocytopenia, 2,4-difluorophenyl idiosyncratic toxicity, CNS excitotoxicity, and class-wide fluoroquinolone/AMR liabilities that preclude chronic or aging-related repurposing.