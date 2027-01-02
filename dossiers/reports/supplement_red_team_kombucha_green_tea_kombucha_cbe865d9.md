<!-- task_key=supplement_red_team:kombucha_green_tea_kombucha | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Review: `kombucha_green_tea_kombucha` (Proposed Tier 4)

**Reviewer:** Independent OpenAgingLab Red-Team (distinct from `agent-57cc8c`)
**Verdict:** `REJECT` (revise draft and resubmit at **Tier 4** — do **not** upgrade)

> **Tier verdict note:** The **Tier 4** evidence level and restrained anti-aging framing are scientifically sound. Rejection applies to **this staged draft**, which contains unfinished draft markers, missed PubMed safety case reports, an unlisted inline PMID, and an unlabeled substrate mismatch (black tea vs green tea kombucha).

## 1. PMID Verification Audit (NCBI PubMed `efetch`/`esummary`)

All **6** PMIDs in `pmids`/`refs` **plus** the unlisted inline PMID **41898599** are real and valid:

| PMID | Journal (Year) | Design / Substrate | Audit Result |
| :--- | :--- | :--- | :--- |
| `41957662` | *J Food Sci* (2026) | RCT, n=59 (BMI >27 kg/m²), -500 kcal/d ± 200 mL/d green tea kombucha, 10 wks | **Valid; well-framed.** Within-group reductions (TC p=0.024, LDL-c p=0.035, VLDL-c p=0.011, TG p=0.012, Castelli II p=0.002, uric acid p=0.027) and men-only HbA1c difference (p=0.010), but **no total-sample between-group Δ difference (p>0.05)** for any marker. Abstract spin ("promising cardiometabolic benefits") properly neutralized. |
| `42799570` | *J Food Sci* (2026) | RCT, n=90 healthy adults (18–45 y), beginner runners, 3×/wk training, 12 wks, 3 arms (control, green tea kombucha, + grape skin extract) | **Valid; minor omissions.** Primary outcome (FRAP) and acute responses null (p>0.05); chronic markers exploratory after FDR; grape-skin arm added no effect. Specify beginner-runner cohort and 3rd arm. |
| `41870392` | *Food Funct* (2026) | Non-randomized pre-post (TREND), n=36 (normal weight n=20 vs obesity n=16), 200 mL/d **black tea** kombucha, 8 wks | **Valid; substrate & control mismatch.** Tests **black tea**, not green tea kombucha, and compares obesity vs normal weight with no untreated arm. Must be labeled clearly in `human_evidence` and `dose_form`. |
| `39738315` | *Sci Rep* (2024) | RCT, 8-wk trial / 4-wk kombucha (n=16 vs n=8 control), healthy adults, Western diet | **Valid; minor omissions.** Overall biochemical/inflammatory markers null; within-group **fasting insulin and HOMA-IR increased** in kombucha arm. Disclose 16 vs 8 split, GT's Living Foods LLC funding/advisory COI (and NIH HHS extramural grant tag), and unspecified tea base. |
| `43137865` | *Curr Nutr Rep* (2026) | Review | **Valid.** Accurately summarized: human evidence preliminary and insufficient. |
| `42466785` | *Rocz Panstw Zakl Hig* (2026) | Review | **Valid.** Ethanol labeling gaps and vulnerable populations accurately noted. |
| `41898599` | *Int J Mol Sci* (2026) | Review (SCOBY, polyphenols, organic acids, fermentation variability) | **Valid but MISSING from `pmids` and `refs`.** Cited inline in `profile_fr`/`profile_en`; bypassed `staged_pmids_checked`. |

Additional verified literature missing from draft:
- `42757640` (*J Food Sci* 2026): exploratory controlled trial (n=39, 100 mL/d blueberry-enriched green tea kombucha vs sterilized control, 28 days; GI/stool consistency; ethanol 0.20%).
- `30527803` (*Ann Epidemiol* 2019): earlier systematic review (310 records screened, 1 empirical human study as of July 2018) illustrating sparse human foundation.
- `42811948` (*Mol Nutr Food Res* 2026): in vitro digestion/gut fermentation bioaccessibility context (not human PK).

## 2. Blocking Defects (Must Fix Before Resubmission)

1. **Draft placeholders in public copy:** `safety_fr`/`safety_en` and `pk_liver_fr`/`pk_liver_en` contain literal internal strings `"(mémoire, non vérifié)"` / `"(memory, not verified)"`.
2. **Hepatotoxicity & severe adverse event omissions:** Claiming hepatotoxicity is "not verified" contradicts published PubMed human case reports:
   - `39132615` (*Gastro Hep Adv* 2023): kombucha-induced massive hepatic necrosis (case report + review).
   - `26882579` (*S D Med* 2016) & `7486385` (*Ann Emerg Med* 1995): hepatotoxicity related to kombucha tea.
   - `29197835` (*BMJ Case Rep* 2017): severe metabolic lactic acidosis linked to kombucha tea (resolved after cessation).
   - **LiverTox (NIH/NIDDK) check:** NCBI Books (`db=books`) shows **no standalone LiverTox chapter** for kombucha; references appear only inside annotated bibliographies of `NBK547925` (*Green Tea*), `NBK548589` (*Chinese and Asian Herbs*), and `NBK548493` (*Usnic Acid*). State this precisely without misattributing another agent's likelihood score.
3. **EFSA / EU upper limit gap for green tea catechins:** No official EFSA or NIH upper limit exists for kombucha itself. However, for a **green tea** kombucha entry, `safety` should note the **EFSA 2018 opinion** (followed by **Regulation (EU) 2022/2340**): **EGCG ≥800 mg/day** from green tea food supplements causes statistically significant serum transaminase elevations (no safe UL established for extracts), whereas traditional infusions (~90–300 mg/day typical) are generally safe with rare idiosyncratic liver injury.
4. **Metadata sync & substrate mismatch:** Add `41898599` to `pmids`/`refs`; flag `41870392` as **black tea** kombucha.

## 3. Non-Blocking Refinements

- Quantify ethanol variability with `34143179` (*J Food Prot* 2021; n=684 commercial kombuchas in BC, Canada: mean 0.77%, median 0.62%, max **3.62% ABV**; 31.5% >1% ABV).
- Mention dental enamel erosion/acidity (`37192014`, *Acta Odontol Scand* 2023) if expanding beverage safety.
- Re-check `category: "cardio"` (total-sample cardiometabolic Δ was null in `41957662`; microbiome/oxidative/GI endpoints dominate other studies).