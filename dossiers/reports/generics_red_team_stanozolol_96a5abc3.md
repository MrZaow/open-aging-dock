<!-- task_key=generics_red_team:stanozolol | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Review: `stanozolol` (Tier 4, Rx)

**Verdict: `REJECT` (remediation required before publication).**
Keep **Tier 4 / `rx: true`** — do **not** downgrade to Tier 2 or Tier 3. Stanozolol has zero human longevity evidence and carries significant hepatic, lipid, endocrine, and cardiovascular risks.

### 1. Staged PMID Verification (NCBI PubMed `esummary` & `efetch`)
All **7/7** staged PMIDs exist and match the cited trials, with minor precision/structural issues:
- **PMID 6341772** (*Metabolism*, 1983): Valid. 29-month double-blind trial, 46 women (23 treated, 23 control). TBC +4.4% (p<0.01 vs baseline; p<0.03 vs control), no RBM difference, 0 vs 3 new spinal fractures, 76% treated had SGOT elevations or other side effects (none led to withdrawal).
- **PMID 139671** (*Rheumatol Rehabil*, 1977): Valid. 4-month double-blind trial in disabled elderly; weight rose in both groups mainly as fat, no anabolic effect demonstrated, activity rose significantly with stanozolol.
- **PMID 25652757** (*Int J Low Extrem Wounds*, 2015): Valid. RCT, 44 enrolled (21 active, 23 placebo), 2 mg BID up to 6 months. 91% on stanozolol had significant HDL fall (p<0.0001; paper abstract prints "37 U/L", an apparent unit anomaly vs mg/dL); AST 29% (p=0.0415) and ALT 33% (p=0.0182) elevated (original abstract reads "stanozolol or placebo, respectively", ambiguous wording) and normalized after stopping.
- **PMID 9284885** (*Metabolism*, 1997): Valid. 6 mg/d × 2 weeks; controls had hepatic lipase +277%, HDL-C −49%, HDL2 −90%, apo A-I −41%.
- **PMID 1994867** (*Ann Rheum Dis*, 1991): Valid. Crossover in primary Raynaud's (19 entered, 11 completed; no indication) and systemic sclerosis (24 entered, 17 completed; objective not subjective microcirculatory gain); withdrawals mainly on stanozolol from anabolic effects.
- **PMID 11476107** (*J Dermatol*, 2001): Valid. 58 enrolled; note omission that **26 vs 24** were evaluable (17/26 vs 7/24 marked/complete resolution at 12 weeks, p<0.01; ITT p<0.007).
- **PMID 33646527** (*Int J Hematol*, 2021): Valid, **but missing from `refs`** (6 refs vs 7 PMIDs). Non-randomised study (n=62; 21 vs 41); PFS 15.0 vs 9.0 mo (HR 0.35, p=0.0005), **OS not significant (21.0 vs 15.0 mo, HR 0.73, p=0.33)** — OS should be noted.

### 2. Clinical Framing Check
**Pass.** `verdict_*`, `dose_form_*`, and `safety_*` properly frame stanozolol as off-label for longevity, doctor-discussion only, unsuitable for self-medication, and label trial regimens explicitly as non-recommendations.

### 3. Blocking Defects Requiring Revision
1. **Unverified draft residue in live copy**: `pk_liver_fr`/`pk_liver_en` state `"(mémoire, non vérifié)"` / `"(memory, not verified)"` and `"Données rénales non lues."` / `"Renal data not read."` PubMed directly confirms stanozolol is an oral **17α-alkylated** testosterone derivative (**PMID 6430603**, **PMID 8487666**, **PMID 8527826**). Remove placeholder disclaimers and replace with verified facts (and explicitly state renal PK limitations cleanly if unassessed).
2. **`refs` mismatch**: Add `PMID 33646527` (`https://pubmed.ncbi.nlm.nih.gov/33646527/`) to `refs`.
3. **Understated severe hepatotoxicity**: Entry covers only reversible transaminase rises. Add verified risks: prolonged cholestasis / **drug-induced ductopenia** in two prospective DILI registries where stanozolol was a causative drug (**PMID 42860753**, 2026), β-catenin-activated **hepatocellular adenoma** after 6 years of oral stanozolol without abdominal imaging (**PMID 40909442**, 2025), and 17α-alkylated AAS hepatotoxicity class signals (cholestasis, peliosis hepatis, hyperplasia, liver tumors; **PMID 8527826**).
4. **Missing endocrine, reproductive, CV, and approved-use context**:
   - Endocrine/virilization: 14 d at 10 mg/d in 9 healthy men cut serum testosterone 55% and reduced LH, SHBG, TBG, total T4/T3, and 25-OH-D (**PMID 6430603**); long-term use in hereditary angioedema (HAE) causes hirsutism, acne, menstrual irregularities/postmenopausal bleeding, weight gain, and mood changes (**PMID 17765757**, **PMID 3693762**); rat testicular/sperm toxicity (**PMID 41952864**).
   - CV/atherosclerosis: ApoE-/- mouse accelerated atherosclerosis (**PMID 42250865**) and AAS-abuse cardiovascular mortality forensic review (**PMID 41143179**).
   - Missing primary approved context: **HAE** (**PMID 7622653**, **PMID 17765757**, **PMID 3693762**; minimal effective doses 0.5–2 mg/d tapered under supervision).
5. **No contraindications & incomplete monitoring**:
   - Zero contraindications listed. Add doctor-review note to check local SmPC/label contraindications (e.g., pregnancy, androgen-dependent malignancies such as prostate/breast cancer, severe hepatic/cholestatic disease, high CV risk).
   - Expand monitoring beyond transaminases and lipids to discuss: **cholestasis markers/bilirubin**, **periodic liver ultrasound/imaging** for long-term therapy (**PMID 17765757**, **PMID 40909442**), **PSA** (**PMID 17765757**), and **endocrine/hormone panel** (**PMID 6430603**).

### 4. Required Changes Before Re-submission
- Keep Tier 4 / `rx: true`; retain doctor-only framing.
- Remove `"(memory, not verified)"` / `"renal data not read"` placeholders; cite verified 17α-alkylated status (**PMID 6430603**, **PMID 8487666**).
- Add `PMID 33646527` to `refs`; report non-significant OS (**PMID 33646527**) and 26/24 evaluable counts (**PMID 11476107**).
- Add HAE context, severe hepatic/tumor/ductopenia risks, endocrine/virilization/CV warnings, contraindications disclaimer (SmPC/label check), and expanded monitoring (bilirubin/ALP/GGT, liver imaging, PSA, hormone axis).