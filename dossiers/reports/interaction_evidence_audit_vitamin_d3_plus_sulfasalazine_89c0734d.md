<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_sulfasalazine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Classification Summary

- **Verdict / Interaction Type:** `NEUTRAL` (Severity `1` / 4 — benign at standard replacement doses)
- **Pair:** Vitamin D3 (cholecalciferol, OTC) + Sulfasalazine (prescription DMARD / 5-ASA prodrug)
- **Bottom Line:** No established direct pharmacokinetic (PK) or pharmacodynamic (PD) interaction exists between standard oral vitamin D3 and sulfasalazine. Co-use in IBD and RA is common; discuss serum 25(OH)D, calcium, hydration, and folate monitoring with the prescribing physician or pharmacist.

### 1. Pharmacokinetic Profile (CYP, Transporters, Absorption)

Sulfasalazine is cleaved by colonic bacteria into sulfapyridine and 5-aminosalicylic acid (5-ASA). Its oral disposition is limited by the efflux transporter BCRP (`ABCG2`): a 36-subject crossover probe study (`PMID: 19569219`) reported high inter-subject variability with enteric-coated sulfasalazine (500 mg) across `ABCG2` C421A genotypes, with no significant shift under pantoprazole or famotidine. No human evidence indicates that cholecalciferol modulates `ABCG2`, or that sulfasalazine impairs fat-soluble vitamin D3 absorption or alters `CYP2R1`, `CYP27B1`, or `CYP24A1` activity.

By contrast, sulfasalazine's classic nutrient interaction targets **folate (vitamin B9)**: Selhub et al. (`PMID: 22555`) demonstrated competitive inhibition of intestinal folate transport and folate-dependent enzymes (dihydrofolate reductase, MTHFR, serine transhydroxymethylase). Accordingly, official FDA Azulfidine labeling (DailyMed) lists impaired folic acid absorption and digoxin interactions, with no listed cholecalciferol interaction.

### 2. Human Clinical Evidence

- **Drug–vitamin D systematic review (`PMID: 23307906`):** Robien et al. (2013; 109 human reports, mostly class C/D evidence) highlighted CYP3A4 substrates (e.g., atorvastatin) and thiazide diuretics (hypercalcemia), but identified **no established clinical interaction** with sulfasalazine.
- **Early RA randomized trial (`PMID: 14504915`):** In an 18-month RCT of 46 premenopausal women randomized to methotrexate (7.5 mg/week) or sulfasalazine (2 g/day), neither group had significant changes in BMD, serum 25(OH)D3, calcium, phosphorus, PTH, or urinary calcium excretion.
- **IBD deficiency meta-analysis (`PMID: 34405817`):** Across 25 studies (n = 5,826), 5-ASA exposure was **unrelated** to vitamin D deficiency (OR 1.10, 95% CI 0.74–1.63), unlike corticosteroids (OR 1.61, 1.28–2.03), disease activity (OR 1.85, 1.61–2.13), Crohn's disease (OR 1.38, 1.21–1.56), surgery (OR 1.61, 1.38–1.89), and biologics (OR 1.78, 1.48–2.14).
- **Adjunctive IBD vitamin D meta-analyses (non-pair-specific):** Guzman-Prado et al. (`PMID: 32385487`; 12 RCTs, n = 611; 4 observational, n = 359) found higher 25(OH)D (+15.50 ng/mL, 95% CI 11.08–19.92), lower Harvey Bradshaw Index (−1.47, −2.47 to −0.47), and lower hsCRP (−1.58 mg/L, −2.95 to −0.21). Guo et al. (`PMID: 34231596`; 17 trials, n = 1,127) confirmed higher 25(OH)D (+12.15 ng/mL) and lower CRP (SMD −0.33, −0.61 to −0.05), but **no significant change** in disease activity index (SMD −0.13, −0.66 to 0.39), ESR, or relapse rate (RR 0.59, 0.19–1.86). Because background therapies varied, these data do not prove direct `SYNERGY` specific to Vitamin D3 + Sulfasalazine.

### 3. Indirect Renal / Safety Caveats

Physiological vitamin D3 replacement is benign with sulfasalazine; caution applies mainly to **excessive/supraphysiologic exposure** combined with dehydration:
- **Sulfasalazine crystalluria:** Rare severe AKI from sulfasalazine-metabolite stones is reported (`PMID: 28669550`), and a 2024 FAERS pharmacovigilance study (`PMID: 39329122`; 7,156 primary-suspect reports, Q1 2004–Q4 2023) confirmed crystalluria as a recognized signal.
- **IBD nephrolithiasis context:** Bianchi et al. (`PMID: 30561398`) list parenteral vitamin D, prolonged high-dose steroids, and sulfasalazine as additional stone risk factors alongside enteric hyperoxaluria and poor hydration.

### 4. Physician / Pharmacist Discussion Framing

Because sulfasalazine is a prescription agent, any vitamin D3 supplementation or monitoring plan should be reviewed with the prescribing physician or pharmacist. Key discussion points: checking baseline 25(OH)D (especially during active IBD or corticosteroid co-therapy), avoiding unnecessary supraphysiologic vitamin D3, ensuring adequate hydration, monitoring calcium and renal function if high doses or stone history apply, and maintaining separate **folate** evaluation.

```json
{
  "id": "vitamin_d3_plus_sulfasalazine",
  "pair_a": "Vitamin D3",
  "pair_b": "Sulfasalazine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Sulfasalazine",
  "name_en": "Vitamin D3 + Sulfasalazine",
  "subtitle_fr": "Aucune interaction directe établie aux doses usuelles ; distinction clé avec les folates et vigilance rénale contextuelle en cas d'excès de vitamine D.",
  "subtitle_en": "No established direct interaction at standard doses; key distinction from folate depletion and contextual renal-stone monitoring if vitamin D is excessive.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) aux apports usuels de vitamine D3. Aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement démontrée n'est répertoriée entre le cholécalciférol et la sulfasalazine dans la revue systématique des interactions médicaments-vitamine D ni dans le résumé officiel américain (DailyMed/Azulfidine). Les deux composés sont fréquemment co-prescrits dans les maladies inflammatoires chroniques intestinales (MICI) et la polyarthrite rhumatoïde. Les preuves de bénéfice clinique de la vitamine D dans les MICI concernent la correction d'une carence de fond plutôt qu'une synergie directe démontrée avec la sulfasalazine. Seules des doses supraphysiologiques de vitamine D3 (hypercalciurie) associées à une hydratation insuffisante justifient une vigilance rénale indirecte.",
  "verdict_en": "Classified NEUTRAL (severity 1/4) at standard vitamin D3 replacement intakes. No clinically proven direct pharmacokinetic or pharmacodynamic interaction is identified between cholecalciferol and sulfasalazine in the human drug-vitamin D interaction systematic review or official FDA labeling (DailyMed/Azulfidine). The pair is routinely co-administered in inflammatory bowel disease (IBD) and rheumatoid arthritis (RA). Evidence supporting adjunctive vitamin D in IBD reflects correction of underlying deficiency and broad mucosal/immune modulation rather than a demonstrated pair-specific synergy with sulfasalazine. Only supraphysiologic vitamin D3 exposure causing hypercalciuria—compounded by dehydration—warrants indirect renal-stone vigilance alongside sulfasalazine.",
  "mechanism_fr": "La sulfasalazine est clivée par la flore colique en sulfapyridine et acide 5-aminosalicylique (5-ASA). Son absorption systémique est modulée par le transporteur d'efflux ABCG2/BCRP, mais aucun effet significatif de la sulfasalazine n'est établi sur l'absorption intestinale liposoluble du cholécalciférol ni sur les enzymes d'activation ou de catabolisme de la vitamine D (CYP2R1, CYP27B1, CYP24A1). À l'inverse, l'interaction nutritionnelle avérée de la sulfasalazine concerne les folates, via une inhibition compétitive du transport intestinal et des enzymes folates-dépendantes (DHFR, MTHFR). Sur le plan pharmacodynamique, aucun antagonisme direct n'existe. Un chevauchement purement indirect peut toutefois survenir sur le risque lithiasique en cas de vitamine D parentérale ou excessive (hypercalciurie) combinée à une cristallurie aux métabolites de sulfasalazine lors d'une déshydratation.",
  "mechanism_en": "Sulfasalazine is cleaved by colonic bacteria into sulfapyridine and 5-aminosalicylic acid (5-ASA). Its systemic disposition involves the efflux transporter ABCG2/BCRP, with no established effect on fat-soluble cholecalciferol absorption or vitamin D hydroxylation/catabolism enzymes (CYP2R1, CYP27B1, CYP24A1). By contrast, sulfasalazine's classic nutrient interaction is with folate, via competitive inhibition of intestinal folate transport and folate-dependent enzymes (DHFR, MTHFR, serine transhydroxymethylase). Pharmacodynamically, no direct antagonism exists. An indirect overlap can arise solely regarding nephrolithiasis risk if parenteral or excessive vitamin D3 drives hypercalciuria alongside potential sulfasalazine-metabolite crystalluria during dehydration.",
  "clinical_evidence_fr": "La revue systématique de Robien et al. (2013, 109 études humaines) ne signale pas d'interaction clinique directe avec la sulfasalazine. Dans un essai randomisé de 18 mois chez 46 femmes atteintes de polyarthrite rhumatoïde précoce, la sulfasalazine (2 g/j) n'a modifié ni la 25(OH)D3 sérique, ni la calcémie, la PTH ou la densité minérale osseuse. Une méta-analyse MICI (25 études, n=5 826) confirme l'absence d'association entre le 5-ASA et la carence en vitamine D (OR 1,10 ; IC 95 % 0,74-1,63), contrairement aux corticoïdes (OR 1,61 ; 1,28-2,03). Deux méta-analyses MICI (12 ECR n=611 ; 17 essais n=1 127) rapportent une baisse modeste de la CRP avec la vitamine D adjuvante, sans réduction significative des rechutes dans la seconde (RR 0,59 ; 0,19-1,86). Enfin, des données cliniques rappellent le risque rare de cristallurie et de calculs liés à la sulfasalazine.",
  "clinical_evidence_en": "Robien et al. (2013; 109 human studies) identified no established clinical interaction between sulfasalazine and vitamin D. In an 18-month RCT of 46 premenopausal women with early RA, sulfasalazine (2 g/day) produced no significant changes in serum 25(OH)D3, calcium, phosphorus, PTH, or BMD. An IBD meta-analysis (25 studies, n=5,826) confirmed 5-aminosalicylates are unrelated to vitamin D deficiency (OR 1.10; 95% CI 0.74-1.63), unlike corticosteroids (OR 1.61; 1.28-2.03). Two IBD meta-analyses (12 RCTs, n=611; 17 trials, n=1,127) show improved 25(OH)D and modestly lower CRP with adjunctive vitamin D, though the larger pooled analysis showed no significant relapse reduction (RR 0.59; 0.19-1.86). Separately, case and review reports document rare sulfasalazine-associated crystalluria and nephrolithiasis in poorly hydrated patients.",
  "guidance_fr": "Pour tout patient traité par sulfasalazine (médicament de prescription), la pertinence et les modalités d'une supplémentation en vitamine D3 doivent être discutées avec le médecin prescripteur ou le pharmacien — jamais en automédication à forte dose. En pratique clinique, il est souvent utile d'aborder le dosage de la 25(OH)D sérique, surtout en cas de MICI active, de corticothérapie associée ou d'exposition solaire limitée, ainsi que le maintien d'une bonne hydratation et la surveillance de la fonction rénale et de la calcémie si des apports élevés sont envisagés (notamment chez les patients ayant des antécédents de calculs rénaux). Ne pas confondre ce sujet avec le suivi spécifique en folates (vitamine B9), qui reste la carence médicamenteuse classique sous sulfasalazine à discuter avec l'équipe soignante.",
  "guidance_en": "Because sulfasalazine is a prescription medication, whether and how to take vitamin D3 should be discussed strictly with the prescribing physician or pharmacist rather than via self-directed high-dose supplementation. Relevant discussion points include checking baseline serum 25(OH)D (especially with active IBD, concurrent corticosteroids, or low sun exposure), avoiding unnecessary supraphysiologic vitamin D3 intakes, maintaining adequate daily hydration, and monitoring renal function and serum calcium if elevated doses are clinically considered—particularly in patients with prior kidney stones. Importantly, do not substitute vitamin D monitoring for folate (vitamin B9) evaluation, which remains the well-established nutrient interaction associated with sulfasalazine and should be reviewed with the care team.",
  "pmids": [
    "23307906",
    "34405817",
    "14504915",
    "32385487",
    "34231596",
    "30561398",
    "28669550",
    "22555"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label: AZULFIDINE (sulfasalazine) Tablets",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a5a23c68-f5bd-42dd-b72c-0641659bae46"
    },
    {
      "label": "Robien et al. (2013) Nutr Clin Pract - Drug-vitamin D interactions",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Shi et al. (2021) Turk J Gastroenterol - IBD vitamin D deficiency",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34405817/"
    },
    {
      "label": "Tascioglu et al. (2003) Rheumatol Int - RA RCT sulfasalazine BMD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14504915/"
    },
    {
      "label": "Guzman-Prado et al. (2020) Inflamm Bowel Dis - IBD vitamin D meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32385487/"
    },
    {
      "label": "Bianchi et al. (2018) Acta Biomed - Pediatric IBD renal lithiasis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30561398/"
    }
  ]
}
```