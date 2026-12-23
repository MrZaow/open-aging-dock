<!-- task_key=pk_cmax_audit:cd38_BROAD_00426 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Arcyriaflavin-A (`CHEMBL268368`, `STAUROSPORINE AGLYCON`, `InChIKey: KAJXOWFGKYKMMZ-UHFFFAOYSA-N`, MW `325.33 g/mol`, `max_phase = None`, `oral = False`) is a planar hexacyclic indolocarbazole natural product (`PMID:7925852`) with **zero human trials, zero FDA labels, and zero oral `%F` or clinical PK**. As highlighted in `PMID:41590715`, natural indolo[2,3-a]pyrrolo[3,4-c]carbazoles suffer from poor pharmacokinetic/solubility properties; accordingly, a 2025 melanoma xenograft study (`PMID:39948552` / `PMC11827473`) bypassed systemic dosing entirely and administered **intratumoral DMSO injections (`75 ug/100 mm^3` twice weekly)**.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No human or rodent `Cmax`, `AUC`, `t1/2`, or `%` PPB values exist in ChEMBL or EuropePMC. Against `-11.512 kcal/mol` CD38 docking (`STABLE_BINDER 1.675 A`, **0 verified CD38 IC50**), ChEMBL documents potent **nanomolar promiscuous kinase inhibition and cytotoxicity**:
- **`CaM kinase II` (`IC50 = 25.0 nM`)**
- **`CDK2/cyclin A2` (`IC50 = 135.0 nM`)**, **`CDK4/cyclin D1` (`IC50 = 140-199 nM`)**, **`CDK2/cyclin E` (`IC50 = 530-900 nM`)**, **`CDK5/p25` (`IC50 = 936 nM`)**
- **`PKC` (`IC50 = 310-550 nM`)**
- **Direct human carcinoma cytotoxicity**: **`NCI-H460 IC50 = 590 nM`**, **`HCT-116 IC50 = 850 nM`** (ChEMBL), plus G1 cell-cycle arrest, apoptosis, and neuroblastoma cytotoxicity (`PMID:39948552`, `PMID:42653354`).

### BBB Penetration & Tissue Distribution
Although `MW = 325.33 Da`, `ALogP = 3.84`, and `PSA = 77.75 A^2` fall within passive permeability limits, no CSF or brain PK measurements exist, and arcyriaflavin-A inhibits the **ABCG2 (`BCRP`) efflux transporter** at `10-20 uM` (`PMID:17575116`).

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (**0 aging trials**). In addition to `25-936 nM` multi-kinase/cell-cycle blockade (CaMKII/CDK2/CDK4/PKC) and `590-850 nM` antiproliferative cytotoxicity in ChEMBL, `PMID:40076762` (`PMC11899857`) required `0.1-5 uM` in vitro to suppress osteoclastogenesis while `PMID:42653354` documented dose-dependent neuroblastoma viability loss and Annexin V apoptosis.

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Preclinical staurosporine aglycon `CHEMBL268368` is a **sub-micromolar cytotoxic multi-kinase inhibitor** (`CaMKII 25 nM`, `CDK4 140 nM`, `NCI-H460 590 nM`, `HCT-116 850 nM`) with poor systemic solubility/PK (`intratumoral DMSO` in vivo) and zero CD38 validation.