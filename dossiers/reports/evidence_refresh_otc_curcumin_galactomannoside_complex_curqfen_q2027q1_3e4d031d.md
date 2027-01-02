<!-- task_key=evidence_refresh:otc:curcumin_galactomannoside_complex_curqfen:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day PubMed Evidence Refresh Summary

**Verdict: `CONFIRMED` (Tier 3 retained)**

A live NCBI PubMed audit through December 2026 (covering `CurQfen`, `curcumin-galactomannoside`, `curcumagalactomannoside`, `CGM`, `FenuMat`, and curcuminoid hepatotoxicity/DILI terms) identified no newly published, independently replicated standalone human RCT or CurQfen-specific hepatotoxicity case report that warrants revising **Tier 3**. The core evidence base already captured in `current_pmids` (`27043120`, `30889454`, `32678677`, `33210408`, `33467250`, `39081970`, `34195017`, `36252717`) remains an accurate reflection of the clinical evidence.

### Newly Added Verified PMIDs (`new_pmids`)

- **PMID `42364655`** — Akhtar N, Barnes J, Gardiner P et al., *Pharm Biol* 2026 Dec (epub Jun 27, 2026), 64(1):866–901. Comprehensive USP Dietary Supplement Admission Evaluation and Labeling Expert Committee review on rare hepatotoxicity associated with turmeric and curcuminoid supplements. Reports that clinically apparent liver injury typically occurs after 1–4 months of use, generally resolves after discontinuation (rare acute liver failure), often involves concomitant products, and likely reflects idiosyncratic, immune-mediated injury with possible genetic susceptibility. Recommends adding cautionary labeling advising consultation for prior liver disease and stopping for abdominal pain, dark urine, or jaundice. This reinforces the class-level hepatic caution already reflected by `36252717` (DILIN) without changing CurQfen's tier.
- **PMID `36655498`** — Matthewman C, Krishnakumar IM, Swick AG, *Nutr Res Rev* 2024 Jun (epub Jan 19, 2023), 37(1):14–31. Dedicated review of 26 CGM manuscripts (14 preclinical, 12 clinical) covering pharmacokinetics, tissue distribution, and "free" unconjugated curcuminoids. Should be interpreted with awareness of industry co-authorship/affiliation.
- **PMID `33295851`** — Khanna A, Das SS, Kannan R et al., *Nutr Neurosci* 2022 Jun (epub Dec 9, 2020), 25(6):1240–1249. Earlier standalone double-blind pilot RCT (n=18 healthy adults, 500 mg CGM vs unformulated curcumin vs placebo BID × 30 d) showing increased α- and β-waves, reduced α/β ratio (p < 0.05), and faster audio-visual reaction times, supporting the cognitive-penetration hypothesis alongside `39081970`.
- **PMID `30345312`** — Krishnareddy NT, Thomas JV, Nair SS et al., *Biomed Res Int* 2018 (CTRI/2018/03/012385). Earlier standalone double-blind RCT (n=48 chronic alcoholics, 250 mg CGM BID × 8 wk) reporting reductions in transaminases (-31%) and GGT (-29%) vs placebo (~+9.5%), with improved GSH/SOD/GPx and lower IL-6/CRP (p < 0.001). Note published corrigendum `30941366` (2019).

### Other 2024–2026 Context (Not Added to Core `pmids`)

- **Co-delivery FenuMat trials:** `39469483` (*Front Allergy* 2024, CTRI/2021/01/030355) used CGM as a comparator arm vs Immufen (CQAB) in mild allergic rhinitis, where CQAB outperformed CGM on TNSS, sleep (BIS), and mood (POMS-SF). `40667507` (*Front Pharmacol* 2025) evaluated FenuMat-Boswellia and curcumin-Boswellia co-delivery rather than standalone CurQfen.
- **Carrier toxicology:** `42948346` (*Toxicol Rep* 2026 Jun, epub Dec 2025) reported negative Ames testing and Wistar rat OECD 423/408 toxicity studies for the FenuMat fenugreek galactomannan carrier (LD50 > 2000 mg/kg; 90-day NOAEL 1000 mg/kg).
- **Independent reviews & safety signal:** `43030140` (*Nutrients* 2026 Oct) cautioned that higher systemic curcuminoid bioavailability does not establish clinical superiority or dose equivalence across formulations, flagging small trials, industry relationships, idiosyncratic liver injury, and drug interactions. `42411087` (*Curr Pharm Des* 2026 Jul) and `42942913` (*Nutrients* 2026 Oct) cite CurQfen among bioavailable cognitive candidates while calling for larger standardized RCTs. A targeted PubMed adverse/DILI query for CurQfen/CGM returned only `34195017` (already indexed), confirming no CurQfen-specific liver injury case report in PubMed through 2026.

### Tier Justification

Standalone CGM human data still derive predominantly from small, largely sponsor-affiliated trials with heterogeneous indications and endpoints, while class-level regulatory and USP (2026) hepatotoxicity warnings apply to concentrated curcuminoids. Retaining **Tier 3** with explicit hepatic monitoring precautions remains warranted.

```json
{
  "new_pmids": [
    "42364655",
    "36655498",
    "33295851",
    "30345312"
  ]
}
```