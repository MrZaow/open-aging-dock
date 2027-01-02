<!-- task_key=evidence_refresh:otc:oroxylum_indicum_extract_sabroxy:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict Rationale: CONFIRMED (Tier 3)
A live PubMed (2024–2027), Europe PMC, and ClinicalTrials.gov audit found **no newly published human RCT, no human efficacy meta-analysis upgrading *Oroxylum indicum* extract (Sabroxy®), and no human safety or DILI alert** that warrants revising Tier 3. The pre-fetched 2025 toxicology paper (PMID 40394874, *Toxicol Mech Methods*, Oct 2025; rodent NOAEL 400 mg/kg bw, negative Ames/micronucleus genotoxicity) is already tracked in `current_pmids`.

### Existing Human Evidence Base (Unchanged)
- **Sabroxy® cognitive RCT (PMID 34531736, 2021, *Front Aging Neurosci*):** 12-week double-blind placebo-controlled trial (n=82; 500 mg twice daily). Benefits were confined to episodic memory, immediate word recall, numeric working memory, and location learning rate; **no significant between-group differences** occurred on MoCA total score, self-report questionnaires, or serum BDNF (rose in both groups). Mild GI complaints and headaches trended higher.
- **Oroxylin A Phase I PK/safety (PMID 40903694, 2026 Mar, *Clin Transl Oncol*, ChiCTR2100051434):** Healthy Chinese volunteers (SAD 400–2400 mg, 10-day MD 1600/2400 mg QD, food effect 1600 mg). No DLT/SAE/death; GI AEs rose with multiple dosing; moderate accumulation (1.51–1.73×); high-fat meal increased Cmax 1.6-fold. Note this evaluates isolated oroxylin A pharmaceutical tablets rather than commercial Sabroxy®.
- **Systematic review (PMID 41154001, 2025 Oct, *Foods*):** PRISMA synthesis of 185 studies (2010–2025) confirming predominantly preclinical data and highlighting gaps in long-term human safety and clinical trials.

### Newly Added PMIDs (4 Verified, Not in Current List)
- **PMID 40653321 (2025 Jul, *Chin J Nat Med*, Review):** Summarizes clinical development of first-in-class oroxylin A tablets (Phase Ib/IIa in HCC), phase II metabolism, enterohepatic recycling, poor bioavailability, and gut-liver axis mechanisms; contextualizes PMID 40903694.
- **PMID 39881662 (2025 Sep, *Drug Chem Toxicol*):** OECD 420/424 acute oral toxicity (2000 mg/kg) and 28-day subacute neurotoxicity evaluation of a flavonoid-enriched *O. indicum* leaf fraction in Sprague Dawley rats; no mortality, hematological/biochemical/histopathological lesions, or neurological deficits.
- **PMID 42160938 (2026 Jul, *Redox Biol*, PMC13213695):** *In vitro* 424-compound screen in rat PCCL3 thyroid follicular cells. Explicitly notes Sabroxy®/oroxylin A altered pNIS-Luc (4.0×), NIS mRNA (0.5×), NIS protein (1.4×), and iodide uptake (1.6×), while chrysin increased iodide uptake (3.4×); authors conclude oroxylin A remains understudied regarding thyroidal effects (mechanistic watch flag only, not clinical toxicity).
- **PMID 41330961 (2025 Dec, *Sci Rep*):** D-galactose aging memory model in 60 male Sprague Dawley rats (*O. indicum* fruit extract, 125/250 mg/kg p.o. × 8 weeks); attenuated memory deficits and hippocampal neurogenesis loss without liver/kidney blood marker changes (minor correction notice PMID 41559373, Jan 2026).

### Pending ClinicalTrials.gov Watch & Integrity Notes
- **NCT07220694 (High-priority watch):** Randomized, quadruple-blind, placebo-controlled 8-week trial (SF Research Institute; Sabinsa-supplied Sabroxy® 250 mg + BioPerine® 5 mg; minor registry discrepancy between "two capsules" in arm text vs "once daily" in intervention description). Actual enrollment **n=140** adults (MCI + insulin resistance); primary outcome HOMA-IR, secondary cognitive endpoints (Immediate Word Recall, Numeric Working Memory, CFQ, MoCA). **Completed 2026-07-28**, last updated 2026-12-17, **no results posted** and no PubMed report yet.
- **NCT07189754:** Older completed MCI study record (n=70, completed 2021-02-08) without posted results.
- **Other checks:** PubMed safety/DILI queries yielded no human liver injury case reports (rodent study PMID 40991455, May 2026, showed protection against acetaminophen/cisplatin toxicity). Two oncology retractions (PMID 39863838, Jan 2025; PMID 40345935, Jun 2025) and an authorship erratum for SH-SY5Y BDNF data (PMID 38931243 / 42075124) do not alter cognitive Tier 3 status. A 2025 MCI network meta-analysis (PMID 41333026, 19 RCTs, n=4,956) matched "Sabroxy" in Europe PMC full text, but PMC XML timed out so Sabroxy's inclusion status/rank could not be verified from the abstract alone. General web search returned HTTP 429 quota error, so checks relied on PubMed, Europe PMC, and ClinicalTrials.gov.

### Next Trigger for Re-Evaluation
Re-review immediately when NCT07220694 publishes peer-reviewed results or posts findings on ClinicalTrials.gov, or if human thyroid/DILI safety data emerge.

```json
{
  "new_pmids": [
    "40653321",
    "39881662",
    "42160938",
    "41330961"
  ]
}
```