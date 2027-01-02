<!-- task_key=supplement_red_team:haskap_berry_lonicera_caerulea_powder | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

# Red-Team Review: Haskap Berry (*Lonicera caerulea*) Powder (`Tier 4`)

**Verdict: `APPROVE` (at Tier 4 — editorial revisions recommended before publication)**

## 1. PMID & Reference Verification
All 4 staged PMIDs were verified live via NCBI PubMed (`esummary`/`efetch`) and match their titles, journals, and years accurately (zero hallucinations):
- **PMID 35215430** (`PMC8877138`) — Howatson et al., *Nutrients* (2022 Feb 13). Valid. Note: PubMed publication type is `Journal Article` (not indexed as `Randomized Controlled Trial`), though the design is double-blind, placebo-controlled, randomly assigned independent groups.
- **PMID 38612968** (`PMC11013737`) — Szumny et al., *Nutrients* (2024 Mar 23). Valid RCT (`AKB` ternary blend; haskap effect is not isolable, as correctly stated).
- **PMID 41470833** — Jurja et al., *Nutrients* (2025 Dec 12). Valid narrative review.
- **PMID 35435788** — Cheng et al., *Crit Rev Food Sci Nutr* (2023). Valid review.
- *Pre-fetched bucket note*: **PMID 38998493** (Dharmawansa et al., *Foods* 2024) is an **animal** DSS-induced colitis model, not human PK or clinical safety data.

## 2. Efficacy & Overhype Challenge (Material Omissions)
Tier 4 placement is **appropriate**: there are no chronic clinical outcome trials, no aging/longevity endpoints, and no meta-analyses. However, the staged draft contains inaccuracies from abstract-only reading:
1. **Missed standalone human trial — PMID 30535796** (`PMC6842388`, Bell & Williams, *Eur J Nutr* 2019 Dec): The draft states there is only *"one small randomized study of the berry alone."* In fact, this double-blind, counterbalanced crossover acute dose-response study in **20 older adults (62–81 y)** tested 100, 200, and 400 mg anthocyanins from haskap extract vs sugar-matched placebo at 1.5 h postprandial. The 400 mg dose lowered DBP and heart rate; 200 and 400 mg improved episodic word recall (400 mg also word recognition), while mood/working memory/executive function were equivocal. Acute postprandial pilot data do **not** justify upgrading above Tier 4, but the draft should reflect it.
2. **Incomplete reporting of PMID 35215430** (`PMC8877138`): Full text resolves key details omitted by the draft:
   - **Population**: **30 male** recreational runners (age 33 ± 7 y) — zero female participants (generalizability limitation).
   - **Dose & protocol**: **6 g/day** freeze-dried commercial powder (Haskapa, ~24.9 mg/g = ~150 mg anthocyanins/dose) in 100 g 0% fat yogurt for 6 consecutive days, plus two doses during Trial 2. Draft claims dose is unspecified.
   - **Funding / COI context**: Collaborative research project between Northumbria University, **Haskapa Limited (UK)**, and **Mibelle Group Biochemistry (Switzerland)** (authors declare funders had no role in design/analysis/manuscript).
   - Outcomes quoted (TTE +20 s, p=0.031; 5 km TT ~21 s faster, p=0.016) match the abstract accurately.
3. **Missed human PK/metabolite data — PMID 23581742** (Heinrich et al., *J Agric Food Chem* 2013): Directly updates the draft's *"no haskap-specific bioavailability... data."* In 10 healthy volunteers consuming 165 g/day fresh berries (208 mg/day anthocyanins) for 1 week, urinary phenolic acids (benzoic, protocatechuic, vanillic, 3-hydroxycinnamic, p-coumaric, isoferulic, ferulic, hippuric) rose significantly, and clinical chemistry safety markers were unaltered. Notably, erythrocyte/plasma TBARS rose alongside GPx and catalase (mixed redox signal; no oxidized LDL/AOPP change).
4. **Additional blend trials & pending protocol**:
   - **PMID 41901190** (Szumny et al., *Nutrients* 2026 Mar 23): AKB extract (anthocyanins ≥25%, iridoids ≥4.5%), 400 mg twice daily × 6 wks, 5-week washout (`n=23`, >50 y). Likely overlaps the same presbyopia cohort as **PMID 38612968** (which cites a `"wash-out" period of 17 weeks`) — flag possible duplicate/follow-up reporting and do not double-count.
   - **PMID 39769201** (Zima et al., *Int J Mol Sci* 2024; `NCT06020001`, retrospectively registered): ELA blend (*Echinacea*, *Lonicera caerulea*, *Aronia*), `n=61`, 60 d, URTI incidence 2 vs 8 (p=0.044). Cannot isolate haskap.
   - **PMID 42087172** (Chamberlin et al., *Trials* 2026 May 5): Protocol only (`NCT06546020`, `n=120`, 8-wk juice vs placebo); no results yet.

## 3. Safety, EFSA/EU Status, LiverTox & Interactions
The draft left regulatory and LiverTox checks unverified. Independent verification:
- **EU / EFSA Novel Food**: **Commission Implementing Regulation (EU) 2018/1991** (CELEX `32018R1991`, amending Regulation (EU) 2017/2470) authorized **fresh or frozen** *Lonicera caerulea* L. berries as a traditional food from a third country (Soloberry Ltd notification; no EFSA safety objections). **No toxicological upper limit (UL)** is established for whole berries. Important caveat: authorization covers **fresh/frozen whole berries**, not automatically concentrated/standardized extracts.
- **LiverTox (NCBI `NBK547852`)**: Live NCBI Books query returns **0 records** for `Lonicera caerulea`, `haskap`, `honeyberry`, `blue honeysuckle`, `Lonicera`, or `anthocyanin*` (not listed as a clinical DILI agent; absence does not prove safety for high-dose extracts).
- **CYP450 interaction signal (preclinical)**: **PMID 39770457** (Amararathna et al., *Pharmaceuticals* 2024) reported hepatic `cyp2a4`/`cyp2a5` modulation in A/J mice and predicted high binding affinity to human **CYP2A13**. Keep cautionary wording for concentrated extracts with medications; human PK interaction studies are absent.

## 4. Recommended Edits (Non-Blocking for Tier 4 Approval)
- Add **PMID 30535796**, **PMID 23581742**, **PMID 39770457** (preclinical CYP note), and protocol **PMID 42087172**.
- Correct **PMID 35215430** summary (male-only, 6 g/day / ~150 mg anthocyanins, Haskapa/Mibelle collaborative funding).
- Replace "unverified" regulatory/LiverTox line with verified **EU 2018/1991** scope (fresh/frozen berries, no UL) and **LiverTox (0 hits)**.