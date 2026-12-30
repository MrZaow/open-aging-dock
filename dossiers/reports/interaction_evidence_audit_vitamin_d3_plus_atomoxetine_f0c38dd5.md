<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_atomoxetine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Atomoxetine (OTC×Rx)

### 1. Verdict & Classification
- **Classification**: `NEUTRAL` — **Severity `1/4`** (no established clinically meaningful pharmacokinetic or pharmacodynamic interaction).
- **Framing**: Atomoxetine is a prescription-only nonstimulant ADHD medication; all decisions regarding treatment or adjunctive supplementation require **physician or pharmacist discussion**.

### 2. Pharmacokinetic Evaluation (Metabolism, Binding, Absorption)
- **Atomoxetine**: Demonstrates rapid oral absorption (63–94% absolute bioavailability), peak plasma concentration at 1–2 h, ~99% plasma albumin binding, and predominant clearance via **CYP2D6** aromatic ring 4-hydroxylation followed by glucuronidation (Sauer et al., 2005, PMID 15910008), with a secondary **CYP2C19** contribution (Yu et al., 2016, PMID 26859445). CYP2D6 poor metabolizers show ~10-fold higher steady-state exposure and prolonged half-life (21.6 h vs 5.2 h; CPIC guideline, Brown et al., 2019, PMID 30801677). Crucially, atomoxetine **does not inhibit or induce CYP enzymes** at therapeutic doses (PMID 15910008).
- **Vitamin D3 (cholecalciferol)**: Activated by hepatic 25-hydroxylation and renal 1α-hydroxylation via sterol hydroxylases and inactivated by **CYP24A1** (Jones et al., 2014, PMID 23564710). Although active calcitriol regulates intestinal CYP3A4 via VDR in experimental models, an in vivo human phenotyping study (n=116) found **no association between plasma vitamin D3 and CYP3A4 metabolic activity** (Antunes et al., 2015, PMID 25853922). No clinical evidence indicates that vitamin D3 inhibits or induces **CYP2D6** or **CYP2C19**, alters albumin binding, or interferes with atomoxetine gastrointestinal absorption.

### 3. Pharmacodynamic & Safety Evaluation
- **No overlapping adverse-effect pathways**: No additive cardiovascular, hepatic, serotonergic, bleeding, or renal/electrolyte risk is documented for standard vitamin D3 co-administration with atomoxetine.
- **Independent vitamin D risk**: Hypercalcemia occurs only with excessive/unmonitored vitamin D intake, independent of atomoxetine. Atomoxetine's primary safety considerations (e.g., boxed warning for suicidal ideation in youth, CYP2D6 poor-metabolizer exposure or strong CYP2D6 inhibitor co-use, cardiovascular/hepatic monitoring per prescribing label) are unaffected by physiologic vitamin D3 status.

### 4. Clinical Evidence Review (Why NEUTRAL, Not SYNERGY)
- **Direct pair evidence (confounded, observational)**: Cai & Liu (2026, *Am J Transl Res*, PMID 42491065) retrospectively analyzed 367 children with ADHD receiving behavioral education + atomoxetine (n=180) vs added **vitamin D + DHA** (n=187) for 3 months. The nutritional intervention group showed lower ADHD-RS-IV and CGI-S scores, a higher total effective rate (94.49% vs 82.95%, P=0.004), and a lower adverse reaction rate (4.72% vs 13.18%, P=0.018); baseline 25(OH)D < 14.26 ng/mL and ferritin < 19.61 ng/mL were independent predictors of poorer efficacy. Because the design was **retrospective** and **DHA was co-administered**, the isolated effect of vitamin D3 cannot be determined.
- **Indirect ADHD RCT evidence**: A systematic review and meta-analysis of 4 RCTs (n=256 children; Gan et al., 2019, PMID 31368773) found small improvements in ADHD total, inattention, hyperactivity, and behavior scores with vitamin D adjunctive to **methylphenidate**—not atomoxetine—graded **low to very low certainty**, and explicitly highlighted the need for RCTs combining vitamin D with other ADHD medications.

### 5. Clinical Guidance Summary
- Consult the **prescribing physician or pharmacist** before initiating, adjusting, or stopping vitamin D3 alongside atomoxetine.
- No evidence-based dosing separation is required for standard supplemental vitamin D3 with atomoxetine.
- Consider serum 25(OH)D evaluation under medical supervision rather than empirical high-dose supplementation, and disclose all concomitant agents—especially **strong CYP2D6 inhibitors** (which markedly increase atomoxetine exposure).

```json
{
  "id": "vitamin_d3_plus_atomoxetine",
  "pair_a": "Vitamin D3",
  "pair_b": "Atomoxetine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Atomoxétine",
  "name_en": "Vitamin D3 + Atomoxetine",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique établie ; intérêt d'adjuvant encore non démontré par ECR dédié",
  "subtitle_en": "No established pharmacokinetic or pharmacodynamic interaction; adjunctive ADHD benefit unproven in dedicated RCTs",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune interaction pharmacocinétique ni pharmacodynamique cliniquement pertinente n'est documentée entre la vitamine D3 (cholécalciférol) et l'atomoxétine. Les voies enzymatiques principales diffèrent nettement et aucun signal de toxicité additive n'est rapporté. À l'inverse, l'hypothèse d'un bénéfice clinique synergique spécifique à cette paire n'est pas encore démontrée par un essai randomisé contrôlé dédié. Toute co-prescription ou supplémentation doit être validée avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): no clinically relevant pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and atomoxetine. Their primary metabolic pathways are distinct and no additive toxicity signal has been reported. Conversely, a synergistic clinical benefit specific to this pair has not yet been demonstrated in a dedicated randomized controlled trial. Any concomitant supplementation should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "L'atomoxétine (inhibiteur sélectif du transporteur de la noradrénaline, liée à ~99 % à l'albumine, biodisponibilité orale 63–94 %) est principalement métabolisée par le CYP2D6 en 4-hydroxyatomoxétine glucuroconjuguée, avec une contribution mineure du CYP2C19. Elle n'inhibe ni n'induit les enzymes CYP aux doses usuelles. La vitamine D3 est activée par des hydroxylases stéroliques hépatiques (25-hydroxylation) et rénales (1α-hydroxylation) puis catabolisée par le CYP24A1. Bien que le récepteur VDR module le CYP3A4 intestinal dans des modèles expérimentaux, les données humaines n'associent pas le statut en vitamine D3 à l'activité du CYP3A4, et aucune inhibition ou induction du CYP2D6 ou du CYP2C19 n'est établie. Aucun chevauchement pharmacodynamique cardiovasculaire, hépatique ou sérotoninergique n'est attendu.",
  "mechanism_en": "Atomoxetine (a selective norepinephrine transporter inhibitor, ~99% albumin-bound, 63–94% oral bioavailability) is metabolized predominantly by CYP2D6 to 4-hydroxyatomoxetine (subsequently glucuronidated), with a minor CYP2C19 contribution, and does not inhibit or induce CYP enzymes at therapeutic doses. Vitamin D3 undergoes hepatic 25-hydroxylation and renal 1α-hydroxylation via sterol hydroxylases and catabolism via CYP24A1. Although VDR signaling can regulate intestinal CYP3A4 in experimental models, human data show no association between vitamin D3 status and in vivo CYP3A4 metabolic activity, and no CYP2D6 or CYP2C19 inhibition or induction is established. No overlapping cardiovascular, hepatic, or serotonergic pharmacodynamic mechanism is expected.",
  "clinical_evidence_fr": "Aucun essai randomisé contrôlé (ECR) n'a évalué l'ajout isolé de vitamine D3 à l'atomoxétine. La seule étude humaine directe identifiée (Cai & Liu, 2026 ; PMID 42491065) est une cohorte rétrospective de 367 enfants TDAH comparant atomoxétine seule (n=180) à atomoxétine + vitamine D + DHA (n=187) sur 3 mois : elle rapporte un taux de réponse plus élevé (94,49 % vs 82,95 %, P=0,004) et moins d'effets indésirables (4,72 % vs 13,18 %, P=0,018), avec une 25(OH)D initiale < 14,26 ng/mL associée à une moindre réponse. Toutefois, son design rétrospectif et la co-administration de DHA empêchent d'isoler l'effet de la vitamine D3. Une méta-analyse de 4 ECR (n=256 ; PMID 31368773) a observé un petit gain symptomatique avec la vitamine D en adjuvant du méthylphénidate — et non de l'atomoxétine — avec une certitude faible à très faible.",
  "clinical_evidence_en": "No randomized controlled trial (RCT) has isolated vitamin D3 added specifically to atomoxetine. The sole direct human study identified (Cai & Liu, 2026; PMID 42491065) is a retrospective cohort of 367 children with ADHD comparing atomoxetine plus behavioral education (n=180) versus added vitamin D plus DHA (n=187) over 3 months: it reported a higher total effective rate (94.49% vs 82.95%, P=0.004) and fewer adverse reactions (4.72% vs 13.18%, P=0.018), with baseline 25(OH)D < 14.26 ng/mL predicting poorer efficacy. However, retrospective design and co-administered DHA prevent causal attribution to vitamin D3 alone. A meta-analysis of 4 RCTs (n=256; PMID 31368773) found modest ADHD symptom improvements only with methylphenidate—not atomoxetine—at low to very low GRADE certainty.",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien indispensable avant toute prise, ajustement ou arrêt d'atomoxétine ou de supplémentation en vitamine D3. D'un point de vue pharmacologique, la co-administration standard ne soulève pas d'alerte d'interaction connue et aucun espacement de prise spécifique n'est requis sur la base des données actuelles. Si une carence en vitamine D est suspectée, demander un avis médical et un dosage biologique de la 25(OH)D plutôt que recourir à des doses élevées non encadrées (risque d'hypercalcémie lié à l'excès chronique de vitamine D, indépendant de l'atomoxétine). Signaler au prescripteur tout autre médicament ou complément, notamment les inhibiteurs puissants du CYP2D6 qui augmentent fortement l'exposition à l'atomoxétine.",
  "guidance_en": "Discuss any initiation, change, or discontinuation of vitamin D3 supplementation or atomoxetine with the prescribing physician or pharmacist. Pharmacologically, standard co-administration raises no known interaction alert and requires no specific dosing separation based on current evidence. If vitamin D deficiency is suspected, consult a clinician regarding serum 25(OH)D testing rather than taking high unmonitored doses (chronic excess vitamin D carries an independent hypercalcemia risk unrelated to atomoxetine). Always disclose all concurrent medications and supplements to the prescriber, particularly strong CYP2D6 inhibitors that markedly elevate atomoxetine exposure.",
  "pmids": [
    "42491065",
    "31368773",
    "15910008",
    "26859445",
    "30801677",
    "23564710",
    "25853922"
  ],
  "refs": [
    {
      "label": "Cai & Liu (2026) — Vitamin D + DHA with atomoxetine in ADHD (retrospective)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42491065/"
    },
    {
      "label": "Gan et al. (2019) — Vitamin D RCT meta-analysis in ADHD (methylphenidate)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31368773/"
    },
    {
      "label": "Sauer et al. (2005) — Clinical pharmacokinetics of atomoxetine",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15910008/"
    },
    {
      "label": "Brown et al. (2019) — CPIC CYP2D6 & atomoxetine guideline",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30801677/"
    },
    {
      "label": "Antunes et al. (2015) — Vitamin D3 status and CYP3A4 activity in humans",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25853922/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```