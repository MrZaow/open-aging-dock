<!-- task_key=evidence_refresh:otc:fursultiamine_ttfd:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: Tier 3 CONFIRMED (90-Day Living-Evidence Refresh — Q4 2026)

A refresh combining the pre-fetched PubMed dataset, live NCBI E-utilities queries (2020–2026 plus all-time clinical trial/meta-analysis filters), ClinicalTrials.gov screening, and regulatory safety searches confirms that **Tier 3** remains appropriate for **Fursultiamine (TTFD)** as an OTC supplement.

### 1. New Human RCTs, Meta-Analyses & Trial Pipeline (2024–2026)
- **Pre-fetched window (`pubmed_recent_2024_2026`)**: 0 records.
- **Live PubMed verification (2023–2026)**: 0 new human randomized controlled trials, systematic reviews, or meta-analyses on fursultiamine/TTFD. Across all publication years, PubMed indexes only 6 records under trial/meta-analysis publication types, of which the relevant core human studies are already represented in `current_pmids` (`27707509`, `9202948`, `8815393`); two older non-RCT pilot/open-label trials (`21963510`, 2011, n=5 healthy volunteers, no GI peptide effect; `12195231`, 2002, n=10 ASD pilot using rectal suppositories) and one fish study (`18536500`, 2008) do not justify any tier upgrade.
- **ClinicalTrials.gov**: No registered trials specifically matching fursultiamine, thiamine tetrahydrofurfuryl disulfide, or TTFD.

### 2. Newly Verified PubMed Records Not in `current_pmids`
- **PMID `42476772` (2026 Jul 18, *Intern Med*, Case Report)**: *Refeeding Syndrome Induced by Fursultiamine Infusion in Wernicke Encephalopathy: A Case Report.* An older adult woman developed refeeding syndrome after high-dose intravenous fursultiamine; the authors attributed the excess caloric load to **glucose contained in the parenteral fursultiamine formulation** rather than an oral supplement toxicity mechanism.
- **PMID `40008856` (2024 Nov 26, *J Physiol Sci*, Rat Study)**: Acute TTFD injection in rats promoted EEG/EMG-measured arousal, reduced SWS and REM sleep, and increased physical activity (linking prior mPFC dopaminergic findings to wakefulness). Preclinical only; does not alter human clinical tier.
- **PMID `40429641` (2025 May 8, *Int J Mol Sci*, In Silico / In Vitro Screen)**: High-throughput molecular dynamics screen of 1,031 drugs identified fursultiamine among five candidates binding PD-L1 with cytotoxicity in A549 cells (pivmecillinam was the leading hit). Exploratory only; no human oncology implication.
- **PMID `33867124` (2021 May 28, *Biochem Biophys Res Commun*, Published Erratum)**: Erratum associated with existing `current_pmids` human PET imaging record `33812058` (11C-labeled TTFD, first-in-human).

### 3. Safety & Regulatory Check (2024–2026)
- **FDA / EFSA / Hepatotoxicity**: No new FDA or EFSA safety alerts, product recalls, or oral hepatotoxicity/DILI warnings specifically concerning fursultiamine/TTFD were identified for 2024–2026.
- **Parenteral hypersensitivity note (background context)**: PMID `37460290` (2023, *Arerugi*, Japanese case report with English abstract) describes anaphylaxis to an IV vitamin B1 derivative (thiamine disulfide phosphate) with positive skin testing to "fluthiamine hydrochloride" (exact spelling in abstract), underscoring rare hypersensitivity risk with **IV** vitamin B1 derivative infusions rather than standard oral OTC use.
- **Existing mechanistic/PK base unchanged**: `current_pmids` already includes the 2025 thiol-redox/Nrf2 cell study (`39302148`, *Biofactors*), human PK/bioavailability studies (`8120670`, `9587048`, `27707509`), first-in-human PET imaging (`33812058`), and older small human trials (`9202948`, `25566430`, `8815393`).

### 4. Data Hygiene Note
Two items returned in pre-fetched `pubmed_general_rcts` — `34277457` (2021 *Front Oncol*, hepcidin in liver cancers) and `17300886` (2007 *Int J Pharm*, cyanocobalamin stability in sugar-coated tablets) — are unrelated to fursultiamine/TTFD and were excluded from `new_pmids`.

### Conclusion
No evidence supports revising the current **Tier 3** classification or core OTC efficacy/safety framing. Four newly verified fursultiamine/TTFD PMIDs (`42476772`, `40008856`, `40429641`, `33867124`) are supplied in `new_pmids` for living-evidence completeness.

```json
{
  "new_pmids": [
    "42476772",
    "40008856",
    "40429641",
    "33867124"
  ]
}
```