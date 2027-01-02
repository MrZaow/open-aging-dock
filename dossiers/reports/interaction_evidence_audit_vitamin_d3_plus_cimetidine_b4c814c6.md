<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_cimetidine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Vitamin D3 × Cimetidine (OTC×Rx)

## Classification
- **Verdict / interaction_type:** `CAUTION`
- **Severity:** `1 / 4` (minor, reversible pharmacokinetic interaction; limited clinical consequence in short-term routine use)
- **Regulatory & clinical context:** Cimetidine is a histamine H2-receptor antagonist (prescription-only in many European jurisdictions and higher-dose indications; lower doses OTC in some regions). Guidance below is strictly for discussion with a physician or pharmacist.

## Pharmacokinetic & Pharmacodynamic Mechanisms
1. **Inhibition of hepatic 25-hydroxylation (primary mechanism):** Cholecalciferol (vitamin D3) requires hepatic 25-hydroxylation—predominantly via CYP2R1 (most important 25-hydroxylase), alongside secondary CYP enzymes—to form circulating 25-hydroxyvitamin D [25(OH)D] (PMID 26681795). Cimetidine is a broad, weak reversible inhibitor of hepatic cytochrome P450 mixed-function oxidases. In rat liver homogenates (Bengoa et al., 1984; PMID 6481217), cimetidine suppressed vitamin D 25-hydroxylase activity to 75%, 65%, and 55% of control at 3, 6, and 10 mmol/L in vitro, and by 22% in vivo after intraperitoneal dosing (120 mg/kg). Note that quantitative inhibition constants (Ki/IC50) for purified human CYP2R1 or CYP27A1 are not established in clinical literature; in vitro rat concentrations are supraphysiologic relative to human plasma levels.
2. **Short-term 1,25(OH)2D stability:** Conversion of 25(OH)D to hormonally active 1,25-dihydroxyvitamin D [1,25(OH)2D] occurs in the kidney and appeared unaffected during short-term cimetidine exposure in humans (PMID 2253823).
3. **Gastric acid & intestinal absorption:** Unlike protein-bound vitamin B12, cholecalciferol is fat-soluble and absorbed via micellar solubilization requiring dietary fat and bile acids rather than gastric acid. Even dietary calcium absorption remained intact after high-dose cimetidine in healthy adults (Bo-Linn et al., 1984; PMID 6707197).
4. **Pharmacodynamic profile:** No clinically documented additive toxicity (bleeding, serotonin excess, electrolyte imbalance, or hepatotoxicity) exists between vitamin D3 and cimetidine.

## Human Clinical Evidence
- **Odes et al., *Digestion* 1990 (PMID 2253823):** In 9 adult patients receiving oral cimetidine 400 mg twice daily for 4 weeks during the winter-to-summer transition, the expected seasonal increase in serum 25(OH)D did not occur during treatment and rose significantly 1 month after cessation. Serum 24,25(OH)2D, 1,25(OH)2D, albumin, total calcium, phosphorus, and alkaline phosphatase remained unchanged and within normal limits. Limitations: very small sample size (n=9), open-label design, short 4-week duration, and endogenous seasonal UV synthesis rather than oral cholecalciferol supplementation.
- **Kennedy et al., *Cancers (Basel)* 2013 (PMID 24216707):** Systematic review examining vitamin D pharmacokinetics with oncology pharmaceuticals; reported that the half-life of 25(OH)D3 and/or 1,25(OH)2D3 was impacted by cimetidine (alongside drugs such as rosuvastatin and prednisone), while explicitly noting that further interactions with vitamin D3 have not been studied.
- **Adachi et al., *Calcif Tissue Int* 1998 (PMID 9504949):** Cross-sectional DXA assessment of 33 patients taking H2-receptor antagonists (cimetidine, ranitidine, or famotidine) for >2 years showed mean age- and sex-matched lumbar BMD of 97.0% overall (98.6% in the cimetidine subgroup), with no significant relationship between drug type or duration (<5 vs ≥5 years) and BMD. Indirect reassurance regarding long-term skeletal outcomes, though small and non-randomized.
- **Older/polypharmacy context:** Kupisz-Urbańska et al., *Nutrients* 2021 (PMID 33920130) emphasize that CYP-mediated drug–vitamin D interactions are most relevant in older adults with comorbidities and polypharmacy, where limited trial data do not exclude subtle clinical effects.
- **Preclinical note:** Pre-fetched avian (poultry) studies were reviewed and excluded from core human conclusions due to low translational relevance; they likewise showed transient 25(OH)D3 changes only at high experimental doses.

## Clinical Guidance (Physician/Pharmacist Discussion Only)
- **Routine short-term use:** Usually low risk; patients should not alter prescribed cimetidine or start/stop supplements on their own.
- **Long-term therapy or high-risk groups:** Discuss with a physician or pharmacist whether periodic serum 25(OH)D monitoring is appropriate—especially during prolonged or higher-dose cimetidine use, older age, baseline vitamin D deficiency, hepatic/renal impairment, or metabolic bone disease—and whether alternative acid-suppressing options with less CYP inhibition might be relevant to review medically.

```json
{
  "id": "vitamin_d3_plus_cimetidine",
  "pair_a": "Vitamin D3",
  "pair_b": "Cimetidine",
  "interaction_type": "CAUTION",
  "severity": 1,
  "name_fr": "Vitamine D3 + Cimétidine",
  "name_en": "Vitamin D3 + Cimetidine",
  "subtitle_fr": "Prudence pharmacocinétique mineure : inhibition hépatique réversible de la 25-hydroxylation",
  "subtitle_en": "Minor pharmacokinetic caution: reversible inhibition of hepatic 25-hydroxylation",
  "verdict_fr": "Prudence mineure (sévérité 1/4) : la cimétidine peut freiner de façon réversible la conversion hépatique de la vitamine D en 25(OH)D, sans impact démontré sur la forme active 1,25(OH)2D ni sur la calcémie à court terme. L'effet clinique reste limité chez la plupart des adultes en usage bref ; à discuter avec un médecin ou un pharmacien en cas de traitement prolongé.",
  "verdict_en": "Minor caution (severity 1/4): cimetidine may reversibly blunt hepatic conversion of vitamin D into 25(OH)D, with no demonstrated short-term impact on active 1,25(OH)2D or serum calcium. Clinical impact appears limited for most adults during brief use; discuss with a physician or pharmacist for prolonged therapy.",
  "mechanism_fr": "Le cholécalciférol (vitamine D3) subit une 25-hydroxylation hépatique médiée principalement par CYP2R1 (PMID 26681795). Inhibiteur large mais faible et réversible des cytochromes P450 hépatiques, la cimétidine a réduit l'activité de la 25-hydroxylase chez le rat (de 25 à 45 % in vitro à concentrations supraphysiologiques, et de 22 % in vivo ; PMID 6481217). Le 1,25(OH)2D sérique a paru préservé à court terme chez l'humain (PMID 2253823). Liposoluble, la vitamine D3 dépend des sels biliaires plutôt que de l'acidité gastrique, et la cimétidine n'altère pas l'absorption alimentaire du calcium (PMID 6707197).",
  "mechanism_en": "Cholecalciferol (vitamin D3) undergoes hepatic 25-hydroxylation primarily via CYP2R1 (PMID 26681795). As a broad, weak reversible inhibitor of hepatic cytochrome P450 enzymes, cimetidine reduced rat hepatic 25-hydroxylase activity (25–45% in vitro at supraphysiologic levels and 22% in vivo; PMID 6481217). Serum active 1,25(OH)2D appeared unaffected during short-term human exposure (PMID 2253823). Because vitamin D3 is fat-soluble and relies on bile acids rather than gastric acid, absorption is unlikely to be impaired, and dietary calcium absorption was intact (PMID 6707197).",
  "clinical_evidence_fr": "Preuves humaines limitées et anciennes. Chez 9 adultes traités 4 semaines par cimétidine (400 mg ×2/j), la hausse saisonnière attendue du 25(OH)D a été absente puis a repris 1 mois après l'arrêt, tandis que le 24,25(OH)2D, le 1,25(OH)2D, le calcium, le phosphore et les phosphatases alcalines sont restés normaux (Odes et al., 1990 ; PMID 2253823). Une revue systématique note un effet de la cimétidine sur la demi-vie du 25(OH)D3 et/ou du 1,25(OH)2D3, sans étude dédiée avec la vitamine D3 orale (PMID 24216707). À long terme (>2 ans), la densité minérale osseuse sous anti-H2 était préservée (PMID 9504949).",
  "clinical_evidence_en": "Human evidence is sparse and dated. In 9 adults taking cimetidine (400 mg twice daily for 4 weeks), the expected seasonal rise in serum 25(OH)D was absent during treatment and resumed 1 month after stopping, while 24,25(OH)2D, 1,25(OH)2D, calcium, phosphorus, and alkaline phosphatase remained normal (Odes et al., 1990; PMID 2253823). A systematic review notes that cimetidine impacted the half-life of 25(OH)D3 and/or 1,25(OH)2D3, while further interactions with vitamin D3 remain unstudied (PMID 24216707). In 33 chronic H2RA users (>2 years), lumbar BMD was preserved (PMID 9504949).",
  "guidance_fr": "Avis médical ou pharmaceutique requis : ne modifiez jamais un traitement prescrit par cimétidine et ne débutez pas d'ajustement posologique de votre propre initiative. Discutez avec votre médecin ou votre pharmacien de l'utilité d'un suivi du 25(OH)D en cas de prise prolongée, de doses élevées, d'âge avancé, de carence initiale, d'insuffisance hépatique ou rénale, ou de fragilité osseuse (PMID 33920130). Ils pourront également évaluer, si nécessaire, l'intérêt clinique d'un autre traitement anti-acide présentant moins d'interactions enzymatiques.",
  "guidance_en": "Physician or pharmacist discussion only: never alter prescribed cimetidine or self-adjust vitamin D dosing independently. Discuss with a physician or pharmacist whether periodic serum 25(OH)D monitoring makes sense during prolonged or higher-dose therapy, older age, baseline deficiency, hepatic or renal impairment, or metabolic bone disease (PMID 33920130). If clinically warranted, a clinician can also review whether an alternative acid-suppressing agent with lower CYP inhibition potential is appropriate.",
  "pmids": [
    "2253823",
    "6481217",
    "24216707",
    "9504949",
    "6707197",
    "26681795",
    "33920130"
  ],
  "refs": [
    {
      "label": "Odes HS et al., Digestion 1990 (PMID 2253823) - Cimetidine and hepatic vitamin D metabolism in humans",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2253823/"
    },
    {
      "label": "Bengoa JM et al., J Lab Clin Med 1984 (PMID 6481217) - Hepatic vitamin D 25-hydroxylase inhibition",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6481217/"
    },
    {
      "label": "Kennedy DA et al., Cancers 2013 (PMID 24216707) - Vitamin D pharmacokinetics and drug review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24216707/"
    },
    {
      "label": "Adachi Y et al., Calcif Tissue Int 1998 (PMID 9504949) - BMD in chronic H2-receptor antagonist users",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9504949/"
    },
    {
      "label": "Christakos S et al., Physiol Rev 2016 (PMID 26681795) - CYP2R1 and vitamin D metabolism",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26681795/"
    },
    {
      "label": "Kupisz-Urbanska M et al., Nutrients 2021 (PMID 33920130) - Vitamin D drug interactions in older adults",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33920130/"
    }
  ]
}
```