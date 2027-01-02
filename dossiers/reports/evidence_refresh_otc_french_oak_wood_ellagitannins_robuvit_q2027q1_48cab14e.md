<!-- task_key=evidence_refresh:otc:french_oak_wood_ellagitannins_robuvit:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh — French Oak Wood Ellagitannins (Robuvit®) — Q1 2027

**Verdict: CONFIRMED (Tier 3 retained)**

A live NCBI PubMed audit (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) and regulatory safety web check conducted on 2027-01-02 confirm that no new independent, multi-center, double-blind, placebo-controlled RCTs, standalone meta-analyses, or safety alerts warrant changing the Tier 3 classification.

#### 1. Safety & Regulatory Watch (2024–2026)
- **PubMed safety screen**: A query pairing `Robuvit` / `"French oak wood"` with hepatotoxicity, DILI, liver injury, case reports, withdrawals, alerts, or adverse/side effects returned **2 records** (`27404261`, `24572451`), both older hepatic registry evaluations already present in `current_pmids`—zero DILI or adverse-event case reports.
- **Regulatory alerts**: No FDA or EFSA safety alerts, recalls, or hepatotoxicity warnings for Robuvit® were identified.

#### 2. Key Recent & Unindexed Human/Clinical Publications
Only **1** PubMed record for `Robuvit` appeared from February 2026 onward (`41800904`, already in `current_pmids`): an open-label pilot registry study (`n=60` men aged 70–80 y; `300 mg/day` + standard management vs standard management for 3 months, *Minerva Med*, Feb 2026) reporting improved handgrip strength, vascularization, vigor, oxidative stress, and lower urinary 3-methylhistidine, with good tolerability. Because it is unblinded and non-placebo-controlled, it does not upgrade evidence quality past Tier 3.

Four newly verified Robuvit®-specific human/clinical PMIDs outside `current_pmids` are recommended for addition:
- **`39630115`** (*Minerva Gastroenterol (Torino)*, 2025 Mar; `doi:10.23736/S2724-5985.24.03787-2`) — *"Robuvit® supplementation reduces progression of non-alcoholic fatty liver disease in elderly subjects."* (PubMed record has no abstract; indexed as `Journal Article`, Belcaro/Cesarone group.)
- **`37534833`** (*Minerva Med*, 2024 Feb; `doi:10.23736/S0026-4806.23.08677-9`) — *"Altitude trekking and Robuvit®: fatigue prevention and recovery."* (PubMed record has no abstract; indexed as `Journal Article`, Belcaro/Cesarone group.)
- **`41394145`** (*Front Pharmacol*, 2025; `doi:10.3389/fphar.2025.1622479`) — Systematic review and network meta-analysis (18 studies, `n=2,062` breast cancer patients) evaluating 15 plant active substances including Robuvit® for QoL and fatigue. *Withania somnifera* ranked highest on QoL/fatigue/pain/nausea SUCRA probabilities; the review does not isolate Robuvit® as a superior standalone therapy.
- **`36995285`** (*Minerva Surg*, 2023 Aug; `doi:10.23736/S2724-5691.23.09885-4`) — Prior-period open-label pilot registry study (`n=51` completed: 29 Robuvit® `200 mg/day` + SM vs 22 SM controls, 6 weeks) on post-chemotherapy colon cancer fatigue, reporting improved fatigue, mood, handgrip strength, fitness, and plasma oxidative stress with no reported side effects.

#### 3. Contextual Preclinical Update
- **`39940368`** (*Nutrients*, 2025 Jan 30; `doi:10.3390/nu17030510`) evaluated generic *Quercus robur* L. extract (not explicitly standardized Robuvit®) *in vitro* in human leukocytes and M1-like macrophages, showing reduced pro-inflammatory cytokines, NF-κB p65 phosphorylation, NLRP3, and STAT3. Excluded from `new_pmids` to keep the registry focused on human/clinical Robuvit® evidence.

#### 4. Why Tier 3 Remains Appropriate
The clinical corpus remains heavily concentrated in a single investigator group (Belcaro/Cesarone, Minerva series) using open-label pilot registry designs rather than independent blinded RCTs. The sole double-blind placebo-controlled pilot RCT in `current_pmids` remains `32230721` (*Nutrients*, 2020), alongside its companion metabolomics study `32174825`. Existing Tier 3 framing accurately reflects preliminary/exploratory human evidence with favorable short-term tolerability.

```json
{
  "new_pmids": [
    "39630115",
    "37534833",
    "41394145",
    "36995285"
  ]
}
```