<!-- task_key=evidence_refresh:otc:porcine_placenta_peptides_placenderm:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict Rationale — Tier 3 Confirmed

Live verification across **NCBI PubMed** (`esearch`/`esummary`/`efetch`, overcoming the pre-fetch HTTP 429), **Europe PMC**, **Crossref**, **ClinicalTrials.gov v2**, and **OpenFDA** confirms that **Tier 3** remains appropriate for **Porcine Placenta Peptides (Placenderm®)**. No new safety alerts, product recalls, or independent multicenter aging/longevity RCTs were found.

### Baseline Evidence Verified (Current PMIDs)
- **PMID 41138781** (*Complement Ther Med*, Dec 2025): 12-week double-blind RCT of oral Placenderm® twice daily vs placebo (n = 90, ages 35–60, dry skin/periorbital wrinkles); improved wrinkle depth, melanin/erythema index, TEWL, hydration, elasticity, and gloss with no reported adverse events. Two co-authors disclose employment at Daehan Chemtech Co., Ltd.
- **PMID 40771219** (*Front Nutr*, 2025; UMIN000053020): 12-week RCT of porcine vs equine placenta extract in Japanese adults (ages 20–65, POMS-2 TMD 40–75); improved TMD and select mood subscales for porcine extract, with null secondary endpoints (fatigue, QoL, sleep, autonomic function, stress hormones). Two authors disclose employment at Japan Bio Products.
- **PMID 33050586** (*Nutrients*, Oct 2020): 8-week RCT (n = 84) of fermented porcine placental extract (320 mg/day) vs placebo; improved fatigue severity scale and IL-1β mRNA expression.
- **PMID 32512710** (*Nutrients*, Jun 2020): 4-week RCT (n = 20 women) of 200 mg/day porcine placenta extract; improved 3 skin-quality parameters.
- **PMID 41470802** (*Nutrients*, Dec 2025): Systematic review of 11 RCTs (porcine or human dried purified placental extract) for menopausal symptoms; symptom score improvements and no significant side effects or lab abnormalities reported (no COI declared).
- **PMID 41211546** (*Food Sci Biotechnol*, Dec 2025): Preclinical hDPC and C57BL/6 mouse hair-regrowth study on Placenderm® (Daehan Chemtech COI).

### Notable New 2026 Human RCT (Not Yet PubMed-Indexed)
- **Gwon et al., 2026** — *Improvements in Scalp Elasticity and Hair Properties Following Supplementation with Low-Molecular-Weight Porcine Placental Peptides (Placenderm®): A Randomized, Double-Blind, Placebo-Controlled Clinical Trial.* Published online **2026-04-21** in *International Journal of Peptide Research and Therapeutics* 32(3), DOI `10.1007/s10989-026-10823-5` (verified via Crossref; Research Square preprint `10.21203/rs.3.rs-8923782/v1` verified via Europe PMC `PPR1159327`, 2026-02-26). Not currently indexed in PubMed/MEDLINE.
- **Design & findings (preprint abstract):** 24-week, parallel-group double-blind RCT (n = 100 adults, 500 mg/day oral Placenderm® vs placebo). Reported significant improvements in scalp elasticity (ballistometry), hair diameter, tensile strength, surface roughness (Ra, SEM/ImageJ), hair luster (SAMBA/visual), and subjective satisfaction, with no serious adverse events.
- **Why Tier 3 does not change:** Endpoints are strictly cosmetic/biophysical (scalp/hair) rather than systemic aging or healthspan outcomes, and the author group overlaps with Daehan Chemtech's prior Placenderm® studies (PMID 41138781 / 41211546), so independent replication is still lacking.

### New Preclinical PubMed PMIDs Added (`new_pmids`)
- **41296445** (*Curr Issues Mol Biol*, Nov 2025): Fermented porcine placenta and dipeptides (LG, PH) attenuated cellular senescence markers (SA-β-gal, p16) and modulated ATP, SIRT1/PGC-1α, NAD+/NADH, NQO1, and SIRT3 in human epidermal keratinocytes.
- **43035137** (*Chem Phys Lipids*, Nov 2026): Topical transethosome formulation of porcine placenta extract improved in vitro skin permeation and suppressed melanogenesis in B16F10 cells.
- **40290014** (*Nutrients*, Mar 2025): Two-week IP porcine placental extract lowered body weight, total cholesterol, and triglycerides in OVX rats without uterine or mammary histological changes.
- **39452604** (*J Funct Biomater*, Oct 2024): Porcine placental extract reduced ROS and improved stress resistance (UV, glycation, H2O2) in human dermal fibroblasts.

*(Also noted but excluded from `new_pmids` as non-oral/non-human or distinct matrix: Medicare porcine placental ECM wound-care studies, veterinary Beagle/canine papers, and rat alcohol-hepatotoxicity data.)*

### Safety, Trials Registry & Limitations
- **Safety / recalls:** No new human adverse-event reports or hepatotoxicity signals appeared in PubMed (2024–2026). OpenFDA food enforcement returned only a 2016 terminated recall of an unrelated herbal product.
- **ClinicalTrials.gov:** 7 matching studies, all surgical/wound-healing porcine placental extracellular matrix grafts (e.g., DFU/VLU) rather than oral Placenderm® aging trials.
- **Method limitation:** Web search (`search_web`) returned HTTP 429 during this run, so non-API EFSA/MFDS/press notices could not be checked independently. Follow up on PubMed indexing and independent replication of the 2026 hair/scalp RCT at the next 90-day refresh.

```json
{
  "new_pmids": [
    "41296445",
    "43035137",
    "40290014",
    "39452604"
  ]
}
```