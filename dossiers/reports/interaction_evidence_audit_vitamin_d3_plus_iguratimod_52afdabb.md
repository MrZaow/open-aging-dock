<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_iguratimod | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Clinical Verdict
- **Classification**: `NEUTRAL` — **Severity `1/4`** (no documented direct PK/PD interaction; no proven clinical synergy).
- **Evidence Gap**: No dedicated randomized controlled trial (RCT) or formal pharmacokinetic drug-drug interaction (DDI) study evaluates cholecalciferol (vitamin D3) co-administered with iguratimod (T-614, a synthetic DMARD approved in Japan and China).
- **Core Clinical Takeaway**: At standard nutritional intakes, no metabolic antagonism or additive toxicity is established between these agents. Because iguratimod is a prescription DMARD requiring hepatic monitoring and co-medication screening, any supplementation choice should be reviewed with a physician or pharmacist.

### Pharmacokinetic Assessment
- **Iguratimod Metabolic/DDI Profile**: Its principal established enzymatic DDI risk is direct competitive inhibition of **CYP2C9** (prompting Japan's May 2013 blue-letter safety advisory with warfarin). In human liver microsomes, iguratimod inhibited S-warfarin 7-hydroxylation with IC50 14.1 µM and Ki 6.74 µM (recombinant CYP2C9.1 IC50 10.8 µM, Ki 4.23 µM; CYP2C9.3 IC50 20.1 µM, Ki 14.2 µM), without metabolism-dependent inhibition (PMID 25757926).
- **Vitamin D3 Pathway**: Cholecalciferol relies on hepatic 25-hydroxylation and renal 1α-hydroxylation for activation, with catabolism via 24-hydroxylase (PMID 30294301). No in vitro or human study shows a CYP2C9-mediated clearance conflict with cholecalciferol.
- **Hepatic Context**: Iguratimod can elevate transaminases and rarely cause severe drug-induced liver injury (updated RUCAM score 9 in a Sjögren's syndrome case; PMID 30143001). All-case post-marketing surveillance in Japan found that safety measures targeting warfarin co-administration and liver dysfunction lowered estimated mean ADR rates to 0.73 (95% CI 0.59–0.90) and 0.72 (95% CI 0.55–0.94), respectively (PMID 34329291).

### Pharmacodynamic & Bone-Metabolism Evidence
- **Only Study Measuring Both Exposures**: A 52-week post-hoc analysis of RCT NCT02839941 in 43 kidney transplant recipients (27 with vascular calcification scans) assessed adjuvant iguratimod 25 mg twice daily added to triple immunosuppression. Iguratimod lowered bone turnover markers—osteocalcin (p=0.010), BALP (p=0.015), NTx (p=0.007), CTx (p=0.012)—and thoracic aortic calcification (p=0.036; coronary p=0.080), while **serum calcium, phosphorus, 25-hydroxyvitamin D, iPTH, and BMD did not differ significantly** versus controls (PMID 37905940).
- **Why Not `SYNERGY`?**: Iguratimod alone (vs methotrexate alone) improves lumbar-spine BMD in rheumatoid arthritis (24 RCTs, n=2,439; MD 0.12, 95% CI 0.04–0.20, p=0.002; OPG +180.36 pg/mL; RANKL -10.65 pmol/L; β-CTx -0.18 pg/mL; PMID 35936067), yet no factorial RCT tests additive clinical benefit from cholecalciferol plus iguratimod. Vitamin D RCT meta-analyses in RA are inconsistent: a dose-response meta-analysis (11 RCTs, n=3,049) reported lower pain-VAS (WMD -1.30, p=0.01), DAS28-CRP (WMD -0.58, p<0.0001), and DAS28-ESR (WMD -0.58, p=0.0001) with high heterogeneity and >100 µg/day vs <100 µg/day differing only on CRP (p<0.05) (PMID 37437898), whereas an earlier review (8 vitamin D RA RCTs) found no reduction in DAS28, pain, or flares (PMID 33396851).

### Safety & Monitoring (Physician/Pharmacist Discussion Only)
- **Avoid Unsupervised High-Dose Vitamin D3**: Exogenous vitamin D toxicity causes severe hypercalcemia, typically with serum 25(OH)D >150 ng/mL (375 nmol/L), from prolonged excessive intake or dysregulated hydroxylation (PMID 30294301). Extra caution applies with calcium supplements, active vitamin D analogs, or kidney disease.
- **DMARD Baseline Vigilance**: Maintain physician-directed liver enzyme monitoring and medication reconciliation (especially warfarin/anticoagulants and hepatotoxic DMARDs) when discussing any OTC supplement alongside iguratimod.
- **FR Summary**: Aucune interaction directe prouvée entre vitamine D3 et iguratimod (NEUTRE, sévérité 1/4), ni synergie établie par essai dédié ; toute supplémentation reste à valider avec le médecin ou le pharmacien dans le cadre du suivi hépatique et médicamenteux de l'iguratimod.

### Key Limitations
- No dedicated human DDI or factorial RA trial tests vitamin D3 + iguratimod together.
- PMID 37905940 is a small post-hoc analysis (n=43) in kidney transplant recipients rather than RA.
- All cited PMIDs (37905940, 35936067, 25757926, 34329291, 30143001, 37437898, 33396851, 30294301) were verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi`.

```json
{
  "id": "vitamin_d3_plus_iguratimod",
  "pair_a": "Vitamin D3",
  "pair_b": "Iguratimod",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Iguratimod",
  "name_en": "Vitamin D3 + Iguratimod",
  "subtitle_fr": "Aucune interaction documentée ; surveillance hépatique et phosphocalcique du traitement de fond",
  "subtitle_en": "No documented interaction; routine hepatic and mineral monitoring of the Rx DMARD applies",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe n'est documentée chez l'humain entre la vitamine D3 (cholécalciférol) et l'iguratimod (DMARD synthétique autorisé au Japon et en Chine). La combinaison est classée NEUTRE (sévérité 1/4) aux apports nutritionnels courants : ni conflit avéré ni synergie clinique démontrée par essai randomisé dédié. Un avis médical ou pharmaceutique reste indispensable compte tenu du suivi hépatique et médicamenteux propre à l'iguratimod.",
  "verdict_en": "No direct pharmacokinetic or pharmacodynamic interaction is documented in humans between vitamin D3 (cholecalciferol) and iguratimod (a synthetic DMARD approved in Japan and China). The pairing is classified as NEUTRAL (severity 1/4) at standard nutritional intakes: neither a confirmed conflict nor clinical synergy proven by a dedicated randomized trial. Physician or pharmacist review remains essential given iguratimod's own hepatic and drug-interaction monitoring requirements.",
  "mechanism_fr": "Le risque documenté d'interaction enzymatique de l'iguratimod concerne une inhibition directe et compétitive du CYP2C9 (mise en garde japonaise vis-à-vis de la S-warfarine : IC50 14,1 µM et Ki 6,74 µM sur microsomes hépatiques humains ; PMID 25757926), sans effet décrit sur le métabolisme de la vitamine D3. Le cholécalciférol est activé par 25-hydroxylation hépatique et 1α-hydroxylation rénale, puis catabolisé par la 24-hydroxylase (PMID 30294301). Sur le plan pharmacodynamique, les deux agents modulent le remodelage osseux par des voies distinctes : l'iguratimod augmente l'ostéoprotégérine et abaisse RANKL et β-CTx dans la polyarthrite rhumatoïde (PMID 35936067), mais sans synergie testée avec le cholécalciférol chez l'humain. Théoriquement, une atteinte hépatique sévère sous iguratimod (PMID 30143001) justifierait une réévaluation médicale du statut vitaminique D.",
  "mechanism_en": "Iguratimod's established enzymatic interaction liability is direct competitive inhibition of CYP2C9 (Japanese safety advisory with S-warfarin: IC50 14.1 µM and Ki 6.74 µM in human liver microsomes; PMID 25757926), with no reported effect on vitamin D3 clearance. Cholecalciferol undergoes hepatic 25-hydroxylation and renal 1α-hydroxylation, followed by 24-hydroxylase catabolism (PMID 30294301). Pharmacodynamically, both agents influence bone turnover via distinct pathways: iguratimod increases osteoprotegerin and lowers RANKL and β-CTx in rheumatoid arthritis (PMID 35936067), yet no human study confirms additive or synergistic benefit with cholecalciferol. Theoretically, clinically significant iguratimod-associated liver injury (PMID 30143001) would warrant clinician reassessment of vitamin D status and handling.",
  "clinical_evidence_fr": "Aucun essai randomisé ni étude d'interaction dédiée n'évalue l'association vitamine D3 + iguratimod. La seule étude PubMed mesurant simultanément la 25-hydroxyvitamine D sous iguratimod (25 mg deux fois/jour, 52 semaines, post-hoc de NCT02839941 chez 43 greffés rénaux) retrouve une baisse des marqueurs de remodelage osseux (ostéocalcine p=0,010, BALP p=0,015, NTx p=0,007, CTx p=0,012) mais aucune différence significative de calcium, phosphore, iPTH, DMO ni 25(OH)D (PMID 37905940). Dans la polyarthrite rhumatoïde, l'iguratimod améliore la DMO lombaire (24 ECR, n=2 439, DM +0,12, p=0,002 ; PMID 35936067). Pour la vitamine D seule, les méta-analyses divergent : baisse modeste de la douleur et du DAS28-CRP/ESR avec forte hétérogénéité (11 ECR, n=3 049 ; PMID 37437898), mais absence d'effet sur l'activité ou les poussées dans une revue antérieure (PMID 33396851).",
  "clinical_evidence_en": "No dedicated randomized trial or drug-interaction study has tested vitamin D3 combined with iguratimod. The sole PubMed study measuring serum 25-hydroxyvitamin D during iguratimod therapy (25 mg twice daily for 52 weeks, post-hoc analysis of NCT02839941 in 43 kidney transplant recipients) found reduced bone turnover markers (osteocalcin p=0.010, BALP p=0.015, NTx p=0.007, CTx p=0.012) with no significant difference in serum calcium, phosphorus, iPTH, BMD, or 25(OH)D (PMID 37905940). In rheumatoid arthritis, iguratimod improves lumbar-spine BMD (24 RCTs, n=2,439, MD +0.12, p=0.002; PMID 35936067). For vitamin D alone, meta-analyses are mixed: modest reductions in pain-VAS and DAS28-CRP/ESR amid high heterogeneity (11 RCTs, n=3,049; PMID 37437898), versus no significant effect on disease activity or flares in an earlier review (PMID 33396851).",
  "guidance_fr": "Ne modifiez jamais un traitement prescrit par iguratimod et ne débutez pas de supplémentation en vitamine D3 à forte dose sans l'accord de votre rhumatologue, médecin ou pharmacien. L'absence d'interaction directe connue ne dispense pas du suivi biologique de référence de l'iguratimod, notamment le bilan hépatique régulier (risque rare de lésion hépatique médicamenteuse ; PMID 30143001, 34329291) et la vigilance sur les traitements associés comme la warfarine (PMID 25757926, 34329291). Discutez d'un dosage de la 25(OH)D avant toute complémentation ciblée, surtout en cas d'insuffisance rénale ou de prise concomitante de calcium ou d'analogues actifs de la vitamine D, afin d'éviter toute hypercalcémie toxique (25(OH)D >150 ng/mL ; PMID 30294301). Ce contenu est purement informatif et ne constitue pas une prescription.",
  "guidance_en": "Never alter prescribed iguratimod therapy or initiate high-dose vitamin D3 supplementation without consulting your rheumatologist, physician, or pharmacist. The absence of a known direct interaction does not replace iguratimod's standard safety monitoring, particularly regular liver function testing (rare drug-induced liver injury risk; PMID 30143001, 34329291) and review of concomitant drugs such as warfarin (PMID 25757926, 34329291). Discuss baseline 25(OH)D testing before targeted supplementation—especially with kidney disease, calcium supplements, or active vitamin D analogs—to avoid hypercalcemia and toxicity (typically 25(OH)D >150 ng/mL; PMID 30294301). This summary is educational only and is not personal dosing advice.",
  "pmids": [
    "37905940",
    "35936067",
    "25757926",
    "34329291",
    "30143001",
    "37437898",
    "33396851",
    "30294301"
  ],
  "refs": [
    {
      "label": "PubMed 37905940 — Iguratimod, 25(OH)D & bone markers (Ren Fail, 2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37905940/"
    },
    {
      "label": "PubMed 35936067 — Iguratimod & bone metabolism meta-analysis (Int J Clin Pract, 2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35936067/"
    },
    {
      "label": "PubMed 25757926 — Iguratimod CYP2C9 inhibition & warfarin (Biol Pharm Bull, 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25757926/"
    },
    {
      "label": "PubMed 34329291 — Iguratimod all-case safety surveillance (PLoS One, 2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34329291/"
    },
    {
      "label": "PubMed 37437898 — Vitamin D in RA RCT meta-analysis (Nutr Rev, 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37437898/"
    },
    {
      "label": "PubMed 30294301 — Vitamin D toxicity clinical perspective (Front Endocrinol, 2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30294301/"
    }
  ]
}
```