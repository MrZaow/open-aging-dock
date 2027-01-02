<!-- task_key=supplement_red_team:heme_iron_polypeptide_hip | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Audit — Heme Iron Polypeptide (HIP), Proposed Tier 4

**Verdict: `APPROVE` (retain at Tier 4; enrich unverified safety placeholders before publishing)**

This staged entry is factually faithful to the primary literature, avoids longevity hype, explicitly states there is no aging evidence, and appropriately frames HIP as an iron-deficiency option rather than a longevity supplement. It should remain **Tier 4** (not promoted/changed to Tier 2/3). However, several `(memory, not verified)` / `not verified here` placeholders can now be replaced with verified regulatory and safety data below.

### 1. PubMed Verification (5/5 Staged PMIDs Valid)
All 5 staged PMIDs were independently verified via NCBI PubMed `efetch` XML:
- **PMID 40803493** (*Am J Clin Nutr*, 2025 Oct) — Valid. RCT in 208 anemic Gambian infants aged 6–12 mo (title uses "children"), 84 days, 10 mg elemental iron/day (HIP vs FeSO4), ~90% adherence. **Primary endpoints (Hb, ferritin): no group difference** (anemia prevalence 83.7%→46.2% FeSO4 vs 84.6%→47.1% HIP). Secondary endpoints favored HIP: serum iron +48.4% (95% CI 15.4–91.0%), TSAT +52.3% (17.9–96.7%), sTfR −9.7% (−16.3 to −2.6%), UIBC −7.8% (−13.4 to −1.7%); post hoc inflammation-adjusted ferritin +22.9% (5.6–43.1%). No AE group difference.
- **PMID 28779269** (*Obes Surg*, 2018 Feb) — Valid. Single-blind RCT, 14 women post-RYGB (FeSO4 n=6, 195 mg/d vs HIP n=8, 31.5–94.5 mg/d), 8 weeks, >94% compliance; **stopped early**. FeSO4 improved Hb (10.8→13.0 g/dL), ferritin (4.9→15.5 µg/L), sTfR, and sTfR:ferritin (all p<0.0001); **HIP produced no change in any iron marker (all p>0.05)**.
- **PMID 22962411** (*Nephrol Dial Transplant*, 2012 Nov, HEMATOCRIT) — Valid. RCT in 62 PD patients on DPO (HIP n=32 vs FeSO4 n=30), 6 mo. Median TSAT 22% (IQR 16–29) vs 20% (17–26), p=0.65 (multivariable p=0.95); **lower ferritin with HIP (p=0.003)** and **7-fold higher cost**.
- **PMID 23514036** (*BMC Nephrol*, 2013 Mar, NCT00318812) — Valid. 40 ND-CKD patients (HIP n=18, 11 mg TID vs IV iron sucrose n=22, 200 mg/mo), 6 mo. Hb 117 vs 113 g/L (p=0.37); TSAT p=0.82; **ferritin lower with HIP (85.5 vs 244 µg/L, p=0.004)**; no AE difference.
- **PMID 25953602** (*J Clin Pharm Ther*, 2015 Aug) — Valid. Review of 3 CKD trials (n=161 total): consistently lower ferritin vs traditional iron, broadly similar Hb/Hct/TSAT/rHuEPO/AE, higher cost (comparable to IV iron); no demonstrated benefit.

**Additional evidence checked:**
- PubMed query `"heme iron polypeptide" AND (aging OR longevity OR lifespan OR healthspan)` returned **0 results**, confirming zero aging trials.
- **PMID 37801789** (*J Trace Elem Med Biol*, 2023 Dec, NCT02404012 archived plasma; FeSO4 n=8 vs HIP n=5): FeSO4 increased serum iron more than HIP (p=0.004); no adverse impact on systemic oxidative stress (MDA/TAC).
- **PMID 12900815** (*Am J Kidney Dis*, 2003 Aug): Open-label, non-randomized HD study (n=37); ferritin fell significantly at months 4–6 (p<0.01) despite maintained Hct/TSAT.
- **PMID 37685181** (*Foods*, 2023 Aug): Verified title documents HIP derived from skipjack tuna blood (*Katsuwonus pelamis*), supporting animal-blood (non-vegetarian) origin; commercial product species (bovine/porcine/fish) should be verified on the label.

### 2. Clinical Framing & Statistical Challenges
- **No efficacy hype:** Staged entry accurately denies superiority over FeSO4 and flags inferiority post-RYGB plus 7× cost.
- **Minor nuance to add (`PMID 23514036`):** With n=40 (18 vs 22), p=0.37 does **not** prove equivalence/non-inferiority to IV iron sucrose; also report exact ferritin (85.5 vs 244 µg/L, p=0.004).
- **Unit ambiguity in `dose_form`:** `PMID 40803493` specifies 10 mg **elemental** iron, whereas the abstracts of `PMID 23514036` ("11 mg TID") and `PMID 28779269` ("31.5–94.5 mg/d") do not explicitly write "elemental." Flag that distinction and note that trial doses in **infants (10 mg/d)** and **adults post-RYGB (up to 94.5 mg/d)** exceed general-population safety thresholds below and are strictly supervised deficiency regimens.

### 3. Regulatory Limits, Hepatotoxicity & Interactions (Closing Staged Gaps)
- **EFSA 2024 (`PMID 38868106`, *EFSA J* 2024):** **No formal UL** established (only black stools had a dose-response; systemic iron overload causes organ toxicity). **Safe level of total intake:** **40 mg/day for adults** (incl. pregnant/lactating), scaled to **10 mg/d (1–3 y)** through **35 mg/d (15–17 y)**, and **5 mg/d supplemental iron** for infants 4–11 mo (excluding infant/follow-on formulae). Does not apply to medically supervised IDA therapy.
- **NIH ODS (search-verified):** UL (all sources) = **45 mg/day (ages 14+/adults)**, **40 mg/day (birth–13 y)**. Excess iron causes GI distress, decreased zinc absorption, accidental pediatric poisoning (multi-organ failure/death; child-resistant packaging required), and toxic accumulation in hereditary hemochromatosis.
- **Drug/nutrient interactions (NIH ODS):** Iron reduces **levodopa** and **levothyroxine** absorption; **calcium** impairs iron absorption; **PPIs** reduce non-heme iron absorption (impact on HIP's distinct pathway is less certain).
- **LiverTox / hepatotoxicity:** Direct LiverTox webpage access hit a reCAPTCHA and was **not** bypassed; per NCBI Bookshelf search summary (verify exact monograph manually before citing an NBK ID), acute iron overdose causes oxidative stress/acute hepatic necrosis and liver failure (marked ALT/AST rise), while chronic overload causes fibrosis, cirrhosis, and HCC risk—consistent with `PMID 38868106` ("systemic iron overload leads to organ toxicity").

### 4. Recommended Edits Prior to Final Publish
1. Replace `non vérifiées ici` in `safety` with verified EFSA 2024 (`PMID 38868106`), NIH ODS UL (45 mg/d adults; 40 mg/d children/infants), and levodopa/levothyroxine/calcium/PPI interaction notes.
2. Add the caveat in `dose_form` that trial regimens exceed general-population EFSA/NIH limits and require medical supervision.
3. Note `PMID 23514036`'s small sample (n=40) and exact ferritin (85.5 vs 244 µg/L) in `human_evidence`, and update `pk_liver` with the chronic/acute iron hepatotoxicity risk while marking direct LiverTox monograph confirmation pending.
4. Keep `tier: 4` and the clear warning against taking iron/HIP without documented deficiency.