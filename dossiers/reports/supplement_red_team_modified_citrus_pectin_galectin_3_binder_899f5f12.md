<!-- task_key=supplement_red_team:modified_citrus_pectin_galectin_3_binder | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Review: Modified Citrus Pectin (`modified_citrus_pectin_galectin_3_binder`)

**Verdict: `REJECT` (revise & resubmit at Tier 4)**  
Do **not** downgrade to Tier 2 or Tier 3 (which would artificially raise an evidence-poor compound on the Tier 1–4 scale). The **Tier 4 rating itself is appropriate**, and the staged author was commendably cautious regarding efficacy claims, sponsor ties, and allergy risk. However, the draft must be **rejected for revision** because upstream PubMed `HTTP 429` errors left core claims factually inaccurate/incomplete.

## 1. Staged PMID Audit (Live NCBI PubMed `efetch.fcgi`)
All **5/5 staged PMIDs are valid** and accurately correspond to the cited studies:
- **34959847** (*Nutrients*, 2021; Phase II multicenter, single-arm): PectaSol P-MCP 4.8 g × 3/day × 6 mo; 60 enrolled, 59 analyzed (1 withdrew); 78% (n=46) responded, 58% (n=34) decreased/stable PSA, 75% (n=44) PSADT improvement (median p=0.003), 22% progressed; no grade 3–4 toxicity. *Missing COI nuance:* `IE` discloses being developer of the sponsoring supplement company.
- **37630724** (*Nutrients*, 2023; Phase II 18-mo follow-up): 46 eligible, 7 withdrew (continued out of pocket), 39 initiated phase 2; 85% (33/39) durable response, 62% (24/39) decreased/stable PSA, 90% (35/39) PSADT improvement, no grade 3–4 toxicity. *Selection bias:* 33/39 reflects only initial non-progressors who stayed on study (33/59 ≈ 56% of the original analyzed cohort). *COI note:* `I.E.` reports no ownership here, whereas in **31683865** (*Nutrients*, 2019 review) `I.E.` disclosed being **owner** of a dietary supplement company.
- **31202207** (*Altern Ther Health Med*, 2019): Uncontrolled 6-person family report using a **combination** MCP:sodium alginate (2:1) blend (3 × 750 mg twice daily); increased fecal uranium at 6 d and 6 wk, dropped post-washout in 5/6; urine undetectable.
- **37659472** (*Ann Allergy Asthma Immunol*, 2023): Confirms citrus pectin may be contaminated with citrus seeds; allergen **citrin** (11S globulin) shares homology with **Ana o 2** (cashew) and **Pis v 2** (pistachio), supporting cross-reactivity warning.
- **39408292** (*Nutrients*, 2024; PubMed `PublicationType`: `Randomized Controlled Trial`): Correctly flagged as a *different product* (unmodified low-methoxy citrus pectin, 20 g/d vs 10 g maltodextrin, n=14 vs 15, 4 wk; dose-response n=15 at 5/10/15 g). *Missing COI:* `AValdes` is on CP Kelco's scientific advisory board.

## 2. Critical Omissions: Two Null Placebo-Controlled MCP RCTs Found
Because both pre-fetched PubMed searches failed with `HTTP 429`, the draft's subtitle and verdict inaccurately state **"no randomized trial found"** (in French and English). Live PubMed queries found **two negative placebo-controlled MCP trials** (both indexed only as `Journal Article`, not `Randomized Controlled Trial[pt]`):
- **33532663** (*JACC Basic Transl Sci*, 2021): NIH-funded proof-of-concept **randomized placebo-controlled trial** in hypertension with elevated Gal-3. **Null result:** MCP did **not** change markers of collagen metabolism.
- **31872160** (*Contemp Clin Trials Commun*, 2020): Pilot 1:1 **randomized placebo-controlled trial** (n=50 knee OA, 4 g BID × 12 wk). **Null result:** no significant change in **serum Gal-3 levels** (failed target engagement) and no improvement in WOMAC-knee, SF-36, or RAPID3 vs placebo.

Minor historical context also verified live: **14663471** (2003, n=10 efficacy single-arm prostate cancer pilot) and **18616067** (2008, uncontrolled pediatric lead study, 15 g/d PectaSol).

## 3. EFSA / NIH Limits, LiverTox & PK/Interactions
Leaving `pk_liver_*` and drug-interaction/hepatotoxicity fields as "not assessed" must be fixed before publication:
- **EFSA:** In *EFSA Journal* 2017;15(7):4866 (`DOI: 10.2903/j.efsa.2017.4866`), food-grade pectin (`E 440i`) and amidated pectin (`E 440ii`) carry **no numerical ADI ("ADI not specified")**. Crucially, this applies to food-additive E 440, **not** specifically to depolymerized MCP supplements claiming systemic galectin-3 inhibition. No MCP-specific EFSA/NIH upper limit was identified.
- **LiverTox (NIH/NIDDK):** Pectin/MCP is **not** listed as a recognized cause of clinically apparent DILI (absence of a monograph does not exclude rare idiosyncratic events or contaminated extracts).
- **PK & Drug Interactions:** Oral systemic PK (`Cmax`, `AUC`, absorbed oligomer fraction) remains uncharacterized in the reviewed human studies; serum Gal-3 was unchanged in **31872160**. Add a practical precaution that high-dose soluble polysaccharides may bind/delay absorption of concomitant oral medications (space dosing apart).

## 4. Required Revisions to Resubmit at Tier 4
1. Replace *"no randomized trial found"* in `subtitle_*` and `verdict_*` with the **two null placebo-controlled MCP RCTs (`33532663`, `31872160`)**.
2. Add `37630724` selection-bias denominator (`33/59` initial) and COI details for `34959847`, `31683865` vs `37630724`, and `39408292` (CP Kelco).
3. Update `pk_liver_*` and `safety_*` with EFSA 2017 E 440 ("ADI not specified", distinguishing E 440 from MCP), LiverTox status, lack of confirmed Gal-3 engagement in **31872160**, and oral drug-binding spacing precaution.