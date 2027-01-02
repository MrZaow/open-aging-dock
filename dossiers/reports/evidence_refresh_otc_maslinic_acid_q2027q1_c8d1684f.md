<!-- task_key=evidence_refresh:otc:maslinic_acid:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Verdict & Tier Assessment

**Verdict:** `CONFIRMED` — **Tier 3** remains accurate for **Maslinic Acid** (OTC).

A targeted 90-day / 2024–2026 PubMed watch (plus a ClinicalTrials.gov v2 check) found **no newly published human randomized controlled trials (RCTs), no quantitative meta-analyses, and no clinical safety alerts or hepatotoxicity case reports** beyond the evidence already indexed in `current_pmids`.

## Existing Baseline (Already Indexed in `current_pmids`)

- **PMID 43030326** (*Nutrients*, Nov 7, 2026, Systematic Review): Searched major registries through September 30, 2026 (11 reports, 10 independent human RCTs across olive-derived interventions; RoB 2: 2 low risk, 8 some concerns). No meta-analysis was performed due to substantial heterogeneity. For maslinic acid, perceived muscle soreness/fatigue was lower in specific settings and selected muscle-related outcomes differed in older adults, without consistent improvements in objective exercise performance. Authors concluded that independent confirmation is required before practical recommendations can be made.
- **PMID 41183972** (*J Nutr Sci Vitaminol (Tokyo)*, 2025, RCT): Full marathon double-blind, placebo-controlled trial (27 amateur runners allocated; 22–26 analyzed depending on endpoint). No between-group differences were observed in blood damage markers or immediate post-race ratings, though subjective Day-1 soreness and systemic fatigue were lower with maslinic acid (`p < 0.017`).
- Earlier indexed baseline studies cover water polo crossover RCT (37498159), PK/exercise grip & trunk muscle mass (37251961), elderly resistance training (31138956), knee osteoarthritis with whole-body vibration (29558490), rat population PK (25045029), and foundational safety assessment (23175023).

## Newly Verified 2024–2026 Literature

Added to `new_pmids` (all verified via NCBI PubMed `esummary`/`efetch`, none previously indexed):

- **PMID 43176868** (*Molecules*, Dec 3, 2026, Review): Places olive minor lipophilic constituents in dietary context, noting that maslinic acid supplement trials offer signals for metabolic/functional outcomes distinct from regular olive oil intake, and reiterates the need for compound-resolved trials and human pharmacokinetics.
- **PMID 42407129** (*Food Chem*, Sep 30, 2026): Preclinical interfacial engineering study using W/O Pickering emulsions to improve the limited oral bioaccessibility of pentacyclic triterpenes including maslinic acid.
- **PMID 41722247** (*Biochem Biophys Res Commun*, Apr 16, 2026): Preclinical study reporting protection against cisplatin-induced ototoxicity via ferroptosis rescue (SLC7A11–GSH–GPX4 pathway).
- **PMID 40789238** (*Phytomedicine*, Oct 2025): Murine DSS-induced ulcerative colitis model showing reduced colitis severity, *Clostridium perfringens* inhibition, and gut microbiota modulation.

Additional non-clinical items screened (not promoted to `new_pmids`): antibacterial/antibiofilm activity against VRE with mammalian cell cytotoxicity/hemolysis checks (41666236, *PLoS One*, 2026), murine alcoholic liver injury/gut–liver axis study (38837352, *J Sci Food Agric*, Oct 2024), human gastric smooth muscle cell study (39881825, *Open Life Sci*, 2025), and computational antileukemic modeling (41282965, *In Silico Pharmacol*, 2025).

## Safety, Retractions & Trial Watch

- **No human safety signal found:** No 2024–2026 PubMed case reports of hepatotoxicity, serious adverse events, or regulatory safety alerts surfaced.
- **Literature hygiene:** Retraction notice **PMID 42640520** (*AMB Express*, Aug 25, 2026) retracted a prior *in vitro* human neuroblastoma study; this does not affect the clinical supplement evidence base or safety profile.
- **Active trial watch:** ClinicalTrials.gov lists `NCT06484543` (*BRACE*, pentacyclic triterpenes and brown fat/metabolic disease) as `ACTIVE_NOT_RECRUITING` (last update submitted April 5, 2026).

## Conclusion

The current evidence base remains preliminary and focused on small exercise/recovery and older-adult functional trials lacking independent large-scale replication or definitive human PK-dose standards. Tier 3 is confirmed without changes to the atlas entry.

```json
{
  "new_pmids": [
    "43176868",
    "42407129",
    "41722247",
    "40789238"
  ]
}
```