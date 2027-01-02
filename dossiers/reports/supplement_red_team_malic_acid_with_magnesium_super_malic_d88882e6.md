<!-- task_key=supplement_red_team:malic_acid_with_magnesium_super_malic | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Audit: `malic_acid_with_magnesium_super_malic` (Proposed Tier 4)

**Verdict: `APPROVE` (for Tier 4 placement, with required safety/PK editorial updates)**

All 4 staged PMIDs are valid and accurately summarized, there is no efficacy overhype, and Tier 4 accurately reflects weak, negative, unreplicated human evidence with zero longevity data. However, the staged entry explicitly left regulatory upper limits (ULs), drug interactions, LiverTox status, and PK notes as "not verified" / "not consulted." These verified findings should replace those placeholders before or upon publication.

### 1. PubMed Citation Verification (Live `esummary` + `efetch`)

| PMID | Verified Citation | Audit Result |
| :--- | :--- | :--- |
| `8587088` | Russell IJ et al., *J Rheumatol* 1995 May; 22(5):953–958 | **Valid & accurate.** Proprietary tablet (`Super Malic`: 200 mg malic acid + 50 mg magnesium); n=24 primary FM crossover RCT (3 tabs bid, 4 weeks/course, 2-week washouts) showed no clear treatment effect vs placebo. Uncontrolled 6-month open-label escalation (up to 6 tabs bid) reported reduced pain/tenderness "without limiting risks." |
| `31150373` | Ferreira I, Ortigoza Á, Moore P, *Medwave* 2019 May 28; 19(4):e7633 | **Valid & accurate.** Epistemonikos/GRADE synthesis (7 systematic reviews, 11 primary studies, only 1 RCT): little or no difference on pain or depressive symptoms. |
| `29457627` | Thorpe J et al., *Cochrane Database Syst Rev* 2018 Feb 19; 2(2):CD010585 | **Valid & accurate.** 16 studies (1,474 adults); only 1 malic acid + magnesium trial (24 participants). Note: GRADE "very low" reflects review-wide risk of bias/small size/heterogeneity, not a separate Super Malic meta-analysis. |
| `11783837` | Moulin DE, *Clin J Pain* 2001 Dec; 17(4 Suppl):S86–93 | **Valid & accurate.** Classifies malic acid with magnesium as having evidence of no effectiveness for fibromyalgia. |

All 4 `refs` URLs resolve to the matching PubMed IDs. A live PubMed search for `Super Malic` or `malic acid` + `magnesium` + `fibromyalgia` returned only these 4 records, confirming **no blinded replication RCT in >30 years**. Unrelated pre-fetched hits (e.g., `40458577`, `43044506`, `42317498`, `38961457`, `6509028`) were appropriately excluded.

### 2. Clinical Framing & Dose vs. Regulatory Upper Limits

- **No overhype:** Subtitle, verdict, and evidence text properly emphasize the negative blinded phase and lack of control in the open-label phase.
- **Missing dose/UL flag (key finding):** The staged `dose_form_*` field lists Russell 1995 regimens without noting total daily magnesium exposure:
  - **Blinded phase (3 tabs bid = 6/day):** 1,200 mg malic acid + **300 mg magnesium/day** — exceeds the **EFSA UL (250 mg/day)** for supplemental magnesium, below the **NIH ODS UL (350 mg/day)**.
  - **Open-label escalation (up to 6 tabs bid = 12/day):** 2,400 mg malic acid + **600 mg magnesium/day** — exceeds **both EFSA (2.4x) and NIH ODS (1.7x) ULs** for supplemental magnesium. *(Verify elemental Mg vs. salt basis in full text before quoting doses; the abstract states "magnesium (50 mg).")*
- **Note on proprietary context:** Russell 1995 describes `Super Malic` as a proprietary tablet; no subsequent independent blinded RCT exists.

### 3. Verified Safety, Upper Limits, Drug Interactions & LiverTox

- **Supplemental magnesium ULs (replace "not verified"):**
  - **EFSA / SCF:** **250 mg/day** elemental magnesium from readily dissociable supplements/fortified foods (adults & children ≥4 y), based on mild osmotic diarrhea. Confirmed in EFSA ANS Panel 2018 (PMID `32625931`, *EFSA J* Jun 2018).
  - **NIH ODS:** **350 mg/day** supplemental magnesium for adults (non-food sources).
- **Renal risk (confirmed):** Impaired renal function/CKD increases risk of hypermagnesemia due to reduced urinary clearance (NIH ODS).
- **Drug interactions (confirmed, NIH ODS):**
  - Oral bisphosphonates: separate by ≥2 hours.
  - Tetracyclines & fluoroquinolones: reduced absorption via chelation; take antibiotic ≥2 h before or 4–6 h after Mg.
  - Diuretics: loop/thiazide increase urinary Mg loss; potassium-sparing reduce loss.
  - Long-term PPIs (≥1 year): risk of hypomagnesemia requiring monitoring.
- **LiverTox (confirmed):** No standalone LiverTox monograph or hepatotoxicity likelihood score for malic acid + magnesium / magnesium malate. LiverTox's overview of trace elements/metals notes no evidence that typical magnesium supplementation causes liver injury (very low/unlikely DILI risk).

### 4. Pharmacokinetics & Bioavailability (Update `pk_liver_*`)

- **EFSA 2018 (PMID `32625931`):** For di-magnesium malate (DMM), insufficient applicant data prevented confirming dissociation into Mg and malic acid; if dissociated, Mg bioavailability appears similar to authorized sources. EFSA warned proposed use levels could exceed the **250 mg/day UL** in food supplements and FSMPs.
- **Preclinical only:** Rat single-dose PK (PMID `29679349`, *Biol Trace Elem Res* 2019 Jan) reported higher serum AUC for magnesium malate vs oxide/citrate, but **no human clinical PK/efficacy advantage is established** for the Super Malic combination.

### 5. Required Pre-Publish Edits

1. Replace `"mémoire, non vérifié"` / `"not verified"` in `safety_*` and `pk_liver_*` with the verified EFSA (250 mg/d) and NIH ODS (350 mg/d) ULs, drug-interaction spacing rules, renal risk, LiverTox note, and PMID `32625931`.
2. Explicitly flag in `dose_form_*` that Russell 1995's 300 mg/d (blinded) and up to 600 mg/d (open-label) regimens exceed EFSA (and, at 600 mg/d, NIH ODS) supplemental magnesium ULs.
3. Optionally note the 1995 study tested a proprietary formulation with zero blinded replication in 30+ years.