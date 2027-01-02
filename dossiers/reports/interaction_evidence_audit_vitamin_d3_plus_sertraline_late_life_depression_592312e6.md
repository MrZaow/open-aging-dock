<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_sertraline_late_life_depression | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Clinical Verdict: **NEUTRAL** (Severity 1/4 — Compatible, Unproven Synergy)

No direct randomized controlled trial (RCT) indexed in PubMed tests **cholecalciferol (vitamin D3)** specifically co-administered with **sertraline** in **late-life depression**. Based on human pharmacology and large geriatric trials, the pair is **compatible without an established pharmacokinetic (PK) or pharmacodynamic (PD) adverse interaction** at standard nutritional intakes. Claims of proven antidepressant synergy in older adults are **not supported** by definitive outcome trials.

### 1. Pharmacokinetic & Metabolic Assessment

- **Distinct Primary Pathways:** Per the 2023 CPIC SSRI guideline (PMID 37032427), **CYP2C19, CYP2B6, and CYP2D6** influence SSRI metabolism including sertraline; sertraline is also a weak-to-moderate CYP2D6 inhibitor without clinically relevant inhibition of CYP3A4, CYP2C9, CYP2C19, or CYP1A2 (FDA labeling). Cholecalciferol follows separate hepatic (CYP2R1/CYP27A1) and renal (CYP27B1) hydroxylation pathways.
- **Theoretical CYP3A4 Induction:** In human intestinal cell lines (Caco-2/LS180), 1,25(OH)2D3 activates VDR-RXR binding to the *CYP3A4* ER6 motif and induces CYP3A4 expression (Thummel et al., 2001; PMID 11723248). Because CYP3A4 is not a dominant sertraline clearance route and no human PK study shows reduced sertraline exposure, this remains theoretical at nutritional doses.
- **Absorption:** Fat-soluble vitamin D3 does not chelate or impair sertraline absorption.

### 2. Pharmacodynamic & Late-Life Clinical Evidence

- **Large Geriatric Trials (Null Primary Outcomes):**
  - **VITAL-DEP (Okereke et al., *JAMA* 2020; PMID 32749491):** Among 18,353 adults >=50 y (mean 67.5 y) without baseline clinically relevant depression, 2,000 IU/d vitamin D3 vs placebo for a median 5.3 y showed no difference in incident/recurrent depression (HR 0.97, 95% CI 0.87-1.09, P = 0.62) or PHQ-8 mood score (diff 0.01, 95% CI -0.04 to 0.05).
  - **D-Health (Rahman et al., *Int J Geriatr Psychiatry* 2023; PMID 36462182):** In 20,487 Australians aged 60-84 y (16,670 Rx records), monthly high-dose vitamin D3 had no overall benefit on PHQ-9 (MD 0.02, 95% CI -0.06 to 0.11), PHQ-9 >=10 (OR 0.99), or incident antidepressant use (HR 1.04). An *exploratory subgroup* taking antidepressants at baseline showed a modest PHQ-9 shift (MD -0.25, 95% CI -0.49 to -0.01; p-interaction = 0.02), while predicted 25(OH)D >=50 nmol/L showed higher incident antidepressant use (HR 1.10, 95% CI 1.01-1.20).
  - **D-Vitaal (de Koning et al., *Am J Clin Nutr* 2019; PMID 31340012):** 155 older adults (60-80 y) with low 25(OH)D, depressive symptoms, and functional limits received 1,200 IU/d for 12 mo; mean 25(OH)D rose to 85 vs 43 nmol/L without depressive symptom improvement.
- **Smaller / Adjunctive Signals (Low Certainty for Sertraline):**
  - **Alavi et al. (*Clin Nutr* 2019; PMID 30316534):** 78 older adults (>60 y) taking 50,000 IU weekly x 8 wk lowered GDS-15 from 9.25 to 7.48 (p = 0.0001) vs non-significant change on placebo.
  - **SSRI Proxy (Khoraminya et al., 2013; PMID 23093054):** In 40 MDD completers, 1,500 IU/d + fluoxetine 20 mg beat fluoxetine alone from week 4 (non-geriatric; fluoxetine, not sertraline).
  - **Neuroimaging Adjunct (Zhao et al., 2024; PMID 38482853):** 46 MDD patients on antidepressants + vitamin D (~7 mo) showed no between-group symptom difference, though white-matter/connectivity metrics appeared preserved.
  - **Meta-Analysis (Ghaemi et al., 2024; PMID 39552387):** 31 RCTs (n = 24,189) found short-term reductions (<=8 wk SMD -0.45; 8-24 wk SMD -0.47) attenuating to null beyond 52 wk (SMD 0.14, 95% CI -0.16 to 0.44).

### 3. Geriatric Safety & Physician-Discussion Framing

- **Upper Intake Limit:** EFSA (2023; PMID 37560437) sets an adult tolerable upper intake level (UL) of **100 mcg/day (4,000 IU/day)** vitamin D equivalents (persistent hypercalciuria endpoint; LOAEL 250 mcg/day). Unsupervised excess intake or co-use with **thiazide diuretics** raises hypercalcemia risk.
- **SSRI Geriatric Risks (Not Caused by Vitamin D3):** Meta-analyses link SSRIs to higher fracture risk (23 studies; RR 1.67, 95% CI 1.56-1.79; PMID 30247774) and antidepressants to geriatric hyponatremia/SIADH (21 cohorts, n = 2,115,187; SSRI pooled rates 9.81% any / 2.75% clinically relevant; RR 2.43-2.96; PMID 42374213).
- **Clinical Guidance:** Discuss all sertraline, 25(OH)D testing, supplementation, bone-health, sodium monitoring, and polypharmacy decisions strictly with a **physician or pharmacist**. Never adjust or stop sertraline in favor of vitamin D3.

```json
{
  "id": "vitamin_d3_plus_sertraline_late_life_depression",
  "pair_a": "Vitamin D3",
  "pair_b": "Sertraline (Late-Life Depression)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Sertraline (Dépression du sujet âgé)",
  "name_en": "Vitamin D3 + Sertraline (Late-Life Depression)",
  "subtitle_fr": "Compatibles sans interaction établie ; preuves dépressives limitées et nulles dans les grands essais gériatriques",
  "subtitle_en": "Compatible with no established interaction; limited mood evidence and null large geriatric trials",
  "verdict_fr": "Compatibilité pharmacologique établie (neutre, gravité 1/4) sans interaction clinique démontrée entre la vitamine D3 et la sertraline aux apports nutritionnels usuels. Aucun essai randomisé direct n'a évalué ce duo spécifique dans la dépression du sujet âgé. Les grands essais gériatriques (VITAL-DEP, D-Health, D-Vitaal) sont négatifs sur les critères dépressifs principaux, malgré un léger signal exploratoire chez les utilisateurs d'antidépresseurs ou en cas de carence initiale. L'intérêt principal reste le soutien osseux face au risque fracturaire lié aux ISRS, sous suivi médical.",
  "verdict_en": "Pharmacologically compatible (neutral, severity 1/4) with no clinically demonstrated interaction between vitamin D3 and sertraline at standard nutritional intakes. No direct randomized trial has evaluated this exact pair in late-life depression. Major geriatric RCTs (VITAL-DEP, D-Health, D-Vitaal) were null on primary mood outcomes, with only modest exploratory signals in baseline antidepressant users or short-term deficient cohorts. Its clearest role remains skeletal support amid SSRI-associated fracture risk, coordinated with a physician.",
  "mechanism_fr": "Les voies métaboliques principales sont distinctes : le métabolisme de la sertraline implique notamment CYP2C19, CYP2B6 et CYP2D6 (elle est aussi inhibiteur faible à modéré de CYP2D6), tandis que le cholécalciférol subit des hydroxylations hépatique (CYP2R1/CYP27A1) et rénale (CYP27B1). In vitro, le calcitriol (1,25(OH)2D3) active le complexe VDR-RXR et induit l'expression intestinale de CYP3A4, sans preuve clinique d'une baisse d'exposition à la sertraline. Sur le plan pharmacodynamique, la vitamine D3 n'aggrave ni l'hyponatrémie (SIADH) ni le risque hémorragique ou sérotoninergique des ISRS, et la signalisation VDR cérébrale reste purement adjuvante et théorique.",
  "mechanism_en": "Primary metabolic pathways are largely distinct: sertraline clearance involves CYP2C19, CYP2B6, and CYP2D6 (with weak-to-moderate CYP2D6 inhibition by sertraline), whereas cholecalciferol undergoes hepatic 25-hydroxylation (CYP2R1/CYP27A1) and renal 1-alpha-hydroxylation (CYP27B1). In vitro, calcitriol (1,25(OH)2D3) activates VDR-RXR to induce intestinal CYP3A4 expression, but no clinical evidence shows reduced sertraline exposure. Pharmacodynamically, vitamin D3 does not compound SSRI bleeding, serotonergic, or SIADH/hyponatremia risks; proposed central VDR neurotrophic effects remain theoretical and adjunctive.",
  "clinical_evidence_fr": "Aucun essai clinique direct vitamine D3 + sertraline n'est indexé dans PubMed pour la dépression gériatrique. Chez les seniors, VITAL-DEP (n=18 353, ≥50 ans, 2 000 UI/j, 5,3 ans ; PMID 32749491) est nul (HR 0,97 ; IC 95 % 0,87-1,09 ; PHQ-8 : +0,01). D-Health (n=20 487, 60-84 ans ; PMID 36462182) est nul globalement (PHQ-9 : +0,02), avec un faible signal exploratoire chez les patients déjà sous antidépresseurs (-0,25 ; IC -0,49 à -0,01). D-Vitaal (n=155, 1 200 UI/j ; PMID 31340012) est négatif, alors qu'Alavi 2019 (n=78 ; PMID 30316534) est positif à 8 semaines. En ajout à la fluoxétine, un petit essai (n=40 ; PMID 23093054) est positif, et une méta-analyse (31 ECR ; PMID 39552387) montre un effet modeste à court terme (≤24 sem.) qui s'annule au-delà de 52 semaines.",
  "clinical_evidence_en": "No direct vitamin D3 plus sertraline RCT is indexed in PubMed for late-life depression. In older adults, VITAL-DEP (n=18,353, ≥50 y, 2,000 IU/d, 5.3 y; PMID 32749491) was null (HR 0.97, 95% CI 0.87-1.09; PHQ-8 diff 0.01). D-Health (n=20,487, 60-84 y; PMID 36462182) was null overall (PHQ-9 MD 0.02), showing only a modest exploratory subgroup signal in baseline antidepressant users (MD -0.25, 95% CI -0.49 to -0.01). D-Vitaal (n=155, 1,200 IU/d; PMID 31340012) was null, whereas Alavi 2019 (n=78; PMID 30316534) improved GDS-15 over 8 weeks. As an SSRI proxy, adjunctive D3 improved fluoxetine outcomes (n=40; PMID 23093054); a 31-RCT meta-analysis (PMID 39552387) found short-term reductions (≤24 wk) fading to null after 52 weeks.",
  "guidance_fr": "Discussion indispensable avec le médecin ou le pharmacien avant toute supplémentation chez une personne âgée sous sertraline (aucune posologie personnalisée). La sertraline étant un médicament de prescription, ne jamais modifier ni arrêter son traitement au profit de la vitamine D3. En pratique gériatrique, le clinicien peut évaluer le statut 25(OH)D (en restant attentif à la limite supérieure EFSA de 100 µg/j soit 4 000 UI/j chez l'adulte hors déficit suivi), surveiller le risque osseux et fracturaire associé aux ISRS (RR 1,67 ; PMID 30247774), vérifier la natrémie (hyponatrémie/SIADH) et contrôler les coprescriptions fréquentes comme les diurétiques thiazidiques (risque d'hypercalcémie).",
  "guidance_en": "Discuss with a physician or pharmacist before starting supplementation alongside prescribed sertraline (no personal dosing advice). Never alter, delay, or discontinue prescription sertraline in favor of vitamin D3. In geriatric care, clinicians may assess baseline 25(OH)D status while considering the EFSA adult tolerable upper intake level of 100 mcg/day (4,000 IU/day) outside medically supervised deficiency correction. Address SSRI-associated fracture risk (RR 1.67; PMID 30247774) and fall prevention, monitor sodium for SSRI-induced hyponatremia/SIADH, and review co-medications such as thiazide diuretics (hypercalcemia risk).",
  "pmids": [
    "32749491",
    "36462182",
    "31340012",
    "30316534",
    "23093054",
    "39552387",
    "37032427",
    "30247774"
  ],
  "refs": [
    {
      "label": "VITAL-DEP RCT (Okereke et al., JAMA 2020) - PMID 32749491",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32749491/"
    },
    {
      "label": "D-Health Trial Depression Analysis (Rahman et al., 2023) - PMID 36462182",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36462182/"
    },
    {
      "label": "D-Vitaal RCT (de Koning et al., Am J Clin Nutr 2019) - PMID 31340012",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31340012/"
    },
    {
      "label": "Vitamin D & Depression Meta-Analysis (Ghaemi et al., 2024) - PMID 39552387",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39552387/"
    },
    {
      "label": "CPIC SSRI Pharmacogenetics Guideline (Bousman et al., 2023) - PMID 37032427",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37032427/"
    },
    {
      "label": "EFSA Vitamin D Upper Intake Level Opinion (2023) - PMID 37560437",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```