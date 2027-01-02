<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_piribedil_parkinsonian_apathy | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Piribedil (Parkinsonian Apathy)

### 1. Verdict & Classification
- **Verdict / `interaction_type`:** `NEUTRAL`
- **Severity:** `1` (benign / no documented clinically meaningful interaction between the two agents)
- **Scope:** OTC × Rx (`Vitamin D3` / cholecalciferol × `piribedil`, prescription dopamine agonist). Clinical decisions require **physician, neurologist, or pharmacist discussion only**.

### 2. Direct Pair Evidence
Targeted NCBI PubMed searches for `piribedil` combined with `vitamin D`, `cholecalciferol`, `calciferol`, `25-hydroxyvitamin D`, or `calcitriol` returned **0 studies** (no randomized controlled trials, no human pharmacokinetic drug–drug interaction studies, and no case reports). Therefore, neither a clinically significant harmful interaction nor a synergistic effect on Parkinsonian apathy is directly proven.

### 3. Pharmacological & Mechanistic Review
- **Piribedil (Rx):** Non-ergot partial selective **D2/D3 dopamine agonist** and **alpha2-adrenoceptor antagonist**, with minimal activity at serotonergic, cholinergic, and histaminergic receptors (Perez-Lloret et al., *CNS Drugs* 2016, PMID 27344665). Used orally (150–300 mg/day extended-release) in early PD and as an adjunct to levodopa. Its dopaminergic class profile includes rare dose-related serious cardiovascular effects, such as position-unrelated hypotension and bradycardia (reported at 75–100 mg in a case report, resolving on switch to pramipexole; Zhang et al., *BMC Neurol* 2018, PMID 30591018).
- **Vitamin D3 (OTC):** Fat-soluble secosteroid whose active metabolite (1,25-dihydroxyvitamin D3) acts via the vitamin D receptor (VDR). In vitro, VDR activation can regulate *CYP3A4* expression, and clinical literature reviews flag theoretical or substrate-specific *CYP3A4* considerations (e.g., reduced atorvastatin concentrations with concurrent vitamin D supplementation; Robien et al., *Nutr Clin Pract* 2013, PMID 23307906). However, **no human evidence demonstrates a CYP3A4-mediated or absorption/chelation/renal interaction between Vitamin D3 and piribedil**.
- **Hypercalcemia / comorbidity context:** Robien et al. (109 human reports, PMID 23307906) highlight hypercalcemia risk mainly when vitamin D and calcium are combined with **thiazide diuretics** in older adults, renal impairment, or hyperparathyroidism—not with dopamine agonists.

### 4. Individual Clinical Evidence Relevant to Parkinsonian Apathy
- **Piribedil for apathy:** In a 12-week double-blind placebo-controlled RCT in post-subthalamic nucleus DBS PD patients with apathy (n = 37; Starkstein Apathy Scale > 14), piribedil up to 300 mg/day reduced Starkstein scores by **34.6% vs 3.2%** on placebo (`P = 0.015`), while Robert Inventory apathy scores improved by **46.6% vs 2.3% worsening** (`P = 0.005`), providing class II evidence (Thobois et al., *Brain* 2013, PMID 23543483). Confirmatory larger trials are still cited as needed (PMID 27344665).
- **Vitamin D3 in PD:** Meta-analytic observational data show prevalent 25(OH)D deficiency (<20 ng/mL; OR 2.55, 95% CI 1.98–3.27) and insufficiency (<30 ng/mL; OR 1.77, 95% CI 1.29–2.43) in PD (Zhou et al., *Med Sci Monit* 2019, PMID 30672512). Interventional evidence is mixed:
  - Suzuki et al. (*Am J Clin Nutr* 2013, PMID 23485413; n = 114, 1200 IU/day × 12 months) prevented Hoehn & Yahr deterioration vs placebo (`P = 0.005`), modified by *VDR FokI* genotype, without triggering hypercalcemia.
  - Zhou et al. (2019, PMID 30672512) found supplements raised 25(OH)D (SMD 1.79) without significant motor benefit (MD −1.82, `P = 0.275`).
  - Xu et al. (*Front Nutr* 2025, PMID 40551732; 8 RCTs, n = 646) found **no reduction in UPDRS-III** (WMD −0.56, 95% CI −2.34 to 1.23), 10/8 m walk, or TUG, though a statistically significant extension of **6-minute walk test distance** (WMD +24.85 m, 95% CI 6.54 to 43.16).
  - Review synthesis confirms **non-motor symptom findings remain conflicting** and direct evidence for reducing clinical PD manifestations is very limited (Pignolo et al., *Nutrients* 2022, PMID 35334877).

### 5. Clinical Framing (Physician/Pharmacist Discussion Only)
Because no direct interaction or apathy-specific synergy exists, `NEUTRAL` (severity `1`) best reflects the evidence. Any decision to test serum 25(OH)D or supplement Vitamin D3 alongside piribedil should be individualized with the prescribing neurologist, physician, or pharmacist—accounting for fall/bone risk, renal function, co-prescribed calcium or thiazide diuretics, and CYP3A4-metabolized comedications—without delaying evidence-based management of Parkinsonian apathy.

```json
{
  "id": "vitamin_d3_plus_piribedil_parkinsonian_apathy",
  "pair_a": "Vitamin D3",
  "pair_b": "Piribedil (Parkinsonian apathy)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Piribédil (apathie parkinsonienne)",
  "name_en": "Vitamin D3 + Piribedil (Parkinsonian apathy)",
  "subtitle_fr": "Aucune interaction clinique directe ni synergie prouvée sur l'apathie ; statut en vitamine D à discuter avec le neurologue",
  "subtitle_en": "No direct clinical interaction or proven synergy for apathy; discuss vitamin D status with the neurologist",
  "verdict_fr": "NEUTRE (sévérité 1/4) : aucune étude clinique ni pharmacocinétique humaine n'a évalué directement l'association vitamine D3 + piribédil, et aucun signal d'interaction délétère n'est documenté dans la littérature. En parallèle, aucune donnée ne démontre que la vitamine D3 renforce l'efficacité du piribédil sur l'apathie parkinsonienne. Les deux substances semblent compatibles en contexte nutritionnel standard, sous réserve d'une validation médicale (neurologue, médecin ou pharmacien), le piribédil étant un médicament sur ordonnance.",
  "verdict_en": "NEUTRAL (severity 1/4): no human clinical or pharmacokinetic study has directly evaluated Vitamin D3 plus piribedil, and no harmful drug interaction is documented in the literature. Conversely, no evidence shows that Vitamin D3 enhances piribedil efficacy for Parkinsonian apathy. The two agents appear compatible in standard nutritional contexts, subject to physician, neurologist, or pharmacist review because piribedil is a prescription medicine.",
  "mechanism_fr": "Le piribédil est un agoniste partiel sélectif D2/D3 non ergoté et antagoniste des récepteurs alpha2-adrénergiques, avec une affinité minime pour les récepteurs sérotoninergiques, cholinergiques et histaminergiques (PMID 27344665). Il agit sur la dénervation dopaminergique mésolimbique impliquée dans l'apathie. La vitamine D3 (cholécalciférol), sécostéroïde liposoluble, active le récepteur VDR après hydroxylation ; la forme active 1,25(OH)2D3 peut moduler la transcription de CYP3A4 in vitro, bien qu'aucune interaction CYP3A4 cliniquement prouvée ne soit établie pour le piribédil. Sur le plan pharmacodynamique, aucun antagonisme direct, risque sérotoninergique ni majoration directe de l'hypotension orthostatique ou de la bradycardie liés au piribédil (PMID 30591018) n'est rapporté avec des apports physiologiques de vitamine D3.",
  "mechanism_en": "Piribedil is a non-ergot selective D2/D3 partial dopamine agonist and alpha2-adrenoceptor antagonist with minimal serotonergic, cholinergic, and histaminergic affinity (PMID 27344665). It targets mesolimbic dopaminergic denervation linked to apathy. Vitamin D3 (cholecalciferol), a fat-soluble secosteroid, binds the vitamin D receptor (VDR) after activation; 1,25(OH)2D3 can transcriptionally modulate CYP3A4 in vitro, yet no clinically established CYP3A4-mediated interaction is documented for piribedil. Pharmacodynamically, no direct antagonism, serotonergic risk, or exacerbation of piribedil-related hypotension or bradycardia (PMID 30591018) is reported with physiological Vitamin D3 status.",
  "clinical_evidence_fr": "PubMed ne retrouve aucune étude directe vitamine D3 + piribédil. Un essai randomisé (n=37, 12 semaines, jusqu'à 300 mg/j) dans l'apathie post-stimulation sous-thalamique a réduit le score Starkstein de 34,6 % vs 3,2 % sous placebo (P=0,015) et amélioré le score Robert de 46,6 % vs 2,3 % d'aggravation (P=0,005 ; PMID 23543483). Dans la maladie de Parkinson, la carence (<20 ng/mL) est fréquente (OR 2,55 ; PMID 30672512). Un essai de 12 mois (n=114, 1 200 UI/j) a stabilisé le stade Hoehn & Yahr sans hypercalcémie selon VDR FokI (P=0,005 ; PMID 23485413). Or, sur 8 essais (n=646), pas d'effet sur l'UPDRS-III (WMD -0,56 [-2,34 ; 1,23]), seulement +24,85 m au test de marche de 6 min (PMID 40551732) ; données non motrices contradictoires (PMID 35334877).",
  "clinical_evidence_en": "PubMed shows no direct trial combining Vitamin D3 and piribedil. For piribedil, a 12-week double-blind RCT in post-subthalamic stimulation apathy (n=37, up to 300 mg/day) reduced Starkstein scores by 34.6% vs 3.2% with placebo (P=0.015), and Robert Inventory apathy improved by 46.6% vs 2.3% worsening (P=0.005; PMID 23543483). In PD, 25(OH)D deficiency (<20 ng/mL) is prevalent (OR 2.55; PMID 30672512). A 12-month RCT (n=114, 1200 IU/day) stabilized Hoehn & Yahr stage without hypercalcemia, modified by VDR FokI genotype (P=0.005; PMID 23485413). Yet an 8-RCT meta-analysis (n=646) showed no UPDRS-III gain (WMD -0.56 [-2.34, 1.23]), only longer 6-minute walk distance (+24.85 m; PMID 40551732), and non-motor data remain conflicting (PMID 35334877).",
  "guidance_fr": "Ne jamais modifier, initier ni associer un traitement de sa propre initiative : discuter systématiquement du piribédil et de tout complément en vitamine D3 avec le neurologue, le médecin traitant ou le pharmacien. Un dosage sérique de la 25(OH)D peut être évoqué en consultation compte tenu de la prévalence élevée des déficits et du risque de chutes dans la maladie de Parkinson, sans présenter la vitamine D3 comme un traitement de l'apathie ni comme un adjuvant prouvé du piribédil. Signaler l'ensemble des co-traitements : la revue de Robien et al. (PMID 23307906) rappelle un risque d'hypercalcémie surtout avec les diurétiques thiazidiques et le calcium chez les sujets âgés ou insuffisants rénaux, et la nécessité de prudence avec certains médicaments métabolisés par CYP3A4 (ex. atorvastatine). Consulter rapidement en cas de vertiges, hypotension ou bradycardie sous piribédil.",
  "guidance_en": "Never start, adjust, or combine therapy independently: always discuss piribedil and any Vitamin D3 supplement with a neurologist, physician, or pharmacist. Discussing serum 25(OH)D testing is reasonable given high deficiency rates and fall risk in Parkinson's disease, without viewing Vitamin D3 as an apathy treatment or proven piribedil booster. Review all co-medications: Robien et al. (PMID 23307906) note hypercalcemia risk mainly with thiazide diuretics plus calcium in older adults or renal impairment, and note potential CYP3A4 substrate considerations (e.g., atorvastatin). Seek prompt medical advice for dizziness, hypotension, bradycardia, or unusual fatigue while taking piribedil.",
  "pmids": [
    "23543483",
    "27344665",
    "23485413",
    "40551732",
    "30672512",
    "35334877",
    "23307906",
    "30591018"
  ],
  "refs": [
    {
      "label": "Thobois et al., Brain 2013 — Piribedil RCT in Parkinsonian apathy (PMID 23543483)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23543483/"
    },
    {
      "label": "Perez-Lloret et al., CNS Drugs 2016 — Piribedil PD review (PMID 27344665)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27344665/"
    },
    {
      "label": "Suzuki et al., Am J Clin Nutr 2013 — Vitamin D3 PD RCT (PMID 23485413)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23485413/"
    },
    {
      "label": "Xu et al., Front Nutr 2025 — Vitamin D PD RCT meta-analysis (PMID 40551732)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40551732/"
    },
    {
      "label": "Pignolo et al., Nutrients 2022 — Vitamin D and PD review (PMID 35334877)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35334877/"
    },
    {
      "label": "Robien et al., Nutr Clin Pract 2013 — Drug-vitamin D review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    }
  ]
}
```