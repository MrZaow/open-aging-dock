<!-- task_key=supplement_red_team:bacillus_subtilis_de111 | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

### Red-Team Review — `bacillus_subtilis_de111` (Proposed Tier 4)

**Verdict: `APPROVE` (at Tier 4)**

All 8 staged PMIDs are valid PubMed-indexed papers about *Bacillus subtilis* DE111 (verified via pre-fetched NCBI checks plus Europe PMC abstracts/metadata; `33105368`, `36713219`, and `39631408` also confirmed live via NCBI `esummary.fcgi`). The staged entry is appropriately conservative for **Tier 4**: it avoids disease/longevity hype, clearly labels surrogate outcomes and small/short trials, and flags industry ties. No efficacy downgrade below Tier 4 or safety rejection is warranted.

---

### 1. PMID & Outcome Verification (8/8 Staged)

| PMID | Design / Sample / Dose | Funding / Affiliation | Verification vs Staged Entry |
| :--- | :--- | :--- | :--- |
| `33161737` | 4-wk RCT, 4 arms, healthy adults 18–65 y (BMI 20–34.9) | NIH NHLBI `R01 HL144611` (no Deerland grant listed) | **Accurate** (vs baseline: TC `-8 mg/dl`, `P=0.04`, CI `-13.40, -0.19`; non-HDL `-11 mg/dl`, `P=0.01`, CI `-12.43, -2.07`; LDL `P=0.06`; endothelial `P=0.05`). **Caveat:** non-HDL point estimate `-11` is noticeably asymmetric vs CI midpoint `-7.25` (likely abstract typo; verify full text before quoting CI); no multiplicity correction stated. |
| `34408741` | Crossover DB-PC, `n=11` ileostomy patients | Public grants (SFI, DAFM, Enterprise Ireland `IP20180711`); Deerland co-authors | **Accurate**: spores (`6.4×10^4`) and vegetative cells (`4.7×10^4` CFU/g dry effluent) at 3 h; spores `9.7×10^7` (~`10^8`) CFU/g at 6 h; vegetative cells `7.3×10^7` CFU/g at 7 h. |
| `33671071` | 4-wk pilot RCT, healthy adults | Deerland grant `5392726` | **Accurate**: increased anti-inflammatory cell populations after ex vivo LPS stimulation of PBMCs; GI perception, microbiota, IL-6, sIgA, and plasma zonulin largely unchanged (possible underpowering noted). |
| `30049931` | 12-wk RCT, `n=25` Div I baseball players (`13`/`12`), `10^9` CFU/d | Deerland Enzymes Inc. grant | **Accurate**: lower TNF-α (`p=0.024`); null on body comp, performance, testosterone, cortisol, IL-10, zonulin, SIgA, SIgM. |
| `33105368` | 10-wk RCT, `n=23` Div I female athletes (`11`/`12`), `5×10^9` CFU/d | No grant listed in Europe PMC metadata | **Accurate**: BF% group×time `p=0.015` (`-2.05±1.38%` vs `-0.2±1.6%`); null on strength, performance, muscle thickness. **Caveat:** small `n`, BODPOD/BIA, multiple outcomes without reported multiplicity adjustment. |
| `33462163` | 28-day RCT, `n=22` active adults (`11`/`11`), `10^9` CFU/d | Deerland Enzymes grant | **Accurate**: null on plasma AA AUC after 25 g whey (leucine `p=0.524`, BCAA `p=0.345`, EAA `p=0.512`, TAA `p=0.712`). |
| `33161736` | 8-wk RCT, children 2–6 y | Sequentia Biotech + Deerland authors | **Accurate**: no between-group overall microbiome shift; within-group alpha diversity ↑ and F/B ↓ (`P<0.05`). **Caveat:** abstract omits `n` and CFU dose; taxa shifts are within-group only (no clinical endpoints). |
| `36790091` | 2023 acute DB-PC ileostomy omics study | Deerland / Teagasc / Mercy Univ. Hospital Cork | **Accurate**: acute metabolomics/proteomics/sequencing only. **Caveat:** abstract cites germination "as early as 4 hours" vs 3 h in `34408741`; same Cork/Deerland ileostomy paradigm — do not count as an independent chronic clinical trial. |

---

### 2. Recent & Excluded Literature Check

Europe PMC `TITLE_ABS:"DE111"` search (12 total hits) confirms no missed single-strain human RCT or meta-analysis through 2026:
- `37026366` (2023, *Benef Microbes*, 98 adults, 45 d): multi-strain *Bacillus* cocktail containing DE111 — **correctly excluded** from primary single-strain `pmids`.
- `36713219` (2022, *Front Microbiol*): in vitro/in silico genomics/functional assay (Deerland/ADM).
- `39631408` (2024, *Benef Microbes*, NIH `R01 HL144611`): Western-diet mouse endothelial study (preclinical only).

---

### 3. Regulatory Status, Upper Limits & LiverTox

The staged safety fields currently say `"non vérifié"` / `"not verified"`. Targeted regulatory checks clarify:
- **FDA GRAS (`GRN 831`, Deerland, closed Aug 13, 2019; corrected Oct 7, 2019):** "No questions" letter for *B. subtilis* DE111 spore preparation in term infant formula (max `2×10^8` CFU/100 mL) and conventional foods/beverages (`1×10^6` to `1×10^10` CFU/serving).
- **EFSA QPS:** *Bacillus subtilis* holds species-level QPS status qualified by strain-level **absence of toxigenic potential** and **absence of acquired antimicrobial resistance genes**; no numeric daily UL.
- **NIH ODS:** No Tolerable Upper Intake Level (UL) established for probiotics.
- **LiverTox:** No DILI entry for *B. subtilis* or probiotics.
- **Clinical caution:** Retains appropriate warning for severely immunocompromised, critically ill, or central-venous-catheter patients (rare opportunistic *Bacillus* bacteremia risk at the genus level).

---

### 4. Non-Blocking Refinements Suggested

1. Replace `"non vérifié"` in `safety_fr/en` with the verified FDA GRN 831, EFSA QPS (conditional qualifications), NIH ODS (no UL), and LiverTox (no DILI entry) status.
2. Add missing URL entries for `36790091` and `33161736` to `refs` (currently 6 of 8 `pmids`).
3. Note the funding distinction precisely (`33161737` cites NIH `R01 HL144611`, while `33671071`, `33462163`, `30049931` disclose Deerland grants and `34408741`, `36790091`, `33161736` have Deerland co-authors).
4. Flag the non-HDL CI asymmetry in `33161737` if quoting CIs, and keep `36790091` framed as acute mechanistic omics rather than a separate efficacy RCT.