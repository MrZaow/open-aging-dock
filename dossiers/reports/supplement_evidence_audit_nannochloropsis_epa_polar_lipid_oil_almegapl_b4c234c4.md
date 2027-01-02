<!-- task_key=supplement_evidence_audit:nannochloropsis_epa_polar_lipid_oil_almegapl | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Nannochloropsis EPA Polar-Lipid Oil (AlmegaPL)

## Verdict: `TIER_3` (Preliminary Human Evidence; Favorable Safety)

AlmegaPL is a DHA-free extract from *Nannochloropsis* (*N. oculata*) standardized to >25% w/w EPA (>=250 mg/g) and >15% w/w polar lipids (glycolipids and phospholipids), with minor ARA (~40 mg), palmitoleic acid (~90 mg), phytosterols (~23 mg), and carotenoids/chlorophyll (PMID 24799253; 32585854; 38379539). Preclinical safety and acute absorption are favorable, but **human evidence is limited to one sponsor-funded surrogate RCT, one uncontrolled cohort with >50% attrition, and one unmatched-dose acute PK study**.

## 1. Human Clinical Evidence

| Study (PMID / Reg.) | Design & n | Dose | Key Outcomes | Limitations |
| :--- | :--- | :--- | :--- | :--- |
| Rao 2020 (PMID 32585854; ACTRN12618000275268) | 12-wk DB placebo RCT; n=120 enrolled, **104 completers** (53/51), healthy adults | 1 g/d AlmegaPL (~250 mg EPA, 0 DHA) | Omega-3 Index 4.96->5.75%; EPA 0.82->1.27%; **VLDL-C -25%**; lower TC; no LDL-C rise | Qualitas-funded (2 employees); short; surrogate lipids; no active control |
| Ganuza 2024 (PMID 38379539; NCT05267301) | 6-mo open-label single-arm cohort; 480 enrolled, **n=223 PP** (Imaware kit) | 1,000-1,100 mg/d AlmegaPL | TG (base 1.62 mmol/L): **-8.0%** (mo 3), **-14.2%** (mo 6, p<0.001); TC -5.0%; non-HDL -5.5%; RC -14.9%; no LDL-C rise | No placebo; 53.5% attrition; healthy-user bias; Qualitas-funded |
| Kagan 2013 (PMID 23855409) | Acute crossover PK; n=10 healthy males (18-45 y), 7-d washout | Single dose after 55 g fat meal: **1.5 g EPA** algal vs **1.02 g EPA + 0.54 g DHA** krill | Higher plasma EPA Cmax (p=0.010), AUC (p=0.020), iAUC (p=0.006) over 10 h; DHA unchanged | Small n; **47% higher EPA dose** confounds matrix comparison |

No independent replications, product-specific meta-analyses, chronic fish/krill/icosapent-ethyl comparator RCTs, or hard endpoints (MACE, cognition, mortality) exist.

## 2. Oral Bioavailability & Gut/Liver First-Pass Metabolism

EPA is carried in >15% polar lipids (phospholipids plus glycolipids) rather than triglycerides/ethyl esters (fish oil) or ~40% phospholipids (krill). In a 7-day rat gavage study (5 mL/kg/d, PMID 25360534), total LC n-3 PUFA deposition in plasma, brain, liver, and gonadal fat matched krill oil (higher in retroperitoneal fat), possibly via smaller glycolipid-driven mixed micelles. After luminal hydrolysis, enterocytes re-esterify EPA into chylomicrons for lymphatic transport (partially bypassing immediate portal first-pass). Remnant uptake delivers EPA to liver for partial beta-oxidation, membrane incorporation, and reduced VLDL secretion without LDL-C elevation. Metabolism follows normal PUFA pathways, not major CYP450 clearance. No human fasted-vs-fed PK RCT exists.

## 3. Toxicology, Limits, LiverTox & Interactions

- **Preclinical safety**: In SD rats (14-d <=2,500 mg/kg/d; 90-d <=2,000 mg/kg/d; PMID 25305242), no mortality or adverse pathology occurred (**NOAEL 2,000 mg/kg/d**); Ames, CHO aberration, and rat micronucleus tests were negative. A 28-d neonatal rat study of *N. oculata*/*Schizochytrium* HMF oils was also negative (PMID 33690766).
- **EFSA / FDA / NIH limits**: EFSA (2012, *EFSA J* 10(7):2815) set no formal UL but considers **<=5 g/d EPA+DHA** and **<=1.8 g/d EPA alone** safe long-term in adults; FDA/NIH advise **<=5 g/d EPA+DHA combined**. One 1 g/d AlmegaPL dose (~250 mg EPA) is >7x below EFSA's EPA-only threshold.
- **EU regulatory status**: EFSA BIOHAZ (2023, PMID 37434788) **did not recommend *N. oculata* for QPS status** (limited food/feed exposure history; Novel Food authorization required).
- **LiverTox & interactions**: NIH LiverTox (NBK548910) rates omega-3 fatty acids **score E** (unlikely hepatotoxicity; mild transient ALT/AST rises mainly at Rx doses). Monitor bleeding with warfarin/anticoagulants (low risk at 250 mg/d). Class-level atrial fibrillation risk from ~4 g/d Rx omega-3 trials is unproven at 250 mg/d OTC. Algal sourcing avoids fish/shellfish allergens and marine methylmercury pending GMP oxidation/purity QC.

## 4. Rationale for `TIER_3`

AlmegaPL is a well-tolerated, sustainable DHA-free EPA polar-lipid source with modest lipid-biomarker benefits. Because **all three human studies are developer-linked**, chronic RCT data rest on **one n=104-completer surrogate trial at 250 mg EPA/d**, and EU QPS status is withheld, **`TIER_3`** is warranted pending independent dose-matched RCT replication and durable clinical outcomes.

```json
{
  "id": "nannochloropsis_epa_polar_lipid_oil_almegapl",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Huile de Nannochloropsis riche en EPA et lipides polaires (AlmegaPL)",
  "name_en": "Nannochloropsis EPA Polar-Lipid Oil (AlmegaPL)",
  "subtitle_fr": "EPA végétal sans DHA lié à des lipides polaires (>15 %) : biodisponibilité prometteuse et baisse modeste du cholestérol VLDL/TG, mais preuves cliniques encore préliminaires.",
  "subtitle_en": "DHA-free microalgal EPA bound to polar lipids (>15%): favorable acute bioavailability and modest VLDL-C/TG reductions, but human efficacy remains preliminary.",
  "verdict_fr": "TIER 3 — Preuves humaines préliminaires et favorables sur les biomarqueurs lipidiques, mais encore insuffisantes pour le haut niveau de preuve. Un seul essai randomisé en double aveugle (n = 120 randomisés, 104 analysés, financé par Qualitas Health) et une cohorte post-commercialisation sans groupe placebo (n = 223 per-protocol sur 480 inclus) montrent une hausse de l'Index Oméga-3 et une baisse des lipoprotéines riches en triglycérides sans élévation du LDL-C. Aucune réplication indépendante, aucun essai d'événements cardiovasculaires majeurs ni de critères de longévité n'est disponible à ce jour.",
  "verdict_en": "TIER 3 — Preliminary yet encouraging human biomarker evidence, insufficient for higher clinical tiers. Evidence rests on a single sponsor-funded double-blind RCT (n = 120 randomized, 104 completers) and an uncontrolled open-label post-market cohort (n = 223 per-protocol of 480 enrolled), showing modest Omega-3 Index gains and lower triglyceride-rich lipoproteins without LDL-C elevation. No independent replication, comparator chronic RCTs against fish or krill oil, or hard cardiovascular/aging outcome trials exist yet.",
  "profile_fr": "Extrait lipidique standardisé issu de la microalgue marine Nannochloropsis oculata (commercialisé sous le nom AlmegaPL). Contrairement aux huiles de poisson, de krill ou de Schizochytrium, il apporte exclusivement de l'acide eicosapentaénoïque (EPA >25 % p/p, soit ~250 mg pour 1 g) sans DHA, partiellement conjugué à des lipides polaires (>15 % p/p : glycolipides/galactolipides et phospholipides). La matrice contient aussi ~40 mg d'acide arachidonique (ARA), ~90 mg d'acide palmitoléique, ~23 mg de phytostérols et des pigments caroténoïdes/chlorophylle pouvant soutenir la stabilité oxydative (PMID 24799253).",
  "profile_en": "Standardized lipid extract from the marine microalga Nannochloropsis oculata (branded AlmegaPL). Unlike fish, krill, or Schizochytrium oils, it supplies eicosapentaenoic acid exclusively (EPA >25% w/w, ~250 mg per 1 g capsule) with zero DHA, partly conjugated to polar lipids (>15% w/w glycolipids/galactolipids and phospholipids). Minor matrix constituents include ~40 mg arachidonic acid (ARA), ~90 mg palmitoleic acid, ~23 mg phytosterols, and carotenoids/chlorophyll that may support oxidative stability (PMID 24799253).",
  "dose_form_fr": "Forme commerciale standard : gélules molles de 1 000 à 1 100 mg/jour d'AlmegaPL (apportant ≥250 mg d'EPA pur, ≥150 mg de lipides polaires et 0 mg de DHA), utilisées sur 3 à 6 mois dans les études humaines publiées. À titre de repère, cette dose reste très inférieure aux 1,8 à 4 g/jour d'EPA pur évalués dans les essais cardiovasculaires médicamenteux. La prise avec un repas contenant des lipides favorise la micellisation et l'absorption intestinale, bien qu'aucun essai croisé à jeun versus postprandial n'ait été conduit spécifiquement pour cet extrait.",
  "dose_form_en": "Commercial protocol studied: 1,000–1,100 mg/day AlmegaPL softgels (supplying ≥250 mg EPA, ≥150 mg polar lipids, and 0 mg DHA) for 3 to 6 months in published human studies. This OTC dose sits far below the 1.8–4 g/day purified EPA regimens tested in prescription cardiovascular outcome trials. Co-administration with a fat-containing meal aligns with the acute PK protocol and aids micellization, although no dedicated human fasted-versus-fed bioavailability RCT has been published for AlmegaPL.",
  "safety_fr": "Profil toxicologique rassurant en préclinique : chez le rat Sprague-Dawley (14 j jusqu'à 2 500 mg/kg/j ; 90 j jusqu'à 2 000 mg/kg/j), aucune mortalité ni toxicité significative n'est observée (NOAEL = 2 000 mg/kg/j) et la batterie de génotoxicité est négative (PMID 25305242). Une étude néonatale de 28 j chez le rat est également négative (PMID 33690766). EFSA (2012) n'a pas fixé d'UL formel mais juge sûrs jusqu'à 5 g/j d'EPA+DHA et 1,8 g/j d'EPA seul chez l'adulte (FDA/NIH : ≤5 g/j combinés). LiverTox (NBK548910) classe les oméga-3 en score E (hépatotoxicité improbable). Prudence avec warfarine/anticoagulants et surveillance du risque de fibrillation auriculaire surtout aux fortes doses (≥4 g/j). Statut UE : N. oculata non recommandé pour le statut QPS (EFSA 2023, PMID 37434788).",
  "safety_en": "Reassuring preclinical toxicology: 14-day (up to 2,500 mg/kg/d) and 90-day (up to 2,000 mg/kg/d) Sprague-Dawley rat gavage studies showed no adverse effects (NOAEL = 2,000 mg/kg/d) and negative genotoxicity assays (PMID 25305242), corroborated by a 28-day neonatal rat study (PMID 33690766). EFSA (2012) set no formal UL but considers up to 5 g/d EPA+DHA or 1.8 g/d EPA alone safe in adults (US FDA/NIH: ≤5 g/d combined). LiverTox (NBK548910) assigns omega-3 fatty acids likelihood score E (unlikely hepatotoxicity). Monitor bleeding with warfarin/anticoagulants; note class-level AF signals pertain mainly to 4 g/d Rx doses. EU status: N. oculata is not QPS-recommended (EFSA 2023, PMID 37434788).",
  "human_evidence_fr": "Trois études humaines publiées (toutes liées au développeur) : (1) Essai randomisé en double aveugle vs placebo de 12 semaines (Rao 2020, PMID 32585854, ACTRN12618000275268 ; n = 120 randomisés, 104 analysés) : 1 g/j augmente l'Index Oméga-3 (4,96 % → 5,75 %), l'EPA (0,82 % → 1,27 %), réduit le VLDL-C de 25 % et le cholestérol total sans hausse du LDL-C. (2) Cohorte ouverte post-marché de 6 mois sans placebo (Ganuza 2024, PMID 38379539, NCT05267301 ; 480 inclus, n = 223 analysés per-protocol) : baisse des triglycérides de 8,0 % à 3 mois et 14,2 % à 6 mois (−0,23 mmol/L, p<0,001), cholestérol total −5,0 %, non-HDL −5,5 %, cholestérol résiduel −14,9 %, sans hausse du LDL-C. (3) Pharmacocinétique aiguë croisée (n = 10 hommes, PMID 23855409) montrant une apparition plasmatique d'EPA supérieure au krill mais avec une dose d'EPA non appariée (1,5 g vs 1,02 g).",
  "human_evidence_en": "Three published human studies (all developer-linked): (1) 12-week double-blind placebo-controlled RCT (Rao 2020, PMID 32585854, ACTRN12618000275268; n = 120 randomized, 104 completers): 1 g/d raised Omega-3 Index (4.96% to 5.75%) and EPA (0.82% to 1.27%), cut VLDL-C by 25%, and lowered total cholesterol without raising LDL-C. (2) 6-month open-label single-arm post-market cohort (Ganuza 2024, PMID 38379539, NCT05267301; 480 enrolled, n = 223 per-protocol): TG fell 8.0% at 3 mo and 14.2% at 6 mo (−0.23 mmol/L, p<0.001), TC −5.0%, non-HDL-C −5.5%, and remnant cholesterol −14.9% without LDL-C rise, though vulnerable to bias/attrition. (3) Acute crossover PK (n = 10 males, PMID 23855409): higher EPA Cmax/AUC than krill oil, though EPA dose was unmatched (1.5 g vs 1.02 g).",
  "pk_liver_fr": "Absorption intestinale et métabolisme hépatique : l'EPA lié aux phospholipides et glycolipides (>15 %) est hydrolysé par les lipases/phospholipases luminales en lysolipides et acide gras libre. Chez le rat (7 j, 5 mL/kg/j, PMID 25360534), la déposition tissulaire totale en oméga-3 à longue chaîne (plasma, cerveau, foie) égale celle d'une huile de krill à 40 % de phospholipides, suggérant des micelles mixtes plus fines grâce aux glycolipides. Après réestérification entérocytaire et transport lymphatique via les chylomicrons (contournant partiellement le premier passage portal immédiat), l'EPA rejoint le foie où il subit une β-oxydation partielle, s'incorpore aux phospholipides membranaires et réduit la sécrétion hépatique de VLDL. Élimination indépendante des CYP450 majeurs ; aucune toxicité hépatique cliniquement apparente attendue (LiverTox NBK548910, score E).",
  "pk_liver_en": "Oral absorption and hepatic first-pass metabolism: EPA bound to phospholipids and glycolipids (>15%) undergoes luminal hydrolysis into lysolipids and free fatty acids. In a 7-day rat tissue study (5 mL/kg/d, PMID 25360534), total LC n-3 PUFA deposition in plasma, brain, and liver matched krill oil (40% phospholipids), hypothesized to reflect smaller glycolipid-driven mixed micelles. Following enterocyte re-esterification and lymphatic chylomicron transport (partially bypassing immediate portal first-pass), EPA reaches the liver via remnants, undergoes partial β-oxidation, integrates into membrane phospholipids, and suppresses hepatic VLDL export without raising LDL-C. Not dependent on major CYP450 clearance; negligible clinical DILI liability (LiverTox NBK548910, score E).",
  "pmids": [
    "32585854",
    "38379539",
    "23855409",
    "25305242",
    "25360534",
    "24799253",
    "33690766",
    "37434788"
  ],
  "refs": [
    {
      "label": "Rao et al. 2020 (Nutrients) — 12-wk DB-RCT AlmegaPL",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32585854/"
    },
    {
      "label": "Ganuza et al. 2024 (Front Nutr) — Post-market cohort NCT05267301",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38379539/"
    },
    {
      "label": "Kagan et al. 2013 (Lipids Health Dis) — Acute human PK vs krill",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23855409/"
    },
    {
      "label": "Kagan et al. 2014 (Int J Toxicol) — 90-day tox & genotoxicity",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25305242/"
    },
    {
      "label": "NIH LiverTox — Omega-3 Fatty Acids (NBK548910, Score E)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548910/"
    },
    {
      "label": "EFSA (2012) — EPA/DHA/DPA Safe Intakes (EFSA J 10(7):2815)",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/2815"
    }
  ]
}
```