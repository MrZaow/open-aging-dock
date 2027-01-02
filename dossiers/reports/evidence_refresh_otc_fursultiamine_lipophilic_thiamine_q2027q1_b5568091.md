<!-- task_key=evidence_refresh:otc:fursultiamine_lipophilic_thiamine:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Scope & Recovery from Prefetch 429
The pre-fetched PubMed snapshot returned `HTTP Error 429: Too Many Requests`. Live verification was executed via NCBI PubMed `esearch.fcgi` / `esummary.fcgi` (2024–2027 window, cross-checked against Europe PMC full abstracts), ClinicalTrials.gov API v2, and web checks for FDA, EFSA, PMDA, and TGA safety actions.

### Baseline Evidence (`current_tier: 3`, `current_pmids`)
Live `esummary.fcgi` verification confirmed the existing 8 baseline references cover human oral PK/multivitamin bioavailability (`8120670`, `27707509`), first-in-human `[11C]`-TTFD PET imaging (`33812058`), small/older exercise and Alzheimer's trials (`9202948`, `25566430`, `8815393`), a vitamin B review (`31644020`), and EFSA 2016 dietary reference values for thiamin (`42006014`).

### 2024–2026 Literature & Registry Findings
Out of **9 PubMed records** returned for fursultiamine / TTFD / Alinamin in 2024–2026, **zero** are new human RCTs or meta-analyses testing oral fursultiamine/TTFD for aging, cognition, fatigue, or cardiometabolic endpoints. ClinicalTrials.gov lists only **1 study** (`NCT02423811`, esophageal cancer chemoradiotherapy, completed December 2017, last updated March 2019).

#### 4 Relevant Newly Verified PMIDs (added to `new_pmids`)
- **PMID `43259642`** (*Curr Med Chem*, 2026 Dec 29 — Narrative Review, Aleshin & Artiukhov): Reviews pleiotropic antioxidant and anti-inflammatory mechanisms of thiamine and lipophilic derivatives (NADPH maintenance, reversible thiazolium ring opening with Trx/GSH redox cycling, Nrf2/ARE activation, NF-κB and p38 MAPK suppression). Explicitly notes clinical evidence remains inconsistent (small samples, heterogeneity, limited bioavailability) and calls for adequately powered RCTs.
- **PMID `42476772`** (*Intern Med*, 2026 Jul 18 — Case Report, Ishikawa et al.): Older adult woman developed refeeding syndrome after high-dose **intravenous** fursultiamine infusion for Wernicke encephalopathy; authors attribute this to the caloric contribution of **glucose contained in the parenteral preparation** exceeding recommended intake despite oral restriction. This is an inpatient IV formulation/excipient caution, not an oral OTC supplement toxicity signal.
- **PMID `39302148`** (*Biofactors*, 2025 Jan–Feb; epub 2024 Sep 20 — In Vitro, Folda et al.): Compares thiamine disulfide, sulbutiamine, and fursultiamine in Caco-2 cells; GSH and thioredoxin reductase (TrxR) reduce these disulfides to active thiol species, protecting against tert-butyl hydroperoxide oxidative stress and upregulating nuclear Nrf2, NQO1, and TrxR.
- **PMID `40008856`** (*J Physiol Sci*, 2024 Nov 26 — Preclinical Rat EEG/EMG, Hata et al.): Acute TTFD injection in rats promotes arousal, reduces slow-wave sleep (SWS) and REM sleep, and increases physical activity, consistent with dopaminergic regulation in the mPFC. Relevant hypothesis-generating context for sleep/arousal timing, not human clinical efficacy.

#### Excluded / Off-Topic 2024–2026 Hits
- **`42107294`** (*J Pediatr Urol*, 2026 Aug): Randomized trial of **sulbutiamine** (distinct derivative) vs imipramine in pediatric nocturnal enuresis.
- **`41654323`** (*Laryngoscope*, 2026 Jul) & **`39660677`** (*Rhinology*, 2025 Feb): Diagnostic intravenous Alinamin olfactory test studies.
- **`41281732`** (*Surg Case Rep*, 2025): Postoperative Wernicke encephalopathy case rescued with IV fursultiamine.
- **`40429641`** (*Int J Mol Sci*, 2025 May): In silico/in vitro PD-L1 drug-repositioning screen (pivmecillinam highlighted as lead).

### Regulatory & Safety Check
No FDA, EFSA, PMDA, or TGA safety alerts, recalls, or black-box warnings specifically affecting oral fursultiamine/TTFD were identified for 2024–2026.

### Verdict Rationale
**`CONFIRMED` (Tier 3).** Existing human evidence remains limited to PK/PET imaging and older small trials, with no new 2024–2026 human RCTs, meta-analyses, or oral OTC safety alerts justifying a tier change or atlas copy rewrite.

```json
{
  "new_pmids": [
    "43259642",
    "42476772",
    "39302148",
    "40008856"
  ]
}
```