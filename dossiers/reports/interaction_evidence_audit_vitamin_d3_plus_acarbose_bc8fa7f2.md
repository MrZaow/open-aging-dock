<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_acarbose | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Interaction Evidence Audit: Vitamin D3 + Acarbose (OTC × Rx)

### Verdict: NEUTRAL (Severity 1 / 4)
Co-administering **vitamin D3 (cholecalciferol)** with **acarbose** shows **no established pharmacokinetic interaction**, **no pair-specific safety signal**, and **no dedicated human evidence of direct drug-pair synergy**. Existing trials point to independent, modest glycemic improvements from correcting vitamin D deficiency in type 2 diabetes (T2D). Because acarbose is a prescription drug, all decisions belong strictly in discussion with the prescribing physician or pharmacist.

### 1. Pharmacokinetics & Absorption
- **Acarbose disposition (NLM DailyMed SPL):** Acts locally in the small-intestinal brush border by reversibly inhibiting α-glucosidases (`PMID 8893066`). Less than **2%** of an oral dose is absorbed as active parent drug (~35% total radioactivity including metabolites; ~51% fecal excretion). Metabolism occurs **exclusively inside the GI tract** via intestinal bacteria and digestive enzymes rather than hepatic cytochrome P450 (CYP) pathways.
- **Low DDI potential:** Minimal systemic exposure and absence of hepatic CYP metabolism make CYP-mediated interference with cholecalciferol activation unlikely. A clinical DDI reappraisal of α-glucosidase inhibitors (`PMID 28010166`, *Xenobiotica* 2018) concluded that bioavailability of most coadministered drugs is not clinically altered, warranting no routine dose adjustment.
- **Labeled GI interactions:** DailyMed warns that intestinal adsorbents (e.g., charcoal) and carbohydrate-splitting digestive enzymes (e.g., amylase, pancreatin) may reduce acarbose efficacy, and reports a possible ~16% digoxin bioavailability shift (90% CI 8–23%). Vitamin D3 is not listed as restricted.
- **Micronutrient note:** DailyMed notes low serum calcium and low plasma vitamin B6 during acarbose therapy as *spurious or of no clinical significance*. While severe, persistent diarrhea could theoretically affect oral absorption of co-ingested supplements, no clinical data document vitamin D3 depletion with acarbose.

### 2. Mechanistic & Preclinical Evidence
- **In vitro α-glucosidase inhibition (`PMID 26744303`, *Food Funct* 2016):** Vitamin D3 inhibited α-glucosidase via a mixed-type mechanism (IC50 = 1.28 × 10^-4 mol/L [128 µM]; Ki = 5.66 ± 0.03 × 10^-5 mol/L) with active-site docking. **Caveat:** 128 µM is supraphysiological and cannot be extrapolated to meaningful α-glucosidase inhibition at standard oral doses in humans.
- **No factorial clinical proof:** No 2×2 randomized controlled trial (RCT) has tested whether vitamin D3 + acarbose exceeds the additive sum of either agent alone.

### 3. Human Clinical Evidence
- **Italian T2D RCT (`PMID 32795167`, *Int J Vitam Nutr Res* 2022):** In 239 vitamin D-deficient T2D patients (122 vitamin D3 vs 117 placebo, 6 months), HbA1c dropped from 7.6% (60 mmol/mol) to 7.1% (54 mmol/mol) (p < 0.05 vs baseline and placebo). Use of **acarbose (p = 0.048)** fell alongside **metformin (p = 0.037)**, **pioglitazone (p = 0.042)**, and insulins (Lispro p = 0.031, Aspart p = 0.037, Glargine p = 0.035 vs placebo), indicating generalized medication-sparing secondary to deficiency correction rather than an acarbose-specific interaction.
- **Updated meta-analysis (`PMID 39355942`, *Diabetes Obes Metab* 2024):** Across 39 RCTs (n = 2,982 T2D patients), vitamin D reduced HbA1c (WMD −0.30%, 95% CI −0.43 to −0.18), fasting glucose (WMD −0.49 mmol/L, 95% CI −0.69 to −0.28), HOMA-IR (WMD −0.39, 95% CI −0.64 to −0.14), and fasting insulin (WMD −1.31 μIU/mL), most clearly in baseline deficiency, overweight, HbA1c ≥ 8%, or short-term high-dose regimens.
- **Earlier meta-analysis (`PMID 28732572`, *Metabolism* 2017):** Confirmed modest HbA1c reduction overall (SMD −0.25) and larger effects in 25(OH)D-deficient subgroups (HbA1c SMD −0.39; FBG SMD −0.27).
- **Acarbose safety profile (`PMID 8913408`, `PMID 1280577`):** Acarbose monotherapy does not stimulate insulin secretion or cause hypoglycemia. Main adverse effects are GI (56–76% vs 32–37% placebo), with mild transaminase rises in US trials (3.8% vs 0.9% controls).

### 4. Clinical Safety Framing (Physician / Pharmacist Only)
- Review any vitamin D3 supplementation and lab monitoring (25(OH)D, calcium, HbA1c, liver enzymes when appropriate) with the prescribing physician or pharmacist.
- Extra clinical attention is warranted if acarbose is combined with **insulin or sulfonylureas**, since improved glycemia from correcting vitamin D deficiency may lead a clinician to reassess background dosing.
- Report persistent diarrhea or GI intolerance to a clinician; never modify prescription therapy independently.

```json
{
  "id": "vitamin_d3_plus_acarbose",
  "pair_a": "Vitamin D3",
  "pair_b": "Acarbose",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Acarbose",
  "name_en": "Vitamin D3 + Acarbose",
  "subtitle_fr": "Aucune interaction pharmacocinétique établie ; effet glycémique complémentaire modeste en cas de carence en vitamine D",
  "subtitle_en": "No established pharmacokinetic interaction; modest complementary glycemic effect in vitamin D deficiency",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) sur le plan des interactions médicamenteuses. Aucune interaction pharmacocinétique cliniquement significative ni aucun risque toxique propre à ce duo n'est documenté chez l'humain. Les données disponibles ne démontrent pas non plus une véritable synergie spécifique au couple : les baisses modestes d'HbA1c observées sous vitamine D3 dans le diabète de type 2 surviennent surtout en cas de carence initiale, quel que soit le traitement de fond. Un suivi médical ou pharmaceutique reste recommandé pour tout médicament sur ordonnance.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4) for drug-drug interaction risk. No clinically significant pharmacokinetic interaction or pair-specific toxicity is documented in humans. Current evidence also does not prove a direct synergistic interaction unique to this pairing: modest HbA1c reductions seen with vitamin D3 in type 2 diabetes occur mainly in patients with baseline vitamin D deficiency regardless of background antidiabetic therapy. Routine physician or pharmacist oversight remains appropriate because acarbose is a prescription medication.",
  "mechanism_fr": "L'acarbose agit localement sur les α-glucosidases de la bordure en brosse intestinale pour retarder la digestion des glucides complexes. Selon la notice FDA/DailyMed, moins de 2 % de la dose orale est absorbée sous forme active et son métabolisme a lieu exclusivement dans le tube digestif (flore bactérienne et enzymes digestives), sans passage significatif par les cytochromes P450 hépatiques. Il n'interfère donc pas de façon attendue avec l'absorption micellaire lipidique du cholécalciférol ni avec son activation enzymatique. In vitro (PMID 26744303), la vitamine D3 inhibe l'α-glucosidase (IC50 = 128 µM, inhibition mixte), mais à des concentrations supraphysiologiques non transposables directement chez l'humain. En clinique, la correction d'une carence améliore modestement la sensibilité à l'insuline de façon indépendante.",
  "mechanism_en": "Acarbose acts locally on intestinal brush-border α-glucosidases to delay digestion of complex carbohydrates. Per FDA/DailyMed labeling, less than 2% of an oral dose is absorbed as active parent drug, and metabolism occurs exclusively in the gastrointestinal tract via intestinal bacteria and digestive enzymes rather than hepatic cytochrome P450 pathways. Consequently, acarbose is not expected to impair micellar lipid absorption or hepatic metabolic activation of cholecalciferol. In vitro (PMID 26744303), vitamin D3 exhibits mixed-type α-glucosidase inhibition (IC50 = 128 µM), but this supraphysiological concentration cannot be extrapolated to meaningful luminal or systemic inhibition in humans. Clinically, vitamin D repletion acts independently via modest improvements in insulin sensitivity and beta-cell function.",
  "clinical_evidence_fr": "Aucun essai randomisé factoriel ni aucune étude pharmacocinétique dédiée n'a évalué directement la co-administration vitamine D3 + acarbose chez l'humain. Dans un essai italien sur 6 mois (n = 239 patients DT2 carencés, PMID 32795167), la vitamine D3 a réduit l'HbA1c (7,6 % à 7,1 %) et s'est accompagnée d'une baisse de l'usage d'acarbose (p = 0,048), mais aussi de metformine (p = 0,037), de pioglitazone (p = 0,042) et d'insuline, reflétant un meilleur équilibre glycémique global. Deux méta-analyses confirment un effet glycémique modeste (PMID 39355942 : 39 ECR, n = 2 982, HbA1c −0,30 %, glycémie à jeun −0,49 mmol/L, HOMA-IR −0,39 ; PMID 28732572 : effet plus net si carence en 25(OH)D). Côté interactions, une revue clinique des inhibiteurs d'α-glucosidase (PMID 28010166) conclut à l'absence d'altération cliniquement pertinente de la biodisponibilité de la plupart des médicaments associés.",
  "clinical_evidence_en": "No dedicated human pharmacokinetic study or 2×2 factorial randomized trial has directly evaluated vitamin D3 co-administered with acarbose. In a 6-month Italian trial (n = 239 vitamin D-deficient T2D patients, PMID 32795167), vitamin D3 lowered HbA1c (7.6% to 7.1%) and coincided with reduced use of acarbose (p = 0.048) alongside metformin (p = 0.037), pioglitazone (p = 0.042), and insulin, reflecting improved overall glycemic control rather than a pair-specific interaction. Meta-analyses confirm modest benefits (PMID 39355942: 39 RCTs, n = 2,982; HbA1c −0.30%, FBG −0.49 mmol/L, HOMA-IR −0.39; PMID 28732572: stronger effect in baseline 25(OH)D deficiency). A clinical drug-interaction appraisal of α-glucosidase inhibitors (PMID 28010166) found no alarming trend of impaired absorption or bioavailability across most coadministered drugs.",
  "guidance_fr": "Aucun ajustement systématique n'est décrit dans les sources cliniques de référence pour associer la vitamine D3 et l'acarbose, mais toute décision thérapeutique relève d'une discussion avec le médecin prescripteur ou le pharmacien. L'acarbose seul ne provoque pas d'hypoglycémie (PMID 8913408) ; en revanche, si une trithérapie inclut de l'insuline ou un sulfamide hypoglycémiant, la correction d'une carence en vitamine D peut améliorer la glycémie et motiver une réévaluation médicale du traitement de fond. Signaler au médecin ou au pharmacien toute diarrhée persistante ou tout trouble digestif important sous acarbose (56 à 76 % vs 32 à 37 % sous placebo dans les essais historiques, PMID 1280577), ainsi que le suivi biologique éventuel (25(OH)D, calcémie, HbA1c, transaminases). Ne jamais modifier seul sa prescription.",
  "guidance_en": "Reference clinical sources do not flag a routine restriction or mandatory adjustment for co-administering vitamin D3 with acarbose, though any supplement or prescription decision should be discussed with the prescribing physician or pharmacist. Acarbose monotherapy does not cause hypoglycemia (PMID 8913408); however, when patients also take insulin or sulfonylureas, correcting vitamin D deficiency may modestly improve glycemic control and prompt clinician reassessment of background therapy. Discuss persistent diarrhea or significant gastrointestinal symptoms under acarbose (56–76% vs 32–37% placebo in historical trials, PMID 1280577) with a clinician, along with any appropriate lab monitoring (25(OH)D, calcium, HbA1c, liver enzymes). Never alter prescription dosing independently.",
  "pmids": [
    "32795167",
    "26744303",
    "39355942",
    "28732572",
    "28010166",
    "8893066",
    "8913408",
    "1280577"
  ],
  "refs": [
    {
      "label": "PubMed 32795167 — Vitamin D3 RCT in T2DM (lower acarbose use, 2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32795167/"
    },
    {
      "label": "PubMed 26744303 — In vitro α-glucosidase inhibition by vitamin D3 (2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26744303/"
    },
    {
      "label": "PubMed 39355942 — Meta-analysis: Vitamin D & glycemic control in T2D (2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39355942/"
    },
    {
      "label": "PubMed 28010166 — Xenobiotica DDI reappraisal of α-glucosidase inhibitors (2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28010166/"
    },
    {
      "label": "PubMed 8913408 — Ann Pharmacother: Acarbose clinical pharmacology (1996)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8913408/"
    },
    {
      "label": "NLM DailyMed — FDA-formatted Acarbose prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d1b627e1-d78d-47dd-93f5-2bf4998466ba"
    }
  ]
}
```