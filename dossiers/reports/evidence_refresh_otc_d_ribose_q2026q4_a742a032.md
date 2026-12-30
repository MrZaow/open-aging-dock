<!-- task_key=evidence_refresh:otc:d_ribose:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Verdict: CONFIRMED (Tier 2 — D-Ribose, OTC)

A 90-day PubMed watch and targeted 2024–2026 literature/regulatory check confirm that **Tier 2** remains appropriate for **D-ribose**. No new D-ribose monotherapy randomized controlled trial (RCT), meta-analysis, or FDA/EFSA safety alert warrants revising the tier or core verdict.

### 1. Pre-Fetched Watch Triage
Of the 8 pre-fetched 2026–2027 PubMed hits, 7 were off-target:
- **D-ribose-L-cysteine animal studies** (different molecule): `43142529`, `43099254`
- **Antimycobacterial / DprE1 enzyme inhibitors**: `43130547`, `42761891`, `42552751`, `42492138`
- **Analytical plant carbohydrate profiling (HPLC-RID)**: `42386879`
- **Relevant**: `42707998` (*Front Nutr* 2026 perioperative cardiac surgery narrative review).

### 2. Newly Verified 2024–2026 Clinical & Synthesis Evidence
Live NCBI PubMed (`esearch` / `esummary` / `efetch`) screening identified 3 relevant human clinical/review publications not in `current_pmids`:
- **Confounded HFrEF multi-ingredient RCT (`41592337`)** — Petrov et al., *Am J Phys Med Rehabil* 2026 Sep 1 (epub 2025 Dec 29; 105(9):814–822). Sixty-eight patients with HFrEF completed 12 weeks of high-intensity aerobic interval training plus either Amendcor (creatine + D-ribose + CoQ10 + vitamin E, n=35) or ubiquinol + D-ribose (n=33). The Amendcor arm showed significantly greater gains (P < 0.05) in 6-min walk test (+19.88%), peak VO2 (+25.46%), perceived exertion (−38.53%), HRQoL (−25.64%), and LVEF (+40.94%). Because **D-ribose was present in both arms** alongside other actives and exercise, this trial cannot isolate D-ribose monotherapy efficacy or justify a tier upgrade.
- **Heart failure systematic review (`39464682`)** — Yu et al., *Front Nutr* 2024 (epub 2024 Oct 11; 11:1428010; PROSPERO CRD42024510847). Synthesized 19 RCTs (2018–2023) from 1,755 records; notes D-ribose (with thiamine, ubiquinol, and L-arginine) enhances LVEF, while concluding there is no definitive evidence on HF prognosis and more high-quality trials are needed.
- **Cardiac surgery narrative review (`42707998`)** — Kong et al., *Front Nutr* 2026 (epub 2026 Aug 24; 13:1929844). Synthesized 89 perioperative studies (through June 2026) and classified D-ribose as **"moderate/promising support"**—below magnesium (strongly recommended) and L-carnitine (recommended)—calling for higher-quality RCTs.

These align with the baseline HFpEF Phase 2 RCT (`35644694`, n=216, 15 g/d D-ribose and/or 600 mg/d ubiquinol for 12 weeks) and do not justify shifting Tier 2.

### 3. Safety, Glycation & Regulatory Check
- **FDA / EFSA (2024–2026):** No new FDA safety alerts/recalls or EFSA emergency restrictions specifically targeting pure D-ribose were identified. The 2018 EFSA NDA Panel novel food opinion (`32625902`) remains the key EU benchmark: acceptable intake up to **36 mg/kg bw/day** for the general population (derived from a 3.6 g/kg bw/day rat subchronic NOAEL), with an adult hypoglycemia NOAEL of **70 mg/kg bw/day** given transient symptomatic hypoglycemia reported at 10 g intakes—consistent with the 2014 PK/PD RCT (`24272966`) showing serum glucose drops up to 26.3 mg/dL (30.3%) within 60 minutes.
- **Emerging mechanistic cautions (non-clinical, watch closely):**
  - `38195757` (Xu et al., *Commun Biol* 2024 Jan 9; 7(1):69): Reanalysis of human depression metabolomics correlated elevated D-ribose with depression severity; oral D-ribose in mice disrupted intestinal barrier integrity, gut microbiota, and glycerophospholipid metabolism, causing depressive-like behaviors.
  - `42196350` (Morresi et al., *Int J Mol Sci* 2026 May 14; 27(10):4370): In vitro D-ribose glycation of human HDL increased protein carbonyls and TBARS, elevated HDL redox activity, and reduced paraoxonase 1 (PON1) activity.
  - `38281218` (Tai et al., *Mol Biol Rep* 2024 Jan 28; 51(1):220): Review linking D-ribose metabolic dysregulation to type 2 diabetes mellitus and complications.

### 4. Conclusion
Maintain **Tier 2** for `d_ribose` and append `41592337`, `39464682`, `42707998`, and `38195757` as newly verified literature references while continuing to monitor for standalone human RCTs, clinical glycation/HbA1c data, or updated EFSA/FDA guidance.

```json
{
  "new_pmids": [
    "41592337",
    "39464682",
    "42707998",
    "38195757"
  ]
}
```