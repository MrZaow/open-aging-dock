<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_ezetimibe | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Interaction Evidence Audit: Vitamin D3 (Cholecalciferol) + Ezetimibe

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (benign; no clinically established interaction)
**Context:** OTC × Rx (physician/pharmacist discussion framing only for prescription ezetimibe)

### 1. Pharmacokinetic & Transporter Evaluation
- **Metabolism (no clash):** Ezetimibe undergoes >80% intestinal and hepatic UGT glucuronidation to active ezetimibe-glucuronide with enterohepatic recycling (half-life ~22 h; ~78% fecal excretion) and negligible CYP450 interaction (PMID:15871634). Cholecalciferol uses CYP2R1/CYP27A1, CYP27B1, and CYP24A1/CYP3A4. No clinically relevant CYP/UGT/P-gp interaction is established.
- **Intestinal transport overlap:** Cell and ex vivo work shows cholecalciferol uptake partly involves cholesterol transporters—**SR-BI, CD36, and NPC1L1** (ezetimibe’s target)—and ezetimibe-glucuronide reduces uptake in Caco-2 and NPC1L1-transfected HEK cells, though acute in vivo mouse inhibition was non-significant (PMID:21280209). Hydroxylated forms (25-hydroxyvitamin D3, 1α-hydroxyvitamin D3) appear **NPC1L1-independent** in Caco-2 TC7 cells (PMID:29065536).
- **Contrast with vitamin K:** NPC1L1 blockade demonstrably impairs vitamin K absorption and potentiated warfarin in >85% of evaluated warfarin-treated patients (PMID:25696002). This clinical effect has not been reproduced for vitamin D at human ezetimibe doses, likely due to SR-BI/CD36 and passive diffusion redundancy.

### 2. Clinical & Preclinical Evidence Summary
- **FDA Zetia (ezetimibe) label (Organon LLC, DailyMed):** Reports *"no clinically meaningful effect on the plasma concentrations of the fat-soluble vitamins A, D, and E (in a trial of 113 patients)"* and no impairment of adrenocortical steroid hormone production (n = 118).
- **Direct human RCT (PMID:26208795, *Bone* 2015, NCT02234544):** Double-blind, placebo-controlled trial in 51 young adults (82.3% baseline 25(OH)D <20 ng/mL). Ezetimibe 10 mg/day or placebo for 5 days preceded a single 50,000 IU oral cholecalciferol dose with a 15 g-fat meal. At day 19, adjusted mean (SD) 25(OH)D change was **8.7 (3.7)** vs **10.0 (3.8) ng/mL** (*p* = 0.26); PTH, calcium, and albumin were similar. *Limits:* short exposure, single bolus, young cohort.
- **Confounded comparator trial (PMID:23288870, *J Cardiovasc Pharmacol Ther* 2013):** 3-month PROBE study (n = 50, baseline 25(OH)D ~6.7–6.8 ng/mL). Simvastatin/ezetimibe 10/10 mg raised 25(OH)D **+36.7%** (6.8 → 9.3 ng/mL, *p* = 0.000) vs simvastatin 40 mg **+79.1%** (6.7 → 12.0 ng/mL, *p* = 0.008; between-group *p* = 0.04) with equal LDL-C lowering. *Limit:* confounded by 10 mg vs 40 mg simvastatin (no ezetimibe monotherapy arm).
- **Mendelian randomization (PMID:35349717, *J Nutr* 2022):** Lipid GWAS instruments (n = 188,577 European-descent individuals) showed **no lower serum vitamin D** from genetically proxied *NPC1L1* inhibition (*PCSK9* inhibition raised vitamin D).
- **Preclinical long-term signal (PMID:31682937, *J Steroid Biochem Mol Biol* 2020):** Six-week study in 30 male mice given 25 μg/kg deuterated vitamin D3-d3 plus supratherapeutic ezetimibe (50 or 100 mg/kg diet). Deuterated D3 fell in serum (−62%), liver (−79%), kidney (−54%), adipose (−55%), and muscle (−41%; all *p* < 0.001), yet serum deuterated 25(OH)D3 paradoxically **increased** at 100 mg/kg (*p* < 0.05) without hydroxylase protein changes.

### 3. Clinical Guidance & Safety Framing
- Discuss any questions regarding prescription **ezetimibe** or **vitamin D3** supplementation with a **physician or pharmacist** (no personal dosing advice).
- Current human evidence supports **no contraindication**, **no dosing separation**, and **no routine dose adjustment** for ezetimibe plus cholecalciferol.
- In documented deficiency, long-term supplementation, or fat-malabsorption disorders, routine periodic 25(OH)D monitoring by the clinician is reasonable.
- **Class distinction:** Unlike ezetimibe, **bile acid sequestrants** (e.g., cholestyramine) reduce bioavailability of both ezetimibe and fat-soluble vitamins and require pharmacist-guided spacing (PMID:15871634).

```json
{
  "id": "vitamin_d3_plus_ezetimibe",
  "pair_a": "Vitamin D3",
  "pair_b": "Ezetimibe",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Ézétimibe",
  "name_en": "Vitamin D3 + Ezetimibe",
  "subtitle_fr": "Aucune interaction clinique significative démontrée entre le cholécalciférol et l’ézétimibe",
  "subtitle_en": "No clinically significant interaction established between cholecalciferol and ezetimibe",
  "verdict_fr": "Association jugée neutre en pratique clinique (sévérité 1/4). L’étiquetage FDA de l’ézétimibe rapporte l’absence d’effet cliniquement significatif sur les concentrations plasmatiques de vitamine D (n = 113), et un essai randomisé en double aveugle chez l’humain n’a pas montré de baisse significative de la réponse en 25(OH)D après une dose unique de cholécalciférol. Des données précliniques sur NPC1L1 justifient toutefois un suivi biologique habituel avec le médecin lors d’une supplémentation au long cours.",
  "verdict_en": "Classified as clinically neutral (severity 1/4). Official FDA ezetimibe labeling reports no clinically meaningful effect on plasma vitamin D concentrations (n = 113), and a double-blind human RCT found no statistically significant reduction in the 25(OH)D response after a single oral cholecalciferol dose. Preclinical NPC1L1 findings warrant noting routine follow-up of vitamin D status with a physician during long-term supplementation, rather than avoiding the combination.",
  "mechanism_fr": "Sur le plan pharmacocinétique, l’ézétimibe est glucuronoconjugué à plus de 80 % (UGT) en un métabolite actif recyclé par voie entérohépatique (demi-vie ~22 h) sans interaction notable avec les enzymes CYP450 impliquées dans l’activation et la clairance de la vitamine D3 (CYP2R1, CYP27A1, CYP27B1, CYP24A1, CYP3A4). En revanche, au niveau intestinal, des études cellulaires montrent que le cholécalciférol emprunte partiellement le transporteur stérolique NPC1L1 (cible de l’ézétimibe), en plus de SR-BI et CD36 — contrairement à la 25(OH)D3 hydroxylée, indépendante de NPC1L1. Contrairement à la vitamine K (où NPC1L1 module l’effet de la warfarine), ce recouvrement partiel ne semble pas suffire à bloquer cliniquement l’absorption globale de la vitamine D aux doses thérapeutiques humaines.",
  "mechanism_en": "Pharmacokinetically, ezetimibe undergoes extensive (>80%) UGT glucuronidation to an active metabolite with enterohepatic recycling (half-life ~22 h) and minimal CYP450 involvement, avoiding metabolic clashes with vitamin D3 hydroxylases/catabolism (CYP2R1, CYP27A1, CYP27B1, CYP24A1, CYP3A4). At the intestinal brush border, however, in vitro studies show that cholecalciferol partly uses cholesterol transporters—SR-BI, CD36, and NPC1L1 (ezetimibe’s target)—whereas hydroxylated 25(OH)D3 is NPC1L1-independent. Unlike vitamin K (where NPC1L1 blockade potentiates warfarin), this partial transport overlap appears insufficient at clinical human doses to cause meaningful vitamin D malabsorption.",
  "clinical_evidence_fr": "L’étiquetage FDA (Zetia) ne rapporte aucun effet cliniquement significatif sur les vitamines liposolubles A, D et E (n = 113). Dans un essai randomisé en double aveugle (NCT02234544, n = 51 jeunes adultes), l’ézétimibe 10 mg/j pendant 5 jours n’a pas modifié la hausse de 25(OH)D 14 jours après 50 000 UI de cholécalciférol (+8,7 ± 3,7 vs +10,0 ± 3,8 ng/mL ; p = 0,26), ni la PTH ou la calcémie. Une randomisation mendélienne (GWAS lipides, n = 188 577) n’associe pas l’inhibition génétique de NPC1L1 à une baisse de vitamine D sérique. À l’inverse, un essai ouvert PROBE de 3 mois (n = 50) note une hausse moindre de 25(OH)D sous simvastatine/ézétimibe 10/10 mg (+36,7 %) que sous simvastatine 40 mg (+79,1 %, p = 0,04), biaisée par la dose de statine. Chez la souris (6 semaines, 50–100 mg/kg), l’ézétimibe réduit le D3 deutéré tissulaire mais élève le 25(OH)D3 sérique à 100 mg/kg.",
  "clinical_evidence_en": "FDA Zetia labeling documents no clinically meaningful effect on plasma fat-soluble vitamins A, D, and E (113-patient trial). In a double-blind, placebo-controlled RCT (NCT02234544, n = 51 young adults), ezetimibe 10 mg/day for 5 days did not significantly alter the 14-day serum 25(OH)D rise after a single 50,000 IU cholecalciferol dose (+8.7 ± 3.7 vs +10.0 ± 3.8 ng/mL; p = 0.26), with unchanged PTH, calcium, and albumin. A Mendelian randomization study (n = 188,577 lipid GWAS) found no link between genetically proxied NPC1L1 inhibition and lower serum vitamin D. By contrast, a 3-month PROBE trial (n = 50) showed a smaller 25(OH)D rise with simvastatin/ezetimibe 10/10 mg (+36.7%) than simvastatin 40 mg (+79.1%; p = 0.04), heavily confounded by differing statin doses. A 6-week mouse study (50–100 mg/kg diet) lowered tissue deuterated D3 while paradoxically raising serum 25(OH)D3 at 100 mg/kg.",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien recommandée pour tout ajustement de traitement prescrit (ézétimibe) ou de supplémentation en vitamine D3. Sur la base des données actuelles, aucune contre-indication, aucun espacement de prise ni aucune réduction de dose n’est requis entre l’ézétimibe et le cholécalciférol. En cas de traitement prolongé, de carence documentée ou de malabsorption lipidique, le médecin peut simplement vérifier l’évolution de la 25(OH)D sérique selon le suivi habituel. Précision importante : si une résine chélatrice des acides biliaires (ex. colestyramine) est co-prescrite, celle-ci diminue réellement l’absorption de l’ézétimibe et des vitamines liposolubles ; un avis pharmaceutique est alors indispensable. Ne jamais modifier un hypolipémiant prescrit sans avis médical.",
  "guidance_en": "Discuss any questions about prescription ezetimibe or vitamin D3 supplementation with a physician or pharmacist; no personal dosing changes should be made independently. Current evidence supports no contraindication, no mandatory dosing separation, and no routine dose adjustment between ezetimibe and cholecalciferol. In patients with documented deficiency, fat-malabsorption disorders, or long-term supplementation, clinicians may simply monitor serum 25(OH)D as part of standard care. Note the class distinction: if a bile acid sequestrant (such as cholestyramine) is also prescribed, it does impair absorption of both ezetimibe and fat-soluble vitamins and requires pharmacist-guided spacing. Never alter prescribed lipid-lowering therapy without consulting the prescribing physician.",
  "pmids": [
    "26208795",
    "23288870",
    "31682937",
    "21280209",
    "29065536",
    "35349717",
    "15871634",
    "25696002"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label — Zetia (ezetimibe), Organon LLC",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=174e45e0-45bb-48b7-9e60-8f6cfc1d22bb"
    },
    {
      "label": "PubMed 26208795 — Ezetimibe & 50,000 IU Vitamin D3 RCT (Bone, 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26208795/"
    },
    {
      "label": "PubMed 23288870 — Simvastatin/Ezetimibe vs Simvastatin 40 mg on 25(OH)D (2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23288870/"
    },
    {
      "label": "PubMed 31682937 — Long-term Ezetimibe & Deuterated Vitamin D3 in Mice (2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31682937/"
    },
    {
      "label": "PubMed 21280209 — Cholesterol Transporters in Vitamin D Uptake (2011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21280209/"
    },
    {
      "label": "PubMed 15871634 — Ezetimibe PK, Metabolism & DDIs Review (2005)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15871634/"
    }
  ]
}
```