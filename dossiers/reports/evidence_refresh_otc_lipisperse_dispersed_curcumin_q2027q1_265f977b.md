<!-- task_key=evidence_refresh:otc:lipisperse_dispersed_curcumin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: LipiSperse-Dispersed Curcumin (HydroCurc)

**Verdict:** **CONFIRMED** at **Tier 3** (OTC).

#### 1. Direct PubMed Audit (Bypassing Pre-Fetch HTTP 429)
Because the automated pre-fetch encountered HTTP 429, live NCBI PubMed E-utilities (`esearch`, `esummary`, `efetch`) queries were executed across all years and 2024–2027.
- Searching `HydroCurc OR LipiSperse` (all fields) returns **9 total PubMed records**:
  - **6 already tracked in `current_pmids`:** `29974228` (*Eur J Nutr* 2019), `32707771` (*Antioxidants* 2020), `32705925` (*J Diet Suppl* 2021), `35277071` (*Nutrients* 2022), `35477159` (*Complement Med Res* 2022), and `37049389` (*Nutrients* 2023).
  - **1 off-target record:** `33302446` (*Pharmaceutics* 2020; trans-resveratrol LipiSperse formulation, not curcumin).
  - **2 HydroCurc records not yet in `current_pmids` (added to `new_pmids`):**
    - **`40613696`** (*Food Funct*, 2025 Jul 14; 16(14):5917–5927; Gámez-Fernández et al.): Mechanistic *in vitro* Caco-2 study comparing native curcumin vs HydroCurc® (5, 10, 20 μM) with iron (20 and 100 μM). HydroCurc® increased ferritin by 160.5% vs free iron (*p* < 0.0001), showed greater ferric-reducing power (*p* < 0.001), and attenuated iron-induced intestinal barrier permeability (*p* < 0.05). Preclinical only.
    - **`34371810`** (*Nutrients*, 2021 Jul 3; 13(7); Lorinczova et al.): Previously omitted double-blind, placebo-controlled, 5-arm RCT (*n* = 155 healthy adults) evaluating acute HydroCurc™ (500 mg) co-administered with ferrous sulphate (0, 18, or 65 mg). Serum iron rose significantly at 180 min across all iron arms (*F*(1,144) = 331.9, *p* < 0.0001: FS18_Plac +8.79, FS18_Curc +11.41, FS65_Plac +19.09, FS65_Curc +16.39 µmol/L), with a haemoglobin increase of 1.55% (2.04 g/L) in FS65_Curc (*p* < 0.05), confirming acute co-administration did not impair iron absorption.
- No new 2024–2026 human RCT specifically testing HydroCurc or LipiSperse curcumin was found (also verified via investigator search for Lorinczova, Zariwala, and Mallard; only `40613696` and cellular liver-disease nanocarrier papers appeared).

#### 2. Broader Curcumin Evidence & Safety Signals (2025–2027)
- **Safety / Hepatotoxicity Labeling (`42364655`, *Pharm Biol*, 2026 Dec; 64(1):866–901; Akhtar et al.):** Comprehensive review by the USP Dietary Supplement Admission Evaluation and Labeling Expert Committee (DSAEL EC). While numerous clinical trials report no organ toxicity or serious adverse events, published human case reports (often with concomitant drugs/supplements) describe rare hepatotoxicity typically emerging after 1–4 months of use and resolving upon discontinuation, with rare acute liver failure and suspected idiosyncratic/immune-mediated or genetic susceptibility. USP recommends adding a monograph cautionary warning (consult a clinician if prior liver issues; stop and seek medical advice for abdominal pain, dark urine, or jaundice). This formalizes—rather than contradicts—the DILIN signal already tracked (`36252717`).
- **Clinical Efficacy Meta-Analysis (`43214720`, *Osteoarthr Cartil Open*, 2027 Mar; 9(1):100910; Bowden et al.):** Systematic review/meta-analysis of 149 placebo-controlled RCTs across 45 oral complementary medicines for osteoarthritis (searched to June 2025; CRD42024546175). Pooled curcumin (*n* = 10 trials) showed pain SMD −1.11 (95% CI −2.06 to −0.16; τ² = 1.50), but GRADE certainty was rated **low to very low** due to risk of bias, heterogeneity, inconsistency, and suspected publication bias.
- **PK & Pre-Fetched Noise Check:** Independent crossover PK reappraisal already in `current_pmids` (`40487425`, *iScience* 2025; *n* = 9 males, testing AOV, Longvida, NovaSOL ± piperine—not HydroCurc directly) underscores minimal unconjugated plasma curcumin across enhanced formulations. Pre-fetched item `43200498` (*J Bodyw Mov Ther* 2026; *n* = 37 T2D 4-week pilot) is non-specific to HydroCurc; the other pre-fetched records are reviews or animal sperm studies irrelevant to tiering. Non-PubMed regulatory notices (FDA/EFSA/TGA/ANSES) could not be cross-checked due to web-search quota limits.

#### 3. Rationale for Keeping Tier 3
No new large, independent HydroCurc human RCT alters efficacy confidence, and the Dec 2026 USP review refines an already-captured hepatotoxicity warning (`36252717`) without justifying a downgrade or upgrade. Tier 3 remains accurate; future editorial copy refreshes may consider citing USP's monograph warning wording verbatim.

```json
{
  "new_pmids": [
    "42364655",
    "43214720",
    "40613696",
    "34371810"
  ]
}
```