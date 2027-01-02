<!-- task_key=generics_red_team:eszopiclone | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Review: Eszopiclone (`generics_red_team:eszopiclone`)

**Verdict:** `REJECT` (hold publication pending targeted safety/PK rewrite; **retain Tier 4, `rx: true`, `brain` classification**).  
**Independence:** Reviewed independently of excluded node `agent-57cc8c`. All 5 staged PMIDs and 6 supplemental PubMed records were verified live via NCBI E-utilities (`esummary.fcgi` and `efetch.fcgi`).

---

### 1. Verification of Staged PMIDs (5/5 Valid & Numerically Accurate)

| PMID | Verified Citation | Check vs Staged Entry |
| :--- | :--- | :--- |
| `30303519` | Rösner S et al., *Cochrane Database Syst Rev*, 2018 | **Pass.** 14 RCTs (n=4,732). Subjective TST MD +27.70 min (95% CI 20.30–35.09; 10 RCTs, n=2,965), SOL MD -11.94 min (95% CI -16.03 to -7.86; 9 RCTs, n=2,890), WASO MD -17.02 min (95% CI -24.89 to -9.15; 8 RCTs, n=2,295); moderate-quality evidence. Unpleasant taste RD 0.18 (95% CI 0.14–0.21), dry mouth RD 0.04, somnolence RD 0.04, dizziness RD 0.03. Caution noted in older adults with cognitive/motor impairment. |
| `31518944` | Liang L et al., *Sleep Med*, 2019 | **Pass.** 6 double-blind placebo-controlled RCTs, n=2,809 with primary insomnia (high clinical heterogeneity noted by authors). |
| `20175406` | Ancoli-Israel S et al., *Sleep*, 2010 | **Pass.** n=388 (194 eszopiclone 2 mg vs 194 placebo), ages 65–85, 12 weeks; improved sleep parameters, no rebound in 2-week placebo run-out. |
| `17702264` | Walsh JK et al., *Sleep*, 2007 | **Pass.** n=830, 3 mg nightly vs placebo for 6 months; improved SF-36 domains (Physical Functioning, Vitality, Social Functioning) and Work Limitations (P<0.05). |
| `35041261` | Huo S et al., *Brain Behav*, 2022 | **Pass.** n=96 elderly AD patients (48 eszopiclone vs 48 alprazolam), single-hospital random-number-table RCT; correctly rated weak evidence (active comparator alprazolam impairs cognition). |

---

### 2. Clinical Framing & Lab Monitoring Check

- **Tier & Indication:** Tier 4 (`rx: true`) is appropriate—no longevity/aging RCTs exist and it is strictly an insomnia prescription drug.
- **No Personal Dosing Advice:** Framing ("not dosing advice: decision belongs to the prescriber") passes. However, omitting FDA's 1 mg lowered starting dose and 2 mg maximum caps creates safety ambiguity when quoting 2 mg and 3 mg trial arms.
- **Lab Monitoring:** Accurate that standard short-term prescribing does **not** mandate routine laboratory monitoring (CBC/LFT/TDM) in healthy adults, though clinical hepatic evaluation matters because severe hepatic impairment requires a lower maximum dose (2 mg).

---

### 3. Blocking Defects Requiring Remediation (`REJECT` Rationale)

1. **Unverified placeholders in live clinical fields (Blocking):** Both `safety_fr`/`safety_en` and `pk_liver_fr`/`pk_liver_en` literally ship **`(mémoire, non vérifié)` / `(from memory, not verified)`** four times. Unverified memory flags must never be published in user-facing Rx safety or PK guidance.
2. **Missing FDA Boxed Warning & Explicit Contraindications (Blocking):** Replace the unverified note with verified FDA label facts:
   - **Boxed Warning:** Complex sleep behaviors (sleepwalking, sleep-driving, etc.), potentially causing serious injury or death; discontinue immediately if they occur.
   - **Contraindications:** History of complex sleep behaviors after eszopiclone or other sedative-hypnotics; known hypersensitivity (angioedema/anaphylaxis).
   - **Regulatory class & dependence:** US Schedule IV controlled substance; avoid alcohol/other CNS depressants. Consensus guidance notes ~25% dependence rate among hypnotic users and recommends gradual tapering (10–25% weekly after >2 weeks) (`PMID 42535778`).
3. **Missing Pharmacokinetics, Hepatic Impairment & CYP3A4/CYP2E1 Details (Blocking):** Verify and replace the empty `pk_liver` field: terminal t½ ~6 h in healthy adults (~9 h in adults ≥65 y); hepatic metabolism via **CYP3A4** and **CYP2E1**; potent CYP3A4 inhibitors raise exposure (FDA max **2 mg**), inducers (e.g., rifampin) reduce exposure; severe hepatic impairment caps max dose at **2 mg**.
4. **Missing Geriatric Safety & Lower Starting Dose Context (Major):** AGS 2023 Beers Criteria list eszopiclone/Z-drugs as potentially inappropriate medications to avoid in adults ≥65 y (cognitive impairment, delirium, falls, fractures, motor vehicle crashes). FDA sets 1 mg starting dose (next-day psychomotor impairment), 3 mg general adult max, and **2 mg max** for elderly/debilitated patients.
5. **Missing Observational Mortality Meta-Analysis (Major for Longevity Atlas):** `human_evidence` says no mortality endpoint exists without mentioning observational data. Add `PMID 41878228` (Park et al., 2026; 9 cohort studies, n=2,018,397): Z-drug use was associated with higher all-cause mortality (HR 1.600, 95% CI 1.027–2.491, P=0.038; extreme heterogeneity I²=99.642%, observational/confounded, non-causal).
6. **Helpful Secondary Additions for Re-Submission:**
   - Recent FAERS signals (hypothesis-generating): amnesia/anterograde amnesia (`PMID 43125958`), dysgeusia/parosmia—eszopiclone 97.6% of Z-drug taste/smell reports (`PMID 42714319`), therapeutic failure/dysgeusia in older adults (`PMID 41883496`), and a VTE drug-interaction signal with concomitant gabapentin (`PMID 42525198`, RIRR 1.92–3.57).
   - Clarify EU/FR context: centralized EMA application (*Lunivia*) was withdrawn in May 2009 (racemic zopiclone is the widely used analogue in Europe).

### 4. Required Changes to Re-Approve
Remove all `(from memory, not verified)` text; insert verified FDA Boxed Warning, contraindications, Schedule IV/tapering, Beers Criteria, PK (`t½`, CYP3A4/CYP2E1, 2 mg caps), and `PMID 41878228` (plus `42535778` if cited) in both FR and EN while keeping Tier 4, `rx: true`, doctor-discussion framing, and the 5 valid staged PMIDs.