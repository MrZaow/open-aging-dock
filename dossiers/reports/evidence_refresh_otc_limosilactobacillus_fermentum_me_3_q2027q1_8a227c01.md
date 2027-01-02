<!-- task_key=evidence_refresh:otc:limosilactobacillus_fermentum_me_3:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Watch (Q1 2027): *Limosilactobacillus fermentum* ME-3 (OTC)

**Verdict: `CONFIRMED` (Tier 3 retained)**

#### 1. Search Scope & Nomenclature Check
Because the pre-fetched 2024–2026 queue was empty, live NCBI PubMed (`esearch` / `esummary` / `efetch`) queries were run across **both** the modern taxonomy (`"Limosilactobacillus fermentum"`) and legacy name (`"Lactobacillus fermentum"`), alongside `"ME-3"`, `"DSM 14241"`, and `"Reg'Activ"`. ClinicalTrials.gov API v2 was also queried (`"fermentum ME-3" OR "ME-3" probiotic`), returning 0 registered studies. False-positive `"ME-3"` chemistry/animal-feed hits (e.g., ruthenium complexes, persulfide complexes, broiler studies) were screened out via `esummary`.

#### 2. New Human Clinical & Safety Evidence (2024–2026)
- **New human RCTs / meta-analyses / systematic reviews:** None identified in 2024–2026 under either taxonomic name.
- **2024 narrative article (non-tier-moving):** One 2024 PubMed entry mentions ME-3 under legacy taxonomy — **PMID 39316535** (Pelton R, *Altern Ther Health Med*, Oct 2024, *"The Glutathione Theory of Aging"*). Because it is a broad narrative review rather than an RCT or systematic review, it is not added to the core atlas `new_pmids`. (A similar Sept 2022 article, **PMID 36644601**, *Integr Med (Encinitas)*, was likewise excluded.)
- **Safety / regulatory watch:** No FDA safety alerts, recalls, or negative regulatory actions specifically targeting ME-3 were identified. In January 2026, EFSA's BIOHAZ Panel published its three-year QPS list update — **PMID 41583337** (Allende A et al., *EFSA J*, Jan 2026, DOI `10.2903/j.efsa.2026.9823`), reviewing 340 notifications from October 2022 to September 2025 and streamlining qualifications (including updated guidance on acquired antimicrobial resistance genes). Note: the PubMed abstract highlights newly evaluated taxonomic units and revised qualifications rather than explicitly naming *L. fermentum*, so it is logged as the current regulatory framework companion updating **PMID 35126735** (2022 QPS statement), alongside the existing 2011 EFSA Article 13(1) opinion record (**PMID 42078721**, ID 3025).

#### 3. Missing Peer-Reviewed Preclinical Context (Not Tier-Moving)
Two verified peer-reviewed preclinical studies absent from `current_pmids` are added for completeness without altering Tier 3:
- **PMID 37047193** (De Gregorio A et al., *Int J Mol Sci*, Mar 2023, DOI `10.3390/ijms24076225`): *In vitro* Caco-2 monolayer and U937-macrophage co-culture study (indexed under *Limosilactobacillus fermentum* ME-3) evaluating protection against irinotecan- or LPS-induced paracellular permeability increase.
- **PMID 31991062** (Guilbaud A et al., *Mol Nutr Food Res*, Mar 2020, DOI `10.1002/mnfr.201901018`): 12-week *LepRdb/db* mouse study reporting reduced renal/pulmonary glycation markers (FL-furosine, free CML) with daily ME-3 gavage (10¹⁰ CFU).

#### 4. Tier 3 Rationale
Existing human clinical citations remain small, short-duration (3–4 week) studies from 2003–2016: an open pilot of fermented goat milk (`n=21`, **PMID 12908907**), a 21-day open goat milk arm (`n=21`) plus double-blind placebo-controlled capsule RCT (`n=24`) in healthy volunteers (**PMID 16080791**), a 3-week crossover RCT of a **multi-strain synbiotic** in asymptomatic *H. pylori*-colonized adults (`n=53`, **PMID 19344357**), and a 4-week **open-label** preliminary study of multi-ingredient Reg'Activ Cholesterol (**PMID 27793203**). Lack of large independent multicenter RCTs or clinical aging endpoints supports retaining **Tier 3**.

#### 5. Added PMIDs (`new_pmids`)
`41583337`, `37047193`, `31991062` (all verified via NCBI `esummary.fcgi`, none previously in `current_pmids`).

```json
{
  "new_pmids": [
    "41583337",
    "37047193",
    "31991062"
  ]
}
```