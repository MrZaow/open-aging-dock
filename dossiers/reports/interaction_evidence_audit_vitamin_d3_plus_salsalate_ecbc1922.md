<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_salsalate | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Salsalate

### Verdict: NEUTRAL (Severity 1/4)
No clinically significant direct pharmacokinetic or pharmacodynamic interaction is documented between **vitamin D3 (cholecalciferol, OTC)** and **salsalate (salicylsalicylic acid, Rx)**. Official prescribing information for salsalate (DailyMed FDA label) and the NIH Office of Dietary Supplements (ODS) Vitamin D Health Professional Fact Sheet do not list this pair among recognized interactions.

### 1. Pharmacokinetic Comparison
- **Absorption & Formulation:** Salsalate is largely insoluble in acidic gastric fluid and dissolves in the small intestine, where it is partially hydrolyzed into two molecules of salicylic acid; parent drug absorbed intact is rapidly hydrolyzed by esterases (half-life ~1 hour) with ~13% excreted renally as a parent glucuronide (DailyMed label). Cholecalciferol is a fat-soluble secosteroid; no evidence indicates that salsalate alters dietary fat emulsification or intestinal vitamin D absorption (unlike lipase inhibitors such as orlistat).
- **Plasma Protein Binding:** Salicylate binds strongly to plasma albumin and can displace albumin-bound drugs such as warfarin, phenytoin, naproxen, methotrexate, and thyroid hormones (DailyMed label). By contrast, circulating vitamin D metabolites bind predominantly to vitamin D-binding protein (DBP), with only a minor albumin-bound fraction. No clinically relevant DBP displacement by salicylates has been reported.
- **Metabolic Pathways:** Vitamin D3 is cleared and activated via cytochrome P450 hydroxylases (hepatic 25-hydroxylation, renal/extrarenal CYP27B1 activation, and CYP24A1 catabolism), exhibiting long residence times (cholecalciferol half-life ~2 months, 25(OH)D ~15 days, 1,25(OH)2D ~15 hours; Christakos et al., 2016, PMID 26681795; Jones, 2008, PMID 18689406). Salicylic acid undergoes primarily saturable glycine conjugation to salicyluric acid (Visagie et al., 2024, PMID 39092921) and secondary glucuronidation via UGT1A6 (Ciotti et al., 1997, PMID 9429234). There is no established shared rate-limiting enzyme.

### 2. Human Clinical Evidence
- **Direct Human Evidence (`PMID 21115878`):** Jablonski et al. (*Hypertension*, 2011) examined 75 middle-aged and older adults without clinical disease stratified by serum 25(OH)D (<20, 20–29, >29 ng/mL). Vitamin D deficiency was linked to lower brachial artery flow-mediated dilation (FMD: 3.2 ± 0.3% vs 4.6 ± 0.4%, P < 0.01), higher endothelial NF-κB (0.59 ± 0.07 vs 0.44 ± 0.05, P < 0.05) and IL-6 (0.67 ± 0.08 vs 0.47 ± 0.05, P < 0.01), and lower endothelial VDR and 1α-hydroxylase expression. Short-term oral salsalate (4 days, used strictly as a mechanistic NF-κB inhibitor probe) improved FMD more strongly in participants with lower versus higher 25(OH)D (+3.7 ± 0.6% vs +2.0 ± 0.2%, P < 0.05). Because vitamin D3 supplementation was not co-administered or tested in a randomized factorial trial, this finding does **not** establish clinical `SYNERGY`.
- **Longer-Term Salsalate Trials (Context):** In the 6-month TINSAL-FMD randomized trial in type 2 diabetes (`PMID 24130358`, 88 enrolled / 75 analyzed, salsalate 3.5 g/day vs placebo), salsalate did not significantly change FMD (+0.70%, 95% CI -0.86 to 2.25%, P = 0.38) and modestly raised LDL cholesterol (+16 mg/dL) and urinary albumin (+2.0 µg/mg creatinine). Similarly, the 48-week TINSAL-T2D trial (`PMID 23817699`, n = 286, 3.5 g/day) improved HbA1c (-0.37%, P < 0.001) while increasing urinary albumin (reversible after discontinuation), with unchanged eGFR.

### 3. Safety & Independent Clinical Considerations
- **No Direct Interaction Does Not Mean Zero Drug Risk:** Salsalate carries FDA boxed NSAID warnings (serious cardiovascular thrombotic and gastrointestinal ulcer/bleeding/perforation risks), salicylism risk, and reversible renal effects (albuminuria), though unlike aspirin it does not meaningfully inhibit platelet aggregation. Supraphysiologic vitamin D3 intake causes hypercalcemia and hypercalciuria (Tebben et al., 2016, PMID 27588937; Jones, 2008, PMID 18689406).
- **Clinical Oversight (Rx Framing Only):** Patients taking prescription salsalate should discuss any vitamin D3 supplementation, baseline 25(OH)D testing, and monitoring plans with their physician or pharmacist—particularly if they have chronic kidney disease, history of calcium stones, or take other interacting agents (e.g., anticoagulants, other NSAIDs, corticosteroids, thiazide diuretics, or orlistat).

```json
{
  "id": "vitamin_d3_plus_salsalate",
  "pair_a": "Vitamin D3",
  "pair_b": "Salsalate",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Salsalate",
  "name_en": "Vitamin D3 + Salsalate",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou clinique directe identifiée ; voies métaboliques distinctes (suivi médical pour le salsalate)",
  "subtitle_en": "No direct pharmacokinetic or clinical interaction identified; distinct metabolic pathways (physician oversight for Rx salsalate)",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement pertinente n'est documentée entre la vitamine D3 (cholécalciférol) et le salsalate. Ni la monographie officielle DailyMed du salsalate ni la fiche NIH ODS de la vitamine D ne signalent ce couple. La prudence générale propre à chaque molécule demeure néanmoins recommandée dans le cadre d'un suivi avec un médecin ou un pharmacien, car le salsalate est un médicament de prescription.",
  "verdict_en": "Neutral (severity 1/4): no clinically meaningful direct pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and salsalate. Neither the DailyMed FDA label for salsalate nor the NIH ODS Vitamin D fact sheet lists this combination among known interactions. Standard molecule-specific safety monitoring remains advisable in discussion with a physician or pharmacist, since salsalate is a prescription NSAID.",
  "mechanism_fr": "Les voies pharmacocinétiques sont distinctes. La vitamine D3 liposoluble est hydroxylée par des cytochromes P450 (CYP2R1/CYP27B1, inactivation par CYP24A1) et circule majoritairement liée à la protéine de liaison à la vitamine D (DBP). Le salsalate, prodrogue salicylée non acétylée, s'hydrolyse dans l'intestin grêle en deux molécules d'acide salicylique fortement liées à l'albumine, puis est éliminé surtout par conjugaison à la glycine (acide salicylurique, voie saturable) et glucuroconjugaison secondaire (UGT1A6). Aucune compétition enzymatique majeure ni déplacement significatif de la DBP n'est attendu.",
  "mechanism_en": "Disposition pathways are largely non-overlapping. Fat-soluble vitamin D3 is metabolized by cytochrome P450 hydroxylases (hepatic 25-hydroxylation, renal/local CYP27B1 activation, CYP24A1 catabolism) and circulates predominantly bound to vitamin D-binding protein (DBP). Salsalate, a non-acetylated salicylate prodrug, dissolves in the small intestine and hydrolyzes into two salicylic acid molecules bound mainly to albumin, cleared primarily via saturable glycine conjugation (salicyluric acid) and secondary UGT1A6 glucuronidation. No major enzymatic competition or DBP displacement is expected.",
  "clinical_evidence_fr": "Aucun essai randomisé n'a évalué l'efficacité ni la tolérance d'une co-administration chronique vitamine D3 + salsalate. L'étude humaine directe (Jablonski et al., 2011 ; n = 75 adultes sains d'âge moyen à avancé) a utilisé le salsalate oral pendant 4 jours comme sonde mécanistique inhibant NF-κB : la vasodilatation endothéliale (FMD) a davantage augmenté en cas de 25(OH)D basse (+3,7 ± 0,6 %) que suffisante (+2,0 ± 0,2 %, p < 0,05), sans démontrer de synergie clinique. En outre, l'essai TINSAL-FMD (6 mois chez des patients diabétiques de type 2) n'a pas retrouvé d'amélioration significative de la FMD avec le salsalate seul, tandis que TINSAL-T2D (48 semaines) a rapporté une albuminurie réversible.",
  "clinical_evidence_en": "No randomized controlled trial has evaluated chronic vitamin D3 plus salsalate co-administration. The sole direct human study (Jablonski et al., 2011; n = 75 healthy middle-aged/older adults) used 4 days of oral salsalate strictly as an NF-κB-inhibiting probe: brachial flow-mediated dilation improved more in adults with lower versus higher 25(OH)D (+3.7 ± 0.6% vs +2.0 ± 0.2%, P < 0.05), which reflects inflammation linked to low vitamin D status rather than proven co-therapy synergy. Later, the 6-month TINSAL-FMD trial in type 2 diabetes showed no FMD benefit from salsalate alone, and TINSAL-T2D (48 weeks) noted reversible albuminuria.",
  "guidance_fr": "Cette évaluation est purement informative et ne constitue pas un avis posologique personnalisé. Le salsalate étant un anti-inflammatoire salicylé sur ordonnance, toute association ou modification avec la vitamine D3 doit être discutée avec votre médecin ou pharmacien. L'absence d'interaction directe connue ne dispense pas du suivi propre à chaque substance : vigilance rénale, digestive et salicylisme (acouphènes, vertiges) sous salsalate, et évitement d'apports excessifs en vitamine D3 en raison du risque d'hypercalcémie, en particulier en cas d'insuffisance rénale ou de co-traitements à risque (anticoagulants, autres AINS, thiazidiques).",
  "guidance_en": "This audit is informational only and does not provide personal dosing advice. Because salsalate is a prescription salicylate NSAID, any decision to start, continue, or adjust vitamin D3 alongside salsalate should be reviewed with a physician or pharmacist. Although no direct interaction is established, independent precautions still apply: monitoring renal function, gastrointestinal risks, and salicylism signs (e.g., tinnitus, dizziness) with salsalate, and avoiding excessive vitamin D3 intake to prevent hypercalcemia, especially in chronic kidney disease or when co-prescribed anticoagulants, other NSAIDs, or thiazide diuretics.",
  "pmids": [
    "21115878",
    "24130358",
    "23817699",
    "39092921",
    "9429234",
    "26681795",
    "18689406",
    "27588937"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label - Salsalate Tablets",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=213f0930-4a4a-4894-90b9-70c12daaa093"
    },
    {
      "label": "NIH ODS - Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "PubMed 21115878 - Jablonski et al., Hypertension 2011",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21115878/"
    },
    {
      "label": "PubMed 24130358 - Goldfine et al., Diabetes Care 2013 (TINSAL-FMD)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24130358/"
    },
    {
      "label": "PubMed 23817699 - Goldfine et al., Ann Intern Med 2013 (TINSAL-T2D)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23817699/"
    },
    {
      "label": "PubMed 26681795 - Christakos et al., Physiol Rev 2016",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26681795/"
    }
  ]
}
```