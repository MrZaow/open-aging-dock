<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_low_dose_aspirin_healthy_primary_prevention | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Pharmacological Audit: Vitamin D3 + Low-Dose Aspirin (Healthy Primary Prevention)

**Classification:** `CAUTION` | **Severity:** `2/4` (driven by unindicated primary-prevention aspirin risk, *not* a direct vitamin D3–aspirin drug interaction).

### 1. Direct Drug–Supplement Interaction (Null)
- **Pharmacokinetics:** Vitamin D3 (cholecalciferol) is a fat-soluble secosteroid absorbed via dietary lipids and bile salts, converted sequentially by hepatic 25-hydroxylases (e.g., CYP2R1/CYP27A1) and renal CYP27B1, and catabolized primarily via CYP24A1. Low-dose aspirin (acetylsalicylic acid, ≤100 mg/d) is rapidly absorbed in the upper GI tract, deacetylated by esterases to salicylic acid, conjugated via UGT1A6/glycine, and cleared renally. They share **no clinically relevant CYP, P-gp, UGT, chelation, or plasma protein-binding interaction**. The NIH Office of Dietary Supplements Vitamin D Health Professional Fact Sheet does not list aspirin as an interacting medication.
- **Pharmacodynamics & Bleeding:** Aspirin irreversibly acetylates Ser529 on platelet COX-1, blocking thromboxane A2 synthesis for the platelet lifespan (7–10 days). Vitamin D3 signals via the nuclear vitamin D receptor (VDR) to regulate calcium homeostasis, bone mineralization, and immune transcription; it is **distinct from vitamin K** and exhibits no clinically relevant antiplatelet or anticoagulant activity. Adding vitamin D3 does not potentiate aspirin-induced bleeding.

### 2. Human Clinical Evidence Summary
- **Combined RCT evidence (no synergy):** The only direct human trial evaluating vitamin D pathway therapy combined with low-dose aspirin (`PMID 26404953`, *Gastroenterology* 2016) randomized patients with prior colorectal adenomas to calcitriol 0.5 μg + aspirin 75 mg + calcium carbonate 1250 mg daily (n=209) vs placebo (n=218) for 3 years. It was **halted early for futility** (adenoma recurrence OR 0.95; 95% CI 0.61–1.48), with no difference in adverse effects. Note that this used active calcitriol plus calcium rather than standalone OTC cholecalciferol, and the pre-fetched direct PubMed hit (`PMID 32994741`) concerned recurrent miscarriage and was excluded as non-applicable to healthy primary prevention.
- **Vitamin D3 monotherapy in primary prevention (`VITAL`, `PMID 30415629`):** Among 25,871 adults (cholecalciferol 2000 IU/d, median 5.3 years), supplementation did **not** lower invasive cancer (HR 0.96; 95% CI 0.88–1.06; P=0.47), major cardiovascular events (HR 0.97; 95% CI 0.85–1.12; P=0.69), colorectal cancer (HR 1.09; 95% CI 0.73–1.62), or all-cause mortality (HR 0.99; 95% CI 0.87–1.12), with no excess hypercalcemia.
- **Low-dose aspirin in healthy primary prevention (source of clinical caution):**
  - **ASPREE (`PMID 30221597`, `PMID 30221595`):** In 19,114 healthy older adults (≥70 yr, or ≥65 yr Black/Hispanic US; aspirin 100 mg/d, median 4.7 years), aspirin showed **no significant CV reduction** (10.7 vs 11.3 events/1000 person-years; HR 0.95; 95% CI 0.83–1.08), significantly **increased major hemorrhage** (8.6 vs 6.2/1000 person-years; HR 1.38; 95% CI 1.18–1.62; P<0.001), and higher all-cause mortality (12.7 vs 11.1/1000 person-years; HR 1.14; 95% CI 1.01–1.29), driven mainly by cancer deaths (HR 1.31; 95% CI 1.10–1.56).
  - **ARRIVE (`PMID 30158069`):** In 12,546 moderate-risk adults (aspirin 100 mg/d, median 60 months), primary CV events were unchanged (4.29% vs 4.48%; HR 0.96; 95% CI 0.81–1.13; P=0.6038), whereas GI bleeding doubled (0.97% vs 0.46%; HR 2.11; 95% CI 1.36–3.28; P=0.0007).
  - **USPSTF 2022 (`PMID 35471505`, `PMID 35471507`):** Pooled analysis of 11 RCTs (N=134,470) found lower major CVD events (OR 0.90; 95% CI 0.85–0.95) offset by higher major bleeding (OR 1.44; 95% CI 1.32–1.57; 10 RCTs, n=133,194), with no mortality reduction. USPSTF issued **Grade D** (recommend against initiating) for adults ≥60 yr and **Grade C** (individualized decision only) for ages 40–59 yr with ≥10% 10-year CVD risk and low bleeding risk.
- **Preclinical note only:** A 2025 rat model (`PMID 39823708`) suggested vitamin D3 attenuated aspirin-induced gastric mucosal injury via GKN1, E-cadherin, Muc5ac, and NLRP3/NF-κB/MMP-9 pathways; this is **not** clinical proof of gastroprotection in humans.

### 3. Clinical Guidance (Physician / Pharmacist Framing Only)
No spacing or dose adjustment is needed between vitamin D3 and prescribed aspirin due to drug–drug interaction. However, healthy adults should **not** self-initiate low-dose aspirin for primary prevention, nor stop prescribed aspirin independently. Any decision regarding primary-prevention aspirin (risk–benefit balance, GI ulcer/bleeding history, age, cardiovascular risk score) or vitamin D3 supplementation should be discussed with a physician or pharmacist. Note that secondary cardiovascular prevention (e.g., post-MI, stent, or stroke) is outside this healthy primary-prevention scope.

```json
{
  "id": "vitamin_d3_plus_low_dose_aspirin_healthy_primary_prevention",
  "pair_a": "Vitamin D3",
  "pair_b": "Low-Dose Aspirin (Healthy Primary Prevention)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Aspirine faible dose (prévention primaire)",
  "name_en": "Vitamin D3 + Low-Dose Aspirin (Primary Prevention)",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe ; prudence liée au risque hémorragique propre à l'aspirine chez l'adulte sain.",
  "subtitle_en": "No direct PK/PD interaction; caution stems from aspirin's standalone bleeding risk in healthy primary prevention.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'est démontrée entre la vitamine D3 et l'aspirine à faible dose, et aucune synergie préventive n'est confirmée chez l'homme. Le niveau Prudence (sévérité 2/4) reflète exclusivement le rapport bénéfice-risque défavorable de l'aspirine en automédication de prévention primaire chez l'adulte sain (risque hémorragique majeur, notamment dès 60 ans). Toute utilisation d'aspirine doit être discutée avec un médecin ou un pharmacien.",
  "verdict_en": "No clinically significant pharmacokinetic or pharmacodynamic interaction is established between vitamin D3 and low-dose aspirin, and no preventive synergy is proven in humans. The Caution rating (severity 2/4) strictly reflects the unfavorable benefit-harm balance of self-initiated low-dose aspirin in healthy primary prevention (elevated major bleeding risk, notably at age 60+). Any aspirin decision requires discussion with a physician or pharmacist.",
  "mechanism_fr": "La vitamine D3 (cholécalciférol) est un sécostéroïde liposoluble activé par 25-hydroxylation hépatique et 1α-hydroxylation rénale, catabolisé par CYP24A1. L'aspirine (≤100 mg/j) est rapidement désacétylée par des estérases en acide salicylique, conjuguée (UGT1A6/glycine) et éliminée par voie rénale. Aucun chevauchement notable CYP, P-gp, UGT ou de liaison protéique n'est décrit. Sur le plan pharmacodynamique, l'aspirine inhibe irréversiblement la COX-1 plaquettaire (thromboxane A2), tandis que la vitamine D3 agit via le récepteur nucléaire VDR sans effet antiagrégant ni anticoagulant (à ne pas confondre avec la vitamine K).",
  "mechanism_en": "Vitamin D3 (cholecalciferol) is a fat-soluble secosteroid activated via hepatic 25-hydroxylation and renal 1α-hydroxylation and cleared mainly by CYP24A1. Low-dose aspirin (≤100 mg/d) is rapidly deacetylated by esterases to salicylic acid, conjugated via UGT1A6/glycine, and renally excreted. No meaningful CYP, P-gp, UGT, chelation, or protein-binding overlap is established. Pharmacodynamically, aspirin irreversibly inhibits platelet COX-1 (blocking thromboxane A2), whereas vitamin D3 acts via nuclear VDR without antiplatelet or anticoagulant activity (distinct from vitamin K).",
  "clinical_evidence_fr": "Un essai randomisé évaluant calcitriol (0,5 μg) + aspirine (75 mg) + calcium (1250 mg) contre placebo sur les adénomes colorectaux (PMID 26404953) a été arrêté pour futilité (OR 0,95 ; IC 95 % 0,61–1,48). Dans VITAL (n=25 871 ; PMID 30415629), la vitamine D3 (2000 UI/j) n'a réduit ni les cancers invasifs (HR 0,96) ni les événements cardiovasculaires majeurs (HR 0,97). En prévention primaire saine, ASPREE (n=19 114 ; PMID 30221597, 30221595) retrouve un surrisque d'hémorragie majeure (HR 1,38 ; P<0,001) et de mortalité (HR 1,14) sans gain CV. ARRIVE (PMID 30158069) montre un doublement des saignements digestifs (HR 2,11). La synthèse USPSTF 2022 (11 essais, N=134 470 ; PMID 35471505, 35471507) conclut à un grade D dès 60 ans et C chez les 40–59 ans à risque ≥10 %. Un effet gastroprotecteur observé chez le rat (PMID 39823708) reste purement préclinique.",
  "clinical_evidence_en": "A randomized trial combining calcitriol (0.5 μg) + aspirin (75 mg) + calcium (1250 mg) vs placebo for colorectal adenoma recurrence (PMID 26404953) stopped early for futility (OR 0.95; 95% CI 0.61–1.48). In VITAL (n=25,871; PMID 30415629), vitamin D3 (2000 IU/d) did not reduce invasive cancer (HR 0.96) or major CV events (HR 0.97). For healthy primary prevention, ASPREE (n=19,114; PMID 30221597, 30221595) showed higher major hemorrhage (HR 1.38; P<0.001) and all-cause mortality (HR 1.14) without CV benefit. ARRIVE (PMID 30158069) found doubled GI bleeding (HR 2.11). USPSTF 2022 (11 RCTs, N=134,470; PMID 35471505, 35471507) issued Grade D for age ≥60 and Grade C (individualized, ≥10% risk) for ages 40–59. A 2025 rat study on gastric injury (PMID 39823708) remains strictly preclinical.",
  "guidance_fr": "Aucun espacement ni ajustement posologique n'est requis au titre d'une interaction directe entre la vitamine D3 et une aspirine prescrite. En revanche, l'adulte sain ne devrait pas initier d'aspirine à faible dose en prévention primaire sans avis médical, compte tenu du risque hémorragique (ulcère, âge ≥60 ans, co-médications). À l'inverse, une aspirine prescrite (notamment en prévention secondaire) ne doit jamais être interrompue sans l'accord du médecin prescripteur. Discutez de la pertinence globale de l'aspirine et d'une éventuelle supplémentation en vitamine D3 avec votre médecin ou pharmacien.",
  "guidance_en": "No timing separation or dose modification is required for a direct vitamin D3–aspirin interaction. However, healthy adults should not self-initiate low-dose aspirin for primary prevention without medical evaluation, given bleeding hazards (ulcer history, age ≥60, concurrent medications). Conversely, prescribed aspirin—particularly for secondary cardiovascular prevention—should never be stopped independently. Discuss whether primary-prevention aspirin or vitamin D3 supplementation is appropriate with your physician or pharmacist.",
  "pmids": [
    "35471505",
    "35471507",
    "30221597",
    "30221595",
    "30158069",
    "30415629",
    "26404953",
    "39823708"
  ],
  "refs": [
    {
      "label": "USPSTF 2022 Recommendation Statement — Aspirin for CVD Primary Prevention (JAMA, PMID 35471505)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35471505/"
    },
    {
      "label": "USPSTF 2022 Systematic Review — Aspirin CVD & CRC (JAMA, PMID 35471507)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35471507/"
    },
    {
      "label": "ASPREE Trial — Aspirin CV Events & Bleeding in Healthy Elderly (NEJM 2018, PMID 30221597)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30221597/"
    },
    {
      "label": "ARRIVE Trial — Aspirin in Moderate-Risk Primary Prevention (Lancet 2018, PMID 30158069)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30158069/"
    },
    {
      "label": "VITAL Trial — Vitamin D3 2000 IU/d Primary Prevention (NEJM 2019, PMID 30415629)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415629/"
    },
    {
      "label": "Pommergaard et al. — Aspirin, Calcitriol & Calcium Adenoma RCT (Gastroenterology 2016, PMID 26404953)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26404953/"
    }
  ]
}
```