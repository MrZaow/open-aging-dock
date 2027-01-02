<!-- task_key=evidence_refresh:otc:acacia_mearnsii_bark_proanthocyanidin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (`acacia_mearnsii_bark_proanthocyanidin`, Tier 3)

Because the pre-fetched PubMed call returned `HTTP 429`, a live, rate-limited NCBI E-utilities sweep (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`) was run covering **2023–2027** (61 broad hits across *Acacia mearnsii*, black wattle, acacia polyphenol, and acacia bark terms; top 40 most recent records screened alongside targeted human/clinical-trial, flavonoid-unit, and key-author queries), complemented by web checks for non-PubMed clinical trials and FDA/EFSA safety notices.

#### 1. Baseline Evidence (`current_pmids`)
- **Human RCTs in baseline (2 small trials):** impaired glucose tolerance feeding trial (PMID `23837032`, 2013) and healthy-adult skin barrier/TEWL double-blind RCT (PMID `30526388`, 2019).
- **Preclinical, digestion, and review context:** `29621196`, `30037047`, `30049977` (2018), `31905679` (2019), `34120298`, and `34835989` (2021).

#### 2. Newly Verified PubMed Records (2024–Jan 2027)
**Zero** new human RCTs, systematic reviews, meta-analyses, or human adverse-event reports were found in PubMed. Nearly all 2024–early 2027 PubMed entries focus on ruminant/livestock methane reduction, animal nutrition, meat preservation (e.g., `39276430`), materials/leather tanning, water treatment, or invasion ecology. Two *A. mearnsii* bark characterization studies are added as supporting phytochemical context:
- **PMID `42053810`** (*Anal Bioanal Chem*, Jul 2026; epub Apr 29, 2026): Untargeted solvent-dependent metabolomics of *A. mearnsii* bark annotated 80 compounds (highest relative abundance in 50%/70% acetone and 70% methanol) and detected proanthocyanidin oligomers up to pentamers with (epi)catechin and (epi)gallocatechin chain initiators.
- **PMID `43262079`** (*Chem Biodivers*, Jan 2027): Green extraction optimization of black wattle bark residues (water and 40% v/v ethanol) yielding total phenolic content up to 723.69 mg GAE/g, antioxidant activity up to 88.60%, and flavonoid content of 55.29 ± 0.45 mg QE/g.

#### 3. Non-PubMed Clinical Trial Identified (Not Tier-Changing)
- **Baba et al., 2024** (*Functional Foods in Health and Disease*, 14(12):947–967; DOI: `10.31989/ffhd.v14i12.1420`; confirmed **not indexed in PubMed** via `esearch.fcgi`, count = 0): Randomized, double-blind, placebo-controlled, parallel-group study in healthy Japanese adults (BMI 25–30 kg/m²; 68 randomized, 65 analyzed: 32 active, 33 placebo) receiving 245 mg/day acacia bark-derived proanthocyanidins (6 tablets/day) for 12 weeks. Reported a statistically significant reduction in abdominal visceral fat area vs. placebo with no clinically problematic adverse events noted.
- **Weighting:** Single small, **industry-funded** (Acacia-No-Ki Co., Ltd., formerly Mimozax Co., Ltd.) surrogate-endpoint trial in a non-PubMed-indexed journal. It slightly reinforces existing preliminary metabolic evidence but does not meet the threshold for independent replication or Tier 2 promotion.
- **Disambiguation:** The 2026 Phase 3 `ACACIA-HCM` trial (NCT06081894) tests the drug aficamten and is unrelated.

#### 4. Safety & Regulatory Alerts (2024–2026)
- No dedicated FDA safety alerts, recalls, drug-induced liver injury flags, or EFSA hepatotoxicity warnings targeting *Acacia mearnsii* bark extract/proanthocyanidins were identified. Existing high-tannin theoretical cautions remain unchanged.

#### 5. Verdict
**`CONFIRMED` (Tier 3).** Existing human evidence remains preliminary (small Japanese RCTs with surrogate/skin/metabolic endpoints and manufacturer ties), with no safety escalation and no independent landmark RCTs or meta-analyses in PubMed.

```json
{
  "new_pmids": [
    "42053810",
    "43262079"
  ]
}
```