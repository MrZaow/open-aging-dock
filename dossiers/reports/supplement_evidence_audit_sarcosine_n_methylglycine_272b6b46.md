<!-- task_key=supplement_evidence_audit:sarcosine_n_methylglycine | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Sarcosine (N-Methylglycine)

## Executive Verdict: **TIER_3** (Category: `brain`)
Sarcosine is an endogenous non-proteinogenic amino acid synthesized from glycine via glycine N-methyltransferase (GNMT) and catabolized by mitochondrial sarcosine dehydrogenase (SARDH). As a competitive glycine transporter-1 (GlyT1) inhibitor, it raises synaptic glycine to co-activate NMDA receptors. Adjunctive psychiatric trials show positive signals at **2 g/day**, yet human evidence for **healthy aging, longevity, or preventive cognition** is absent—warranting **TIER_3**.

## 1. Human Clinical Evidence (PubMed-Verified)

| Study (PMID) | Design & Population | Regimen | Key Verified Findings |
| :--- | :--- | :--- | :--- |
| Chang et al., 2020 (`32122256`) | Meta-analysis, 7 DB-RCTs (n=326, schizophrenia) | Oral vs comparators | Symptoms **SMD = 0.51** (95% CI 0.26–0.76, p<0.01); stable ES = 0.53 (p<0.01). **Cognition (4 RCTs): SMD = 0.27** (95% CI -0.06 to 0.60, **p=0.10, NS**). |
| Marchi et al., 2021 (`33538213`) | Meta-analysis, 6 RCTs (n=234, schizophrenia) | 2 g/day oral add-on | Overall effect **NS** at 2, 4, 6, >6 wk (high heterogeneity). 6-wk subgroups: chronic **SMD = -0.36**; non-clozapine **SMD = -0.31**. |
| Pawlak et al., 2026 (`41929255`) | PULSAR 6-mo DB-RCT, NCT01503359 (n=60) | 2 g/day oral vs placebo | PANSS total, negative, general improved (**p≤0.006**); CDSS **p=0.10 (NS)**; serum S100B **p≥0.14 (NS)**. |
| Padhan et al., 2024 (`39180989`) | 8-wk DB-RCT, NCT04975100 (n=60, MDD) | SSRI + sarcosine vs placebo | MADRS **-13.3 vs -8.7** (diff **-4.6**, 95% CI -7.5 to -1.7, **p=0.003**); response p=0.007; remission p=0.038; BDNF p=0.041; glycine p<0.001. |
| Lane et al., 2006 (`16780811`) | 6-wk DB-RCT (n=20, on clozapine) | 2 g/day oral add-on | **No added benefit** over clozapine + placebo; well tolerated. |
| Walters et al., 2018 (`30332646`) | Metabolomics (rodents/humans) + autophagy | Aging / dietary restriction | Plasma sarcosine declines with age, rises with DR, and induces autophagy in cells/rodents. **No human intervention.** |

**Aging Gap:** Zero RCTs exist in healthy older adults, frailty, longevity endpoints, Alzheimer's, or Parkinson's disease. Foundational trials (`15023571`, `16275807`, `19887019`) all targeted schizophrenia. Note opposing SMD signs: Chang 2020 uses positive values favoring sarcosine; Marchi 2021 uses negative values for symptom reduction.

## 2. Oral Pharmacokinetics & Metabolism
- **Human PK (`25841105`, n=22; 2 and 4 g/day):** Linear kinetics with **Tmax ~1.5–2.5 h** and short **t½ ~1 h**. Absolute human oral bioavailability (%) is not formally quantified.
- **First-Pass & Catabolism:** Hepatic/renal mitochondrial **SARDH** (`10444331`, FAD-dependent flavoenzyme) demethylates sarcosine to **glycine**, feeding one-carbon folate metabolism—consistent with higher serum glycine after 8 weeks (`39180989`, p<0.001). Minimal CYP450 involvement suggests low enzyme-mediated drug-interaction risk.

## 3. Safety, LiverTox, Interactions & Limits
- **EFSA / NIH Upper Limits:** **None established.** In the EU, isolated sarcosine lacks pre-1997 food history and falls under **Novel Food** rules (Regulation (EU) 2015/2283). In the US, despite NDI filings, active pharmaceutical investigations raise FDA DSHEA drug-preclusion scrutiny.
- **LiverTox / Hepatotoxicity:** **No dedicated LiverTox monograph** and no clinical DILI signal across trials up to 6 months (`41929255`, `39180989`, `25841105`).
- **Tolerability & Interactions:** Well tolerated overall in RCTs at 2 g/day. One case report (`24523591`) noted increased drive, activity, libido, unpleasant inner tension, and irritability at 2 g/day with citalopram plus quetiapine, resolving at 1 g/day (possible glutamate–serotonin interaction). **Clozapine** blunts additive efficacy (`16780811`).
- **Prostate Cancer Controversy:** Sreekumar et al. (`19212411`) and Khan et al. (`23633921`) linked elevated sarcosine, high GNMT, and reduced SARDH to metastatic progression and invasion in experimental prostate models, while independent clinical cohorts (`20117878`, n=106 vs 33; `21168877`, n=92) found urine/tissue sarcosine failed to predict detection or aggressiveness. Causality from oral OTC use is unproven, but avoidance in active or high-risk prostate cancer is prudent.

## Conclusion
Graded **TIER_3**: meaningful adjunctive psychiatric RCT activity and benign short-to-medium-term tolerability, offset by zero healthy-aging RCTs, NS pooled cognition, absent EFSA/NIH ULs, regulatory friction, and unresolved prostate-cancer biology.

```json
{
  "id": "sarcosine_n_methylglycine",
  "tier": 3,
  "category": "brain",
  "name_fr": "Sarcosine (N-méthylglycine)",
  "name_en": "Sarcosine (N-Methylglycine)",
  "subtitle_fr": "Inhibiteur endogène de GlyT1 : essais positifs en psychiatrie, aucune preuve clinique dans le vieillissement sain",
  "subtitle_en": "Endogenous GlyT1 inhibitor: adjunctive psychiatric RCT signals, zero human healthy-aging trials",
  "verdict_fr": "Verdict TIER_3 (preuves préliminaires / hors indication longévité). La sarcosine est un acide aminé non protéinogène endogène inhibant le transporteur de la glycine GlyT1 et potentialisant la transmission NMDA. En psychiatrie, elle montre des signaux cliniques prometteurs en adjuvant (schizophrénie hors clozapine jusqu'à 6 mois ; un ECR dans la dépression majeure sous ISRS). Toutefois, pour un usage OTC axé sur le vieillissement ou la santé générale, les données manquent : aucun ECR chez l'adulte sain âgé, méta-analyse cognitive non significative (p = 0,10), absence de limite supérieure EFSA/NIH, statut réglementaire européen de nouvel aliment (Novel Food) et controverse biologique autour du cancer de la prostate imposent la prudence.",
  "verdict_en": "Verdict TIER_3 (preliminary / domain-mismatched for aging). Sarcosine is an endogenous non-proteinogenic amino acid that inhibits glycine transporter-1 (GlyT1) and potentiates NMDA receptor signaling. Adjunctive psychiatric trials report meaningful symptom benefits in non-clozapine schizophrenia (up to 6 months) and one SSRI-augmentation trial in major depressive disorder (MDD). However, for OTC healthy-aging or general-health supplementation, evidence is insufficient: zero RCTs in healthy older adults or longevity endpoints, a non-significant pooled cognitive effect (p = 0.10), marked heterogeneity across trials, no EFSA/NIH upper limit, EU Novel Food constraints, and unresolved prostate-cancer biology caution against routine preventive use.",
  "profile_fr": "Dérivé N-méthylé de la glycine issu du métabolisme à un carbone et de la choline, la sarcosine est synthétisée principalement par la glycine N-méthyltransférase (GNMT) à partir de la glycine et de la S-adénosylméthionine (SAM). Elle agit comme inhibiteur compétitif de GlyT1, augmentant la disponibilité synaptique de la glycine pour co-activer les récepteurs NMDA. En géroscience, une étude métabolomique (Walters et al., 2018) a montré que la sarcosine circulante baisse avec l'âge et remonte sous restriction calorique chez le rongeur et l'humain, tout en stimulant l'autophagie dans des modèles cellulaires et murins ; aucune démonstration interventionnelle humaine n'a suivi.",
  "profile_en": "An N-methylated glycine derivative within choline and one-carbon metabolism, sarcosine is synthesized mainly by glycine N-methyltransferase (GNMT) transferring a methyl group from S-adenosylmethionine (SAM) to glycine. It acts as a competitive GlyT1 inhibitor, elevating synaptic glycine to co-activate NMDA receptors. In geroscience, metabolomic profiling (Walters et al., 2018) found circulating sarcosine declines with age and rises with dietary restriction in rodents and humans, is elevated in long-lived Ames dwarf mice, and activates autophagy in cultured cells and rodents. However, no human interventional aging or longevity trials exist.",
  "dose_form_fr": "Les essais contrôlés randomisés cliniques utilisent quasi exclusivement la sarcosine orale libre (poudre ou gélules) à 2 g/jour, avec une étude pilote ouverte ayant testé jusqu'à 4 g/jour sans toxicité majeure aiguë. En cas d'effets d'activation (tension interne, irritabilité) rapportés dans un cas clinique sous 2 g/jour avec citalopram et quétiapine, la réduction à 1 g/jour a amélioré la tolérance. Aucune posologie préventive ou anti-âge n'est validée chez le sujet sain, et aucune dose journalière maximale (UL) n'a été établie par l'EFSA ni le NIH. En UE, la sarcosine isolée relève du règlement Novel Food (UE) 2015/2283 faute d'historique alimentaire significatif avant mai 1997.",
  "dose_form_en": "Clinical RCTs almost uniformly administer oral free-base sarcosine (powder or capsules) at 2 g/day; an open-label pilot evaluated up to 4 g/day over a short duration. A clinical case report of inner tension and irritability at 2 g/day with concomitant citalopram and quetiapine resolved after lowering to 1 g/day. No preventive or longevity dose is validated in healthy adults, and neither EFSA nor NIH has established a Tolerable Upper Intake Level (UL). In the EU, isolated sarcosine lacks a pre-1997 food consumption history and faces Novel Food authorization rules (Regulation (EU) 2015/2283); in the US, pharmaceutical investigations trigger FDA DSHEA drug-preclusion scrutiny.",
  "safety_fr": "Bonne tolérance globale dans les ECR jusqu'à 6 mois à 2 g/jour, sans fiche dédiée LiverTox ni signal d'hépatotoxicité clinique. Un cas clinique (2014) sous 2 g/jour associés au citalopram et à la quétiapine a rapporté tension interne désagréable, irritabilité et hausse de l'élan et de la libido, résolus à 1 g/jour (interaction glutamate-sérotonine). Inefficacité démontrée en ajout à la clozapine (Lane et al., 2006). Prudence formelle en cas de cancer de la prostate actif ou à haut risque : des travaux métabolomiques et expérimentaux (Sreekumar 2009 ; Khan 2013) relient la sarcosine à l'invasion cellulaire prostatique, bien que sa valeur diagnostique urinaire ou tissulaire échoue en clinique (Jentzmik 2010, 2011).",
  "safety_en": "Generally well tolerated in RCTs at 2 g/day for up to 6 months, with no dedicated LiverTox monograph or clinical drug-induced liver injury signal. One published case (2014) combining 2 g/day with citalopram and quetiapine reported unpleasant inner tension, irritability, and increased drive, activity, and libido, resolving after reduction to 1 g/day (possible glutamate-serotonin interaction). Co-administration with clozapine yields no added benefit (Lane et al., 2006). Precaution is advised in active or high-risk prostate cancer: Sreekumar (2009) and Khan (2013) linked elevated sarcosine to metastatic progression and invasion in experimental models, though diagnostic urine and tissue cohorts (Jentzmik 2010, 2011) failed to confirm predictive value.",
  "human_evidence_fr": "Toutes les preuves interventionnelles proviennent de la psychiatrie. Schizophrénie : la méta-analyse de Chang et al. (2020 ; 7 ECR, n = 326) trouve un gain global sur les symptômes (DMS = 0,51 ; IC95 % 0,26–0,76 ; p < 0,01) mais un effet cognitif non significatif (4 ECR ; DMS = 0,27 ; p = 0,10). Celle de Marchi et al. (2021 ; 6 ECR, n = 234, 2 g/j) ne retrouve pas d'effet global significatif en raison d'une forte hétérogénéité, mais confirme des gains en sous-groupes chroniques (DMS = -0,36) et non réfractaires (DMS = -0,31). L'ECR PULSAR sur 6 mois (Pawlak et al., 2026 ; n = 60, 2 g/j) améliore les scores PANSS (p <= 0,006) sans modifier CDSS ni S100B. Dépression majeure : un ECR sur 8 semaines (Padhan et al., 2024 ; n = 60, ajout aux ISRS) réduit la MADRS de -4,6 points vs placebo (p = 0,003) et augmente le BDNF (p = 0,041). Zéro ECR chez le sujet sain âgé.",
  "human_evidence_en": "All human RCT data reside in psychiatry. Schizophrenia: Chang et al. (2020; 7 double-blind RCTs, n = 326) reported improved overall symptoms (SMD = 0.51, 95% CI 0.26–0.76, p < 0.01) but non-significant overall cognition (4 RCTs; SMD = 0.27, 95% CI -0.06 to 0.60, p = 0.10). Marchi et al. (2021; 6 RCTs, n = 234, all 2 g/d) found no significant overall effect due to marked heterogeneity, though 6-week chronic (SMD = -0.36) and non-clozapine (SMD = -0.31) subgroups improved. The 6-month PULSAR RCT (Pawlak et al., 2026; n = 60, 2 g/d) improved total, negative, and general PANSS (p <= 0.006), with null CDSS (p = 0.10) and S100B (p >= 0.14). In MDD, an 8-week SSRI add-on RCT (Padhan et al., 2024; n = 60) improved MADRS by -4.6 vs placebo (p = 0.003) and raised BDNF (p = 0.041). Zero healthy-aging RCTs.",
  "pk_liver_fr": "Dans une étude pilote humaine (Amiaz et al., 2015 ; n = 22, 2 à 4 g/j), la sarcosine orale présente une cinétique linéaire, avec un Tmax d'environ 1,5 à 2,5 heures et une demi-vie plasmatique (t½) courte d'environ 1 heure. La biodisponibilité orale absolue (%) n'est pas formellement caractérisée chez l'humain. Le catabolisme majeur est hépatique et rénal via la sarcosine déshydrogénase mitochondriale (SARDH, flavoenzyme à FAD), qui déméthyle la sarcosine en glycine (avec hausse vérifiée de la glycine sérique dans l'ECR de Padhan et al., 2024, p < 0,001) en alimentant le cycle des folates. Aucune toxicité hépatique liée à la supplémentation n'est décrite et aucun métabolisme CYP450 notable n'est impliqué.",
  "pk_liver_en": "In a human pharmacokinetic pilot (Amiaz et al., 2015; n = 22, 2–4 g/day), oral sarcosine showed linear kinetics with a Tmax of approximately 1.5–2.5 hours and a short plasma half-life (t½) of approximately 1 hour. Absolute human oral bioavailability (%) has not been formally quantified. Primary clearance occurs in liver and kidney mitochondria via sarcosine dehydrogenase (SARDH, a FAD-dependent flavoenzyme), which demethylates sarcosine into glycine—consistent with elevated serum glycine observed in the 8-week MDD RCT (Padhan et al., 2024, p < 0.001)—feeding one-carbon folate metabolism. No CYP450 burden, clinically significant hepatic enzyme signal, or LiverTox DILI listing is established.",
  "pmids": [
    "32122256",
    "33538213",
    "41929255",
    "39180989",
    "25841105",
    "30332646",
    "19212411",
    "20117878"
  ],
  "refs": [
    {
      "label": "Chang et al., 2020 — Schizophrenia RCT Meta-Analysis (J Psychopharmacol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32122256/"
    },
    {
      "label": "Marchi et al., 2021 — Schizophrenia Add-On Meta-Analysis (Expert Opin Drug Metab Toxicol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33538213/"
    },
    {
      "label": "Pawlak et al., 2026 — PULSAR 6-Month RCT (Front Pharmacol, NCT01503359)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41929255/"
    },
    {
      "label": "Padhan et al., 2024 — MDD Add-On RCT (J Psychiatr Res, NCT04975100)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39180989/"
    },
    {
      "label": "Amiaz et al., 2015 — Human Safety & PK Pilot (Isr J Psychiatry Relat Sci)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25841105/"
    },
    {
      "label": "Walters et al., 2018 — Aging & Dietary Restriction Metabolomics (Cell Rep)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30332646/"
    }
  ]
}
```