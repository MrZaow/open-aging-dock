<!-- task_key=supplement_red_team:corn_bran_arabinoxylan | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Review: Corn bran arabinoxylan (`corn_bran_arabinoxylan`)

## Verdict: `REJECT` (staged draft requires revision; **keep Tier 4** upon resubmission)

The proposed **Tier 4** rating and conservative tone are appropriate—there is no justification to upgrade to Tier 2 or Tier 3. However, the **staged entry text should not be published as drafted** because it omits a key publication from the same `NCT02322112` trial (`PMID 35562794`), misaligns the `inflammation` category with those trial results, and retains raw unverified placeholder disclaimers in user-facing copy.

## 1. Live PMID Verification (NCBI PubMed `efetch.fcgi`)

All 3 staged PMIDs exist and match their cited scope:
- **`32814582`** (*Microbiome* 2020; [PubMed](https://pubmed.ncbi.nlm.nih.gov/32814582/)) — **VALID.** Parallel two-arm exploratory RCT (`NCT02322112`), 31 adults with overweight/class-I obesity, corn bran arabinoxylan (AX; `n = 15`, 25 g/day F, 35 g/day M) vs microcrystalline cellulose (MCC; `n = 16`). Reports global microbiota shift, reduced α-diversity, enrichment of *Bifidobacterium longum*, *Blautia obeum*, and *Prevotella copri* OTUs, and increased fecal propionate (`p = 0.012`, Friedman's test) with two distinct temporal response groupings (`p ≤ 0.025`, PERMANOVA). Note: the 6-week duration is explicitly stated in `35562794` and `38860973` rather than in `32814582`'s abstract.
- **`38860973`** (*Gut Microbes* 2024; [PubMed](https://pubmed.ncbi.nlm.nih.gov/38860973/)) — **VALID.** 6-week RCT matching the same AX (`n = 15`) vs MCC (`n = 16`) design and 25/35 g/day dosing (no `ClinicalTrials.gov` databank tag in PubMed XML). Flatulence, bloating, and stomach aches increased over the first 3 weeks vs MCC (`p < 0.05`, Mann-Whitney tests), then returned toward baseline; adaptation correlated with baseline *B. longum* (`rs = 0.74, p = 0.002`), AX-utilizing *B. longum* (`rs = 0.69, p = 0.006`), and acetate shifts (`rs = 0.54, p = 0.039`).
- **`35407113`** (*Foods* 2022; [PubMed](https://pubmed.ncbi.nlm.nih.gov/35407113/)) — **VALID.** Review confirming that AX physiological effects depend strongly on structure/origin and that most studies test AX-containing fibres (e.g., bran) rather than pure AX.

**Additional PubMed audit notes:**
- **`35562794`** (*Microbiome* 2022; [PubMed](https://pubmed.ncbi.nlm.nih.gov/35562794/)) — **CRITICAL OMISSION.** Also registered to `NCT02322112` (same 6-week trial, BMI 25–35 kg/m², AX `n = 15` vs MCC `n = 16`, 25/35 g/day). Assessed surrogate metabolic/inflammatory/barrier biomarkers (TMAO, gut hormones, cytokines, intestinal barrier integrity). Results: **AX increased post-meal satiety and reduced HOMA-IR**, whereas **MCC (control), not AX, reduced TNF-α and fecal calprotectin**. Biomarkers typically linked to SCFA fermentation were **not affected** by AX vs MCC.
- **`42854572`** (*Food Chem* 2026) — Pre-fetched query false positive (DBD plasma covalent conjugation of catechin monomers to corn bran AX); **not** a human RCT or PK/safety study. Do not cite as clinical or safety evidence.

## 2. Factual & Framing Challenges

1. **Trial publication count is wrong:** `verdict_fr/en` states *"two publications"*—`NCT02322112` has at least **three** (`32814582`, `35562794`, `38860973`).
2. **Clinical-outcome statement is outdated/inaccurate:** `human_evidence_fr/en` claims no clinical outcomes (glucose, inflammation, lipids) are reported. `35562794` *did* measure HOMA-IR, satiety, TNF-α, fecal calprotectin, and barrier/cytokine biomarkers, with mixed/null results vs MCC.
3. **Category mismatch (`inflammation`):** In `35562794`, the **non-fermentable control (MCC)**—not AX—reduced TNF-α and fecal calprotectin. Reconsider filing under `inflammation` (a microbiota/metabolic-fiber category better reflects evidence, or explicitly state null/control-favored inflammation data).
4. **Placeholder text leaked into copy:** `safety_fr/en` contains *"(mémoire, non vérifié)" / "(memory, not verified)"* and `pk_liver_fr/en` says *"LiverTox not consulted."* Replace before publishing.

## 3. Regulatory, Upper Limits, LiverTox & Safety Verification

- **EFSA / IOM (NIH) UL:** **No numeric Tolerable Upper Intake Level (UL)** is set for dietary fiber, arabinoxylan, or corn bran. EFSA's **25 g/day** is an **Adequate Intake (AI)** for *total* daily dietary fiber in adults, not a UL—important context because the trial *supplement* alone supplied 25–35 g/day on top of habitual diet.
- **EFSA Health Claim nuance:** The EU authorized Article 13(1) post-prandial blood glucose claim (ID 830; ≥8 g AX-rich fiber with ≥60% AX per 100 g available carbohydrates) applies **only to wheat endosperm arabinoxylan**, not corn bran arabinoxylan.
- **FDA GRAS:** Corn bran arabinoxylan (Soluble Fiber Corn) is covered by FDA GRAS notice **GRN 1073**.
- **LiverTox (`NBK547852`):** No LiverTox monograph or indexed hepatotoxicity listing found for arabinoxylan, corn bran, or dietary fiber. Absence of a listing does not prove zero idiosyncratic risk for purified/modified extracts.
- **PK / Interactions / Microbiome caveat:** Unabsorbed fiber fermented to SCFAs; potential absorption effects of high-dose (25–35 g/day) fiber on concurrent oral medications remain unassessed in the trial abstracts (generic physician caution is warranted). Reduced α-diversity (`32814582`) should not be overlooked.

## 4. Required Revisions Before Approval (at Tier 4)

1. Add `PMID 35562794` to `pmids`, `refs`, `verdict_*`, and `human_evidence_*`, accurately reporting HOMA-IR/satiety (AX), TNF-α/calprotectin reductions (MCC control only), and null SCFA-linked biomarkers vs MCC.
2. Correct *"two publications"* to reflect at least three papers from `NCT02322112`.
3. Remove *"(memory, not verified)"* / *"LiverTox not consulted"* placeholders and insert the verified regulatory/UL/LiverTox statements above, noting the EFSA wheat-endosperm-only distinction and GRN 1073.
4. Re-evaluate `"category": "inflammation"` given MCC (not AX) improved TNF-α and fecal calprotectin.