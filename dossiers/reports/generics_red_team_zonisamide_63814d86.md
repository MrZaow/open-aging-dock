<!-- task_key=generics_red_team:zonisamide | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Review: `zonisamide` (Proposed Tier 4, Rx)

**Verdict: `APPROVE`** (with minor non-blocking editorial recommendations)

### 1. Tier & Longevity Evidence Check
- **Tier 4 (`brain`, `rx: true`) is fully appropriate.** Zonisamide is a prescription sulfonamide antiseizure drug (weak carbonic anhydrase inhibitor) with **no human longevity/healthy-aging trials** and no established geroprotective evidence (no NIA ITP/CITP lifespan signal identified).
- Framing in both FR and EN clearly warns against longevity use, restricts regimens to trial observations ("non des conseils" / "not advice"), and contains **no personal dosing recommendation**.

### 2. PMID Verification (7/7 Valid via NCBI PubMed `esummary` + `efetch` XML)
Every staged PMID resolves to a real, relevant paper and matches the entry's claims:
- **`23147455`** — Gadde KM et al., *Arch Intern Med*, 2012 Nov 12: 1-yr RCT, 225 obese adults without diabetes (218 follow-up); weight change `-4.0 kg` placebo, `-4.4 kg` 200 mg/d (P=.79, NS), `-7.3 kg` 400 mg/d (P=.009); higher GI/CNS/psychiatric adverse events. Matches.
- **`25123600`** — Shin JH et al., *Diabetes Obes Metab*, 2014 Aug: 6-mo off-treatment follow-up (n=154); month 12–18 change `+0.5 kg` placebo vs `+1.5 kg` (200 mg, p=0.26) vs `+2.4 kg` (400 mg, p=0.04). Matches.
- **`12684361`** — Gadde KM et al., *JAMA*, 2003 Apr 9: 16-wk RCT (n=60, optional 16-wk extension), titrated 100→400→600 mg/d; `-5.9 kg` vs `-0.9 kg` at 16 wks. Matches.
- **`26094993`** — Murata M et al., *Mov Disord*, 2015 Sep: Japan multicenter RCT, 389 randomized (12 wks, 25 or 50 mg/d vs placebo); daily "off" time `-0.719 ± 0.179 h` at 50 mg/d vs `0.011 ± 0.173 h` placebo (P=0.005). Matches.
- **`31982288`** — Murata M et al., *Parkinsonism Relat Disord*, 2020 Jul: Japan phase 3 DLB RCT, 351 randomized (346 mITT), 25 or 50 mg/d vs placebo, 12 wks; UPDRS III vs placebo `-2.7 ± 0.9` (25 mg, P=0.005) and `-2.6 ± 0.9` (50 mg, P=0.005). Matches.
- **`41326428`** — Hiraga K et al., *NPJ Parkinsons Dis*, 2025 Dec 1: Phase II pilot in prodromal LBD, n=29 (50–100 mg/d, n=14 vs placebo n=15), 96 wks; DaT-SPECT SBR diff `0.072` (95% CI `-0.565` to `0.709`, p=0.817), non-motor symptoms worsened. Matches.
- **`41813017`** — Straub L et al., *BMJ*, 2026 Mar 11: US cohort (2000–2021, n=8,887 unexposed epilepsy reference); prenatal valproate and zonisamide associated with several neurodevelopmental outcomes (aHR `1.26–4.50`). Valid Safety PMID.

### 3. Label, Contraindications, Monitoring & PK Check
Verified against live DailyMed Zonegran SPL (`d12de43e-3ac3-4335-bc85-70d7366a91eb`, 25/100 mg capsules, Advanz Pharma US) and FDA approval of Zonisade oral suspension (100 mg/5 mL, July 2022, ≥16 yrs):
- **Confirmed accurate:** sulfonamide/zonisamide hypersensitivity contraindication; rare fatal sulfonamide reactions (SJS, TEN, fulminant hepatic necrosis, agranulocytosis, aplastic anemia, blood dyscrasias); suicidality/depression/psychosis/cognitive slowing/somnolence; metabolic acidosis occurring as low as `25 mg/day`; kidney stones (4.0% in 991 epilepsy patients); ~8% mean creatinine/BUN increase; hyperammonemia/encephalopathy (especially with valproate/topiramate/CA inhibitors); acute myopia/secondary angle-closure glaucoma; oligohidrosis/heat stroke (primarily pediatric; 1 US 18-yr case); fetal risk/contraception; gradual withdrawal in epilepsy; plasma t½ ~`63 h` (RBC ~`105 h`), acetylation + CYP3A4 reduction to SMAP, hepatic impairment PK unstudied, weak in vitro P-gp inhibitor (IC50 267 µmol/L).
- **Lab monitoring:** baseline and periodic serum bicarbonate and periodic renal function accurately reflect the label.

### 4. Non-Blocking Editorial Recommendations
1. **Add missing `refs` entries** for `41326428` (Hiraga 2025) and `41813017` (Straub 2026), which are in `pmids` but absent from `refs` (and optionally add the Zonisade oral suspension label).
2. **Strengthen renal restriction:** the Zonegran SPL states zonisamide **should not be used in renal failure (`eGFR < 50 mL/min`)**, stronger than "prudence" in `safety`.
3. **Surface `41813017` in `safety`:** note the BMJ 2026 human cohort signal (aHR `1.26–4.50` for childhood neurodevelopmental disorders after late-pregnancy exposure) alongside animal/label fetal warnings.
4. **Minor precision notes:** `26094993` tested 25–50 mg/d (not 100 mg/d, which only appears in `41326428`); label also mentions elevated serum chloride/alkaline phosphatase and symptom-triggered ammonia checks (e.g., unexplained lethargy/encephalopathy, especially with valproate).

None of these minor polish items affect clinical safety, tiering, or factual accuracy; approve for Tier 4.