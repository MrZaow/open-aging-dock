<!-- task_key=evidence_refresh:otc:herring_roe_phospholipid_oil:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Scope & Verdict
**Status: CONFIRMED (Tier 3 retained)** for `herring_roe_phospholipid_oil` (OTC), covering NCBI PubMed publications through January 2027 (resolving the HTTP 429 gap in pre-fetched 2024–2026 data) plus regulatory safety surveillance. No new peer-reviewed human RCT established definitive efficacy gains over standard omega-3 formulations or met a large Phase IIb/III primary endpoint, and no FDA or EFSA safety alerts were identified.

### Already-Tracked Key Evidence (Re-verified via NCBI PubMed)
- **PMID 32378724** (2020, *Acta Derm Venereol*, Tveit KS): Randomized, double-blind, placebo-controlled trial (`NCT03359577`, N=64 plaque psoriasis); statistically significant improvement in mean PASI vs placebo at week 26 (strongest in baseline PASI 5.5–9.9).
- **PMID 42614141** (2026, *Front Med (Lausanne)*, Ringheim-Bakka TA): Exploratory post hoc analysis of `NCT03359577` (n=60 with baseline CBCs). Herring roe oil significantly lowered SII, SIRI, and PLR at week 26 vs placebo, with higher PASI50 response among patients with lower baseline SII.
- **PMID 41514392** (2026, *BMC Complement Med Ther*, Urina-Triana M): Pilot double-blind RCT (47 randomized, 44 completed, 12 weeks) comparing phospholipid-bound omega-3 (825 mg/day EPA+DHA) vs standard omega-3 (903 mg/day EPA+DHA) in mild-to-moderate hypertriglyceridemia (150–499 mg/dL). Primary endpoints did not differ significantly between groups (TG −9.1 vs +15.2 mg/dL, p=0.416; O3I +1.78% vs +1.50%, p=0.446), though more PL recipients reached TG ≤150 mg/dL (36.4% vs 13.6%, p=0.041); no serious adverse events occurred.
- **PMID 27151222** (2016, *Prostaglandins Leukot Essent Fatty Acids*, Cook CM): Crossover trial (n=32) showing higher acute 0–12 h plasma PC EPA/DHA iAUC vs TAG fish oil (p<0.01), but comparable 2-week fasting plasma PC EPA+DHA elevation (~2.8–3.0-fold; p=0.422).
- **Other tracked records verified:** PMID 24886291 (2014 clinical trial), PMID 27419088 (2016 lyophilized powder), PMID 37744329 (2023 cytokine profiling), and PMID 43041723 (2026 *Front Nutr* review).

### Newly Identified PubMed Records (Not in `current_pmids`)
- **PMID 42707987** (2026, *Front Med (Lausanne)*, Mildenberger J) — *Mechanistic / Preclinical*: In human primary macrophage, T-cell, keratinocyte, and fibroblast models, herring roe oil reduced IL-23 and IL-17 secretion, blunted IL-17-induced S100A7 expression, and limited keratinocyte proliferation in fibroblast coculture.
- **PMID 41812728** (2026, *J Lipid Res*, Ringheim-Bakka TA) — *Mechanistic / Preclinical*: In stimulated macrophages and an IL-17A-stimulated keratinocyte/fibroblast coculture, herring roe phospholipids promoted specialized pro-resolving mediator (SPM) biosynthesis, dominantly resolvin E2 and E3, alongside resolvin D2, protectin DX, and PCTR2 in macrophages.
- **PMID 40690043** (2025, *Int Ophthalmol*, Luo J) — *Observational Pilot*: Three-month single-center observational study in 50 eyes with IOP-controlled primary open-angle glaucoma (n=19 herring caviar oil 1 capsule/day vs n=31 control). Visual field median deviation improved (p=0.01); PSD (p=0.08) and IOP (p=0.07) showed borderline trends with no adverse events. Authors explicitly state RCT confirmation is required.
- **PMID 41802993** (2026, *J Agric Food Chem*, Bastardo-Fernández I) — *Quality / Safety*: Trace-element analysis of Norwegian herring (*Clupea harengus* L.) side-streams and oil. In the oil fraction, potentially toxic trace elements (including Pb, Hg, Cd) were below detection limits except arsenic, with inorganic arsenic <0.1% (whereas Cd exceeded EU muscle limits in most non-skin solid side-streams).

### Non-PubMed Trial Context & Regulatory Safety Check
- **HeROPA Phase IIb (`NCT06125808`, HRO350, N=521):** No primary peer-reviewed publication was indexed on PubMed as of January 2027. Sponsor releases and congress communications (EADV Symposium 2026) indicate the 26-week PASI50 primary endpoint was missed amid a high placebo response, with favorable 52-week tolerability and exploratory subgroup signals in patients with lower baseline SII.
- **Regulatory Alerts:** No FDA or EFSA safety alerts, bans, or recalls specific to herring roe oil were found for 2024–2026; standard marine omega-3 precautions (anticoagulant/bleeding caution) continue to apply.

### Rationale for Keeping Tier 3
The four newly indexed PubMed papers expand mechanistic plausibility (IL-17/IL-23 and SPM pathways), add one small observational ophthalmic pilot, and reinforce raw-oil contaminant safety, but provide no new definitive positive RCT evidence. Unpeer-reviewed Phase IIb top-line data missing the primary endpoint further argue against upgrading. Re-evaluate once the full peer-reviewed `NCT06125808` report is published on PubMed.

```json
{
  "new_pmids": [
    "42707987",
    "41812728",
    "40690043",
    "41802993"
  ]
}
```