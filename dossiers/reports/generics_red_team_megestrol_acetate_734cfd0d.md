<!-- task_key=generics_red_team:megestrol_acetate | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `REJECT` (Draft Not Ready — Tier 4 Rx Classification Itself Is Appropriate)

**Candidate:** `megestrol_acetate` (`category: "muscle"`, proposed Tier 4, `rx: true`)

All **5/5 staged PMIDs are valid** and the Tier 4, Rx-only, doctor-discussion-only positioning is clinically right (no personal dosing instructions). However, this staged draft **must not be published as-is** because it ships literal `"(mémoire, non vérifié)"` / `"(from memory, not verified)"` placeholders in public safety/PK fields, misses critical mortality and body-composition hazards directly relevant to `category: "muscle"`, omits key FDA-label monitoring/PK/interaction facts, and misstates that healthy adults were never studied.

### 1. Live NCBI PubMed Verification (5/5 Staged PMIDs Valid)
- **`PMID 35807039`** (Lim et al., 2022, *J Clin Med*): **Verified.** 23 trials found, 8 pooled for weight: MD `+0.75 kg` (95% CI `-1.64 to 3.15`, `tau^2 = 9.35`, `I^2 = 96%`), RoB 2 moderate-to-high, clear thromboembolic risk especially at higher doses. *Omitted nuance:* high-dose MA (`>320 mg/day`) tended toward weight loss rather than gain.
- **`PMID 29542279`** (Ruiz-García et al., 2018, *J Cachexia Sarcopenia Muscle*): **Verified.** Updated 2005/2013 Cochrane review. Vs placebo: MD `+2.25 kg` (`1.19–3.3`), QoL SMD `0.5` (`-0.13 to 1.13`), AEs RR `1.46` (`1.05–2.04`), deaths RR `1.26` (`0.70–2.27`). **Critical omission:** vs active comparators, deaths were **higher: RR `1.53` (95% CI `1.02–2.29`)**.
- **`PMID 33246937`** (Saeteaw et al., 2021, *BMJ Support Palliat Care*): **Verified.** NMA of 80 RCTs (`10,579` patients; `7,220` cancer). High-dose MA (`>=400 mg/day`) at 8 wk: MD `+2.66 kg` (`1.47–3.85`) vs placebo; combination (`Megace_H_Com`): MD `+4.29 kg` (`2.23–6.35`); no significant SAE difference vs placebo in the NMA (contrasting with Lim 2022 / Ruiz-García 2018).
- **`PMID 10811540`** (Yeh et al., 2000, *J Am Geriatr Soc*): **Verified.** 12-wk double-blind RCT (`800 mg/day` oral suspension) + 13-wk off-treatment follow-up in VA nursing-home patients: no significant weight or body-composition difference at 12 wk; improved appetite, enjoyment of life, and well-being. *Nuance:* at Week 25 (3 mo post-treatment), `61.9%` vs `21.7%` gained `>=1.82 kg` (`4 lbs`).
- **`PMID 8478668`** (Loprinzi et al., 1993, *J Clin Oncol*): **Verified.** `342` assessable cancer patients randomized to `160, 480, 800, or 1,280 mg/day`; positive dose-response on appetite (`P <= 0.02`). Authors concluded `160 mg/day` is reasonable initially due to cost/inconvenience.

### 2. Critical Editorial & Clinical Gaps Blocking Publication
1. **Unverified draft tags in live copy:** Both `safety_fr`/`safety_en` and `pk_liver_fr`/`pk_liver_en` retain `"(mémoire, non vérifié)"` / `"(from memory, not verified)"`. Replace with verified FDA DailyMed label facts:
   - **Contraindications:** hypersensitivity to MA; known or suspected pregnancy. Thromboembolic history is a **Warning/Precaution** ("use with caution"), not listed as an absolute contraindication on the standard FDA label.
   - **HPA-axis / adrenal monitoring:** frequent asymptomatic pituitary-adrenal suppression on ACTH stimulation testing; clinical adrenal insufficiency and Cushing's syndrome reported on therapy and withdrawal (fatal risk during stress/intercurrent illness without stress-dose glucocorticoids). Add morning cortisol / ACTH evaluation guidance (doctor-directed).
   - **Glycemia & interactions:** new-onset diabetes, worsened pre-existing diabetes, glucose intolerance, and hyperglycemia confirmed. Missing **indinavir interaction** (`Cmax` −32%, `AUC` −21%; consider higher indinavir dose).
   - **PK / elimination:** predominantly **renal** (`56.5–78.4%`, mean `66.4%` over 10 days) vs fecal (`7.7–30.3%`, mean `19.8%`); plasma half-life mean `34.2 h` (range ~`13–105 h`; `20–50 h` for Megace ES). PK **not studied in renal or hepatic impairment**; renal impairment may increase toxicity risk.
2. **Anti-anabolic trap (`category: "muscle"`) & inaccurate `profile` claim:**
   - **`PMID 11994348`** (Lambert et al., 2002, *J Clin Endocrinol Metab*; `30` older men, `67.0 ± 5.8` yr, 12-wk RCT; `800 mg/day` confirmed in follow-up **`PMID 15345738`**): despite `+3.8 kg` mean weight gain (`P < 0.0001`), thigh muscle cross-sectional area **fell `−5.20 cm²` (`P = 0.05`)** with placebo and **`−4.44 cm²` (`P = 0.04`)** with testosterone alone (resistance training attenuated loss). Thus `profile` claiming MA was "not studied in healthy adults" is inaccurate, and failing to state that weight gain is predominantly fat—not functional muscle—is misleading in `category: "muscle"`.
   - **`PMID 43053594`** (Muangwong et al., 2026, *Head Neck*, `n = 102` RCT): weight gain (`+2.07 kg` vs `−1.74 kg`, `p < 0.01`) was primarily fat mass with no muscle-mass or QoL difference. (Retrospective NSCLC/ICI study **`PMID 42735561`**, Zhang et al., 2026, reported L3-mSMI gain and OS HR `0.75`, with higher thrombosis/hyperglycemia at `320 mg >=6 wk`, but is observational/confounded.)
3. **AGS Beers Criteria (2023):** Explicitly lists MA as potentially inappropriate to avoid in older adults (minimal weight benefit, increased thrombosis and possible mortality).

### 3. Required Fixes Before Re-Staging
- Keep **Tier 4** and **`rx: true`** (doctor-discussion-only framing verified clean).
- Strip all `"(from memory, not verified)"` tags; integrate verified FDA-label contraindications, HPA-axis/glucose/thrombosis/BP monitoring, renal PK caveat, and indinavir interaction.
- Add **`PMID 29542279` mortality vs active drugs (`RR 1.53`)**, **`PMID 11994348`** (and optionally `43053594`), and **AGS Beers Criteria 2023** warning.
- Clarify in `profile` and `verdict` that MA increases fat mass and can reduce thigh muscle in healthy older men—do not frame it as a muscle-preserving longevity option.