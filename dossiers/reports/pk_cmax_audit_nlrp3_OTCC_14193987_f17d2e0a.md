<!-- task_key=pk_cmax_audit:nlrp3_OTCC_14193987 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Ganoderenic acid A (`nlrp3_OTCC_14193987`)

**Verdict:** `PK_LOW_EXPOSURE`  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`) — Docking Consensus: `-9.765 kcal/mol` (`STABLE_BINDER`)  
**Identifiers:** PubChem CID `14193987` | CAS `100665-40-5` | ChEMBL `CHEMBL1922171` (`CHEMBL3827861`) | Phase: `OTC/Nutra`

---

## 1. Physicochemical & Drug-Likeness Profile
- **Formula / MW:** $\text{C}_{30}\text{H}_{42}\text{O}_7$, **514.66 g/mol** (PubChem: `514.6`; 1 Lipinski Ro5 violation: MW > 500)
- **Lipophilicity & Polarity:** `ALogP` 4.05 (ChEMBL) / `XLogP` 2.3 (PubChem); **TPSA 128.97 Å²**; HBD 3; HBA 6; Rotatable bonds 5
- **Regulatory Status:** Non-approved nutraceutical triterpenoid constituent of *Ganoderma lucidum* (Reishi / Lingzhi). No FDA or EMA prescribing label exists.

---

## 2. Human Dosing, Oral Bioavailability (`%F`), and Plasma `Cmax`

### Direct Data Availability vs. Structural Read-Across
No clinical or preclinical pharmacokinetic study has reported isolated human plasma `Cmax`, absolute `%F`, or experimental plasma protein binding (`fu`) specifically for **Ganoderenic acid A** (`CAS 100665-40-5`). In commercial OTC *Ganoderma lucidum* supplements (fruiting body extracts or sporoderm-broken/removed spore powders), typical human oral dosing is **1,000–3,000 mg/day** of crude/standardized extract, within which individual lanostane triterpenoid acids represent only a small weight fraction.

Because Ganoderenic acid A differs from **Ganoderic acid A** (`MW 516.7 g/mol`, same acidic lanostane scaffold) by a single C20–C22 unsaturation, human and rodent PK data from *Ganoderma* triterpenoids provide the best verified translational benchmark:

| Parameter | Value / Estimate | Evidence Source |
| :--- | :--- | :--- |
| **Typical Human Oral Regimen** | 1,000–3,000 mg/day *G. lucidum* extract (single 3,000 mg PO dose in PK trials) | `PMID:22577465` (`PMC3346975`), `PMID:27747224` (`PMC5055913`) |
| **Oral Bioavailability (`%F`)** | **Low (~8.7%–18% in rats for close analogs)**; 8.68% for Ganoderic acid A; 10.5% for Ganoderiol F; 22% for Ganoderic acid D suspension | `PMID:28346885`, `PMID:19407927`, `PMID:23692850` |
| **Absorption Rate (`Tmax`)** | **~0.5 h (30 min)** fasted in humans (delayed by food); 0.15–2.33 h in rats | `PMID:22577465`, `PMID:28346885`, `PMID:40315696` |
| **Human Total `Cmax` (Benchmark)** | **10.99 ± 4.02 ng/mL (~21.3 nM)** for Ganoderic acid A; **2.57 ± 0.91 ng/mL (~4.5 nM)** for Ganoderic acid F after 3,000 mg Ling Zhi water extract PO | `PMID:22577465` (`PMC3346975`) |
| **Preclinical Total `Cmax` (Rat)** | 42.52–643.13 ng/mL (~82–1,250 nM) across 12 triterpenoids after oral sporoderm-removed spore powder | `PMID:40315696` |
| **Elimination Half-Life (`t1/2`)** | **< 40 min (< 0.67 h)** in humans; ~2.46 h PO in rats | `PMID:22577465`, `PMID:28346885` |
| **Plasma Protein Binding (`fu`)** | **High (>95% bound; est. `fu ≤ 0.05`)** for acidic *Ganoderma* triterpenoids (inferred read-across; no direct experimental `fu` for Ganoderenic acid A) | Structural class read-across (`ALogP 4.05`, carboxylic acid) |
| **Estimated Unbound Human `Cmax`** | **< 0.05–1 nM** (assuming 1–20 nM total `Cmax` from OTC extract and `fu = 0.01–0.05`) | Calculated from `PMID:22577465` benchmark |
| **BBB Penetration** | **Very Low (~2.96% brain-to-plasma ratio)** measured for analog Ganoderic acid A in rat lateral ventricle (IV); passive CNS entry impaired by **TPSA 128.97 Å²** and **MW 514.66** | `PMID:28346885`, `CHEMBL1922171` |

*PK Bottleneck Drivers:* Extensive CYP3A/Phase I–II first-pass hepatic metabolism, poor aqueous solubility, active efflux, and rapid hepatobiliary clearance (`PMID:30989848`, `PMID:42653670`, `PMID:39619618`). Concomitant food further depresses human `Cmax` and delays `Tmax` (`PMID:22577465`).

---

## 3. Target Potency Comparison vs. Human Unbound `Cmax`

- **Observed Bioactivity (`CHEMBL1922171` / `CHEMBL3827861`):**
  - No direct biochemical/cellular **NLRP3 `IC50`** is verified for isolated Ganoderenic acid A in ChEMBL or PubMed.
  - Verified in vitro cellular/enzymatic activities for Ganoderenic acid A fall strictly in the **micromolar range**:
    - Anti-inflammatory inhibition of LPS-induced NO in mouse BV2 microglia (`CHEMBL3827861`): **`IC50 = 8,730 nM` (`8.73 µM`)**
    - Cytotoxicity in human Bel-7402, SGC-7901, and mouse P388 cells (`CHEMBL1922171`): **`IC50 = 7,250 nM` (`7.25 µM`)**
    - Human aldose reductase (AKR1B1) inhibition: **`IC50 = 119,200 nM` (`119.2 µM`)**
- **Exposure-to-Potency Gap:**
  - Estimated unbound human plasma `Cmax` (**<0.05–1 nM**) is **~8,700-fold to >170,000-fold below** the `8.73 µM` anti-inflammatory `IC50` in BV2 cells, and even hypothetical nanomolar NLRP3 affinity (~100 nM) would exceed estimated human `Cmax,u` by **≥100-fold**.
  - For CNS NLRP3 neuroinflammation targets, combining sub-nanomolar unbound plasma exposure with ~2.96% brain partitioning (`PMID:28346885`) yields estimated unbound brain levels in the **picomolar (<0.03 nM)** range.
  - Short human elimination (`t1/2 < 40 min`) also precludes chronic steady-state accumulation at standard OTC dosing.

---

## 4. ClinicalTrials.gov Check (Aging & Inflammatory Indications)
- **Ganoderenic acid A (isolated compound):** **0 registered trials** (`totalCount = 0`).
- ***Ganoderma lucidum* / Lingzhi / Reishi preparations:** Trials evaluate crude extracts or spore powders rather than isolated Ganoderenic acid A, including aging/neurodegenerative and inflammatory/metabolic studies:
  - `NCT00224263` (Completed): Lingzhi in Early Parkinson's Disease
  - `NCT03594656` (Unknown): Lingzhi on Disease Progression in Untreated Early Parkinson's Disease
  - `NCT05504668` (Completed): Cognitive Effects of Supplement in Cognitively Intact Older Adults
  - `NCT01718548` (Unknown): Cordyceps and Lingzhi on Cardiovascular Fitness and Cognitive Function
  - `NCT07564947` (Enrolling by invitation): *Ganoderma lucidum* on NRF2 and Antioxidant Status in MAFLD
  - `NCT07964892` (Not yet recruiting): Reishi Mushroom Effect on Liver Enzymes, Fasting Glucose, and CRP
  - `NCT07316400` (Completed): PsP *Ganoderma lucidum* Supplementation on Oxidative Stress & Inflammation in Smokers
  - `NCT04728009` (Completed): Longan and Lingzhi Syrup on Immune and Inflammatory Responses in Healthy Volunteers
  - `NCT00432484` (Completed): Lingzhi and Sen Miao San for Rheumatoid Arthritis

None validate isolated Ganoderenic acid A exposure or human NLRP3 target engagement.

---

## 5. Safety & Final Verdict

- **Safety Considerations:** *Ganoderma* extracts are generally well tolerated clinically, though triterpenoids inhibit cytochrome P450 enzymes (`PMID:39619618`, drug-drug interaction risk) and Ganoderenic acid A shows micromolar cytotoxicity (`7.25 µM`) in carcinoma lines. Safety does not block OTC dosing at current exposure levels.
- **Conclusion (`PK_LOW_EXPOSURE`):** Despite favorable in silico docking (`-9.765 kcal/mol`) and MD stability against NLRP3, **Ganoderenic acid A** suffers from poor oral bioavailability (~8.7–18% in rodent analogs), rapid human clearance (`t1/2 < 40 min`), high inferred plasma protein binding (`>95%`), very low BBB penetration (~3%, `TPSA 128.97 Å²`), and low-nanomolar total (`~4.5–21 nM` analog benchmark) / sub-nanomolar unbound (`<0.05–1 nM`) human plasma `Cmax` after oral OTC dosing—falling orders of magnitude short of micromolar cellular anti-inflammatory concentrations.