<!-- task_key=evidence_refresh:otc:purple_perilla_leaf_extract_perilla_frutescens_v:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed (`esearch`/`esummary`/`efetch`) and ClinicalTrials.gov API v2 checks confirm that **Tier 3** remains appropriate for **Purple Perilla Leaf Extract (standardized)** (OTC). No new independent human RCT on standardized leaf-extract monotherapy or human regulatory withdrawal has emerged since the already-indexed 2026 studies. *(Note: general web search was rate-limited, so regulatory status relied on PubMed-indexed EFSA records and ClinicalTrials.gov.)*

#### 1. Baseline Evidence Already Indexed (`current_pmids`)
- **Cognition (PMID 41901135, *Nutrients*, 2026 Mar 18):** 12-week double-blind placebo-controlled RCT (n = 100; 500 mg/day standardized ethanol extract of *Perilla frutescens* Britton var. *acuta* Kudo leaves vs placebo) in adults with cognitive impairment. Significant between-group gains in K-MMSE-2 total (attention/calculation, language) and ADAS-Cog total/subscales; no significant between-group differences in plasma Aβ or BDNF; no clinically significant safety changes. Single-center result awaiting independent replication.
- **Toxicology (PMID 43027484, *Foods*, 2026 Oct 28):** GLP/OECD acute oral (LD50 > 2,000 mg/kg), 28- and 90-day repeated-dose oral studies (NOAEL 5,000 mg/kg/day), and negative genotoxicity battery (Ames, chromosomal aberration, in vivo micronucleus) for *P. frutescens* var. *frutescens* leaf extract.
- **Earlier leaf-extract RCTs & PK:** Seasonal allergic rhinoconjunctivitis (PMID 14988517, 2004), GI discomfort pilot (PMID 24885816, 2014; NCT01931930), mild knee joint pain (PMID 36998613, 2023), human rosmarinic acid PK (PMID 15309457, 2005), CYP/UGT interactions of rosmarinic acid (PMID 30466000, 2019), and EFSA FGE.208Rev3 (PMID 32626109, 2019) recording the earlier in vivo genotoxicity finding and EU Union List removal of *p*-mentha-1,8-dien-7-al (perillaldehyde, FL-no: 05.117).

#### 2. Newly Verified PMIDs Added (`new_pmids`)
- **PMID 43258617 (*Toxicol Appl Pharmacol*, 2026 Dec 30):** Zebrafish embryos exposed to perilla ketone (0–8 mg/L, 6–96 hpf) showed dose-dependent reduced survival, morphological abnormalities, and neurobehavioral deficits linked to ROS accumulation and NF-κB/TNF-related inflammation. Authors caution this is a developmental hazard signal in zebrafish rather than proof of an adult/embryonic dichotomy, reinforcing avoidance of unstandardized perilla-ketone-containing extracts in pregnancy rather than downgrading adult Tier 3 evidence.
- **PMID 43114303 (*BMC Complement Med Ther*, 2026 Sep 10):** Systematic review and network meta-analysis (PROSPERO CRD420251052539; 27 RCTs, n = 1,681, through March 2025) comparing 24 plant-derived agents for allergic rhinitis, including *P. frutescens* extract. Top-ranked agents were Tomato Extract, *Glycyrrhiza glabra*, Spirulina, Fermented Red Ginseng, Flos Magnoliae volatile oil, and Phlai; *P. frutescens* was not among top-ranked interventions, supporting Tier 3 restraint.
- **PMID 39771560 (*Pharmaceutics*, 2024 Dec 11):** In vitro human liver microsomes, rCYP3A4 (+cytochrome b5), and hPSC-derived hepatic organoids showed perillyl alcohol (a perilla essential-oil monoterpene) inhibited CYP2A6 (Ki 6.35 μM) and CYP2B6 (Ki 3.78 μM) and heterotropically activated CYP3A4 metabolism of midazolam (2.7-fold Vmax/Km at 100 μM) and fimasartan, not atorvastatin/buspirone/donepezil/nifedipine/tadalafil. Complements PMID 30466000 for volatile-fraction DDI awareness.
- **PMID 32365849 (*Molecules*, 2020 Apr 30):** 6-month RCT (n = 60 healthy Japanese adults) of whole ALA-rich *P. frutescens* leaf powder vs pectin fiber placebo lowered plasma Ox-LDL, raised erythrocyte ALA and antioxidant potential, and reduced morning/nocturnal SBP in the prehypertensive subgroup (SBP ≥ 120 mmHg). Supportive context, though distinct from standardized ethanol extract.

#### 3. Screened & Excluded Recent Records
Excluded from `new_pmids` due to wrong plant part, multicomponent confounding, non-RCT design, or animal-only scope: perilla *seed oil* RCTs (PMIDs 42132779, 39440465), pediatric multicomponent blends (PMIDs 42202393, 41918962), topical *seed-extract* ophthalmic spray (PMID 43091044), retrospective perilla+ginger dyspepsia study (PMID 32283883), and rat IgA nephropathy meta-analysis (PMID 37513901). ClinicalTrials.gov returned only NCT01931930 (completed, 2013).

```json
{
  "new_pmids": [
    "43258617",
    "43114303",
    "39771560",
    "32365849"
  ]
}
```