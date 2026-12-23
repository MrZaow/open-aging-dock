<!-- task_key=pk_cmax_audit:cd38_BROAD_04005 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
SHA-68 (`CHEMBL1765704`, `InChIKey: SFRQIPRTNYHJHP-QHCPKHFHSA-N`, PubChem CID `52951680`, MW `445.49 g/mol`, `max_phase = None`, `oral = False`) is a selective preclinical Neuropeptide S receptor (NPSR1) antagonist (`PMID:18337476` / `PMC2583099`) with **zero human clinical trials, zero FDA labels, and zero human or oral `%F` data**. Rodent tool studies administer SHA-68 parenterally (typically **`40-50 mg/kg IP`** in mice/rats; `PMID:18337476`, `PMID:35631458`) or intra-cerebrally (`0.1-10 nmol` ICV; `PMID:40466934`).

### Plasma Cmax & Unbound Fraction vs Target Exposure
Although `PMID:18337476` (`PMC2583099`) noted that SHA-68 reaches pharmacologically active plasma and brain levels after `50 mg/kg IP` in mice, no absolute human or rodent `Cmax`, `AUC`, `t1/2`, or `%` PPB values were reported in ChEMBL or retrieved EuropePMC abstracts/open-access text. Recent medicinal chemistry papers explicitly highlight that SHA-68 suffers from **"suboptimal ADME profiles"** (poor aqueous solubility and rapid clearance; `PMID:40752839`, `PMID:34681248` / `PMC8538004`). In ChEMBL (`CHEMBL1765704`), SHA-68 shows NPSR antagonism (`pKb < 6.0` in HEK293 assays; `nM` Ca2+ blockade in `PMID:18337476`) and only weak `29.7%` SARS-CoV-2 3CL-Pro inhibition at `20 uM`, with **zero CD38 enzymatic IC50** (`-10.826 kcal/mol` docking, `STABLE_BINDER 1.832 A`).

### BBB Penetration & Tissue Distribution
With `MW = 445.49 Da`, `ALogP = 4.12`, and `PSA = 61.88 A^2`, SHA-68 crosses the rodent BBB after `50 mg/kg IP` to antagonize central NPS-induced hyperlocomotion and modulate hippocampal/amygdala neurotransmission (`PMID:18337476`, `PMID:35631458`), but CNS exposure is limited by rapid systemic clearance and poor solubility (`PMID:40752839`).

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (**0 aging trials**). No GLP toxicology, hERG, or cytotoxicity flags were retrieved in ChEMBL, though central NPSR1 blockade alters sleep/wake, anxiety, and orexinergic reward circuits (`PMID:38381789`, `PMID:40466934`).

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Preclinical NPSR1 tool SHA-68 (`CHEMBL1765704`) has **zero human clinical PK**, suboptimal ADME/solubility requiring `40-50 mg/kg IP` in rodents (`PMID:40752839`), no quantified unbound `Cmax`, and zero verified CD38 inhibition.