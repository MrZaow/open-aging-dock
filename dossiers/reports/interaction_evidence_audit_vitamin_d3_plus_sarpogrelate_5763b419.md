<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_sarpogrelate | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Audit Summary: Vitamin D3 + Sarpogrelate (OTC × Rx)

- **Classification**: `NEUTRAL` (Severity **1/4** — no demonstrated or strongly predicted clinical interaction)
- **Direct human clinical evidence**: **0** randomized trials, observational studies, or case reports evaluating vitamin D3 (cholecalciferol) coadministered with sarpogrelate.

### 1. Pharmacokinetic (PK) Assessment
- **Sarpogrelate & active metabolite M-1**: In human liver microsomes (PMID 24167220), sarpogrelate and M-1 selectively and competitively inhibit **CYP2D6** (IC50 3.05 μM, Ki 1.24 μM; M-1 IC50 0.201 μM, Ki 0.120 μM, comparable to quinidine Ki 0.129 μM), with **no apparent inhibition** of CYP1A2, CYP2A6, CYP2B6, CYP2C8, CYP2C9, CYP2C19, CYP2E1, or **CYP3A4/5**, and no time-dependent inactivation.
- **In vivo magnitude**: In healthy male volunteers genotyped CYP2D6*1/*1 or *1/*2 (PMID 25268386), sarpogrelate raised metoprolol AUCt by 51–53% (GMR 1.51–1.53) without clinically significant blood pressure or heart-rate changes. PBPK modeling (PMID 27695293) classifies sarpogrelate hydrochloride as a **weak CYP2D6 inhibitor in vivo** (predicted AUC ratios ≥1.25 to <2-fold for sensitive CYP2D6 substrates).
- **Vitamin D3 / calcitriol pathways**: In intestinal Caco-2 cells (PMID 9145912), 1α,25-dihydroxyvitamin D3 upregulates **CYP3A4**, NADPH-cytochrome P450 reductase, and **P-glycoprotein (MDR1)**, with **no detectable effect on CYP2D6**. A systematic review of 109 human drug–vitamin D reports (PMID 23307906) flags CYP3A4-related concerns (e.g., vitamin D lowering atorvastatin concentrations) and hypercalcemia with thiazide diuretics plus calcium/vitamin D, but identifies no sarpogrelate interaction.
- **Remaining PK uncertainty**: Whether vitamin D-induced CYP3A4/P-gp expression could modestly affect uncharacterized disposition pathways of sarpogrelate, or whether sarpogrelate/M-1 interact with vitamin D-metabolizing CYPs (CYP2R1, CYP27A1, CYP27B1, CYP24A1 — not included in the 9-CYP panel of PMID 24167220), has **not** been studied in humans.

### 2. Pharmacodynamic (PD) Assessment
- **Antiplatelet / bleeding profile**: Sarpogrelate is a selective 5-HT2A receptor antagonist that blocks serotonin-induced platelet aggregation and vasoconstriction. In the S-ACCESS randomized trial (n = 1,510, PMID 18388340), overall bleeding occurred less frequently with sarpogrelate (11.9%) than with aspirin (17.3%, P < 0.01), although noninferiority for recurrent cerebral infarction was not met (HR 1.25; 95% CI 0.89–1.77).
- **Vitamin D3 cardiovascular & safety profile**: In the VITAL randomized trial (n = 25,871, cholecalciferol 2,000 IU/day, median follow-up 5.3 years, PMID 30415629), vitamin D3 did not lower major cardiovascular events (HR 0.97; 95% CI 0.85–1.12; P = 0.69) and showed no excess hypercalcemia or other adverse events. Thus, there is **no RCT evidence of cardiovascular synergy** or additive bleeding risk with antiplatelet therapy.
- **PAD observational link**: A 2025 meta-analysis (PMID 41196504) linked lower serum 25(OH)D to peripheral arterial disease (MD −2.12 ng/mL; deficiency <20 ng/mL OR 1.52, 95% CI 1.07–2.18). Because these data are observational, they do not establish clinical synergy between vitamin D3 and sarpogrelate.

### 3. Clinical & Safety Framing (Physician/Pharmacist Discussion Only)
- Sarpogrelate is a prescription antiplatelet agent used in Asian markets (such as Japan and South Korea) for chronic arterial occlusion/PAD. Any co-use of supplements, especially above standard nutritional maintenance, should be reviewed with the prescribing physician or pharmacist.
- Practical clinical context matters more than a direct pair interaction: patients prescribed sarpogrelate commonly have PAD, diabetes, or polypharmacy including **statins** (CYP3A4/vitamin D interplay), **thiazide diuretics** (hypercalcemia risk with calcium/vitamin D in older adults or renal impairment), **CYP2D6 substrates** such as metoprolol, or additional antithrombotics affecting bleeding risk.
- Unsupervised high-dose vitamin D3 should be avoided without medical follow-up and serum 25(OH)D / calcium evaluation where clinically indicated. No personal dosing advice is provided.

### Verified PubMed References
- PMID 24167220 (Cho & Bae, *Drug Metab Dispos* 2014)
- PMID 25268386 (Cho & Bae, *Xenobiotica* 2015)
- PMID 27695293 (Min & Kim, *Drug Des Devel Ther* 2016)
- PMID 18388340 (Shinohara et al., *Stroke* 2008)
- PMID 9145912 (Schmiedlin-Ren et al., *Mol Pharmacol* 1997)
- PMID 23307906 (Robien et al., *Nutr Clin Pract* 2013)
- PMID 30415629 (Manson et al., *N Engl J Med* 2019)
- PMID 41196504 (*Curr Atheroscler Rep* 2025)

```json
{
  "id": "vitamin_d3_plus_sarpogrelate",
  "pair_a": "Vitamin D3",
  "pair_b": "Sarpogrelate",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Sarpogrélate",
  "name_en": "Vitamin D3 + Sarpogrelate",
  "subtitle_fr": "Aucune interaction clinique démontrée ; voies métaboliques distinctes (CYP3A4/P-gp vs CYP2D6).",
  "subtitle_en": "No demonstrated clinical interaction; distinct metabolic pathways (CYP3A4/P-gp vs CYP2D6).",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) faute d’interaction pharmacocinétique ou pharmacodynamique démontrée chez l’humain. Aucune étude clinique directe n’a évalué la vitamine D3 associée au sarpogrélate. Les mécanismes connus sont largement orthogonaux : le sarpogrélate inhibe faiblement le CYP2D6 sans affecter le CYP3A4/5, tandis que le calcitriol induit le CYP3A4 et la P-gp sans effet détectable sur le CYP2D6. Il n’existe pas non plus de preuve clinique de synergie cardiovasculaire ni de sur-risque hémorragique. La prise concomitante doit rester validée avec le médecin ou le pharmacien.",
  "verdict_en": "Classified NEUTRAL (severity 1/4) with no demonstrated pharmacokinetic or pharmacodynamic interaction in humans. No direct clinical studies have assessed vitamin D3 with sarpogrelate. Known pathways are largely orthogonal: sarpogrelate weakly inhibits CYP2D6 without inhibiting CYP3A4/5, whereas active vitamin D (calcitriol) induces intestinal CYP3A4 and P-gp with no detectable effect on CYP2D6. Likewise, clinical evidence shows neither proven cardiovascular synergy nor added bleeding risk. Co-administration should still be discussed with a physician or pharmacist.",
  "mechanism_fr": "En microsomes hépatiques humains (PMID 24167220), le sarpogrélate et son métabolite actif M-1 inhibent sélectivement le CYP2D6 (Ki = 1,24 μM et 0,120 μM), sans inhibition apparente de 8 autres CYP dont CYP3A4/5, CYP2C9 et CYP2C19. Chez l’humain et en modèle PBPK (PMID 25268386, 27695293), l’inhibition du CYP2D6 reste faible in vivo (AUC < 2×). À l’inverse, la 1α,25-dihydroxyvitamine D3 induit in vitro CYP3A4 et la P-gp (MDR1) en cellules Caco-2 sans modifier le CYP2D6 (PMID 9145912). Limite théorique : les enzymes de la vitamine D (CYP2R1, CYP27A1, CYP27B1, CYP24A1) n’ont pas été testées contre le sarpogrélate, et l’impact d’une induction CYP3A4/P-gp sur son élimination reste non étudié. Aucune potentialisation de l’action antiagrégante 5-HT2A n’est établie.",
  "mechanism_en": "In human liver microsomes (PMID 24167220), sarpogrelate and its active metabolite M-1 selectively and competitively inhibit CYP2D6 (Ki 1.24 μM and 0.120 μM), with no apparent inhibition of eight other CYPs including CYP3A4/5, CYP2C9, and CYP2C19. Human PK data and PBPK modeling (PMID 25268386, 27695293) classify sarpogrelate as a weak in vivo CYP2D6 inhibitor (AUC ratios <2-fold). Conversely, 1α,25-dihydroxyvitamin D3 induces intestinal CYP3A4 and P-gp (MDR1) in Caco-2 cells without detectable changes in CYP2D6 (PMID 9145912). Residual uncertainty: vitamin D-specific CYPs (CYP2R1, CYP27A1, CYP27B1, CYP24A1) were not screened against sarpogrelate, and CYP3A4/P-gp induction effects on sarpogrelate disposition remain unstudied. No potentiation of 5-HT2A antiplatelet effects by vitamin D3 is established.",
  "clinical_evidence_fr": "Aucun essai, aucune cohorte ni aucun cas clinique ne documente directement la paire vitamine D3 + sarpogrélate. Une revue systématique de 109 rapports médicaments–vitamine D (PMID 23307906) relève surtout un risque via le CYP3A4 (baisse des taux d’atorvastatine) et une hypercalcémie sous thiazidiques avec calcium et vitamine D, sans mention du sarpogrélate. Côté sarpogrélate, l’essai S-ACCESS (n = 1 510, PMID 18388340) montre moins de saignements que sous aspirine (11,9 % vs 17,3 %, P < 0,01), sans non-infériorité sur la récidive d’AVC ischémique. L’essai VITAL (n = 25 871, 2 000 UI/j, PMID 30415629) ne retrouve ni baisse des événements cardiovasculaires majeurs ni excès d’hypercalcémie. Une méta-analyse de 2025 (PMID 41196504) associe le déficit en 25(OH)D à l’artériopathie périphérique (données observationnelles, sans preuve de synergie).",
  "clinical_evidence_en": "No randomized trials, cohorts, or case reports directly evaluate vitamin D3 with sarpogrelate in humans. A systematic review of 109 drug–vitamin D reports (PMID 23307906) highlights CYP3A4-related interactions (reduced atorvastatin levels) and hypercalcemia with thiazides plus calcium/vitamin D, without mentioning sarpogrelate. For sarpogrelate, the S-ACCESS RCT (n = 1,510, PMID 18388340) showed fewer bleeding events than aspirin (11.9% vs 17.3%, P < 0.01), though noninferiority for recurrent ischemic stroke was not met. In VITAL (n = 25,871, cholecalciferol 2,000 IU/day, PMID 30415629), vitamin D3 did not lower major cardiovascular events or raise hypercalcemia. A 2025 meta-analysis (PMID 41196504) linked low 25(OH)D to peripheral arterial disease (observational data only, no proof of synergy).",
  "guidance_fr": "Le sarpogrélate étant un antiagrégant sur ordonnance, toute association avec la vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien (aucun conseil posologique individuel ici). Aucune contre-indication directe ni espacement spécifique n’est établi entre les deux molécules ; l’évaluation porte surtout sur le terrain et les comédications fréquentes en artériopathie ou diabète : statines métabolisées par le CYP3A4, diurétiques thiazidiques (hypercalcémie avec calcium/vitamine D), substrats du CYP2D6 (ex. métoprolol), autres antithrombotiques, fonction rénale et calcémie. Éviter toute dose élevée non supervisée de vitamine D3 sans suivi médical de la 25(OH)D et de la calcémie si indiqué. Consulter en cas de saignement inhabituel ou de signes d’hypercalcémie.",
  "guidance_en": "Because sarpogrelate is a prescription antiplatelet agent, co-use with vitamin D3 supplements should be reviewed strictly with the prescribing physician or pharmacist (no personal dosing advice is given here). No direct contraindication or dosing separation is established, so review should focus on comedications common in PAD or diabetes: CYP3A4-metabolized statins, thiazide diuretics (hypercalcemia risk with calcium/vitamin D), CYP2D6 substrates such as metoprolol, additional antithrombotics, kidney function, and calcium status. Avoid unsupervised high-dose vitamin D3 without medical monitoring of 25(OH)D and serum calcium when warranted. Seek medical evaluation for unusual bleeding or symptoms suggestive of hypercalcemia.",
  "pmids": [
    "24167220",
    "25268386",
    "27695293",
    "18388340",
    "9145912",
    "23307906",
    "30415629",
    "41196504"
  ],
  "refs": [
    {
      "label": "Cho & Bae (2014) — Sarpogrelate & M-1 CYP2D6 inhibition in HLM (PMID 24167220)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24167220/"
    },
    {
      "label": "Cho & Bae (2015) — Sarpogrelate-metoprolol clinical DDI study (PMID 25268386)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25268386/"
    },
    {
      "label": "Min & Kim (2016) — Sarpogrelate PBPK CYP2D6 DDI modeling (PMID 27695293)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27695293/"
    },
    {
      "label": "Shinohara et al. (2008) — S-ACCESS RCT: sarpogrelate vs aspirin (PMID 18388340)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18388340/"
    },
    {
      "label": "Robien et al. (2013) — Systematic review of drug-vitamin D interactions (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Manson et al. (2019) — VITAL RCT: vitamin D3 and cardiovascular events (PMID 30415629)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415629/"
    }
  ]
}
```