<!-- task_key=generics_red_team:mycophenolate_mofetil | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `APPROVE` (Tier 4, Rx)

Independent review of `mycophenolate_mofetil` (FR/EN staged entry) confirms **Tier 4** placement and `rx: true`. Mycophenolate mofetil (MMF) is a potent immunosuppressant (IMPDH inhibitor) with no human aging, healthspan, epigenetic-clock, or longevity trials on PubMed or ClinicalTrials.gov (targeted queries returned only transplant, autoimmune, toxicity, and opportunistic-infection literature; pre-fetched 2026 items reflect disease/transplant care only).

### 1. Live PMID Verification (NCBI PubMed `esummary` + `efetch` XML)
All 5 staged PMIDs exist and match every cited trial figure:
- **PMID 8623181** (*Transplantation*, 1996, Tricontinental trial): `n=503` (MMF 3 g `n=164`, MMF 2 g `n=173`, AZA `n=166`), IMPDH mechanism confirmed; 6-mo failure 34.8% (P=0.0045) and 38.2% (P=0.0287) vs 50.% (AZA); BPR 15.9%/19.7% vs 35.5%; GI toxicity and tissue-invasive CMV higher at 3 g/day. *Minor attribution note*: leukopenia is stated in **9645801**, not the `8623181` abstract.
- **PMID 9645801** (*Transplantation*, 1998, 3-yr follow-up): ITT survival 81.9% (2 g), 84.8% (3 g) vs 80.2% (AZA) — non-significant; GI toxicity, leukopenia, tissue-invasive CMV higher at 3 g/day. *Nuance*: lymphoproliferative disorders occurred in 0.6% (AZA, 1), 1.2% (2 g, 2), 1.8% (3 g, 3); other noncutaneous malignancies in 3.7% (AZA, 6), 2.3% (2 g, 4), 5.5% (3 g, 9); 3-yr mortality was comparable (8.6%, 4.7%, 9.1%).
- **PMID 22728292** (*Transplantation*, 2012, 15-yr Australian cohort): confirms little evidence of MMF superiority over AZA. *Context to add*: small sample (`n=133`), median follow-up 13.8 yrs, and 42% permanent switch from MMF to AZA by yr 5.
- **PMID 16306519** (*N Engl J Med*, 2005, `n=140`): MMF 1,000→3,000 mg/day vs IV cyclophosphamide; 24-wk complete remission 22.5% (16/71) vs 5.8% (4/69), P=0.005; partial remission 29.6% vs 24.6% (P=0.51); fewer severe infections/hospitalizations but more diarrhea with MMF.
- **PMID 22087680** (*N Engl J Med*, 2011, ALMS NCT00377637, `n=227`): MMF 2 g/day vs AZA 2 mg/kg/day; treatment failure 16.4% (19/116) vs 32.4% (36/111), HR 0.44 (95% CI 0.25–0.77, P=0.003); AE withdrawals 25.2% vs 39.6% (P=0.02).

### 2. Clinical Framing & Safety Check
- **Doctor-discussion framing**: PASS. Both FR/EN explicitly state no longevity benefit, frame doses strictly as trial-observed regimens, prohibit self-use without specialist follow-up, and direct readers to their physician.
- **Major risks verified (FDA CellCept label & EMA SmPC)**: replace `(mémoire, non vérifié)` / `(memory, not verified)` placeholders with verified label facts:
  - **FDA Boxed Warning**: (1) embryofetal toxicity (EMA SmPC: 45–49% first-trimester loss, 23–27% congenital malformations); (2) malignancies (lymphoma, skin cancer); (3) serious/opportunistic infections, including fatal outcomes and **PML** (JC virus).
  - **Contraindications & reproduction**: contraindicated in pregnancy (unless no suitable transplant alternative) and **breastfeeding** (FDA: avoid breastfeeding during therapy and for 6 wks after); two negative pregnancy tests pre-initiation (immediate + 8–10 days later). Male patients: reliable contraception and no **semen donation** during therapy + **90 days** post-stop. No **blood donation** during therapy + **6 wks** post-stop.
  - **Required monitoring**: **CBC** weekly (mo 1), twice monthly (mos 2–3), monthly through yr 1; interrupt/reduce if ANC < 1.3 × 10³/µL; watch for **pure red cell aplasia (PRCA)** plus routine renal/hepatic follow-up.
  - **Omitted precautions**: avoid **live attenuated vaccines** (and expect blunted vaccine response); avoid in hereditary **HGPRT deficiency** (Lesch-Nyhan / Kelley-Seegmiller, hyperuricemia risk); in severe chronic renal impairment (GFR < 25 mL/min/1.73 m²), avoid > 1 g BID in renal transplant (MPAG accumulates and displaces MPA from albumin).
  - **Key drug interactions**: **combined oral contraceptives** (levonorgestrel AUC −15% → add barrier method); **sevelamer** (Cmax −36%, AUC −26% → take ≥ 2 h after MMF); **cholestyramine** (interrupts enterohepatic recirculation, drops MPA AUC); **PPIs** (lansoprazole/pantoprazole can alter MPA exposure); **telmisartan** (induces UGT1A9).

### 3. Pharmacokinetics & Liver (Replacing Unverified `pk_liver`)
Per FDA CellCept prescribing information and EMA SmPC: MMF is rapidly hydrolyzed to active **mycophenolic acid (MPA)** (oral bioavailability **94%**). MPA is mainly glucuronidated by hepatic **UGT1A9** to inactive **MPAG**, undergoing enterohepatic recirculation. Apparent oral elimination half-life is **17.9 ± 6.5 h** (IV ~16.6 h). Radiolabeled recovery: **93% urine**, **6% feces**. Single-dose studies in severe alcoholic cirrhosis showed rapid conversion to MPA and relatively preserved glucuronidation.

### 4. Minor Polish Recommendations (Non-blocking)
- Note FDA/EMA also approve MMF for **heart and liver** transplant rejection prophylaxis (in combination therapy).
- Remove all `(mémoire, non vérifié)` / `(memory, not verified)` tags once the verified FDA/EMA text above is integrated.
- Cite **PMID 9645801** specifically for leukopenia and include comparator cancer rates to avoid overstating causality from a single uncontrolled line.