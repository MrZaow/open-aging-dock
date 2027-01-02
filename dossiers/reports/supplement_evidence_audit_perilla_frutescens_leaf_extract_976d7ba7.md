<!-- task_key=supplement_evidence_audit:perilla_frutescens_leaf_extract | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: *Perilla frutescens* Leaf Extract (TIER_3)

## Verdict Rationale
*Perilla frutescens* leaf extract receives **TIER_3** (preliminary, heterogeneous evidence). Four double-blind, placebo-controlled human RCTs report symptomatic improvements across distinct indications, backed by GLP/OECD repeated-dose toxicology. However, **no trial is independently replicated**, **no human longevity or aging-biomarker endpoints exist**, **secondary biomarkers were null** in the two largest extract trials, **intact rosmarinic acid (RA) bioavailability is low**, and **extract standardization is inconsistent**.

## Human Clinical Evidence
- **Cognitive Impairment (PMID 41901135, 2026, *Nutrients*)**: 12-week RCT (n=100; 50 vs 50) of standardized purple perilla (*var. acuta*) leaf ethanol extract **500 mg/day**. K-MMSE-2 total and ADAS-Cog total (plus multiple subdomains) improved significantly vs placebo, but **plasma Aβ and BDNF showed no between-group differences**. Population had baseline cognitive impairment, not healthy aging prevention.
- **Mild Knee Joint Pain (PMID 36998613, 2023, *Front Pharmacol*)**: 8-week RCT (n=80 enrolled, 75 completed) of *var. frutescens* extract **700 mg twice daily (1,400 mg/day)** vs placebo. VAS (-19.6 ± 10.9 vs -6.8 ± 10.5, p<0.001) and WOMAC (-20.5 ± 14.7 vs -9.3 ± 16.5, p<0.01) improved, yet **COMP, COX-2, NLR, hs-CRP, and ESR were unchanged**—no systemic anti-inflammatory signal confirmed.
- **Seasonal Allergic Rhinoconjunctivitis (PMID 14988517, 2004; PMID 43114303, 2026)**: 21-day RCT (n=29; 200 mg or 50 mg RA-enriched extract vs placebo) improved symptom responder rates (p<0.05) and reduced nasal neutrophils/eosinophils. However, a 2026 network meta-analysis of 24 botanicals (27 RCTs, n=1,681; PMID 43114303) did **not** rank perilla extract among top interventions across TNSS, SNOT-22, VAS/QoL, IgE, eosinophils, or IL-5.
- **GI Discomfort Pilot (PMID 24885816, 2014, NCT01931930)**: 4-week pilot RCT (n=50 healthy adults; dose omitted from abstract). All symptoms improved within-group on perilla, but **between-group significance vs placebo appeared only in a female subgroup subscore** (bloating + abdominal discomfort, 95% CI 0.003–0.77, p=0.048).
- **Whole Leaf Powder (PMID 32365849, 2020, *Molecules*)**: 6-month RCT (n=60) of ALA-rich dried leaf powder lowered Ox-LDL and prehypertensive SBP vs pectin; confounded by omega-3 ALA and distinct from polyphenol extracts.

## Bioavailability, First-Pass Metabolism & Interactions
In a human crossover PK trial (n=6 healthy men; single perilla extract containing **200 mg RA**, PMID 15309457), plasma Tmax was **0.5 h** (RA, ferulic acid) and **2 h** (methyl-RA). Most analytes circulated and excreted as **glucuronide/sulfate conjugates** after extensive intestinal/hepatic first-pass metabolism and methylation. Total 48 h urinary recovery (RA + methyl-RA, caffeic, ferulic, trace *m*-coumaric acid) was **6.3 ± 2.2%** (~75% within 6 h).

**Interaction potential (preclinical only)**: In human liver microsomes/recombinant enzymes (PMID 30466000), RA weakly inhibited CYP2C9 (IC50 39.6 μM) and CYP2E1 (61.0 μM) but **moderately inhibited UGT1A1 (9.24 μM), UGT1A6 (19.1 μM), and UGT2B7 (23.4 μM)**. In HEK293/rats (PMID 33435470), RA inhibited **OAT3 (IC50 1.52 μM)** and raised furosemide exposure. Human clinical DDI relevance remains untested.

## Safety, LiverTox & Regulatory Limits
- **Limits & LiverTox**: No EFSA or NIH Tolerable Upper Intake Level (UL) and no LiverTox monograph exist.
- **Human & GLP Tox**: Short-term RCTs (3–12 wk) reported no serious adverse events or lab abnormalities; human data >6 months are lacking. GLP/OECD studies on *var. frutescens* leaf extract (PMID 43027484, 2026) showed LD50 >2,000 mg/kg, **28- and 90-day NOAEL = 5,000 mg/kg/day** in rats, and negative Ames, chromosomal aberration, and micronucleus assays.
- **Perillaldehyde EU Caveat**: In **FGE.208Rev1** (recounted in FGE.208Rev3, PMID 32626109, 2019), EFSA deemed perillaldehyde (*p*-mentha-1,8-dien-7-al, FL-no 05.117 — abundant in essential oil) genotoxic in vivo and removed it from the EU Union List of flavourings. Later data were mixed to negative (PMID 27593899: TA98 −S9 positive, liver comet weakly positive only at hepatotoxic dose; PMID 34271990: negative Ames and MutaMouse up to 1,000 mg/kg/day). Hydro-ethanolic/aqueous leaf extracts should carry low volatile terpene specs.

## Excluded Pre-Fetched Records
Out-of-scope records excluded: `40843925` (topical hyperpigmentation), `40878883` (gold nanoparticles), `39666306` (hamster SARS-CoV-2), and `31289656` (surimi food tech). `43027484` was retained.

```json
{
  "id": "perilla_frutescens_leaf_extract",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Extrait de feuille de périlla (Perilla frutescens)",
  "name_en": "Perilla frutescens Leaf Extract",
  "subtitle_fr": "Polyphénols (acide rosmarinique, lutéoline) : signaux cliniques émergents mais hétérogènes, sans preuve de longévité.",
  "subtitle_en": "Polyphenol-rich botanical (rosmarinic acid, luteolin): emerging heterogeneous RCT signals, no longevity proof.",
  "verdict_fr": "Tier 3 — Preuve préliminaire et hétérogène. Quatre essais contrôlés randomisés (ECR) humains évaluent des extraits distincts de feuille de périlla sur des symptômes ciblés (cognition, gonalgie légère, rhinite allergique saisonnière, inconfort digestif), mais aucun n'est répliqué de façon indépendante ni ne porte sur des marqueurs de vieillissement biologique ou de longévité. Les biomarqueurs objectifs secondaires (Aβ, BDNF, hs-CRP, ESR, COX-2) restent non significatifs. La tolérance à court terme et la toxicologie BPL sont rassurantes, mais la biodisponibilité systémique de l'acide rosmarinique intact est faible.",
  "verdict_en": "Tier 3 — Preliminary and heterogeneous evidence. Four human randomized controlled trials (RCTs) test distinct perilla leaf extracts on targeted symptoms (cognition, mild knee pain, seasonal allergic rhinoconjunctivitis, GI discomfort), yet none are independently replicated or evaluate biological aging or longevity endpoints. Objective secondary biomarkers (Aβ, BDNF, hs-CRP, ESR, COX-2) remained null. Short-term clinical tolerability and GLP toxicology are reassuring, but systemic bioavailability of intact rosmarinic acid is low.",
  "profile_fr": "Plante aromatique de la famille des Lamiaceae traditionnellement consommée en Asie de l'Est. Les extraits de feuille standardisés concentrent des acides phénoliques (notamment l'acide rosmarinique), des flavones (lutéoline, apigénine) et, selon le procédé d'extraction, des fractions variables de composés volatils terpéniques (périllaldéhyde, limonène). Ces molécules modulent in vitro et in vivo l'infiltration neutrophile/éosinophile, la signalisation inflammatoire et le stress oxydatif. À distinguer strictement de l'huile de graine de périlla (riche en acide alpha-linolénique) et de l'huile essentielle.",
  "profile_en": "An aromatic Lamiaceae herb traditionally consumed in East Asia. Standardized leaf extracts concentrate phenolic acids (notably rosmarinic acid), flavones (luteolin, apigenin), and—depending on extraction method—variable amounts of volatile monoterpenes (perillaldehyde, limonene). Preclinical and early human mechanistic data point to attenuation of neutrophil/eosinophil infiltration, inflammatory signaling, and oxidative stress. Leaf extract must be strictly distinguished from perilla seed oil (ALA-rich) and essential oil.",
  "dose_form_fr": "Aucune posologie consensuelle ni limite supérieure officielle n'existe : les essais utilisent des matrices non interchangeables. Les ECR publiés emploient 500 mg/j d'extrait éthanolique standardisé de feuille pourpre (12 semaines, cognition, PMID 41901135), 700 mg × 2/j soit 1 400 mg/j d'extrait var. frutescens (8 semaines, genou, PMID 36998613), ou 50 à 200 mg/j d'extrait enrichi en acide rosmarinique (21 jours, rhinite allergique, PMID 14988517). Privilégier un extrait hydro-éthanolique ou aqueux standardisé en acide rosmarinique et pauvre en périllaldéhyde volatil.",
  "dose_form_en": "No consensus dose or official upper limit exists; trials use non-interchangeable matrices. Published RCTs administered 500 mg/day of standardized purple leaf ethanol extract (12 weeks, cognition, PMID 41901135), 700 mg twice daily (1,400 mg/day) of var. frutescens extract (8 weeks, knee pain, PMID 36998613), or 50–200 mg/day of rosmarinic acid-enriched extract (21 days, allergic rhinitis, PMID 14988517). Aqueous or hydro-ethanolic extracts standardized for rosmarinic acid with low volatile monoterpene content (perillaldehyde) are preferable.",
  "safety_fr": "Absence de limite supérieure (UL) établie par l'EFSA ou le NIH, et absence de monographie LiverTox. Dans les ECR (3 à 12 semaines), aucun effet indésirable grave ni anomalie biologique cliniquement pertinente n'est rapporté. Une étude BPL/OCDE récente (PMID 43027484) fixe une NOAEL à 5 000 mg/kg/j sur 28 et 90 jours chez le rat sans génotoxicité (Ames, aberration chromosomique, micronoyau). Vigilance réglementaire UE : le périllaldéhyde (composant majeur de l'huile essentielle) a été jugé génotoxique in vivo dans l'avis EFSA FGE.208Rev1 et retiré de la liste de l'Union des arômes (PMID 32626109), bien que des essais ultérieurs soient négatifs. Données humaines > 6 mois absentes ; prudence en cas d'allergie aux Lamiaceae.",
  "safety_en": "No EFSA or NIH Tolerable Upper Intake Level (UL) exists, and no LiverTox monograph is listed. Short-term RCTs (3–12 weeks) reported no serious adverse events or clinically meaningful lab abnormalities. A GLP/OECD toxicology package (PMID 43027484) established a 28- and 90-day oral NOAEL of 5,000 mg/kg/day in rats with negative genotoxicity assays (Ames, chromosomal aberration, in vivo micronucleus). Key EU caveat: perillaldehyde (abundant in essential oil, variable in leaf extracts) showed in vivo genotoxicity in EFSA FGE.208Rev1 and was deleted from the EU flavourings Union List (PMID 32626109), though later mutagenicity assays were negative. No human safety data beyond 6 months.",
  "human_evidence_fr": "4 ECR principaux sur extrait de feuille (un par indication) : (1) Cognition (PMID 41901135, n=100, 12 sem., 500 mg/j) : amélioration vs placebo des scores K-MMSE-2 et ADAS-Cog, mais aucun effet sur Aβ ni BDNF plasmatiques. (2) Gonalgie légère (PMID 36998613, n=80/75 analysés, 8 sem., 1 400 mg/j) : baisse VAS (-19,6 vs -6,8, p<0,001) et WOMAC (-20,5 vs -9,3, p<0,01), sans variation des marqueurs inflammatoires (COMP, COX-2, NLR, hs-CRP, ESR). (3) Rhinite allergique (PMID 14988517, n=29, 21 j, 50/200 mg d'extrait enrichi en AR) : plus de répondeurs et baisse des neutrophiles/éosinophiles nasaux, mais la méta-analyse en réseau 2026 (PMID 43114303, 27 ECR) ne classe pas la périlla en tête. (4) Inconfort digestif (PMID 24885816, n=50, 4 sem.) : significatif vs placebo uniquement dans le sous-groupe féminin (p=0,048).",
  "human_evidence_en": "Four core leaf-extract RCTs (single trial per indication): (1) Cognition (PMID 41901135, n=100, 12 wk, 500 mg/day): improved K-MMSE-2 and ADAS-Cog vs placebo, with null plasma Aβ and BDNF. (2) Mild knee pain (PMID 36998613, n=80/75 completed, 8 wk, 1,400 mg/day): VAS (-19.6 vs -6.8, p<0.001) and WOMAC (-20.5 vs -9.3, p<0.01) improved vs placebo, yet COMP, COX-2, NLR, hs-CRP, and ESR were unchanged. (3) Seasonal allergic rhinoconjunctivitis (PMID 14988517, n=29, 21 d, 50/200 mg RA-enriched extract): higher responder rates and fewer nasal neutrophils/eosinophils, but the 2026 network meta-analysis (PMID 43114303, 27 RCTs) did not rank perilla among top interventions. (4) GI pilot (PMID 24885816, n=50, 4 wk): beat placebo only in a female subgroup subscore (p=0.048).",
  "pk_liver_fr": "Étude pharmacocinétique humaine croisée (PMID 15309457, n=6 hommes sains, dose unique d'extrait apportant 200 mg d'acide rosmarinique) : absorption rapide mais exposition systémique intacte très limitée. Tmax plasmatique : 0,5 h (acide rosmarinique et acide férulique) et 2 h (méthyl-AR). La majorité circule et est excrétée sous forme conjuguée (glucuronides/sulfates) après métabolisme de premier passage intestinal/hépatique et méthylation. Récupération urinaire totale (AR + métabolites caféique, férulique, m-coumarique) : 6,3 ± 2,2 % de la dose sur 48 h (~75 % en 6 h). In vitro (PMID 30466000) : inhibition modérée d'UGT1A1/1A6/2B7 (CI50 9,2–23,4 µM), faible sur CYP2C9/2E1. Chez le rat/HEK293 (PMID 33435470) : inhibition d'OAT3 (CI50 1,52 µM), interaction potentielle non confirmée chez l'humain.",
  "pk_liver_en": "Human crossover PK study (PMID 15309457, n=6 healthy men, single extract dose with 200 mg rosmarinic acid): rapid absorption but low intact systemic exposure. Plasma Tmax was 0.5 h (rosmarinic acid, ferulic acid) and 2 h (methyl-RA). Most circulating and excreted species occurred as glucuronide/sulfate conjugates reflecting extensive intestinal/hepatic first-pass metabolism and methylation. Total 48 h urinary recovery of RA plus metabolites (methyl-RA, caffeic, ferulic, trace m-coumaric acid) was 6.3 ± 2.2% (~75% within 6 h). In vitro (PMID 30466000): moderate UGT1A1/1A6/2B7 inhibition (IC50 9.2–23.4 µM) and weak CYP2C9/2E1 inhibition. In HEK293/rats (PMID 33435470): OAT3 inhibition (IC50 1.52 µM) altered furosemide PK; human relevance unproven.",
  "pmids": [
    "41901135",
    "36998613",
    "14988517",
    "24885816",
    "43114303",
    "15309457",
    "43027484",
    "32626109"
  ],
  "refs": [
    {
      "label": "Cognition RCT 2026 (Nutrients)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41901135/"
    },
    {
      "label": "Knee Pain RCT 2023 (Front Pharmacol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36998613/"
    },
    {
      "label": "Allergic Rhinitis NMA 2026 (BMC)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43114303/"
    },
    {
      "label": "Human RA PK Study 2005 (Eur J Nutr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15309457/"
    },
    {
      "label": "GLP Toxicity 2026 (Foods)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43027484/"
    },
    {
      "label": "EFSA FGE.208Rev3 2019 (EFSA J)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32626109/"
    }
  ]
}
```