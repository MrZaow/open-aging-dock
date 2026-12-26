<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03706 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics & Safety Audit: Regorafenib (`nlrp3_BROAD_03706`)

### 1. Compound Identity & Pre-Fetched Context
- **Candidate:** Regorafenib (`BROAD_03706`, PubChem CID `11167602`, CAS `755037-03-7`)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`nlrp3`)
- **Physicochemical & Docking Profile:** MW `482.8 g/mol`, XLogP `4.2`, 5 rotatable bonds, consensus docking score `-9.292 kcal/mol`, development phase `Launched` (oncology).

### 2. Human Clinical Dosing & Pharmacokinetics (FDA Stivarga Label)
- **Approved Oral Regimen:** `160 mg` (four 40 mg tablets) orally once daily for the first `21 days of each 28-day cycle`, administered after a low-fat meal (<600 kcal, <30% fat). A high-fat meal increases mean AUC by `48%` versus fasted state.
- **Bioavailability (`%F`):** Mean relative bioavailability of tablets compared to an oral solution is `69%–83%`.
- **Plasma Protein Binding (`fu`):** Extensive binding at `99.5%` (`fu = 0.005`) for parent regorafenib; active metabolites `M-2` and `M-5` are `99.8%` (`fu = 0.002`) and `99.95%` (`fu = 0.0005`) bound, respectively.
- **Peak Plasma Concentration (`Cmax`) & Exposure (MW = 482.8 g/mol):**
  - **Single 160 mg dose:** Geometric mean total `Cmax = 2.5 µg/mL` (`5.178 µM` / `5,178.1 nM`) at median `Tmax = 4 h` (`AUC = 70.4 µg·h/mL`). **Unbound `Cmax = 25.89 nM` (`0.0259 µM`).**
  - **Steady state (repeated 160 mg QD):** Geometric mean total `Cmax = 3.9 µg/mL` (`8.078 µM` / `8,077.9 nM`, `AUC = 58.3 µg·h/mL`, inter-subject CV `35%–44%`). **Unbound `Cmax = 40.39 nM` (`0.0404 µM`).**
- **Elimination Half-Life (`t1/2`):** Geometric mean `28 hours` (range `14–58 h`) for regorafenib; `25 hours` (`14–32 h`) for `M-2`; `51 hours` (`32–70 h`) for `M-5`.
- **BBB / CNS Penetration:** LC-MS/MS studies in glioma/oncology patients detect regorafenib and `M-2`/`M-5` in human CSF at low nanomolar concentrations (`~1–10 nM`), representing moderate CSF penetrance and substantially lower exposure than plasma due to BBB restriction and `99.5%` protein binding.

### 3. Unbound Exposure vs. NLRP3 Potency & Literature Context
- Although regorafenib yielded a `-9.292 kcal/mol` consensus docking score against NLRP3, **no validated sub-100 nM biochemical `IC50` for direct NLRP3 inhibition has been established**:
  - **PMID `39895416`** reported suppression of SARS-CoV-2-induced NLRP3 inflammasome activation (reduced Caspase-1/GSDMD cleavage) in THP-1 macrophages and K18-hACE2 mice, without reporting a numerical `IC50`.
  - **PMID `35530283`** demonstrated that combining the dedicated NLRP3 inhibitor `RRx-001` with regorafenib attenuated *regorafenib-induced toxicity* in human CRC xenograft mice.
  - **PMID `38672578`** examined inflammasome induction by tyrosine kinase inhibitors in hepatocellular carcinoma, while **PMID `40415077`** and **PMID `38804602`** concern pyroptosis/NLRP3 oncology contexts.
- Consequently, unbound steady-state `Cmax` (`40.39 nM` plasma; `~1–10 nM` CSF) cannot be assumed to achieve potent direct NLRP3 engagement, and dose escalation is prohibited by toxicity.

### 4. ClinicalTrials.gov & Safety Assessment
- **ClinicalTrials.gov:** Pre-fetched oncology/PK trials include `NCT01002378` (food-effect PK, Phase 1), `NCT00960258` (Japanese solid tumors PK, Phase 1), `NCT04718909` (HCC, Phase 2), `NCT05608044` (CRC, Phase 2), and `NCT07148427` (gastric/GEJ adenocarcinoma, Phase 2). A ClinicalTrials.gov search found **zero** trials investigating regorafenib for aging, longevity, cellular senescence, Alzheimer's disease, or osteoarthritis.
- **Safety Block (FDA Prescribing Information):** Stivarga carries a **Boxed Warning for severe and sometimes fatal hepatotoxicity** (requiring baseline and periodic LFT monitoring and frequent dose interruption/reduction/discontinuation), as well as warnings for **severe/life-threatening hemorrhage** and **severe hypertension / hypertensive crisis**.

### 5. Verdict: `PK_SAFETY_BLOCK`
Regorafenib is disqualified for chronic or preventative geroprotective NLRP3 repurposing by severe oncology-grade multi-kinase toxicity (**FDA Boxed Warning for fatal hepatotoxicity**, hemorrhage, and hypertension) at the `160 mg` dose, where unbound `Cmax` (`25.9–40.4 nM` plasma; `~1–10 nM` CSF) also lacks demonstrated direct nanomolar NLRP3 potency.