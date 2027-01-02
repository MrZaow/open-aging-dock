<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_topical_ivermectin_1_cream_rosacea | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Topical Ivermectin 1% Cream (Rosacea)

**Classification:** `NEUTRAL` — **Severity:** `1/4` (benign; no clinically significant interaction identified and no proven therapeutic synergy)

### 1. Direct Human Clinical Evidence
Targeted NCBI PubMed screening found **no direct clinical trials, pharmacokinetic DDI studies, or case reports** evaluating oral vitamin D3 (cholecalciferol) combined with topical ivermectin 1% cream in rosacea. PubMed citations co-mentioning both agents involve **oral** ivermectin within multimodal COVID-19 regimens and do not apply to topical dermatologic therapy.

### 2. Pharmacokinetic Evaluation (CYP3A4, P-gp, Absorption)
- **Ivermectin disposition:** Ivermectin is metabolized mainly by **CYP3A4** (minor CYP3A5 and CYP2C9 contributions) and effluxed by **P-glycoprotein (P-gp / ABCB1)** at low concentrations, with MRP1–3 contributing at higher micromolar levels (Rendic 2021, PMID 33719007).
- **Vitamin D3 → CYP3A4:** Active vitamin D (calcitriol) activates VDR to induce CYP3A4 transcription, predominantly in intestinal enterocytes. In humans, oral vitamin D (800 IU/day for 6 weeks) lowered plasma concentrations of the oral CYP3A4 substrate **atorvastatin** and its active metabolites (Schwartz 2009, PMID 18754003), and higher serum vitamin D correlated inversely with dose-adjusted levels of **aripiprazole** and **quetiapine** (n = 80; Gaebler 2022, PMID 35380747).
- **Low relevance for topical 1% cream:** Facial ivermectin 1% cream acts locally with very low systemic absorption, bypasses intestinal first-pass CYP3A4 metabolism, and exhibits no plasma accumulation (FDA Soolantra label, 2014). Intestinal CYP3A4 induction by vitamin D3 is therefore unlikely to meaningfully reduce cutaneous efficacy.
- **Topical ivermectin → Vitamin D3:** In vitro CYP inhibition IC50 values start at ≥ 5.3 µM (Rendic 2021, PMID 33719007), and labeling reports neither CYP inhibition nor induction at therapeutic concentrations. Systemic exposure from topical 1% cream sits well below these thresholds, making altered vitamin D3 metabolism or calcium homeostasis implausible.

### 3. Pharmacodynamic Evaluation & Rosacea Context
- **Topical ivermectin:** Once-daily 1% cream is clinically established for inflammatory lesions of rosacea with favorable local tolerability (Cardwell 2016, PMID 27051311).
- **Vitamin D in rosacea (conflicting, no synergy proven):**
  - *Inverse risk signal:* In UK Biobank (n = 370,209) with two-sample Mendelian randomization (Mao 2023, PMID 37686836), serum 25(OH)D > 50 nmol/L vs < 25 nmol/L tracked lower incident rosacea risk (HR 0.81, 95% CI 0.70–0.94; MR HR 0.77/SD, 95% CI 0.63–0.93).
  - *Opposite signal:* A case-control study (60 vs 60; Akdogan 2019, PMID 30246390) found slightly higher median 25(OH)D3 in rosacea cases (12.9 vs 10.5 ng/mL, P < 0.001) and associations with VDR SNPs (ApaI, TaqI, Cdx2); both groups showed low absolute levels.
  - *Review:* Algarin et al. (2024, PMID 38695936) concluded that vitamin D outcomes in rosacea vary across studies. Because UV-driven cutaneous vitamin D signaling also intersects with cathelicidin LL-37 pathways, oral supplementation should not be assumed synergistic with ivermectin absent randomized trials.

### 4. Practical Guidance (Physician/Pharmacist Discussion Only)
- Combining standard oral OTC vitamin D3 with prescribed topical ivermectin 1% cream raises no established contraindication, bleeding, electrolyte, renal, hepatic, or routine adjustment concern. Frame any individual decision strictly through physician or pharmacist discussion (not personal dosing advice).
- Disclose concomitant strong oral CYP3A4/P-gp inhibitors or inducers, severe hepatic impairment, or extensively compromised facial skin barrier; do not extrapolate topical safety to **oral** ivermectin.
- Do not replace prescribed rosacea therapy with supplements, and avoid excessive UV exposure (a rosacea trigger) to raise vitamin D status.
- Separate prescription **topical** vitamin D analogues (e.g., calcipotriene) pose distinct facial irritation risks and require dermatologist oversight.

```json
{
  "id": "vitamin_d3_plus_topical_ivermectin_1_cream_rosacea",
  "pair_a": "Vitamin D3",
  "pair_b": "Topical ivermectin 1% (cream, rosacea)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Ivermectine topique 1 % (crème, rosacée)",
  "name_en": "Vitamin D3 + Topical ivermectin 1% (cream, rosacea)",
  "subtitle_fr": "Aucune interaction pharmacocinétique cliniquement significative ni synergie clinique prouvée (usage cutané à faible absorption systémique)",
  "subtitle_en": "No clinically significant pharmacokinetic interaction or proven clinical synergy (low systemic absorption topical route)",
  "verdict_fr": "Interaction jugée neutre (sévérité 1/4). Aucune étude clinique humaine n’a évalué directement l’association vitamine D3 orale et ivermectine topique 1 % crème dans la rosacée. Compte tenu du passage systémique minimal de la crème cutanée (qui contourne le premier passage intestinal), le risque d’interaction pharmacocinétique pertinente apparaît négligeable, sans preuve non plus de synergie thérapeutique. Toute association complément–médicament sur ordonnance reste à valider avec un médecin ou pharmacien.",
  "verdict_en": "Interaction classified as neutral (severity 1/4). No human clinical study has directly evaluated oral vitamin D3 alongside topical ivermectin 1% cream for rosacea. Because facial cream application results in minimal systemic exposure and bypasses intestinal first-pass metabolism, the risk of a clinically relevant pharmacokinetic interaction appears negligible, and no clinical synergy is proven. Any combination of a supplement with a prescription drug should still be confirmed with a physician or pharmacist.",
  "mechanism_fr": "L’ivermectine est principalement métabolisée par le CYP3A4 (avec contribution mineure de CYP3A5 et CYP2C9) et transportée par la glycoprotéine P (P-gp/ABCB1). Le calcitriol (vitamine D3 active) peut induire la transcription du CYP3A4 via le récepteur VDR, surtout dans l’intestin, réduisant l’exposition de certains substrats oraux. Toutefois, la crème d’ivermectine 1 % agit localement avec une absorption systémique très faible et sans accumulation, limitant fortement tout impact d’une induction intestinale. Inversement, les concentrations plasmatiques cutanées restent bien inférieures aux seuils inhibiteurs in vitro (IC50 ≥ 5,3 µM) des CYP et transporteurs, sans effet attendu sur le métabolisme de la vitamine D3. Sur le plan pharmacodynamique, le lien vitamine D–cathélicidine LL-37 dans la rosacée n’implique pas de synergie démontrée avec l’ivermectine.",
  "mechanism_en": "Ivermectin is primarily metabolized by CYP3A4 (with minor CYP3A5 and CYP2C9 contribution) and transported by P-glycoprotein (P-gp/ABCB1). Active vitamin D3 (calcitriol) can induce CYP3A4 transcription via the vitamin D receptor (VDR), predominantly in the intestine, reducing exposure to certain oral substrates. However, topical ivermectin 1% cream acts locally on facial skin with very low systemic plasma levels and no accumulation, markedly limiting relevance of intestinal induction. Conversely, systemic exposure after topical use sits far below in vitro CYP/transporter inhibitory concentrations (IC50 ≥ 5.3 µM) and is not expected to alter vitamin D3 metabolism or calcium balance. Pharmacodynamically, vitamin D signaling intersects with cathelicidin LL-37 innate immunity in rosacea, but no additive or synergistic effect with topical ivermectin has been established.",
  "clinical_evidence_fr": "Aucun essai clinique direct ne teste vitamine D3 orale + ivermectine crème 1 % dans la rosacée (les références PubMed co-citant les deux portent sur des protocoles oraux COVID-19). Indirectement, la vitamine D réduit les taux plasmatiques d’atorvastatine (Schwartz 2009) et corrèle négativement avec des antipsychotiques CYP3A4 (Gaebler 2022), sans extrapolation à un topique cutané. L’ivermectine 1 % est établie avec une bonne tolérance locale (Cardwell 2016). Les données vitamine D/rosacée divergent : l’UK Biobank (n = 370 209, Mao 2023) associe 25(OH)D > 50 nmol/L à un moindre risque incident (HR 0,81 ; MR HR 0,77), tandis que l’étude cas-témoins d’Akdogan (2019, 60 vs 60) note un taux légèrement plus élevé chez les patients (12,9 vs 10,5 ng/mL). La revue d’Algarin (2024) conclut à des résultats hétérogènes.",
  "clinical_evidence_en": "No direct clinical trial evaluates oral vitamin D3 plus topical ivermectin 1% cream in rosacea (PubMed hits co-mentioning both concern oral COVID-19 regimens). Indirectly, vitamin D lowered atorvastatin concentrations (Schwartz 2009) and correlated inversely with CYP3A4 antipsychotics (Gaebler 2022), which does not extrapolate to low-absorption facial creams. Topical ivermectin 1% is established with favorable local safety (Cardwell 2016). Vitamin D rosacea data conflict: the UK Biobank cohort and MR study (n = 370,209; Mao 2023) linked 25(OH)D >50 nmol/L to lower incident risk (HR 0.81; MR HR 0.77), whereas Akdogan (2019; 60 vs 60) found slightly higher median 25(OH)D3 in cases (12.9 vs 10.5 ng/mL). Algarin (2024) reports variable outcomes across studies.",
  "guidance_fr": "Approche réservée à la discussion avec votre médecin ou pharmacien (aucun conseil de dosage personnalisé). D’après les données disponibles, la vitamine D3 orale et l’ivermectine topique 1 % ne présentent pas de contre-indication ni de besoin d’ajustement de principe. Signalez toutefois au clinicien tout traitement oral inhibiteur ou inducteur puissant du CYP3A4/P-gp, une insuffisance hépatique sévère ou une barrière cutanée très altérée, et ne transposez pas cette tolérance à l’ivermectine orale. Ne substituez pas des compléments au traitement prescrit et évitez l’exposition solaire excessive (déclencheur de poussées de rosacée) pour obtenir de la vitamine D. Si un analogue topique de la vitamine D (ex. calcipotriol) était envisagé sur le visage, un avis dermatologique s’impose vu le risque d’irritation.",
  "guidance_en": "For physician or pharmacist discussion only (not personalized dosing advice). Based on available evidence, oral vitamin D3 supplementation alongside prescribed topical ivermectin 1% cream raises no principled contraindication or routine dose-adjustment need. Still, inform your clinician about concomitant oral strong CYP3A4/P-gp inhibitors or inducers, severe hepatic impairment, or extensively compromised facial skin barrier, and never extrapolate topical safety to oral ivermectin products. Do not substitute supplements for prescribed rosacea therapy, and avoid seeking vitamin D through excessive UV exposure, a well-known rosacea flare trigger. If a separate prescription topical vitamin D analogue (e.g., calcipotriene) is ever considered on facial skin, consult a dermatologist because irritation risks differ substantially from oral vitamin D3.",
  "pmids": [
    "33719007",
    "27051311",
    "37686836",
    "30246390",
    "38695936",
    "18754003",
    "35380747"
  ],
  "refs": [
    {
      "label": "Rendic 2021 - Ivermectin CYP3A4 & P-gp review (PMID 33719007)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33719007/"
    },
    {
      "label": "Cardwell 2016 - Topical ivermectin 1% in rosacea (PMID 27051311)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27051311/"
    },
    {
      "label": "Mao 2023 - UK Biobank & MR vitamin D rosacea (PMID 37686836)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37686836/"
    },
    {
      "label": "Akdogan 2019 - Serum 25(OH)D3 & VDR SNPs in rosacea (PMID 30246390)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30246390/"
    },
    {
      "label": "Schwartz 2009 - Vitamin D & atorvastatin levels (PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "FDA Label - Soolantra (ivermectin) 1% cream (2014)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2014/206255lbl.pdf"
    }
  ]
}
```