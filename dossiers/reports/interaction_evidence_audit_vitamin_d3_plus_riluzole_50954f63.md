<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_riluzole | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Riluzole

### Verdict & Classification
- **Classification:** `NEUTRAL` (Severity: `1/4`)
- **Context:** OTC × Rx (neurodegenerative care / ALS). Vitamin D3 supplementation is frequently considered in ALS to address high baseline deficiency rates, while riluzole is standard prescription therapy.
- **Clinical framing:** Educational pharmacology synthesis only. All decisions regarding riluzole or vitamin D3 supplementation require discussion with the prescribing neurologist, physician, or pharmacist.

### 1. Pharmacokinetic (PK) Assessment
- **Hepatic metabolism (non-overlapping):** Riluzole is cleared mainly via hepatic **CYP1A2** (with extra-hepatic **CYP1A1** contribution) and **glucuronidation** (PMID 17852022, PMID 18098330). In ALS patients, Ajroud-Driss et al. (2007; n=32) observed wide interindividual variability (mean peak 202 ± 111 ng/mL, trough 54.3 ± 37.5 ng/mL) without significant association across tested CYP1A1/CYP1A2 SNPs; van Kan et al. (2008; n=14 confirmed glucuronide, n=131 genotyped) confirmed in vivo riluzole-glucuronide formation unrelated to `UGT1A1*28`. Cholecalciferol relies on separate hydroxylase pathways and has no established clinically relevant CYP1A2, CYP1A1, or UGT inhibition/induction liability.
- **Practical food-effect nuance:** Oral riluzole has ~60% bioavailability, Tmax 1.0–1.5 h, and reaches steady state within 5 days (Le Liboux et al., 1997; PMID 9549636). Crucially, a **high-fat meal** lowers riluzole Cmax from **387 to 216 ng/mL (−44%)**, reduces AUC from **1,269 to 1,047 ng·h/mL (−17.5%)**, and delays Tmax from 0.8 h to 2 h. Because fat-soluble vitamin D3 is commonly taken with a fat-containing meal, co-ingesting riluzole with that same meal would reduce drug exposure. This reflects a drug–food interaction rather than a direct vitamin D3–riluzole molecular interaction.

### 2. Pharmacodynamic (PD) & Safety Assessment
- **No direct additive toxicity:** Riluzole carries recognized risks of transient serum aminotransferase elevations and rare clinically apparent drug-induced liver injury requiring routine baseline and serial liver-enzyme monitoring (LiverTox, PMID 31644225). Vitamin D3 does not share an established hepatotoxicity risk at nutritional replacement levels, though unsupervised excess dosing carries hypercalcemia risk.
- **Why not `SYNERGY`?** Preclinical reviews note CNS vitamin D receptor expression, reduced glutamate excitotoxicity in vitro, and functional preservation in G93A ALS mice, raising the hypothesis of complementarity with antiglutamatergic riluzole (Gianforcaro & Hamadeh, 2014; PMID 24428861). However, human clinical data have not confirmed disease-modifying synergy.

### 3. Human Clinical Evidence Summary
- **Karam et al. (2013; PMID 23815870):** Observational study of 37 consecutive ALS patients (81% with 25(OH)D <30 ng/mL; 43% <20 ng/mL). Twenty patients took 2,000 IU/day; median 25(OH)D rose from 18.5 to 31.0 ng/mL at 6 months. Adjusted ALSFRS-R decline was smaller at 9 months (p=0.02), though non-significant at 3 or 6 months, with no vitamin D-attributed side effects reported. Observational design limits causal inference.
- **Trojsi et al. (2020; PMID 31197218):** Randomized trial in 48 ALS patients (34 deficient <20 ng/mL, 14 insufficient 20–29 ng/mL; 33 evaluated at 6 months) comparing 50,000, 75,000, and 100,000 IU/month cholecalciferol. Higher doses increased serum 25(OH)D more than 50,000 IU/month, but ANCOVA showed **no significant effect** on ALSFRS-R or upper motor neuron scores (p>0.05).
- **Lanznaster et al. (2020; PMID 32849187):** Systematic review and meta-analysis (13 studies: 12 observational, 1 clinical trial). ALS patients had slightly lower 25(OH)D than controls (mean difference −6 ng/mL, 95% CI [−10.8; −1.3]) with unadjusted confounders. Supplementation outcomes were discordant (two small improvements, two deleterious ALSFRS-R effects, one very small limited trial). Authors concluded vitamin D should be offered to prevent deficiency-related complications, not as a proven ALS therapy.

### 4. Key Discussion Points for Physician / Pharmacist
- Do not start, adjust, or stop prescription riluzole without specialist guidance.
- Ask whether serum 25(OH)D (and calcium if supplementing) should be checked to target safe deficiency correction rather than unsupervised high doses.
- Preserve fasting administration for riluzole by separating it from meals containing fat taken alongside vitamin D3.
- Continue mandatory liver-function test monitoring during riluzole therapy.

*Limitations:* No dedicated PK drug–drug interaction trial specifically quantifies riluzole exposure with and without cholecalciferol; the `NEUTRAL` classification reflects absence of known direct interaction pathways alongside unconfirmed clinical synergy.

```json
{
  "id": "vitamin_d3_plus_riluzole",
  "pair_a": "Vitamin D3",
  "pair_b": "Riluzole",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Riluzole",
  "name_en": "Vitamin D3 + Riluzole",
  "subtitle_fr": "Aucune interaction pharmacologique directe documentée ; synergie clinique SLA non confirmée, précaution pratique sur la prise à jeun du riluzole.",
  "subtitle_en": "No documented direct pharmacological interaction; ALS clinical synergy unconfirmed, with a practical fasting-meal timing note for riluzole.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) sur le plan pharmacologique : aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement significative n'est documentée entre la vitamine D3 (cholécalciférol) et le riluzole. Bien que des hypothèses précliniques évoquent une complémentarité neuroprotectrice dans la sclérose latérale amyotrophique (SLA), les essais et méta-analyses chez l'humain ne confirment pas de synergie sur l'évolution motrice. La supplémentation en vitamine D3 vise surtout à prévenir les complications liées à la carence, fréquente dans la SLA, sous suivi médical. La principale nuance pratique concerne le moment des prises : le riluzole doit rester séparé d'un repas riche en graisses utilisé pour absorber la vitamine D3.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4) pharmacologically: no clinically significant direct pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and riluzole. Although preclinical hypotheses propose complementary neuroprotection in amyotrophic lateral sclerosis (ALS), human trials and meta-analyses do not confirm synergy on motor progression. Vitamin D3 supplementation primarily aims to prevent complications of deficiency, which is common in ALS, under clinician oversight. The main practical nuance is administration timing: riluzole should be kept separate from a fat-containing meal used to absorb vitamin D3.",
  "mechanism_fr": "Le riluzole est principalement métabolisé par voie hépatique via le CYP1A2 (avec contribution du CYP1A1 extra-hépatique) et par glucuronoconjugaison, avec une forte variabilité interindividuelle des concentrations plasmatiques. Le cholécalciférol est hydroxylé par d'autres enzymes (voie des 25- et 1α-hydroxylases) et n'exerce pas d'inhibition ni d'induction cliniquement établie du CYP1A2, du CYP1A1 ou des voies de glucuronoconjugaison. En revanche, l'absorption du riluzole est sensible aux lipides : un repas riche en graisses abaisse sa Cmax de 44 % et son ASC de 17,5 % (retard du tmax de 0,8 h à 2 h). Si la vitamine D3 liposoluble est prise avec un repas gras, la co-ingestion simultanée du riluzole risque donc de réduire l'exposition au médicament. Aucune toxicité additive hépatique ou neuromusculaire directe n'est établie entre les deux molécules.",
  "mechanism_en": "Riluzole undergoes hepatic clearance primarily via CYP1A2 (with extra-hepatic CYP1A1 contribution) and glucuronidation, driving wide interindividual variability in plasma exposure. Cholecalciferol is activated through distinct hydroxylase pathways and has no established clinically relevant inhibition or induction of CYP1A2, CYP1A1, or glucuronidation. However, riluzole absorption is sensitive to dietary fat: a high-fat meal lowers Cmax by 44% and AUC by 17.5%, delaying tmax from 0.8 h to 2 h. If fat-soluble vitamin D3 is taken alongside a fatty meal, co-ingesting riluzole at the same time can blunt drug exposure. No direct additive hepatic or neuromuscular toxicity between the two agents has been established.",
  "clinical_evidence_fr": "Aucun essai pharmacocinétique dédié n'a évalué directement la paire vitamine D3 + riluzole chez l'humain. Les preuves proviennent de cohortes et d'essais dans la SLA où le statut vitaminique D est souvent abaissé. Dans une étude observationnelle (Karam 2013, n=37 ; 81 % <30 ng/mL), 20 patients prenant 2 000 UI/j ont présenté un déclin ALSFRS-R moindre à 9 mois (p=0,02), non significatif à 3 ou 6 mois, sans effet indésirable attribué à la vitamine D. En revanche, un essai randomisé (Trojsi 2020, n=48, 33 analysés à 6 mois) comparant 50 000, 75 000 et 100 000 UI/mois n'a montré aucun effet sur l'ALSFRS-R ni les scores du motoneurone supérieur (p>0,05). Une méta-analyse (Lanznaster 2020, 13 études) juge les données discordantes et insuffisantes pour un rôle thérapeutique direct, malgré des résultats précliniques encourageants (Gianforcaro 2014).",
  "clinical_evidence_en": "No dedicated human pharmacokinetic trial has directly evaluated the vitamin D3 + riluzole pair. Available evidence comes from ALS cohorts and trials where low vitamin D status is common. In an observational study (Karam 2013, n=37; 81% <30 ng/mL), 20 patients taking 2,000 IU/day showed slower ALSFRS-R decline at 9 months (p=0.02), non-significant at 3 or 6 months, with no vitamin D-attributed side effects. Conversely, a randomized trial (Trojsi 2020, n=48, 33 analyzed at 6 months) comparing 50,000, 75,000, and 100,000 IU/month found no effect on ALSFRS-R or upper motor neuron scores (p>0.05). A systematic review and meta-analysis (Lanznaster 2020, 13 studies) found supplementation data discordant and insufficient for ALS therapy, despite encouraging preclinical hypotheses (Gianforcaro 2014).",
  "guidance_fr": "Information éducative uniquement — toute décision concernant le riluzole (médicament sur ordonnance) ou une supplémentation en vitamine D3 doit être discutée avec le neurologue, le médecin prescripteur ou le pharmacien. En pratique : ne pas modifier ni interrompre le riluzole sans avis médical ; évoquer un dosage sanguin de 25(OH)D (et de la calcémie si une supplémentation est envisagée) afin de corriger une éventuelle carence sans excès ; éviter les fortes doses non encadrées exposant à une hypercalcémie ; respecter la prise à jeun recommandée pour le riluzole en l'espaçant du repas pris avec la vitamine D3 ; poursuivre la surveillance hépatique régulière des transaminases imposée par le traitement par riluzole.",
  "guidance_en": "Educational information only — any decision regarding prescription riluzole or vitamin D3 supplementation should be discussed with the prescribing neurologist, physician, or pharmacist. In practice: do not adjust or stop riluzole without medical advice; discuss baseline serum 25(OH)D testing (and calcium monitoring if supplementing) to correct deficiency safely without excess; avoid unsupervised high doses that risk hypercalcemia; preserve fasting administration requirements for riluzole by separating it from any fat-containing meal taken with vitamin D3; and maintain routine liver-enzyme monitoring required during riluzole therapy.",
  "pmids": [
    "32849187",
    "31197218",
    "23815870",
    "24428861",
    "9549636",
    "17852022",
    "18098330",
    "31644225"
  ],
  "refs": [
    {
      "label": "Lanznaster et al., Front Neurol 2020 — Vitamin D in ALS meta-analysis (PMID 32849187)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32849187/"
    },
    {
      "label": "Trojsi et al., Eur J Clin Nutr 2020 — Cholecalciferol RCT in ALS (PMID 31197218)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31197218/"
    },
    {
      "label": "Karam et al., J Clin Neurosci 2013 — Vitamin D supplementation in ALS (PMID 23815870)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23815870/"
    },
    {
      "label": "Le Liboux et al., J Clin Pharmacol 1997 — Riluzole PK & food effect (PMID 9549636)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9549636/"
    },
    {
      "label": "Ajroud-Driss et al., ALS 2007 — Riluzole CYP1A1/2 metabolism (PMID 17852022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17852022/"
    },
    {
      "label": "LiverTox (NIDDK) — Riluzole hepatotoxicity monograph (PMID 31644225)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31644225/"
    }
  ]
}
```