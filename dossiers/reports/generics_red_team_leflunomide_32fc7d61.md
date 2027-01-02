<!-- task_key=generics_red_team:leflunomide | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Review — `leflunomide` (Proposed Tier 4, Rx)

**Verdict: `APPROVE`** (Tier 4, `rx: true`, `category: "inflammation"`).
Reviewed independently against live NCBI PubMed XML records (`efetch.fcgi` / `esearch.fcgi`), FDA/DailyMed prescribing information for Arava (leflunomide), and pre-fetched evidence.

### 1. Tier Assignment & Longevity Evidence
Tier 4 is clearly warranted. Leflunomide is a prescription immunosuppressant (DHODH/pyrimidine synthesis inhibitor converted to teriflunomide) with two FDA Boxed Warnings and zero longevity/geroprotection RCTs. A targeted PubMed search (`leflunomide[Title/Abstract]` combined with aging/longevity/lifespan/biological age/healthspan/epigenetic clock/geroprotect*) returned 6 records, none evaluating anti-aging efficacy (polypharmacy/hypertension reviews, vascular aging EPC association in RA, triple-DMARD retention, hydrogel review, and a 1988 MRL/lpr autoimmune mouse study). Consistent with this, a 2026 narrative review (`PMID 42920274`) describes human cardiovascular outcome data for leflunomide as conflicting, and a 2026 pharmacovigilance/MR/animal study (`PMID 43157335`) reinforces its hypertension signal (FAERS ROR 1.32, 95% CI 1.21–1.43). Downgrading to Tier 2 or Tier 3 would be clinically inappropriate.

### 2. PMID & Claim Audit (8/8 Valid & Accurately Represented)
| PMID | Verified Source & Design | Staged Claim Check |
| :--- | :--- | :--- |
| `9929017` | Smolen 1999, *Lancet* — DB RCT, n=358 active RA | Matches: 100 mg/d × 3 d then 20 mg/d; superior to placebo (p=0.0001 joint counts, p<0.001 assessments), similar to sulfasalazine. |
| `10888712` | Emery 2000, *Rheumatology* — DB RCT, n=999 RA (501 LEF / 498 MTX) | Matches: MTX showed significantly greater improvements at year 1 (year-2 distinction lost on tender joint count/patient global; radiographic progression favored MTX at 2 yr). |
| `22353705` | Golicki 2012, *Pol Arch Med Wewn* — Meta-analysis, 7 DB RCTs (n=2,861) | Matches: RA monotherapy superior to placebo (ACR20 RR 2.02 [1.46–2.80]; ACR50 RR 4.36 [2.33–8.17]); broadly similar to MTX/SSZ. |
| `15188371` | Kaltwasser 2004, *Arthritis Rheum* — DB RCT, n=190 PsA/psoriasis | Matches: PsARC responders 58.9% vs 29.7% (P<0.0001) at 24 wk. |
| `42161318` | Wong 2026, *Lancet Rheumatol* (RepurpSS-II) — DB Phase 2b RCT, n=46 Sjögren | Matches: LEF 20 mg/d + HCQ 400 mg/d (n=21) vs placebo (n=25); no loading dose noted; ESSDAI diff −4.135 (−6.558 to −1.709, p=0.0012). |
| `32113839` | Wang 2020, *Semin Arthritis Rheum* (NCT02703194) — Open-label RCT, n=66 IgG4-RD | Matches: GCs + LEF 20 mg/d vs GCs alone (33/33); relapse 18.2% vs 42.4% (P=0.032), time-to-relapse HR 0.35 (0.13–0.90, P=0.023); no loading dose noted. |
| `16645972` | Suissa 2006, *Arthritis Rheum* — Nested case-control (62,734 RA; 74 serious ILD) | Supports ILD safety mention; adjusted RR 1.9 (1.1–3.6), concentrated in prior MTX/pre-existing ILD (RR 2.6 [1.2–5.6] vs 1.2 [0.4–3.1] without), suggesting channeling bias. |
| `12074690` | Rozman 2002, *Clin Pharmacokinet* — Clinical PK review | Matches: almost complete conversion to M1 (teriflunomide), t1/2 ~2 wk, steady state ~20 wk, 43% urine / 48% feces, rapid washout via charcoal or cholestyramine. |

### 3. Safety, Monitoring, Contraindications & Clinical Framing
- **Doctor-discussion framing:** PASS. Explicitly rejects longevity use, labels trial regimens as *observed, not a recommendation*, and defers all decisions to the physician.
- **US FDA Boxed Warnings & Contraindications:** PASS. Embryo-fetal toxicity and severe/sometimes fatal hepatotoxicity are accurately stated. Contraindications (pregnancy, severe hepatic impairment, hypersensitivity, concomitant teriflunomide) and the separate warning against initiating in pre-existing liver disease or ALT > 2× ULN match DailyMed/FDA Arava labeling, as does discontinuing breastfeeding.
- **Blood-test & clinical monitoring:** PASS. ALT and CBC (WBC, platelets, hemoglobin/hematocrit) monthly for 6 months then every 6–8 weeks matches the exact US FDA Arava label, along with blood pressure monitoring, TB screening prior to initiation, and avoiding live vaccines.
- **PK & interactions:** PASS. Up to 2-year spontaneous elimination without cholestyramine/activated charcoal washout, warfarin (INR), rosuvastatin/BCRP/OATP, oral contraceptives, CYP1A2/CYP2C8/OAT3, skin ulcers, SJS/TEN, peripheral neuropathy, and ILD are all verified on DailyMed/FDA labeling.

### 4. Minor Non-Blocking Polish Suggestions (Optional Follow-Up)
1. **Reproductive & washout specifics:** Mention the target `<0.02 mg/L` plasma threshold and US label paternal caution (teriflunomide is detected in semen; men planning conception should discuss washout/discontinuation).
2. **Monitoring & interaction precision:** Specify *baseline* ALT/CBC testing and *monthly* ongoing monitoring when combined with methotrexate or other immunosuppressants; note the FDA rosuvastatin cap (`≤10 mg/day`) and warfarin peak INR reduction (`~25%`).
3. **Regional label & citation hygiene:** Because the text correctly specifies *"US label consulted"*, briefly noting EMA approval for psoriatic arthritis avoids confusion for EU readers; also add `refs` links for `16645972` and `12074690` (already in `pmids`), and consider noting channeling bias for ILD (`16645972`) and EU SmPC's severe hypoproteinemia contraindication.