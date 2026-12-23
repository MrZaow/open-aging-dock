<!-- task_key=pk_cmax_audit:cd38_BROAD_02837 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
ML228 (`CHEMBL2144958`, `InChIKey: QNRODODTMXCRKU-UHFFFAOYSA-N`, PubChem CID `46742353`, MW `415.50 g/mol`, `max_phase = None`, `oral = False`) is an NIH MLPCN iron-chelating hypoxia-inducible factor (HIF-1alpha) pathway activator (`PMID:22172704` / `PMC3251333`) with **zero human clinical trials, zero FDA labels, and no human or animal oral `%F` data**. Preclinical in vivo studies dosed ML228 parenterally in DMSO: e.g., `0.03 mg/mL x 0.1 mL` (`0.003 mg/mouse`, `~0.1-0.15 mg/kg`) **intraperitoneally QD for 5 days** in aged (`23-25 mo`) mice (`PMID:33064329` / `PMC7756517`), and IP in rat global ischemia and spinal cord injury models (`PMID:27383646`, `PMID:28450910`).

### Plasma Cmax & Unbound Fraction vs Target Exposure
No quantitative `Cmax`, `AUC`, `t1/2`, or `%` PPB values exist in ChEMBL or EuropePMC (`ALogP = 5.88`, `PSA = 63.59 A^2`, `Ro5 = 1`). In U2OS cells (`CHEMBL2144958`), ML228 activates HIF-1alpha/VEGF at **`EC50 = 1.12-1.63 uM`** (iron-reversible chelation in PubChem `AID 493228/493237`, `9.2-9.5 uM`), while **zero CD38 biochemical IC50** is verified (`-10.491 kcal/mol` docking, `STABLE_BINDER 1.721 A`). Crucially, ChEMBL radioligand-displacement safety profiling at **`10 uM`** reveals **massive promiscuous GPCR/ion-channel off-target blockade**:
- **`hERG (KCNH2)`: `86%` inhibition** (QT prolongation / arrhythmia risk)
- **`5-HT2B`: `92%` inhibition** (cardiac valvulopathy flag)
- **`Rat Na+ channel site 2`: `105%` inhibition**
- **`DAT`: `87%`**, **`Mu-opioid`: `85%`**, **`A3`: `80%`**, **`Kappa-opioid`: `71%`**, **`NET`: `67%`**, **`D3`: `67%`**, **`H1`: `65%`**, **`L-type Ca2+ channel`: `56%`**.

### BBB Penetration & Tissue Distribution
Although `PSA = 63.59 A^2` and systemic IP ML228 modulated hippocampal cytokines after rat ischemia (`PMID:27383646`), `ALogP = 5.88` drives high protein binding and broad CNS/cardiac ion-channel and monoamine-transporter off-target occupancy.

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (**0 aging trials**). Iron chelation, `86%` hERG blockade, `92%` 5-HT2B, `105%` Na+ channel inhibition, and `85-87%` opioid/DAT promiscuity at `10 uM` represent severe preclinical safety blocks.

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Preclinical iron-chelating tool ML228 (`CHEMBL2144958`) exhibits **severe off-target cardiotoxic/neurotoxic flags at 10 uM (`86% hERG`, `92% 5-HT2B`, `105% Na+ channel`, `87% DAT`, `85% mu-opioid`)**, high `ALogP = 5.88`, no quantitative PK, and zero CD38 potency.