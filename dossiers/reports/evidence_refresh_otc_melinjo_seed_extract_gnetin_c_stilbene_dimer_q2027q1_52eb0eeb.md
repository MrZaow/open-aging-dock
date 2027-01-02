<!-- task_key=evidence_refresh:otc:melinjo_seed_extract_gnetin_c_stilbene_dimer:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Retrieval Note
The pre-fetched NCBI snapshot returned HTTP 429 (`Too Many Requests`), so live verification was run on 2027-01-02 directly against NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), ClinicalTrials.gov API v2, and targeted regulatory web checks.

### Human Clinical Trial & Meta-Analysis Watch
- **Existing baseline (`current_pmids`, all 8 verified live):** Four human intervention studies—`24454499` (2013, uric acid RCT), `31234376` (2019, Gnetin-C immunomodulatory/metabolic RCT), `32152335` (2020, adiponectin multimerization RCT), and `36328447` (2022, DsbA-L-focused RCT, *Yakugaku Zasshi*)—plus human PK/safety (`24495149`), preclinical acute/subchronic toxicity (`24602829`), mouse warfarin/trans-resveratrol interaction (`26947597`), and the 2025 narrative review (`40077738`, *Nutrients*).
- **2024–2026 PubMed scan:** Searching `("melinjo"[Title/Abstract] OR "gnetin C"[Title/Abstract] OR "Gnetum gnemon"[Title/Abstract])` for `2024–2027` returned **19 records** (`40077738` already tracked; 18 new). None are human RCTs, meta-analyses, or systematic reviews.
- **All-time PubMed RCT/placebo check:** Returned **4 hits**, all already present in `current_pmids`.
- **ClinicalTrials.gov API v2:** Returned **0 registered studies** for `melinjo OR "gnetin C" OR "Gnetum gnemon"` (consistent with prior human trials having been conducted in Japan outside this registry).

### Safety & Regulatory Watch
A broader 2023–2027 PubMed query (13 hits) and web checks for FDA/EFSA safety alerts, hepatotoxicity signals, or withdrawals found **no new safety alerts or human adverse-event reports** for melinjo seed extract (MSE) or gnetin C. Existing caution around potential anticoagulant interactions (e.g., warfarin, `26947597`) remains appropriate.

### Newly Verified Preclinical PMIDs Added (Cap: 4)
1. **`41290813`** (*Sci Rep*, 2025 Nov 25; `10.1038/s41598-025-25705-x`): Isolated gnetin C in high-fat diet (HFD) mice improved body weight and fasting glucose, promoted adiponectin multimerization via the PPARγ–DsbA-L axis, and modulated hepatic Sirt1 / paracrine FGF21 signaling—mechanistically aligning with human trials `32152335` and `36328447`.
2. **`39245578`** (*Exp Anim*, 2025 Jan 10; `10.1538/expanim.24-0050`): Dietary 1% (w/v) MSE prevented HFD-induced weight gain and NREM sleep/wake fragmentation in obese mice.
3. **`39058737`** (*J Med Food*, 2024 Oct; `10.1089/jmf.2024.k.0021`): Melinjo endosperm extract (0.1% and 0.5%) attenuated colonic inflammation in a DSS mouse colitis model (restoring Alcian blue mucus area and Mucin 2 mRNA at 0.5%) via the AMPK/NFκB/Sirt1 pathway.
4. **`38611022`** (*Cancers (Basel)*, 2024 Mar 29; `10.3390/cancers16071344`): Daily intraperitoneal gnetin C (7 mg/kg bw for 12 weeks) in MTA1-overexpressing *Pten*-null prostate cancer mice suppressed proliferation, angiogenesis, MTA1 levels, and mTOR signaling (S6K, 4EBP1) without observed toxicity.

*Other verified non-human items noted outside the 4-PMID cap:* `40393106` (*Biochem Biophys Res Commun*, 2025, `10.1016/j.bbrc.2025.152009`; in vitro darolutamide-resistant prostate cancer cells / NAD⁺ metabolism) and `41968764` (*Pharm Nanotechnol*, 2026, `10.2174/0122117385414050251209205041`; hard-shell nanoextract in CRL2522 fibroblasts and Wistar rat PK).

### Rationale for `CONFIRMED` (Tier 3)
Because human clinical evidence remains unchanged since 2022 and no meta-analyses, new registered ClinicalTrials.gov trials, or regulatory safety alerts emerged during 2024–2026, **Tier 3 remains accurate**. Preclinical publications reinforce mechanistic plausibility but do not justify promoting the tier.

```json
{
  "new_pmids": [
    "41290813",
    "39245578",
    "39058737",
    "38611022"
  ]
}
```