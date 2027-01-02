<!-- task_key=evidence_refresh:otc:calanus_finmarchicus_wax_ester_oil:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh — Calanus finmarchicus Wax Ester Oil (OTC)

**Verdict: `CONFIRMED` (Tier 3 retained)**

Targeted live queries across NCBI PubMed (`esummary`/`efetch`) and Europe PMC (2024–2026, plus human clinical trial backfill) found **no safety alerts, toxicity reports, or landmark RCTs/meta-analyses** warranting a change from Tier 3. The pre-fetched `pubmed_recent_2024_2026` feed was empty, and our expanded search located two additional post-2024 human studies (including one newly indexed December 2026 clinical trial analysis) alongside two earlier human trials not yet listed in `current_pmids`.

#### Newly Verified Human Studies Added (`new_pmids`)
- **PMID `43261149`** (*Front Nutr*, Dec 16, 2026; post-hoc analysis of RCT NCT02908828; funded by Calanus AS): 6 months of 2 g/day Calanus oil vs control in 58 healthy, normolipidemic middle-aged adults (39.6 ± 4.9 y, BMI 24.7 ± 2.5 kg/m², LDL-C 2.80 ± 0.61 mmol/L). 1H-NMR profiling of 21 lipoprotein fractions and 80 subfractions showed **no between-group effect** on triglycerides (−6.22 [−13.4 to 25.9] mg/dL), total cholesterol (0.97 [−10.9 to 9.0] mg/dL), or ApoB (0.70 [−5.0 to 3.7] mg/dL). Within-group ApoB/ApoA1 rose slightly (0.52 to 0.54, p < 0.05) in the Calanus arm but was not significant vs control.
- **PMID `41002980`** (*Metabolites*, Sep 8, 2025; open-label single-arm pilot; partially funded by Zooca): 12 weeks of 4 g/day Calanus oil (276 mg EPA + 256 mg DHA) in 20 obese, prediabetic women. E/A ratio improved (p = 0.023), Met-S score and TyG-WHtR fell (p < 0.001 each), and diastolic BP and resting HR decreased (p = 0.047); PWV and systolic BP were unchanged. Absence of a placebo control limits causal inference.
- **PMID `32698912`** (*Br J Nutr*, Feb 28, 2021; epub Jul 2020; RCT subset): 12 weeks of 2 g/day Calanus oil (124 mg SDA, 109 mg EPA, 87 mg DHA) plus exercise (n = 36) vs exercise alone in 72 older adults (59.2 ± 6.2 y). Omega-3 Index rose from 6.07% to 7.37% (p < 0.001) vs 6.01% to 6.15% (p = 0.238) in exercise-only controls.
- **PMID `35011022`** (*Nutrients*, Dec 29, 2021; RCT): 4 months of exercise training + Calanus oil vs sunflower oil placebo in 55 older women (62–80 y). Both groups improved VO2max similarly; the Calanus arm increased maximal cardiac output alongside peripheral extraction (vs peripheral extraction alone in placebo) and showed lower % trunk fat / higher % leg fat.

#### Contextual Findings (Not Added to `new_pmids`)
- **Existing 2025 IR RCT (`40278260`, already tracked)**: *Mar Drugs* 2025 (n = 266, 12 wk) reported HOMA-IR modulation dependent on baseline HOMA² (interaction p = 0.011), with post-hoc/secondary subgroup signals for 2 g/d + lifestyle (p = 0.021) and 4 g/d in mild IR (p = 0.043), though reported 95% CIs crossed zero in the abstract.
- **Digestion / formulation context (`39767119`, *Foods*, Dec 2024)**: *In vitro* simulated digestion showed lower free fatty acid release from wax-ester Calanus oil than fish or krill oils, contrasting with comparable 12-week human Omega-3 Index gains in `36960737`.
- **Other**: `34836079` (*Nutrients*, Oct 2021) noted exercise + 2 g/d Calanus oil elevated plasma SIRT1/SIRT3 vs sedentary control (comparable to exercise + dietary counseling). `42505980` (*Mar Drugs*, Jul 2026) evaluated *in vitro* digestion of side-stream *C. finmarchicus* protein hydrolysate (CFH), distinct from wax-ester oil.

#### Safety & Tier Rationale
One-year clinical safety remains anchored by `27233921` (2 g/day, n = 64 vs n = 53 placebo; no treatment-related safety signals), with batch purity/arsenolipid monitoring flagged in `35182530` (arsenic hydrocarbons 169–2048 ng/g in unprocessed fish/fish liver and calanus oils; inorganic arsenic detected only in seaweed). Industry sponsorship affects both `43261149` and `41002980`. Taken together, the null lipid trial (`43261149`) tempers expectations in normolipidemic adults while the uncontrolled pilot (`41002980`) is insufficient for an upgrade; Tier 3 remains accurate. No regulatory/EFSA/FDA database check was accessible due to search quota limits in this run.

```json
{
  "new_pmids": [
    "43261149",
    "41002980",
    "32698912",
    "35011022"
  ]
}
```