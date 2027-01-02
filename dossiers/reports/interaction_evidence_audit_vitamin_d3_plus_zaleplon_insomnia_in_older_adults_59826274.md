<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_zaleplon_insomnia_in_older_adults | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Zaleplon (Insomnia in Older Adults)

### Verdict & Classification
- **Classification:** `CAUTION` (`severity: 2` / 4 — minor-to-moderate practical and geriatric caution; *no contraindication and no documented major direct drug-drug interaction*).
- **Direct pair evidence:** **0** direct human clinical trials, pharmacokinetic studies, or case reports retrieved in PubMed evaluating coadministration of vitamin D3 (cholecalciferol) and zaleplon.
- **Safety framing:** All prescription decisions (initiating, modifying, spacing, or deprescribing zaleplon) belong strictly to a **physician or pharmacist discussion**.

### 1. Pharmacokinetic Assessment (PK)
- **Primary clearance pathway mismatch (reassuring):** Zaleplon has a plasma half-life of roughly **1 hour** and undergoes extensive presystemic metabolism primarily via cytosolic **aldehyde oxidase** to inactive 5-oxo-zaleplon, with **CYP3A4** acting only as a minor secondary pathway (DailyMed FDA label; PMID 11060714). Vitamin D3 is not a known inhibitor or substrate of aldehyde oxidase.
- **Theoretical VDR/CYP3A4 induction (minor):** Active vitamin D (calcitriol) can upregulate CYP3A4 via the VDR/RXR nuclear receptor pathway. Clinically, a two-phase oral midazolam (CYP3A4 probe) study (PMID 35678297) showed that up to 16 weeks of daily cholecalciferol repletion in vitamin D-insufficient subjects (<30 ng/mL) increased midazolam clearance in all **5** healthy controls (median **+10.5 L/h**, IQR **0.62–16.7 L/h**), with no change in **14** patients with chronic kidney disease. Because potent CYP3A4 inducers (e.g., rifampicin) reduce zaleplon exposure and sedative effect (PMID 12751920), long-term correction of severe deficiency could theoretically exert a very modest effect—unlikely to dominate over aldehyde oxidase clearance, and far weaker than rifampicin.
- **Meal-timing confounder (practical):** Fat-soluble vitamin D3 is commonly taken alongside a lipid-containing meal. By contrast, taking zaleplon with or immediately after a heavy, **high-fat meal** delays Tmax by approximately **2 hours** and reduces Cmax by approximately **35%**, without significantly altering AUC or elimination half-life (DailyMed FDA label). Co-ingesting both with a heavy dinner may therefore attenuate zaleplon's sleep-onset effect.
- **Co-medication warning:** Unlike vitamin D3, dual aldehyde oxidase + CYP3A4 inhibitors such as **cimetidine** elevate zaleplon mean Cmax and AUC by **85%** (DailyMed FDA label), illustrating the importance of reviewing the entire medication list.

### 2. Pharmacodynamic & Geriatric Context (PD)
- **Why this is NOT classified as `SYNERGY`:** While meta-analyses suggest modest improvements in subjective sleep quality (PSQI) with vitamin D supplementation—**MD −2.33** (95% CI −3.09 to −1.57, p < 0.001, I² = 0%; 3-RCT pooled analysis in PMID 35268051) and **MD −1.63** (95% CI −3.15 to −0.10, I² = 85%; PMID 33441476)—effects on clinical sleep disorders are inconsistent, and no trial tests add-on benefit with zaleplon.
- **No proven offset of hypnotic fracture/fall risk:** Older adults frequently receive vitamin D3 expecting bone/fall protection alongside Z-drugs. However, in a meta-analysis of RCTs in older adults (PMID 37654099), vitamin D supplementation showed **no statistically significant reduction** in falls (**OR 1.01**, 95% CI 0.92–1.11, p = 0.86; 17 RCTs, n = 38,598) or fractures (**OR 1.12**, 95% CI 0.97–1.29, p = 0.11; 8 RCTs, n = 19,946).
- **Independent Z-drug geriatric risk (Beers Criteria):** The **2023 AGS Beers Criteria** (PMID 37139824) flag nonbenzodiazepine BzRA hypnotics (including zaleplon) as potentially inappropriate in adults **≥65 years** due to delirium, cognitive impairment, motor vehicle crashes, falls, and fractures. A systematic review and meta-analysis of 14 observational studies (PMID 29077902) associated Z-drugs with higher odds of fractures (**OR 1.63**, 95% CI 1.42–1.87, I² = 90%, n = 830,877) and a non-significant trend toward falls (**OR 2.40**, 95% CI 0.92–6.27; confounding possible).

### 3. Physician / Pharmacist Discussion Points
1. Confirm there is no clinical expectation that vitamin D3 mitigates acute sedation, delirium, fall, or fracture risk from zaleplon.
2. Discuss timing separation: taking vitamin D3 with an earlier fat-containing meal rather than co-administering zaleplon with a heavy, high-fat evening meal.
3. Re-evaluate zaleplon's benefit-risk balance against the 2023 AGS Beers Criteria and first-line non-pharmacologic insomnia therapy (CBT-I and sleep hygiene).
4. Screen the full medication list for strong CYP3A4/aldehyde oxidase modulators, alcohol, and cumulative CNS-active agents.

```json
{
  "id": "vitamin_d3_plus_zaleplon_insomnia_in_older_adults",
  "pair_a": "Vitamin D3",
  "pair_b": "Zaleplon (insomnia in older adults)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Zaléplon (insomnie du sujet âgé)",
  "name_en": "Vitamin D3 + Zaleplon (insomnia in older adults)",
  "subtitle_fr": "Aucune interaction directe majeure établie, mais prudence gériatrique (CYP3A4 mineur, repas gras et risques des Z-drugs)",
  "subtitle_en": "No major direct interaction established, but geriatric caution applies (minor CYP3A4, high-fat meal timing, and Z-drug risks)",
  "verdict_fr": "Prudence modérée (gravité 2/4), non pas en raison d'une contre-indication pharmacologique directe — aucune interaction clinique majeure n'est documentée entre la vitamine D3 et le zaléplon — mais à cause de l'absence d'essais dédiés, de nuances pharmacocinétiques mineures (induction théorique de CYP3A4 et décalage lié aux repas gras) et du profil gériatrique du zaléplon. Chez l'adulte âgé de 65 ans et plus, les critères AGS Beers 2023 classent les hypnotiques « Z-drugs » parmi les médicaments potentiellement inappropriés (confusion aiguë, chutes, fractures). La vitamine D3 ne compense pas ces risques aigus et ne remplace pas un avis médical ou pharmaceutique.",
  "verdict_en": "Moderate caution (severity 2/4), not due to a direct pharmacological contraindication—no major clinical drug-drug interaction is documented between vitamin D3 and zaleplon—but because of absent dedicated trials, minor pharmacokinetic nuances (theoretical CYP3A4 induction and high-fat meal timing), and zaleplon's geriatric risk profile. For adults aged 65 and older, the 2023 AGS Beers Criteria classify Z-drug hypnotics as potentially inappropriate medications (delirium, falls, fractures). Vitamin D3 does not offset these acute hypnotic risks, and any combined use or change should be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Le zaléplon (demi-vie plasmatique d'environ 1 heure) est métabolisé principalement par l'aldéhyde oxydase hépatique (métabolite inactif 5-oxo-zaléplon) et secondairement par le CYP3A4. La vitamine D3 (cholécalciférol), via le calcitriol et le récepteur nucléaire VDR/RXR, peut moduler modestement l'expression du CYP3A4 : dans une étude clinique chez des témoins carencés, la réplétion a accru la clairance du midazolam oral (substrat sonde CYP3A4). Toutefois, la voie CYP3A4 restant minoritaire pour le zaléplon, l'impact clinique attendu demeure faible. Un enjeu pratique existe avec les repas : la vitamine D3 étant liposoluble, elle est souvent prise lors d'un repas gras, alors qu'un repas riche en graisses pris avec le zaléplon retarde son Tmax d'environ 2 heures et réduit sa Cmax d'environ 35 % (sans modifier l'AUC ni la demi-vie), atténuant l'endormissement.",
  "mechanism_en": "Zaleplon (plasma half-life ~1 hour) is cleared primarily by cytosolic aldehyde oxidase to inactive 5-oxo-zaleplon and secondarily by CYP3A4. Vitamin D3 (cholecalciferol), via calcitriol activation of the VDR/RXR nuclear receptor pathway, can modestly upregulate CYP3A4; in a clinical probe study in vitamin D-insufficient controls, cholecalciferol repletion increased oral midazolam clearance. Because CYP3A4 is a minor route for zaleplon compared with aldehyde oxidase, clinically meaningful pharmacokinetic reduction is likely limited. A practical absorption issue arises with meal fat: fat-soluble vitamin D3 is commonly taken with a fat-containing meal, whereas taking zaleplon with a heavy, high-fat meal delays Tmax by ~2 hours and reduces Cmax by ~35% (leaving AUC and half-life largely unchanged), blunting sleep-onset efficacy.",
  "clinical_evidence_fr": "Aucune étude clinique directe ni rapport de cas ne documente l'association vitamine D3 + zaléplon (0 résultat PubMed direct). Sur le plan mécanistique, l'essai clinique oral midazolam (PMID 35678297) montre qu'après 16 semaines de réplétion en cholécalciférol, la clairance du midazolam a augmenté chez les 5 témoins sains (médiane +10,5 L/h ; IIQ 0,62–16,7 L/h), sans changement chez 14 patients atteints de maladie rénale chronique. Concernant le sommeil, deux méta-analyses rapportent une amélioration modeste du score PSQI avec la vitamine D (MD −2,33 ; IC 95 % −3,09 à −1,57 ; PMID 35268051 ; et MD −1,63 ; I² = 85 % ; PMID 33441476), avec des effets hétérogènes. En gériatrie, les Z-drugs s'associent à un risque accru de fractures (OR 1,63 ; IC 95 % 1,42–1,87 ; PMID 29077902), sans protection démontrée par la vitamine D sur les chutes (OR 1,01 ; p = 0,86) ni les fractures (OR 1,12 ; p = 0,11 ; PMID 37654099).",
  "clinical_evidence_en": "No direct human clinical trial or case report evaluates vitamin D3 coadministered with zaleplon (0 direct PubMed hits). Mechanistically, an oral midazolam probe study (PMID 35678297) found 16 weeks of cholecalciferol repletion increased midazolam clearance in all 5 healthy controls (median +10.5 L/h; IQR 0.62–16.7 L/h), with no change in 14 chronic kidney disease patients. For sleep outcomes, meta-analyses report modest subjective PSQI improvements with vitamin D (MD −2.33, 95% CI −3.09 to −1.57, PMID 35268051; MD −1.63, I² = 85%, PMID 33441476), though effects on sleep disorders remain heterogeneous. In older adults, Z-drugs carry higher fracture odds (OR 1.63, 95% CI 1.42–1.87; observational data, PMID 29077902), while vitamin D supplementation showed no statistically significant reduction in falls (OR 1.01, p = 0.86) or fractures (OR 1.12, p = 0.11; PMID 37654099).",
  "guidance_fr": "Discutez systématiquement de cette association avec un médecin ou un pharmacien avant toute modification : ne modifiez ni n'arrêtez jamais le zaléplon de votre propre initiative. Demandez comment espacer les prises (la vitamine D3 avec un repas antérieur contenant des lipides, plutôt qu'avec un dîner lourd proche d'une éventuelle prise de zaléplon). Vérifiez avec le prescripteur la pertinence globale du zaléplon chez une personne âgée au regard des critères AGS Beers 2023 (chutes, confusion, fractures), ainsi que le rôle des approches non pharmacologiques en première intention (thérapie cognitivo-comportementale de l'insomnie, hygiène du sommeil). Signalez tout autre médicament inhibant l'aldéhyde oxydase ou le CYP3A4 (ex. cimétidine, qui accroît Cmax/AUC du zaléplon de 85 %) ainsi que toute prise d'alcool ou d'autre sédatif.",
  "guidance_en": "Review this combination with a physician or pharmacist before making any changes, and never adjust or discontinue prescription zaleplon without medical supervision. Ask about practical timing—such as taking fat-soluble vitamin D3 with an earlier meal rather than pairing a heavy, high-fat evening meal with bedtime zaleplon. Discuss with the prescriber whether zaleplon remains appropriate for an older adult under the 2023 AGS Beers Criteria (delirium, falls, fracture risk) and whether first-line non-pharmacologic options (cognitive behavioral therapy for insomnia, sleep hygiene) should be prioritized. Disclose all concurrent medications, especially aldehyde oxidase/CYP3A4 inhibitors (e.g., cimetidine increases zaleplon Cmax/AUC by 85%), alcohol, or other CNS depressants.",
  "pmids": [
    "12751920",
    "11060714",
    "35678297",
    "37139824",
    "29077902",
    "35268051",
    "33441476",
    "37654099"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label - SONATA (zaleplon) capsules",
      "url": "https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=43ac81cb-1e3f-4d44-86bd-13db2721d060"
    },
    {
      "label": "Hesse et al. 2003 - Drug interactions with Z-drugs (PMID 12751920)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12751920/"
    },
    {
      "label": "Cholecalciferol repletion & oral midazolam PK (PMID 35678297)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "AGS 2023 Updated Beers Criteria (PMID 37139824)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37139824/"
    },
    {
      "label": "Treves et al. 2018 - Z-drugs falls & fractures (PMID 29077902)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29077902/"
    },
    {
      "label": "Abboud 2022 - Vitamin D & sleep meta-analysis (PMID 35268051)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35268051/"
    }
  ]
}
```