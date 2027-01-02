<!-- task_key=supplement_red_team:zinc_picolinate | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Audit — `zinc_picolinate` (Proposed Tier 4)

## Verdict: `REJECT` (staged text rejected for revision; Tier 4 classification endorsed)

The **Tier 4 classification** and skeptical efficacy framing are scientifically sound, and **3/3 staged PMIDs are valid**. However, the **staged entry should not be published verbatim** because:
1. Production fields (`safety_fr`/`safety_en`, `pk_liver_fr`/`pk_liver_en`) retain unfinished audit placeholders (`"from memory, not verified"`, `"not verified in this audit"`).
2. `safety` unconditionally asserts that the `87 mg/day` regimen in `PMID 12132610` exceeds EFSA/NIH ULs without addressing the **elemental zinc vs. zinc picolinate compound weight** ambiguity.
3. Key verified safety data (LiverTox rating, major drug interactions, copper-depletion clinical sequelae, EU regulatory authorization) are missing.

---

## 1. PMID Verification (Live NCBI PubMed `efetch.fcgi`)

| PMID | Verified Citation | Design & Key Result vs. Staged Entry |
| :--- | :--- | :--- |
| `3630857` | Barrie et al., 1987, *Agents Actions* | **Match.** Double-blind 4-period crossover RCT (`n=15` healthy volunteers, 4 weeks/period, equivalent to `50 mg` elemental Zn/day). Hair (`p<0.005`), urine (`p<0.001`), and erythrocyte (`p<0.001`) Zn rose with picolinate; citrate, gluconate, and placebo showed no significant change. Serum Zn change non-significant across picolinate, citrate, and placebo. Indirect markers only; unreplicated. |
| `12132610` | Sakai et al., 2002, *Acta Otolaryngol Suppl* | **Match with wording caveat.** Double-blind placebo-controlled RCT (`n=73` completers; `n=37` Zn group, idiopathic Zn-deficiency taste disorder, `"29 mg of zinc picolinate orally by capsule 3 times a day for 3 months"`). Subjective symptoms and whole-mouth taste non-significant; filter-paper disk taste and serum Zn significantly improved. **Caveat:** abstract does *not* state whether `29 mg` is elemental Zn or compound mass. |
| `18295467` | Kirkil et al., 2008, *Respir Med* | **Match with caveats.** 30 stable COPD patients + 15 matched healthy non-smokers; `"22 mg of zinc picolinate daily"` for 8 weeks. No placebo group described in abstract despite PubMed `Randomized Controlled Trial` publication tag. SOD (`p=0.029`) and Zn (`p<0.001`) rose; MDA, CAT, FEV1 (% pred.), and FEV1/FVC (%) unchanged. **Caveats:** elemental vs. compound mass unspecified; abstract prints `mg/dL` instead of plausible `µg/dL` (`77.33+/-4.29` vs `91.45+/-3.95`). |

### Additional PubMed Records Found (Context / Missing Literature)
- `7562235` (1995, *Nihon Jibiinkoka Gakkai Kaiho*): earlier Japanese double-blind taste-disorder study mirroring `12132610` (possible cohort overlap; do not double-count).
- `30699842` (2019, *J Affect Disord*): multi-ingredient RCT in MDD (`n=158`, includes zinc picolinate) — null (`Group x Time p=0.33`).
- `34966750` (2021, *Front Med*): non-placebo-controlled ambulatory single-blind COVID-19 study (`n=104`, 10/25/50 mg/day).
- `41515211` (2025, *Nutrients*): *in vitro* digestion bioaccessibility model only (preclinical).
- `42935815` (2026, *Diabetes Obes Cardiometab CARE*): VITAFOOT double-blind pilot RCT (`n=99`) combining VitC, VitA, and zinc picolinate `25 mg/day` for diabetic foot ulcers — primary outcome null (`P=0.42`).

None support form-specific superiority or aging/longevity efficacy; **Tier 4 remains appropriate**.

---

## 2. Verified Upper Limits, LiverTox, Interactions & Regulation

- **Adult Tolerable Upper Intake Levels (UL, elemental Zn, all sources):**
  - **EFSA:** **`25 mg/day`** (derived from copper status indicators).
  - **NIH / US Food and Nutrition Board:** **`40 mg/day`** (US literature commonly notes `≥50 mg/day` over weeks for copper malabsorption).
- **Critical Correction (`dose_form` & `safety`):** EFSA/NIH ULs apply to **elemental zinc**. Only `PMID 3630857` specifies elemental Zn (`50 mg/day`). If `PMID 12132610` (`"29 mg of zinc picolinate"` × 3 = `87 mg/day`) reflects **compound weight**, anhydrous zinc picolinate (~21.1% elemental Zn by mass; ~18.9% dihydrate) would deliver ~16–18 mg/day elemental Zn — **below** both ULs. Flag this ambiguity instead of stating `87 mg/day > UL` unconditionally.
- **Copper Depletion Mechanism:** Excess chronic zinc induces enterocyte metallothionein, trapping dietary/biliary copper (fecal loss) and risking **iron-refractory anemia, neutropenia, and potentially irreversible myeloneuropathy**.
- **LiverTox (NIDDK / NCBI Bookshelf):** Likelihood score **E** (unlikely cause of clinically apparent liver injury at normal therapeutic/dietary doses). Severe **acute overdose** can cause direct liver injury, jaundice, and hepatic failure. Mild aminotransferase rises in Wilson disease patients transitioning from penicillamine are generally attributed to underlying disease/suboptimal copper control. Chronic excess mainly presents as copper deficiency.
- **Drug Interactions (NIH ODS):**
  - **Quinolone & tetracycline antibiotics:** GI binding impairs absorption of both; separate (antibiotic ≥2 h before or 4–6 h after Zn).
  - **Penicillamine:** reduced absorption/effect; separate by ≥1 h.
  - **Thiazide diuretics:** increased urinary Zn excretion, reducing serum Zn over time.
- **EU Regulatory Status:** EFSA ANS Panel (June 4, 2009) found zinc picolinate of no safety concern as a zinc source in food supplements; authorized in the EU by **Commission Regulation (EC) No 1170/2009** amending Directive 2002/46/EC.

---

## 3. Required Edits Before Resubmission / Approval
1. Remove all `"from memory, not verified"` / `"not verified in this audit"` / `"not assessed here"` draft notes in FR and EN fields.
2. Replace `safety_fr`/`safety_en` and `pk_liver_fr`/`pk_liver_en` with the verified EFSA (`25 mg/d`), NIH (`40 mg/d`), copper-depletion sequelae, LiverTox **score E** (vs. acute overdose), NIH ODS drug interactions, and EU authorization status above.
3. Clarify elemental vs. compound zinc mass for `PMID 12132610` (`87 mg/day`) and `PMID 18295467` (`22 mg/day`), and optionally note the `2019`/`2026` null multi-ingredient RCTs in `human_evidence`.