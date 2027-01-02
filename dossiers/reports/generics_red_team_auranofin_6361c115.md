<!-- task_key=generics_red_team:auranofin | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

# Red-Team Review: Auranofin (`auranofin`, Proposed Tier 4, Rx)

## Verdict: `APPROVE`

Independent verification supports keeping **Auranofin** at **Tier 4 (`rx: true`, `inflammation`)** with a clear do-not-use-for-longevity verdict. No human longevity, healthspan, frailty, or senescence clinical trials were identified on PubMed or ClinicalTrials.gov. All 8 staged PMIDs resolve cleanly on NCBI PubMed, every FDA label figure checked matches DailyMed prescribing information for Ridaura, and the entry maintains strict non-prescriptive framing.

## 1. PMID & Reference Audit (8/8 Verified via NCBI `esummary`/`efetch`)

- **`10796461`** (Suarez-Almazor et al., *Cochrane Database Syst Rev* 2000) — Matches `refs`. Confirms modest 6-month RA benefit vs placebo on tender joints, pain, global assessments, and ESR.
- **`1977391`** (Felson et al., *Arthritis Rheum* 1990) — Matches `refs`. Confirms auranofin was significantly weaker than methotrexate (`P = 0.006`), injectable gold (`P < 0.0001`), D-penicillamine (`P < 0.0001`), and sulfasalazine (`P = 0.009`).
- **`20447954`** (Gaujoux-Viala et al., *Ann Rheum Dis* 2010) — Matches `refs`. EULAR systematic review (97 RCTs, 14,159 patients): confirms auranofin showed no significant superiority over placebo.
- **`12509606`** (Jones et al., *Rheumatology* 2003) — Matches `refs`. Confirms benefit over placebo on erosion score change, though odds of radiological progression missed significance (`P = 0.06`).
- **`3532786`** (Bombardier et al., *Am J Med* 1986) — Matches `refs`. Six-month multicenter RCT of 3 mg twice daily (`n = 154` vs `149`); superior on clinical (`p = 0.003`), functional (`p = 0.001`), and global (`p = 0.007`) composites, trend on pain (`p = 0.021`).
- **`33740465`** (Wallis et al., *Lancet Respir Med* 2021) — Matches `refs`. Phase 2 open-label TB trial testing 3 mg/day for 7 doses then 6 mg/day (days 1–112). Showed no lung function (`FEV1`/`FVC`) or sputum clearance benefit and carried serious treatment-attributable adverse events (including fatal suspected intra-abdominal sepsis, life-threatening thrombocytopenia, and acute hepatitis).
- **`27821451`** (Capparelli et al., *Antimicrob Agents Chemother* 2017) — **Valid, cited in `dose_form`, missing from `refs`.** Phase I healthy-volunteer PK/safety trial (6 mg/day for 7 days, 126-day follow-up): 47% had mild self-resolving AEs; reported non-steady-state plasma `t1/2` of 35 days (`Cmax` 0.312 ug/mL).
- **`41114938`** (Jatoi et al., *Am J Clin Oncol* 2026) — **Valid, cited in `human_evidence`, missing from `refs`.** Phase 2 recurrent ovarian cancer combination trial (auranofin 6 mg/day + sirolimus 5 mg/day): 0/21 tumor responses, early termination, 14/21 (67%) grade >=3 adverse events (combination regimen).

Additional non-PMID claim check: ClinicalTrials.gov confirms a completed paclitaxel-induced pain syndrome trial (`NCT02063698`, ~30 participants, summary results posted) and a withdrawn HIV reservoir trial (`NCT02176135`, withdrawn prior to enrollment).

## 2. FDA Label, Monitoring & PK Verification (DailyMed — Ridaura)

- **Indication & form:** Active adult RA after inadequate response or intolerance to NSAIDs; 3 mg oral capsules — **exact match**.
- **Boxed warning & contraindications:** Gold toxicity boxed warning and history of gold-induced anaphylaxis, necrotizing enterocolitis, pulmonary fibrosis, exfoliative dermatitis, bone marrow aplasia, or other severe hematologic disorder — **exact match**.
- **Pregnancy & lactation:** Not recommended in pregnancy or breastfeeding — **exact match**.
- **Adverse reaction incidences:** Loose stools/diarrhea 47%, rash 24%, pruritus 17%, stomatitis 13%, thrombocytopenia 1–3%, proteinuria 3–9%, elevated liver enzymes 1–3% — **all exact matches**.
- **Monitoring:** CBC with differential, platelets, and urinalysis at baseline then at least monthly; renal and liver function tests at baseline — **exact match**.
- **PK:** ~25% oral gold absorbed; steady-state terminal plasma `t1/2` 26 days (range 21–31); whole-body `t1/2` 80 days (range 42–128); ~60% of absorbed gold excreted in urine, remainder in feces — **all exact matches**.

## 3. Clinical Framing Audit

- Explicitly prohibits longevity use ("should not be used for longevity" / "off-label and unsupported").
- Labels trial regimens strictly as "observed in trials, not a recommendation" — zero personal dosing guidance.
- Correctly flags `rx: true` and severe organ toxicity.

## 4. Minor Non-Blocking Polish Suggestions

1. Add `27821451` and `41114938` to `refs` so all 8 `pmids` appear in the visible reference list.
2. Note in `human_evidence` that `33740465` had serious treatment-attributable AEs (including severe thrombocytopenia/hepatitis) and that the `41114938` toxicity reflects auranofin + sirolimus combined.
3. Add label nuance: review labs before each prescription, numeric alert thresholds (WBC <4,000/mm3, granulocytes <1,500/mm3, platelets <150,000/mm3, fall in hemoglobin, hematuria), ongoing renal/liver checks as indicated, and caution in progressive renal disease alongside hepatocellular disease.
4. Clarify that `27821451` measured a 35-day plasma `t1/2` after 7-day non-steady-state dosing (vs 26 days at steady state on the label).
5. Either cite `NCT02063698` / HIV status accurately (noting `NCT02176135` was withdrawn) or tighten the generic wording around HIV/paclitaxel.