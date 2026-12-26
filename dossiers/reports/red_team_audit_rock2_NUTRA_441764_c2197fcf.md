<!-- task_key=red_team_audit:rock2_NUTRA_441764 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Silicristin (`NUTRA_441764` / `CHEMBL4802105`) vs. ROCK2

**Verdict: `DOWNGRADE_RISK`** — Do **not** spend additional GPU MD compute on native silicristin (silychristin). While ROCK2 inhibition by silicristin appears novel, the candidate faces a severe **bioavailability-versus-toxicity Catch-22**: negligible free oral exposure (`<1%` unconjugated $F$) combined with a previously missed **submicromolar off-target liability at the thyroid hormone transporter MCT8 (`SLC16A2`)**, alongside micromolar OATP2B1/1B1 inhibition.

---

### 1. PubMed Novelty Check
- **Novelty confirmed:** Both pre-fetched PubMed novelty queries (`pubmed_novelty: []`) and targeted PubMed E-utilities searches (`silychristin AND (ROCK1 OR ROCK2 OR "rho-associated" OR "Rho kinase")`) returned **0 records**.
- Crude milk thistle / *Silybum marianum* extracts (silymarin) appear peripherally in studies touching downstream RhoA/ROCK signaling in fibrosis or barrier models, but **no published biochemical or cellular evidence establishes silicristin as a direct ROCK2 (or ROCK1) inhibitor**.
- Thus, the `-9.886 kcal/mol` consensus docking score remains unvalidated experimentally and could represent a false-positive polyphenolic binding pose.

### 2. Oral Bioavailability, First-Pass Metabolism & Delivery Check
- **Physicochemical & BCS IV bottleneck:** Silicristin (`CID: 441764`, MW `482.44 g/mol`, `XLogP 2.1`, `4` rotatable bonds) has an excessive polar surface area (**TPSA `166.14 Å²`**), zero predicted BBB penetration (`bbw=0`), poor aqueous solubility, and low GI permeability (BCS Class IV).
- **Extensive Phase II conjugation:** Following oral silymarin administration ($T_{\max} \approx 1–3\text{ h}$), silicristin (typically ~10–20% of standardized silymarin) undergoes rapid gut/hepatic glucuronidation and sulfation plus enterohepatic recirculation. Circulating plasma species are dominated by conjugates (~55% glucuronides, ~28% sulfates, only ~17% free near $T_{\max}$; conjugated AUC 4–30× higher than free fraction), yielding **<1% oral bioavailability of unconjugated parent drug**.
- **In vivo PK confirmation:** Even high-dose oral gavage of purified silychristin in adult female rats (**250–500 mg/kg/day for 7 days**, `PMID:42088407`) produced largely negative systemic effects explicitly attributed to low oral bioavailability.
- **Delivery requirement:** Achieving meaningful unbound systemic exposure would require advanced formulation (phytosome/phospholipid complex, SMEDDS, or micellar delivery) or chemical derivatization (removing/masking phenolic OH groups to cut TPSA and glucuronidation).

### 3. Clinical PK / Dose Realism vs. Predicted Affinity
- Standard OTC silymarin dosing (e.g., **140 mg TID**, where silicristin is a minor ~10–20% fraction) yields sub-micromolar/nanomolar free parent plasma $C_{\max}$, consistent with low unbound portal vein $C_{\max}/IC_{50}$ ratios (`PMID:23401473`).
- Even with phytosome/micellar enhancement (which shifts $T_{\max}$ to ~0.5 h and raises $C_{\max}$ several-fold), systemic free silicristin concentrations are unlikely to sustain selective ROCK2 engagement in non-hepatic tissues without triggering higher-affinity transporter off-targets first (see Section 4).
- ClinicalTrials.gov shows only crude milk thistle / silymarin studies (`NCT04717726` Phase 3 on exercise/milk thistle/bilirubin; `NCT02006498` Phase 2 on silymarin in NAFLD), with no isolated silicristin systemic PK trials.

### 4. Regimen & Safety Fit (Critical Off-Target Finding)
- **Uncovered Liability — Potent MCT8 (`SLC16A2`) Thyroid Hormone Transporter Inhibition:** Beyond the prior audit's OATP note, literature reveals that silicristin is a **canonical submicromolar inhibitor of human MCT8** (`~100 nM` potency; cryo-EM structure locked in outward-facing state published in `PMID:40368961`; confirmed in `PMID:35699060`, `PMID:42633883`).
  - Functional consequences demonstrated in human models: reduced maternal-to-fetal T4 transfer by ~60% in ex vivo human placenta (`PMID:42329790`) and disrupted T3 metabolism/gene expression in hiPSC brain organoids (`PMID:42274556`).
  - In rats (`PMID:42088407`), 500 mg/kg/day oral silychristin altered thyroidal deiodinase 1 and dehalogenase activity despite poor bioavailability.
- **Hepatic/Intestinal OATP DDI Risk (`PMID:23401473`):** Silicristin inhibits **OATP2B1 (`IC50 = 3.6 µM`)**, **OATP1B1 (`IC50 = 9.0 µM`)**, and **OATP1B3 (`IC50 = 36.4 µM`)**. Standard OTC silymarin carries low hepatic DDI risk due to poor absorption, but phytosome/high-dose strategies substantially increase victim-drug interaction risk (e.g., statins, fexofenadine) and bilirubin handling perturbations.
- **Classification:** Tolerable only as an unabsorbed/low-exposure OTC extract (`CHRONIC_DAILY_CANDIDATE` solely for crude silymarin at standard doses with `0` hERG/PAINS alerts), **NOT viable as a chronic systemic ROCK2 modulator** (`INTERMITTENT_PULSE_ONLY` / unfavorable therapeutic index if bioavailability-enhanced due to ~100 nM MCT8 blockade).

### 5. Lab & OTC Access
- **CAS:** `33889-69-9` (`PubChem CID: 441764`, `CHEMBL4802105`).
- **Procurement:** Readily available as a >=95% analytical reference standard from **PhytoLab, Sigma-Aldrich/MilliporeSigma, Cayman Chemical, Santa Cruz Biotechnology, MedChemExpress, and ChemNorm**. However, **not sold OTC as an isolated pure generic** (only present at ~10–20% inside unstandardized/standardized *Silybum marianum* extracts).

### Actionable Recommendation
Halt GPU MD spending on native silicristin. Only reconsider if an inexpensive **1-concentration biochemical ROCK2 & ROCK1 kinase assay** (<=10 µM) confirms genuine activity **and** medicinal chemistry analogs can lower TPSA (<110 Å²), block Phase II conjugation, and dial out **MCT8 (`~100 nM`)** and **OATP2B1/1B1** inhibition.