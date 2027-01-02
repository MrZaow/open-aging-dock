<!-- task_key=supplement_red_team:rosemary_leaf_rosmarinus_officinalis_oral_extrac | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `REJECT` (Revise & Resubmit as Tier 4)

**Bottom line:** The proposed **Tier 4** placement is scientifically sound—human data are small, short, heterogeneous, and lack any clinical ageing, dementia-prevention, or longevity endpoint. However, **this staged entry must NOT be published verbatim**: it retains explicit unverified draft text (`"from memory, unverified"` / `"mémoire, non vérifié"`), makes an outdated negative claim (`"no meta-analysis found"`), omits key human/safety literature and regulatory limits, and drops a cited PMID from `refs`.

### 1. Staged PMID Audit (All 7 Valid via NCBI PubMed)
All 7 staged PMIDs exist and match the cited topics:
- **PMID 29389474** (2018, *Complement Ther Clin Pract*): Double-blind RCT, 68 university students, 500 mg rosemary BID x 1 month; questionnaire scores improved vs placebo (abstract-only limitation appropriately disclosed).
- **PMID 30318972** (2018, *J Psychopharmacol*): Single-dose 250 mL commercial rosemary water (extract + hydrolat) in 80 healthy adults; small acute cognitive/cerebrovascular effects (not equivalent to chronic dry leaf extract).
- **PMID 21877951** (2012, *J Med Food*): Crossover RCT in 28 older adults (mean age 75 y); biphasic speed-of-memory effect—750 mg beneficial (`P=0.01`) vs 6,000 mg impairing (`P<0.01`). Should also mention abstract's note of less consistent deleterious effects on other cognitive measures.
- **PMID 39135397** (2024, *J Evid Based Integr Med*): 32 women (`n=8`/arm) co-treated with aesthetic radiofrequency (confounded), 100/500/1,000 mg/day; 500 mg/day altered surrogate oxidative markers (higher NP-SH, lower SOD/CAT; non-monotonic across doses). Note that intervention duration is not stated in the abstract.
- **PMID 29433682** (2018, *Phytomedicine*): 2-week pilot of a **polyherbal** sage-rosemary-melissa extract (`n=44`; abstract lists subgroups `n=26` + `n=19` = 45, minor source discrepancy); null overall result, delayed recall improved only in under-63 subgroup (`p<0.0123`). Cannot isolate rosemary's effect.
- **PMID 36828782** (2023, *J Chromatogr Sci*): Single healthy-volunteer HPLC-UV method paper; no generalizable human PK conclusion.
- **PMID 23625681** (2013, *Mol Nutr Food Res*): Zucker rat metabolite profiling (glucuronides of carnosic acid, carnosol, rosmanol; trace brain levels). **Defect:** Listed in `pmids` but **omitted from `refs`**.

### 2. Missed Evidence (Verified Live via PubMed)
- **Outdated claim (`"No meta-analysis found"`):** **PMID 43230390** (2026, *J Herb Med*) is a systematic review and meta-analysis of 14 studies (`n=865`, 9 inhalation / 5 oral 4-8 wk). Overall pooled effects on depression, anxiety, and stress were **non-significant**, with high heterogeneity and high/some-concerns bias in 11/14 trials (planned oral subanalysis showed anxiety SMD `-0.61`, 95% CI `-0.99` to `-0.23`; authors conclude effects remain uncertain). Also note animal cognition SR/MA **PMID 35170682** (2022, *Braz J Med Biol Res*).
- **Missed oral human RCTs:**
  - **PMID 37758539** (2024, *Explore*): 77 COPD patients, 500 mg hydroalcoholic extract BID x 2 mo, triple-blind RCT; MoCA-B total score improved (`P=0.022`; adjusted `P=0.014`). Note abstract typo claiming no IADL/LCADL difference with `(P < 0.05)`.
  - **PMID 36343423** (2022, *Complement Ther Clin Pract*): Adjunctive rosemary BID x 8 wk (21.13 mg/g rosmarinic acid) in major depressive disorder; reduced HADS-anxiety and BDI scores vs placebo.
  - **PMID 33233510** (2020, *Nutrients*): Post-hoc subgroup (`n=8` vs `n=13`) from a 4-wk RCT in working-age Japanese men with higher baseline mood disturbance.
  - **PMID 31450563** (2019, *Nutrients*): 6-wk safety RCT (`n=60` healthy adults) of supercritical rosemary extract + shark liver oil (confounded vehicle; no adverse liver/oxidation signal).
- **Missed safety review:** **PMID 39096378** (2025, *Naunyn Schmiedebergs Arch Pharmacol*) reviews rosemary toxicity, cautioning that chronic/high doses show preclinical liver, kidney (BUN/AST), reproductive (spermatogenesis/testosterone/motility), genotoxic/fetotoxic signals, allergic dermatitis, and potential drug interactions.

### 3. Safety Limits & Regulatory Verification (Replacing Unverified Placeholders)
- **EFSA / JECFA (`PMID 32626018`, 2018 *EFSA J*):** EFSA (2008) did not set a numerical ADI for food additive E 392 (margin-of-safety approach); refined 2018 food-additive exposure reached mean 0.09 / p95 0.20 mg/kg bw/day in children (3-9 y), and max p95 from culinary herbs 1.66 mg/kg bw/day. **JECFA (2016)** set a **temporary ADI of 0-0.3 mg/kg bw/day** as **carnosic acid + carnosol** (~21 mg/day for a 70 kg adult)—potentially exceeded by concentrated extracts depending on standardization.
- **EMA HMPC monograph (*Rosmarinus officinalis* L., folium):** Oral use is **contraindicated** in bile duct obstruction, cholangitis, **liver disease**, gallstones, and biliary disorders; **not recommended in pregnancy or lactation** due to insufficient data. No clinically confirmed drug interactions are listed in the monograph, though theoretical interactions warrant clinician/pharmacist review.
- **LiverTox (NCBI Bookshelf `NBK547852`):** No standalone rosemary monograph is currently indexed.

### 4. Required Edits Before Approval (Keep Tier 4)
1. Remove `"from memory, unverified"` / `"mémoire, non vérifié"` in `safety_fr/en` and insert verified JECFA/EFSA, EMA contraindications (biliary/liver disease, pregnancy/lactation), LiverTox status, and **PMID 39096378** cautions.
2. Replace `"no meta-analysis found"` with **PMID 43230390** (noting null overall result, high heterogeneity, and bias) and consider citing **PMID 37758539**, **PMID 36343423**, **PMID 33233510**.
3. Add **PMID 23625681** to `refs` (plus newly added PMIDs).
4. Tighten **PMID 39135397** (co-intervention, unstated duration in abstract, non-monotonic dosing) and **PMID 21877951** (other deleterious cognitive measures).
5. Maintain **Tier 4**; no evidence supports upgrading.