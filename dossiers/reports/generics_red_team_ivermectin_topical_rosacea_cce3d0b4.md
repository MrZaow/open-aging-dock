<!-- task_key=generics_red_team:ivermectin_topical_rosacea | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Review: `ivermectin_topical_rosacea`

## Verdict: `REJECT` (revision required before publication — Tier 4 scope itself is correct)

The staged entry correctly assigns **Tier 4** (`rx: true`, outside longevity scope), accurately quotes all **3 staged PMIDs** verified live via NCBI PubMed (`esummary.fcgi` / `efetch.fcgi`), and maintains strict physician-discussion framing with no personal dosing advice. It is **not** a candidate for Tier 2 or Tier 3.

However, the staged draft is **rejected for rework** because four user-facing fields (`safety_fr`, `safety_en`, `pk_liver_fr`, `pk_liver_en`) ship raw `"mémoire, non vérifié"` / `"memory, not verified"` placeholders and omit verified regulatory safety, pregnancy/lactation, contraindication, pharmacokinetic, and hepatic-metabolism data required for an Rx entry.

---

## 1. PMID & Outcome Verification (Live NCBI PubMed)

- **PMID `24595578` — PASS** (*Stein L, 2014 Mar, J Drugs Dermatol*): Two identically designed, randomized, double-blind, vehicle-controlled pivotal studies (once daily, 12 weeks, moderate-to-severe papulopustular rosacea). Verified verbatim: IGA clear/almost clear **38.4% and 40.1%** vs **11.6% and 18.8%** for vehicle (both `P < .001`); inflammatory lesion reduction **76.0% and 75.0%** vs **50.0%** (both vehicle groups, `P < .001`); fewer subjects reported dermatologic AEs and more had no skin dryness/itching vs vehicle.
- **PMID `25228137` — PASS** (*Taieb A, 2015 Apr, Br J Dermatol*): Phase 3 randomized, **investigator-blinded** parallel-group trial (`n = 962`: `478` IVM 1% OD vs `484` metronidazole 0.75% BID, 16 weeks). Verified verbatim: lesion reduction **83.0% vs 73.7%** (`P < 0.001`, LOCF); IGA clear/almost clear **84.9% vs 75.4%** (`P < 0.001`); comparable overall AE incidence and better local tolerability with IVM 1%. *Minor clarity note:* state explicitly that this trial was investigator-blinded (not double-blind) due to differing daily frequencies.
- **PMID `40246142` — PASS** (*Gao X, 2025 Sep, Actas Dermosifiliogr*): Systematic review and meta-analysis of **21 RCTs** evaluating 6 topical drugs. Confirms qualitative conclusion that ivermectin is more effective than azelaic acid and metronidazole (well-tolerated/safe). *Minor note:* abstract omits pooled effect sizes, confidence intervals, and heterogeneity metrics; qualitative phrasing is appropriate.

---

## 2. Longevity Scope & Clinical Framing Check

- **Scope (`tier: 4`):** Confirmed. Targeted PubMed search (`ivermectin AND topical AND aging/longevity/skin aging/senescence/lifespan/healthspan`) returned only 1 unrelated veterinary study (**PMID `28749021`**, sheep screwworm insecticide). Zero human aging or longevity data exist.
- **Framing (`rx: true`):** Strictly compliant. Uses *"Regimens observed in trials"* and directs all use to a physician/dermatologist; explicitly states it is not a longevity product and does not conflate topical cream with oral ivermectin.

---

## 3. Blocking Gaps: Safety, Contraindications, Monitoring & PK/Hepatic

Replace all `"memory, not verified"` / `"mémoire, non vérifié"` strings with verified labeling from **FDA NDA 206255** (Soolantra 1% cream) and **EU SmPC** (Soolantra 10 mg/g cream), plus verified PubMed context:

1. **Blood-test monitoring:** Confirm that **no routine laboratory monitoring** (`eGFR`, lipids, `HbA1c`, `K+`, or liver panel) is mandated by FDA NDA 206255 or EU SmPC for topical use (consistent with low systemic exposure).
2. **Contraindications & excipients:** EU SmPC (§4.3) contraindicates hypersensitivity to ivermectin or excipients (e.g., cetyl/stearyl alcohol, methyl/propyl parahydroxybenzoate, propylene glycol); FDA NDA 206255 lists no formal contraindications beyond hypersensitivity.
3. **Pregnancy & lactation (important clinical gap):** EU SmPC (§4.6) states Soolantra is **not recommended during pregnancy**, and requires a decision to discontinue breastfeeding or therapy (oral ivermectin is excreted in human milk; animal studies show milk excretion). FDA labeling cites no adequate controlled human pregnancy data (legacy Category C; oral animal developmental toxicity only at maternally toxic doses). Verified PubMed review **PMID `34391325`** (*Gomolin T, 2021, Dermatol Online J*) explicitly notes topical ivermectin carries a *"more concerning pregnancy category"* than topical metronidazole.
4. **Pharmacokinetics (maximal-use steady state, 1 g/day × 2 weeks, FDA NDA 206255):** Low but measurable systemic absorption — `Cmax 2.10 ± 1.04 ng/mL` (range `0.69–4.02`), `AUC0–24h 36.14 ± 15.56 ng·hr/mL` (range `13.69–75.16`), `Tmax 10 ± 8 h`, terminal `t1/2 ~6.5 days` (`155 ± 40 h`). No accumulation observed up to 52 weeks in phase 3 studies.
5. **Hepatic metabolism & interactions:** Primarily metabolized by **CYP3A4**; does not inhibit or induce tested CYP enzymes in vitro at therapeutic concentrations. Formal hepatic/renal impairment and DDI studies have **not** been conducted; **caution is advised in severe hepatic impairment** (and theoretical caution with potent CYP3A4 inhibitors).
6. **Optional long-term safety citation:** Consider adding **PMID `25607706`** (*Stein Gold L, 2014 Nov, J Drugs Dermatol* — two 40-week investigator-blinded extensions up to 52 weeks vs azelaic acid 15% gel, lower related AE incidence and zero related-AE discontinuations for IVM 1%).

---

## 4. Required Edits to Re-Submit for `APPROVE`

1. Populate `safety_fr/en` with verified hypersensitivity/excipient contraindication, EU/FDA pregnancy & lactation warnings (`PMID 34391325`), and confirmation of no mandatory routine lab monitoring.
2. Populate `pk_liver_fr/en` with maximal-use PK parameters, CYP3A4 metabolism, lack of impairment/DDI trials, and severe hepatic impairment caution (no `"memory, not verified"` text).
3. Clarify `PMID 25228137` as investigator-blinded and optionally add `PMID 25607706` for 52-week safety.
4. Keep `tier: 4`, `rx: true`, and strict physician-discussion framing unchanged.