<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_carbocisteine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Verdict: NEUTRAL (Severity 1/4)

A live NCBI PubMed audit found **zero human pharmacokinetic (PK) or randomized controlled interaction trials** evaluating **vitamin D3 (cholecalciferol)** combined with **carbocisteine (S-carboxymethyl-L-cysteine)**. The only PubMed record co-mentioning both domains (PMID `22963552`, Biswas et al., *Curr Med Chem* 2013) is a narrative review of antioxidant and thiol strategies in COPD that does not assess drug–vitamin interactions. Likewise, the systematic review of drug–vitamin D interactions by Robien et al. (*Nutr Clin Pract* 2013, PMID `23307906`) identifies no interaction signal for carbocisteine or mucolytic agents.

### Pharmacokinetic Assessment (CYP / Transporters / Absorption)

- **Vitamin D3 (cholecalciferol)**: A lipophilic secosteroid absorbed with dietary fat, undergoing hepatic 25-hydroxylation (primarily CYP2R1) and renal/extrarenal 1α-hydroxylation (CYP27B1) to active 1α,25(OH)2D3, with catabolism via CYP24A1 and CYP3A4 (PMIDs `18689406`, `26681795`, `35654576`). Because of adipose storage, vitamin D3 displays a slow turnover (half-life ~2 months; circulating 25(OH)D3 ~15 days; PMID `18689406`).
- **Carbocisteine (S-carboxymethyl-L-cysteine)**: A hydrophilic cysteine derivative showing linear PK without accumulation or enzyme induction in healthy volunteers dosed repeatedly (750 mg three times daily for 4 days; PMID `4039146`). Human HPLC quantification shows 10–30% excreted unchanged in 8-hour urine, 2–20% as thiodiglycolic acid, and <1% as sulfoxides (PMID `2050173`; supported by `8287066` and review `22497630`). No clinically meaningful inhibition or induction of CYP3A4, CYP2R1, CYP27B1, CYP24A1, UGT, or P-gp is established.
- **Absorption & chelation**: Distinct physicochemical profiles (hydrophilic amino-acid derivative vs lipophilic vitamin) argue against luminal chelation or competitive intestinal absorption.

### Pharmacodynamic & Safety Considerations

- **No proven synergy**: Although both compounds have been investigated separately in respiratory conditions, clinical efficacy evidence is insufficient to classify the pair as `SYNERGY`. For vitamin D, an individual participant data (IPD) meta-analysis in COPD (*Thorax* 2019, PMID `30630893`, n=469) showed no overall reduction in moderate/severe exacerbations (adjusted IRR 0.94, 95% CI 0.78–1.13), with benefit confined to severe baseline deficiency (<25 nmol/L; aIRR 0.55, 95% CI 0.36–0.84; p for interaction=0.015). An updated 2025 meta-analysis on acute respiratory infections (40 studies, n=61,589; PMID `39993397`) likewise found no statistically significant overall protection (OR 0.94, 95% CI 0.88–1.00; p=0.057). For carbocisteine, a 2025 COPD meta-analysis (4 RCTs, n=1,746; PMID `41562960`) reported fewer annual exacerbations (WMD -0.40, 95% CI -0.69 to -0.11; AE OR 1.02, 95% CI 0.76–1.37), whereas a 2025 bronchiectasis trial (*N Engl J Med*, n=288; PMID `41020514`) and the 2026 MARCH ICU trial (*N Engl J Med*, n=1,956; PMID `42267821`) found no benefit on primary endpoints.
- **Standalone safety signals (non-overlapping)**: Carbocisteine carries a clinically relevant **upper gastrointestinal bleeding** signal highlighted in the 2026 MARCH trial of critically ill ventilated patients receiving enteral carbocisteine 750 mg TID (13/965 [1.4%] vs 2/966 [0.2%]; RR 6.51, 95% CI 1.47–28.76; P=0.01; PMID `42267821`). Vitamin D3 does not cause gastric mucosal erosion, and its primary standalone toxicity is hypercalcemia at pharmacological/excess exposure (PMID `18689406`).

### Physician / Pharmacist Discussion Guidance

Because no PK/PD interaction or shared toxicity is established, **vitamin D3 + carbocisteine** is rated **NEUTRAL (severity 1/4)**. Nevertheless, concurrent use with carbocisteine (regulated as Rx in some jurisdictions and OTC in others) should be reviewed with a **physician or pharmacist**—especially in patients with peptic ulcer disease, prior GI bleeding, polypharmacy (e.g., NSAIDs, anticoagulants, or vitamin D-interacting agents such as thiazides), renal impairment, or critical illness. No personal dosing recommendations are provided; clinicians should manage each agent according to local labeling and clinical indication.

```json
{
  "id": "vitamin_d3_plus_carbocisteine",
  "pair_a": "Vitamin D3",
  "pair_b": "Carbocisteine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Carbocistéine",
  "name_en": "Vitamin D3 + Carbocisteine",
  "subtitle_fr": "Voies pharmacocinétiques et pharmacodynamiques distinctes : aucune interaction clinique connue, mais vigilance gastrique propre à la carbocistéine.",
  "subtitle_en": "Distinct pharmacokinetic and pharmacodynamic pathways: no known clinical interaction, with standalone gastric caution for carbocisteine.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement établie n’est identifiée entre la vitamine D3 (cholécalciférol) et la carbocistéine (S-carboxyméthyl-L-cystéine). Les deux agents ne partagent ni enzymes CYP majeures, ni transporteurs critiques, ni toxicité additive documentée. À l’inverse, aucun essai humain ne démontre de synergie clinique de l’association : la classification retenue est donc NEUTRAL (sévérité 1/4), et toute utilisation conjointe avec ce médicament respiratoire relève d’une validation avec le médecin ou le pharmacien.",
  "verdict_en": "No clinically established pharmacokinetic or pharmacodynamic interaction is identified between vitamin D3 (cholecalciferol) and carbocisteine (S-carboxymethyl-L-cysteine). The two agents share no major CYP enzymes, critical drug transporters, or documented additive toxicities. Conversely, no human trial demonstrates clinical synergy for the combination; accordingly, the classification is NEUTRAL (severity 1/4), and any concurrent use with this respiratory medication warrants confirmation with a physician or pharmacist.",
  "mechanism_fr": "La vitamine D3 est lipophile, absorbée avec les lipides, activée via CYP2R1 puis CYP27B1 et catabolisée par CYP24A1 et CYP3A4 (demi-vie de la 25(OH)D3 ~15 jours ; cholécalciférol ~2 mois). La carbocistéine est un dérivé hydrophile de la L-cystéine présentant une pharmacocinétique linéaire sans accumulation ni induction enzymatique chez l’humain après prises répétées. Elle est excrétée en partie inchangée dans les urines (10–30 % à 8 h) et métabolisée en acide thiodiglycolique (2–20 %), avec une sulfoxydation mineure (<1 %). Aucune chélation, interférence d’absorption lipidique ni inhibition significative de CYP3A4, CYP2R1, CYP27B1, CYP24A1, UGT ou P-gp n’est démontrée entre ces deux composés.",
  "mechanism_en": "Vitamin D3 is lipophilic, absorbed with dietary lipids, activated via CYP2R1 then CYP27B1, and catabolized by CYP24A1 and CYP3A4 (25(OH)D3 half-life ~15 days; cholecalciferol ~2 months). Carbocisteine is a hydrophilic L-cysteine derivative with linear pharmacokinetics, showing no accumulation or enzyme induction in humans after repeated dosing. It is partly excreted unchanged in urine (10–30% over 8 h) and metabolized to thiodiglycolic acid (2–20%), with negligible sulfoxidation (<1%). No chelation, impaired lipid absorption, or clinically relevant inhibition of CYP3A4, CYP2R1, CYP27B1, CYP24A1, UGT, or P-gp is established between the two agents.",
  "clinical_evidence_fr": "Aucun essai contrôlé randomisé ni étude pharmacocinétique humaine n’a évalué la paire vitamine D3 + carbocistéine. L’unique notice PubMed co-mentionnant les deux classes (PMID 22963552) est une revue générale sur les antioxydants dans la BPCO, sans analyse d’interaction. Une revue systématique des interactions médicaments–vitamine D (PMID 23307906) ne signale aucun risque avec la carbocistéine. Séparément, la vitamine D ne réduit pas globalement les exacerbations de BPCO (aIRR 0,94 ; IC 95 % 0,78–1,13 ; bénéfice seulement si 25(OH)D <25 nmol/L, aIRR 0,55 ; PMID 30630893). Pour la carbocistéine, la méta-analyse 2025 (PMID 41562960) retrouve moins d’exacerbations BPCO, mais l’essai MARCH 2026 en réanimation (PMID 42267821) note une hausse des hémorragies digestives hautes (1,4 % vs 0,2 % ; RR 6,51 ; p=0,01).",
  "clinical_evidence_en": "No randomized controlled trial or human pharmacokinetic study has evaluated vitamin D3 combined with carbocisteine. The sole PubMed hit co-mentioning both classes (PMID 22963552) is a broad COPD antioxidant review without interaction testing, and a systematic review of drug–vitamin D interactions (PMID 23307906) reports no carbocisteine alert. Separately, vitamin D did not significantly lower overall COPD exacerbations (aIRR 0.94; 95% CI 0.78–1.13; benefit only at 25(OH)D <25 nmol/L, aIRR 0.55; PMID 30630893). For carbocisteine, a 2025 COPD meta-analysis (PMID 41562960) showed fewer exacerbations, whereas the 2026 MARCH ICU trial (PMID 42267821) reported increased clinically important upper GI bleeding (1.4% vs 0.2%; RR 6.51; p=0.01).",
  "guidance_fr": "En l’absence d’interaction documentée, aucune contre-indication ni espacement particulier n’est généralement requis sur le plan mécanistique, mais la prise concomitante d’un médicament respiratoire comme la carbocistéine doit toujours être discutée avec le médecin ou le pharmacien (selon le statut Rx/OTC local et le terrain clinique). Les précautions restent propres à chaque agent : prudence digestive avec la carbocistéine (antécédent d’ulcère gastro-duodénal, saignement digestif, soins critiques), et surveillance éventuelle du bilan phosphocalcique ou de la 25(OH)D en cas de supplémentation prolongée en vitamine D3. Consulter un médecin devant toute douleur épigastrique ou signe de saignement (méléna, hématémèse).",
  "guidance_en": "Given the absence of a documented interaction, no specific contraindication or dose separation is mechanistically required; however, concurrent use with a respiratory medication such as carbocisteine should always be discussed with a physician or pharmacist (depending on local Rx/OTC status and clinical context). Precautions remain agent-specific: gastrointestinal caution with carbocisteine (history of peptic ulcer, GI bleeding, or critical illness), and monitoring of serum calcium or 25(OH)D when appropriate during prolonged vitamin D3 use. Seek prompt medical review for epigastric pain or signs of GI bleeding (melena, hematemesis).",
  "pmids": [
    "22963552",
    "22497630",
    "2050173",
    "4039146",
    "23307906",
    "18689406",
    "30630893",
    "42267821"
  ],
  "refs": [
    {
      "label": "Mitchell & Steventon, Drug Metab Rev 2012 (PMID 22497630)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22497630/"
    },
    {
      "label": "Brockmöller et al., Eur J Clin Pharmacol 1991 (PMID 2050173)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2050173/"
    },
    {
      "label": "Arzneimittelforschung 1985 — Carbocisteine PK (PMID 4039146)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/4039146/"
    },
    {
      "label": "Robien et al., Nutr Clin Pract 2013 (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Jolliffe et al., Thorax 2019 (PMID 30630893)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30630893/"
    },
    {
      "label": "Connolly et al., N Engl J Med 2026 (PMID 42267821)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42267821/"
    }
  ]
}
```