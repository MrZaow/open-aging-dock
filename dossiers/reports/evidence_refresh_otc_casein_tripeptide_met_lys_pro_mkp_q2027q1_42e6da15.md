<!-- task_key=evidence_refresh:otc:casein_tripeptide_met_lys_pro_mkp:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (q2027q1 Watch)

- **Candidate:** Casein Tripeptide Met-Lys-Pro (MKP) (`casein_tripeptide_met_lys_pro_mkp`, OTC)
- **Verdict:** **CONFIRMED** — **Tier 3** remains appropriate.
- **Databases Checked (through 2027-01-02):** Live NCBI PubMed (`esearch`/`esummary`/`efetch`), PMC (`PMC11397617`), Europe PMC (2024–2027), and ClinicalTrials.gov API v2 (`0` registered studies; Japanese trials register on UMIN). External EFSA/FDA web portals were not directly searchable in this run (no EFSA/FDA/safety-alert records returned on PubMed).

### Verification of Existing Bibliography (8 Current PMIDs)

All 8 indexed PMIDs resolved cleanly on PubMed with **no errata, comments, or retractions**:

- **Blood-pressure RCT — PMID `39275290`** (*Nutrients*, 2024 Sep 3; `UMIN000052102`, `PMC11397617`, DOI `10.3390/nu16172975`): Double-blind, placebo-controlled, parallel-group trial in `n=121` healthy Japanese adults with SBP 120–139 and/or DBP 80–89 mmHg receiving `100 μg/day` MKP powder or placebo for 12 weeks. Week-12 ANCOVA LS mean ± SE: SBP `123.0 ± 1.4` vs `128.1 ± 1.4 mmHg` (`p < 0.05`; change `−7.6 ± 10.2` vs `−2.7 ± 10.3 mmHg`), DBP `77.4 ± 0.9` vs `80.1 ± 0.9 mmHg` (`p < 0.05`; change `−4.0 ± 6.7` vs `−1.1 ± 6.2 mmHg`). No MKP-related adverse events. Limitation: 7 of 8 authors are employed by Morinaga Milk Industry Co., Ltd.
- **Bioavailability — PMID `39160040`** (*Food Res Int*, 2024 Oct; DOI `10.1016/j.foodres.2024.114831`): In vitro transport in Caco-2 (`Papp 0.57 ± 0.14 × 10^-7 cm/s`) and hiSIECs (`1.03 ± 0.44 × 10^-7 cm/s`); casein hydrolysate protected intact MKP from degradation and increased transport versus synthetic MKP alone.
- **High-dose safety RCT — PMID `33598151`** (*Food Sci Nutr*, 2021 Feb; DOI `10.1002/fsn3.2028`): 4-week RCT (`n=30`, `1,000 μg/day` vs placebo). No clinically relevant lab, BP, or anthropometric abnormalities and no MKP-related adverse events.
- **Cognition RCT — PMID `32546992`** (*Clin Interv Aging*, 2020; DOI `10.2147/CIA.S253116`): 24-week RCT (`n=268` adults without dementia, `200 μg/day` as four `50 μg` tablets). **Primary outcome (ITT ADAS-cog total score) was non-significant**; only the orientation subscale improved (`p = 0.022`). No serious MKP-related adverse events.
- **Preclinical foundation:** `35964178` (2022, APP/PS1 mice), `28158298` (2017, Aβ1-42 ICV mice), `25442576` (2015, ACE `IC50 = 0.43 μM`, oral absorption & SHR BP lowering), `23993549` (2013, αS2-casein CH-3 hydrolysate discovery, ACE `IC50 = 0.3 μM`).

### Screening of 2024–early 2027 Hits (Excluded Collisions)

No newly published human RCTs, meta-analyses, or safety alerts specifically testing MKP were found after `39275290` / `39160040`. Recent hits were verified and **excluded as distinct peptides or acronym collisions**:

- **`43260668`** (*Food Sci Nutr*, 2027 Jan, `UMIN000059387`): 10 g/day safety RCT of **MMP1C**, a distinct Morinaga skin-health casein hydrolysate.
- **`43047134`** (*J Cosmet Dermatol*, 2026 Jul): Skin dullness/AGEs RCTs of **MMP1C** and **MMP2W** (not MKP).
- **`40263513`** (*Sci Rep*, 2025 Apr 22): Antihypertensive RCT of **HCP-C7C12** (`GPFPIIV` / `FFVAPFPEVFGK`), distinct casein peptides.
- **`38789103`** (*J Agric Food Chem*, 2024 Jun 5): 19-aa lactononadecapeptide (not MKP).
- **`42231856`** (*J Alzheimers Dis*, 2026 Jul), **`43028056`** (2026 Nov), **`40818599`** (2026 Feb): **MKP-1** phosphatase / unrelated hits.

### Newly Added Supporting PMID

- **`32922259`** (*Front Neurosci*, 2020; 14:845, `PMC7457086`, DOI `10.3389/fnins.2020.00845`): Older preclinical (not 2024–2026 clinical) study in male SHRSP/Izm hypertensive rats showing improved 181-day survival with CH-3 and reduced MRI hemorrhagic lesions, diencephalic atrophy, astrogliosis, aldosterone, and corticosterone after 4 weeks of synthetic MKP. Does not alter the tier.

### Rationale for Keeping Tier 3

Modest placebo-controlled BP lowering at `100 μg/day` (`39275290`) and clean short-term high-dose safety (`33598151`) support keeping MKP above preclinical-only tiers, while single-sponsor (Morinaga) concentration, lack of independent non-Japanese replication, absence of meta-analyses or hard outcomes, and the null primary cognitive endpoint (`32546992`) preclude upgrading above Tier 3.

```json
{
  "new_pmids": [
    "32922259"
  ]
}
```