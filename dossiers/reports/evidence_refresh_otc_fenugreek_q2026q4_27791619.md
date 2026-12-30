<!-- task_key=evidence_refresh:otc:fenugreek:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Verdict & Scope
**CONFIRMED — Tier 2** for *Fenugreek (Trigonella foenum-graecum)* (`fenugreek`, OTC). The 90-day PubMed watch and a targeted live NCBI PubMed search (2025–2026) plus regulatory safety check identified no class-wide safety alerts and no practice-changing clinical trials warranting a tier change. Four newly verified 2026 reviews are added to `new_pmids` to keep the record current on testosterone certainty, liver-enzyme safety, comparative glycemic evidence, and adverse effects.

## Triage of Pre-Fetched Watch Records
Of the eight pre-fetched entries, five are non-clinical or unrelated to oral human supplementation: agricultural wastewater toxicology (`43241016`), chromium-stress microbiology (`43117697`), *Aporosa* cobalt nanoparticles (`43036228`), and *in silico* docking/peptide modeling (`43203356`, `43103224`). The remaining three are background/narrative sources: the LactMed monograph record (`30000838`, noting mixed galactagogue evidence), a network-pharmacology antidiabetic review (`43122756`), and a narrative review of perimenopausal emotional health (`42973544`). None alters Tier 2 status.

## Newly Verified PubMed Evidence (2025–2026)
- **Testosterone outcomes — `42688439` (*Front Nutr*, 2026; PROSPERO CRD420261364708):** Systematic review and meta-analysis of 13 randomized placebo-controlled trials in adult men (searched through May 11, 2026; 8 with primary testosterone-axis data). Total testosterone (6 RCTs) showed a small association (SMD 0.25, 95% CI 0.02–0.48, p = 0.037, I² = 0%), while free testosterone (5 RCTs) was null and heterogeneous (SMD 0.08, 95% CI -0.48 to 0.63, p = 0.725, I² = 66.7%). Eleven studies had RoB 2 "some concerns" and two "high risk" (none low risk), yielding **very low GRADE certainty** for both outcomes. Authors conclude current evidence does not support clinical or commercial testosterone-boosting claims—reinforcing our existing Tier 2 caution alongside `37253363` and `39288153`.
- **Liver function enzymes — `42558777` (*Health Sci Rep*, 2026 Aug):** Meta-analysis of 16 controlled clinical trials (n = 1,171; searched to April 2025). Fenugreek had no significant pooled effect on ALP (SMD -0.21, 95% CI -0.44 to 0.03), AST (WMD 0.03 IU/L, 95% CI -0.12 to 0.18), or ALT (WMD -1.41 IU/L, 95% CI -3.07 to 0.26), with a subgroup reduction in ALP above 1 g/day. No systemic hepatotoxicity signal emerged.
- **Comparative glycemic evidence — `42514462` (*Nutrients*, 2026 Jul 22; PROSPERO CRD420261368159):** Systematic review of 50 RCTs across galactomannan sources (20 fenugreek: 12 seed powder, 7 seed extract, 1 leaf extract). Despite substantial heterogeneity in dose and duration, fenugreek consistently improved glycemic outcomes, whereas guar gum appeared more consistent for lipids and weight/BMI effects were inconsistent. This aligns with existing T2DM meta-analyses (`41509111`, `39286181`, `37762302`).
- **Human adverse effects — `41625343` (*Iran J Med Sci*, 2026 Jan):** Scoping review of 60 publications (14 RCTs reporting AEs, 23 reporting none, 13 omitting AE data; 10 allergy/hypersensitivity case reports/series). Most events were mild, self-limiting GI discomfort; other reported issues included hypoglycemia, potential hypokalemia, allergic reactions, maple-syrup odor, and drug interactions, with no attributed fatalities.

**Secondary 2025–2026 trials (context only):** Small or combination RCTs do not shift core claims—fenugreek + shatavari (`Fenavari`) improved menopausal symptoms in a 150-woman 84-day trial (`42539366`, multi-ingredient); sprouted fenugreek chapatti (`42738984`, n = 18) and Fenuflakes (`41038677`, n = 15 completers) lowered postprandial/24-h glucose variability; postpartum sleep trial (`42547874`, n = 60, baseline imbalance adjusted); preterm lactation RCT (`41239794`, n = 68, milk volume higher at day 7 but NS at day 15; prolactin NS); hydrolyzed protein lipid trial (`39935620`, n = 60, wide CIs); and rat OECD 423/408 toxicity testing on FenuMat (`42948346`, NOAEL 1,000 mg/kg/day, Ames negative).

## Safety, Interactions & Regulatory Check
One isolated oncology case report (`40388649`, *J Oncol Pharm Pract*, 2025 Sep) describes grade III ribociclib-induced hepatotoxicity potentially exacerbated by concurrent fenugreek via CYP3A4 modulation (DIPS 5, probable herb–drug interaction; revised RUCAM 4), underscoring caution with narrow-therapeutic-index drugs. No broad FDA, EFSA, ANSES, or TGA hepatotoxicity alerts or bans targeting pure fenugreek were identified through 2026 (regulatory actions remain focused on food-borne contamination such as *Salmonella* recalls rather than inherent liver toxicity).

## Rationale for Tier 2
Glycemic benefit remains reproducible across meta-analyses yet limited by high heterogeneity and variable trial quality, while testosterone-axis claims carry very low GRADE certainty and free testosterone remains null. Safety is favorable at standard doses with mild GI/hypoglycemia/allergy/CYP-interaction caveats. Neither an upgrade to Tier 1 nor a downgrade to Tier 3 is justified.

```json
{
  "new_pmids": [
    "42688439",
    "42558777",
    "42514462",
    "41625343"
  ]
}
```