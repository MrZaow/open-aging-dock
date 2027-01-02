<!-- task_key=evidence_refresh:otc:perilla_frutescens_leaf_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed surveillance (2024–2026, queried 2027-01-02) alongside pre-fetched records confirms that **Tier 3** remains appropriate for oral *Perilla frutescens* leaf extract. No new standalone human RCT of leaf extract, no meta-analysis upgrading its rank, and no FDA/EFSA blanket recall or human liver-injury/anaphylaxis case-report alert emerged beyond the anchors already in `current_pmids`.

### 1. Re-check of Existing Anchors & Pre-fetched Records
- **PMID 43027484** (*Foods*, 2026 Oct 28 — pre-fetched, already in `current_pmids`): GLP/OECD toxicology of *P. frutescens* var. *frutescens* leaf extract (PFE) reported acute oral LD50 > 2000 mg/kg, 28- and 90-day repeated-dose oral NOAEL = 5000 mg/kg/day (minor shifts at 5000 mg/kg/day lacked histopathological correlates and were largely reversible), and negative Ames, in vitro chromosomal aberration, and in vivo bone marrow micronucleus assays. Supports a broad nonclinical oral safety margin for standardized whole leaf extract.
- **PMID 41901135** (*Nutrients*, 2026 Mar 18 — already in `current_pmids`): 12-week double-blind placebo-controlled RCT (n = 100, 500 mg/day standardized purple perilla leaf ethanol extract) showing significant between-group improvements on K-MMSE-2 and ADAS-Cog without significant plasma Aβ or BDNF differences and no clinically significant safety changes. Single un-replicated trial; insufficient alone to exceed Tier 3.
- **PMID 43114303** (*BMC Complement Med Ther*, 2026 Sep 10 — already in `current_pmids`): Network meta-analysis of 27 allergic rhinitis (AR) RCTs (n = 1,681, through March 2025) across 24 plant actives; *P. frutescens* extract did not rank among the six highlighted top interventions (tomato extract, *Glycyrrhiza glabra*, spirulina, fermented red ginseng, *Flos Magnoliae* volatile oil, phlai).
- **Pre-fetched records excluded as tangential**: **PMID 40843925** (*J Cosmet Dermatol*, 2025 Aug) reviews topical axillary hyperpigmentation (10 studies; *P. frutescens* leaf extract mentioned among topical agents, non-oral). **PMID 40878883** (*ACS Appl Bio Mater*, 2025 Sep 15) is a green-synthesis materials study of chitosan-stabilized gold nanoparticles using leaf extract (in vitro cancer/antibacterial assays), irrelevant to oral supplementation.

### 2. Newly Verified Watch Evidence (4 added to `new_pmids`)
- **PMID 43258617** (*Toxicol Appl Pharmacol*, 2026 Dec 30): Isolated perilla ketone (0, 2, 4, 8 mg/L, 6–96 hpf) produced dose-dependent reduced survival, morphological abnormalities, neurobehavioral deficits, oxidative stress (elevated ROS/MDA; lower SOD/CAT/GPX), and NF-κB/TNF-related inflammatory activation in zebrafish embryos. Authors note no adult-vs-embryo comparison was run and frame it as a potential developmental hazard signal—relevant for pregnancy caution alongside chemotype variation and existing EFSA perillaldehyde opinion (**32626109**), though not a human or mammalian toxicity event requiring tier downgrade.
- **PMID 42202393** (*Int Immunopharmacol*, 2026 Sep 1; NCT07308288): INAPRA multicenter double-blind pilot RCT (n = 40 children aged 5–12 y, 6 months) testing a multicomponent supplement containing *P. frutescens* extract plus sodium butyrate, heat-inactivated *L. rhamnosus* GG, FOS, vitamin D3, DHA, and quercetin. Improved c-ACT (+4.625, 95% CI 3.705–5.545), TNSS (−3.960, −4.890 to −3.030), and CARATkids (−7.019, −8.143 to −5.895; all p < 0.001) with zero adverse events. Confounded by co-ingredients.
- **PMID 40094983** (*J Clin Med*, 2025 Feb 24): Randomized parallel-group study (n = 100 children, 3 months) comparing Quertal® (*P. frutescens*, quercetin, vitamin D3) plus antihistamines vs antihistamines alone in grass-pollen AR; lower nFeNO, eFeNO, and nasal eosinophils (p < 0.001). Confounded by quercetin and vitamin D3.
- **PMID 39771560** (*Pharmaceutics*, 2024 Dec 11): In vitro human liver microsome and hepatic organoid study showing perillyl alcohol (volatile-oil monoterpene) inhibited CYP2A6 (Ki 6.35 μM) and CYP2B6 (Ki 3.78 μM) and activated CYP3A4 midazolam 1'-hydroxylation (Vmax/Km 2.7-fold at 100 μM). Mechanistic PK/DDI watch item for essential-oil-rich preparations.

### 3. Additional Context Screened (not added)
- **PMID 41918962** (*Front Allergy*, 2026; NCT06751810): 6-month pilot RCT (n = 30) of a multicomponent supplement containing *P. frutescens* in pediatric cow's milk allergy (zero AEs, heavily confounded).
- **PMID 39440465** (*Food Funct*, 2025 Mar 3): 8-week crossover RCT using supercritical CO2 seed-oil complex (*Portulaca oleracea* + *P. frutescens* seed oil, not leaf extract).
- **PMID 41080072** (*Drug Des Devel Ther*, 2025): Retraction notice for DOI 10.2147/DDDT.S336826 (preclinical essential oil/perillaldehyde angiogenesis study).

### Recommendation
Keep **Tier 3**. Track replication of cognitive trial **41901135** and mammalian developmental/reproductive toxicology for perilla ketone-containing chemotypes (**43258617**).

```json
{
  "new_pmids": [
    "43258617",
    "42202393",
    "40094983",
    "39771560"
  ]
}
```