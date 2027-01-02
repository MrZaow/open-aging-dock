<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pentaerithrityl_tetranitrate_petn | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Verdict: NEUTRAL (Severity 1/4)

A live PubMed audit found **no dedicated human pharmacokinetic (PK) interaction trial, randomized controlled combination study, or case report** demonstrating an interaction—adverse or synergistic—between **vitamin D3 (cholecalciferol, OTC)** and **pentaerithrityl tetranitrate (PETN, Rx)**. The sole PubMed record retrieving both terms (PMID 32127134, Rahnemaei et al., 2020) is a systematic review of 29 interventional preeclampsia-prevention studies (28 RCTs) that evaluated PETN and vitamin D (alone or with calcium) in **separate trials**, not as a co-administered pair.

## Pharmacokinetic Assessment

- **Vitamin D3 disposition:** Cholecalciferol undergoes hepatic 25-hydroxylation (primarily **CYP2R1**) and renal 1α-hydroxylation (**CYP27B1**) to form active 1,25(OH)2D3, followed by inactivation mainly via **CYP24A1** (PMID 26681795). **CYP3A4** represents an alternative/secondary clearance route demonstrated by hereditary gain-of-function mutations causing VDDR3 (PMID 39893280).
- **PETN bioactivation:** PETN is an organic nitrate prodrug sequentially denitrated to release nitric oxide (NO). Although recombinant human vascular CYP2C9 and CYP2C8 released nitrite from NTG and PETN in vitro, smooth-muscle-specific cytochrome P450 reductase knockout mice (smcPOR-/-) displayed unchanged NTG- and PETN-induced vascular relaxation and nitrite generation; by contrast, ALDH2 inhibition by benomyl inhibited NTG-induced nitrite production and relaxation, while POR deletion did not modulate responses (PMID 33450066). Thus, vascular CYP pathways do not drive the pharmacological function of organic nitrates.
- **Absorption, transporters & conjugation:** No luminal chelation, lipid-absorption blockade, or clinically established P-gp/UGT clash links oral cholecalciferol with PETN. Overall PK interaction probability is low.

## Pharmacodynamic Assessment

- **Blood pressure / additive hypotension:** An individual-patient-data (IPD) meta-analysis of 46 RCTs (4,541 participants; IPD from 27 trials, n=3,092; PMID 25775274) found no clinically or statistically significant blood pressure reduction with vitamin D supplementation at the trial level (SBP 0.0 mm Hg, 95% CI -0.8 to 0.8, P=0.97; DBP -0.1 mm Hg, 95% CI -0.6 to 0.5, P=0.84) or in IPD analyses (SBP -0.5 mm Hg, P=0.27; DBP 0.2 mm Hg, P=0.38). Additive hypotension is therefore unsupported.
- **Endothelial function / potential synergy:** Reviews highlight that PETN differs from nitroglycerin and isosorbide nitrates with respect to nitrate tolerance and endothelial dysfunction (PMID 25446162), and the CLEOPATRA RCT (n=655; 80 mg twice daily on beta-blocker background therapy; PMID 24071762) showed placebo-comparable overall safety (primary endpoint TED P=0.423; benefit noted in patients symptomatic at low exercise levels, n=120, P=0.017). However, a meta-analysis of 26 RCTs (n=2,808; 42% deficient/insufficient; PMID 31653512) showed no significant improvement from vitamin D on flow-mediated dilation (MD 1.17%, 95% CI -0.20 to 2.54, p=0.095), pulse wave velocity (SMD -0.09 m/s, p=0.275), or augmentation index (SMD 0.05%, p=0.52). Accordingly, classifying the pair as **SYNERGY** is not supported by human clinical endpoints.
- **Other safety domains:** No overlapping bleeding, serotonergic, hepatic, or direct nitrate-specific electrolyte mechanism is documented.

## Clinical Guidance (Physician/Pharmacist Framing)

Because PETN is a prescription cardiovascular medication, any initiation or adjustment of vitamin D3 supplementation should be discussed with the prescribing physician or pharmacist. Patients should avoid unmonitored high-dose vitamin D regimens that risk hypercalcemia—an indirect concern in cardiovascular and renal populations rather than a PETN-specific interaction—and ensure their clinician screens all concurrent therapies (especially **PDE5 inhibitors**, which are contraindicated with organic nitrates, and co-prescribed antihypertensives).

## Evidence Gaps & Limitations

- Zero dedicated human PK or PD DDI trials directly tested vitamin D3 plus PETN.
- Findings rely on live-verified PubMed pharmacology, clinical safety, and meta-analytic evidence for each agent separately; rare idiosyncratic reactions cannot be excluded.

```json
{
  "id": "vitamin_d3_plus_pentaerithrityl_tetranitrate_petn",
  "pair_a": "Vitamin D3",
  "pair_b": "Pentaerithrityl Tetranitrate (PETN)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Tétranitrate de pentaérythrityle (PETN)",
  "name_en": "Vitamin D3 + Pentaerithrityl Tetranitrate (PETN)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique établie ; avis médical requis pour tout traitement par nitrate organique.",
  "subtitle_en": "No established pharmacokinetic or pharmacodynamic interaction; physician or pharmacist review remains essential with prescription organic nitrates.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) au vu des preuves humaines actuelles. Aucun essai clinique ni rapport de cas ne démontre d'interaction pharmacocinétique ou pharmacodynamique cliniquement pertinente entre la vitamine D3 (cholécalciférol) et le tétranitrate de pentaérythrityle (PETN), ni d'effet synergique prouvé sur la fonction endothéliale ou la pression artérielle. Les données disponibles reposent toutefois sur la pharmacologie de chaque agent plutôt que sur un essai dédié à la combinaison ; toute prise conjointe avec le PETN (médicament sur ordonnance) doit être validée par le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4) based on current human evidence. No dedicated clinical trial or case report demonstrates a clinically meaningful pharmacokinetic or pharmacodynamic interaction between vitamin D3 (cholecalciferol) and pentaerithrityl tetranitrate (PETN), nor proven clinical synergy on endothelial function or blood pressure. Because evidence is inferred from separate agent pharmacology rather than a formal interaction study, any concurrent supplementation alongside prescription PETN should be confirmed with a physician or pharmacist.",
  "mechanism_fr": "Les voies métaboliques des deux molécules ne se chevauchent pas de façon cliniquement significative. La vitamine D3 est activée par CYP2R1 (25-hydroxylation) puis CYP27B1 (1α-hydroxylation) et dégradée surtout par CYP24A1, avec une voie catabolique secondaire impliquant CYP3A4 (PMID 26681795 ; 39893280). Le PETN est un promédicament nitrate organique bioactivé vers le monoxyde d'azote principalement via ALDH2 ; chez la souris, la délétion vasculaire de POR/CYP n'altère pas la relaxation ni la libération de nitrite induites par le PETN (PMID 33450066). Aucun risque connu de chélation digestive, d'effet hémorragique ou sérotoninergique, ni d'hypotension additive n'est établi.",
  "mechanism_en": "The two agents rely on distinct, non-overlapping primary metabolic pathways. Vitamin D3 undergoes hepatic 25-hydroxylation (CYP2R1) and renal 1α-hydroxylation (CYP27B1), with primary clearance via CYP24A1 and a secondary catabolic route involving CYP3A4 (PMID 26681795; 39893280). PETN is an organic nitrate prodrug whose vascular vasodilatory bioactivation to nitric oxide depends mainly on ALDH2 rather than vascular CYPs; smooth-muscle POR/CYP deletion in mice did not alter PETN-induced relaxation or nitrite release (PMID 33450066). No luminal chelation, bleeding or serotonergic overlap, or established additive hypotension mechanism is identified.",
  "clinical_evidence_fr": "Aucun essai d'interaction direct vitamine D3 + PETN n'est recensé dans PubMed. La seule revue systématique mentionnant les deux composés (PMID 32127134, 29 études dont 28 ECR en prévention de la prééclampsie) les évalue dans des essais distincts et non en association. L'essai randomisé CLEOPATRA (n = 655, PMID 24071762) confirme le profil de tolérance du PETN (80 mg 2×/j) dans l'angor stable chronique, et les revues soulignent sa pharmacologie distincte parmi les nitrates (PMID 25446162). Par ailleurs, deux méta-analyses montrent l'absence d'effet significatif de la vitamine D sur la pression artérielle (46 essais, n = 4 541 ; PMID 25775274) et sur la fonction endothéliale (26 ECR, n = 2 808 ; PMID 31653512).",
  "clinical_evidence_en": "No direct vitamin D3 plus PETN interaction trial exists in PubMed. The sole systematic review mentioning both agents (PMID 32127134; 29 studies, 28 RCTs on preeclampsia prevention) evaluated PETN and vitamin D in separate trials rather than as a combined regimen. The randomized CLEOPATRA trial (n=655; PMID 24071762) established placebo-comparable overall safety for PETN (80 mg twice daily) in chronic stable angina, while mechanistic reviews highlight PETN's distinct profile among organic nitrates (PMID 25446162). Meanwhile, meta-analyses show no significant effect of vitamin D supplementation on blood pressure (46 trials, n=4,541; PMID 25775274) or endothelial function (26 RCTs, n=2,808; PMID 31653512).",
  "guidance_fr": "Le PETN étant un médicament de prescription cardiovasculaire, discutez systématiquement de toute supplémentation en vitamine D3 avec votre médecin ou votre pharmacien. Évitez l'automédication à fortes doses non suivie : un excès de vitamine D peut provoquer une hypercalcémie, indésirable en contexte cardiovasculaire ou rénal. Ne considérez pas la vitamine D3 comme un traitement antihypertenseur ni comme un substitut ou renfort prouvé des nitrates. Conservez le suivi cardiologique habituel et signalez tout autre traitement associé (notamment inhibiteurs de la PDE5, formellement incompatibles avec les nitrates organiques, et autres antihypertenseurs).",
  "guidance_en": "Because PETN is a prescription cardiovascular medication, discuss any vitamin D3 supplementation with your physician or pharmacist before starting or changing it. Avoid unmonitored high-dose vitamin D supplementation, as excess intake can cause hypercalcemia, which is undesirable in cardiovascular or renal care. Do not treat vitamin D3 as a blood-pressure-lowering agent or as a proven enhancer of organic nitrate therapy. Maintain routine cardiology follow-up and disclose all concurrent medications—especially PDE5 inhibitors, which are strictly incompatible with organic nitrates, and any co-prescribed antihypertensives.",
  "pmids": [
    "32127134",
    "24071762",
    "33450066",
    "25446162",
    "25775274",
    "31653512",
    "26681795",
    "39893280"
  ],
  "refs": [
    {
      "label": "Rahnemaei et al. (2020) - Preeclampsia prevention systematic review (PubMed 32127134)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32127134/"
    },
    {
      "label": "Munzel et al. (2014) - CLEOPATRA PETN angina RCT (PubMed 24071762)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24071762/"
    },
    {
      "label": "Lopez et al. (2021) - Vascular CYP-independent nitrate bioactivation (PubMed 33450066)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33450066/"
    },
    {
      "label": "Beveridge et al. (2015) - Vitamin D & blood pressure IPD meta-analysis (PubMed 25775274)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Pincombe et al. (2019) - Vitamin D & endothelial function meta-analysis (PubMed 31653512)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31653512/"
    },
    {
      "label": "NCBI PubChem - Pentaerythritol tetranitrate (PETN) compound summary",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Pentaerythritol-tetranitrate"
    }
  ]
}
```