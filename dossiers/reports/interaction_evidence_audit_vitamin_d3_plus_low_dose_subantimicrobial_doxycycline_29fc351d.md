<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_low_dose_subantimicrobial_doxycycline | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Low-Dose (Subantimicrobial) Doxycycline (OTC×Rx)

### Classification
- **Verdict / Interaction Type:** `NEUTRAL`
- **Severity:** `1` (mild / benign for pure cholecalciferol)
- **Scope:** Pure vitamin D3 (cholecalciferol) combined with prescription low-dose, subantimicrobial-dose doxycycline (SDD; e.g., 20 mg twice daily for periodontitis or 40 mg modified-release once daily for rosacea).

### 1. Pharmacokinetic & Chelation Analysis
- **No direct enzyme/transporter interaction:** Cholecalciferol is a lipophilic secosteroid processed via hepatic/renal hydroxylases (CYP2R1, CYP27A1, CYP27B1) and inactivated by CYP24A1. Doxycycline is not an established potent CYP3A4/PXR inducer or inhibitor comparable to rifampin or older anticonvulsants, and official FDA DailyMed labeling for Oracea (doxycycline 40 mg modified-release) does not list vitamin D or cholecalciferol under Drug Interactions.
- **Formulation trap — divalent/trivalent cation chelation:** Unlike pure vitamin D3, polyvalent cations (calcium, magnesium, iron, aluminum) chelate tetracyclines in the gastrointestinal lumen into insoluble complexes, impairing absorption. FDA labeling (Section 7.4) explicitly flags antacids containing aluminum, calcium, or magnesium, iron preparations, bismuth subsalicylate, and proton pump inhibitors, and recommends Oracea be taken on an empty stomach (at least 1 hour before or 2 hours after meals). In a crossover PK study (n = 9 healthy volunteers; Meyer et al., 1989, PMID 2767766), milk reduced doxycycline peak plasma concentration by 24% and absorption by 9–53% (mean 30%). In an inpatient cross-sectional audit (Eljaaly et al., 2021, PMID 34866992), 74.5% of patients co-administered oral fluoroquinolones/tetracyclines (including doxycycline, 12.8%) and divalent/trivalent cation products received them simultaneously. Because many retail "vitamin D" products contain calcium or multimineral blends, label inspection is the main practical OTC×Rx risk-mitigation step.

### 2. Pharmacodynamic & Human Clinical Evidence
- **No proven factorial synergy (so `SYNERGY` is not supported):** A 2-year, multicenter, double-masked, placebo-controlled RCT in 128 postmenopausal osteopenic women with chronic periodontitis (Payne et al., 2007, PMID 17716313; Golub et al., 2008, PMID 18672990; Golub et al., 2010, PMID 20348487; Payne et al., 2011, PMID 21357860) administered baseline calcium (1,200 mg/day) and vitamin D (400 IU/day) across **both** the SDD (20 mg BID) and placebo arms. SDD significantly reduced gingival crevicular fluid collagenase/MMP-8 activity, median serum hs-CRP (-18%, P = 0.02), and serum MMP-9 (-28.44 scanning units, P < 0.001) without adverse vitamin D interaction signals. However, because vitamin D was uniform background therapy rather than a randomized factorial factor, no human RCT proves supra-additive synergy between vitamin D3 and SDD. Translational reviews (Payne & Golub, 2011, PMID 20937388; Golub et al., 2016, PMID 27009489) reinforce this host-modulation mechanism (MMP inhibition) rather than a vitamin D drug interaction.
- **Evidence quality note (retracted literature excluded):** An older 2013 retrospective report evaluating prolonged doxycycline/hydroxychloroquine regimens for Q fever and serum vitamin D was formally retracted in January 2024 for research ethics breaches and is therefore excluded from this evidence audit and PMID list. Independently, FDA labeling for Oracea (Section 5.5) still warns that photosensitivity can occur and advises minimizing exposure to natural or artificial sunlight—meaning clinicians may consider whether reduced UV exposure warrants checking vitamin D status during long-term therapy.

### 3. Clinical Safety Framing (Doctor/Pharmacist Discussion Only)
Because subantimicrobial-dose doxycycline is a prescription drug, all decisions regarding supplementation, timing, or lab monitoring should be reviewed strictly with the prescribing physician or pharmacist rather than self-adjusted. Key practical questions for the clinician/pharmacist:
- Confirm whether the patient's vitamin D3 product is **pure cholecalciferol** versus a calcium- or mineral-containing combination (which requires dose separation to protect doxycycline absorption).
- Review empty-stomach timing instructions for modified-release 40 mg capsules and any concurrent antacids, iron, or PPIs.
- Discuss broad-spectrum photoprotection and whether periodic serum 25(OH)D monitoring is clinically appropriate during prolonged SDD courses.

```json
{
  "id": "vitamin_d3_plus_low_dose_subantimicrobial_doxycycline",
  "pair_a": "Vitamin D3",
  "pair_b": "Low-Dose (Subantimicrobial) Doxycycline",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Doxycycline faible dose (sous-antimicrobienne)",
  "name_en": "Vitamin D3 + Low-Dose (Subantimicrobial) Doxycycline",
  "subtitle_fr": "Aucune interaction directe documentée avec la vitamine D3 pure ; vigilance sur le calcium co-formulé et la photoprotection.",
  "subtitle_en": "No direct interaction with pure cholecalciferol; watch for co-formulated calcium/minerals and sun-avoidance effects.",
  "verdict_fr": "Association globalement neutre et compatible pour la vitamine D3 pure (cholécalciférol) avec la doxycycline sous-antimicrobienne (médicament sur ordonnance, p. ex. 20 mg 2×/j ou 40 mg à libération modifiée). Aucune interaction pharmacocinétique ou pharmacodynamique directe n'est répertoriée, mais aucun essai factoriel ne prouve non plus de synergie clinique propre à l'ajout de vitamine D3. Deux points pratiques justifient un échange avec le médecin ou le pharmacien : le risque de chélation en cas de calcium ou minéraux associés dans le complément, et la photoprotection recommandée sous doxycycline qui limite la synthèse cutanée de vitamine D.",
  "verdict_en": "Overall neutral and compatible profile for pure vitamin D3 (cholecalciferol) alongside subantimicrobial-dose doxycycline (Rx formulations such as 20 mg twice daily or 40 mg modified-release once daily). Neither direct pharmacokinetic/pharmacodynamic interaction nor FDA-labeled antagonism is reported, while no human factorial trial proves added clinical synergy from vitamin D3 over doxycycline alone. Two practical OTC×Rx considerations warrant discussion with a physician or pharmacist: avoiding hidden chelation if vitamin D3 is co-formulated with calcium or minerals, and addressing reduced cutaneous vitamin D synthesis during doxycycline-related sun avoidance.",
  "mechanism_fr": "La vitamine D3 est un sécostéroïde liposoluble métabolisé principalement par les cytochromes CYP2R1, CYP27A1 et CYP27B1 (inactivation par CYP24A1) : ce n'est pas un cation polyvalent et elle ne chélate donc pas la doxycycline dans le tube digestif. La doxycycline faible dose agit surtout par modulation de l'hôte (inhibition des métalloprotéinases matricielles comme MMP-8 et MMP-9 et diminution des médiateurs inflammatoires), sans induction ni inhibition majeure connue du métabolisme de la vitamine D. En revanche, les cations divalents ou trivalents (calcium, magnésium, fer, aluminium) forment des complexes insolubles avec la doxycycline et réduisent fortement son absorption gastro-intestinale.",
  "mechanism_en": "Vitamin D3 is a lipophilic secosteroid hydroxylated mainly via CYP2R1, CYP27A1, and CYP27B1 (catabolized by CYP24A1); it is not a polyvalent metal cation and does not chelate doxycycline in the gastrointestinal tract. Subantimicrobial-dose doxycycline acts primarily via non-antibiotic host modulation—inhibiting matrix metalloproteinases (MMP-8, MMP-9) and dampening inflammatory mediators—without recognized major induction or inhibition of vitamin D metabolism. Conversely, divalent or trivalent cations (calcium, magnesium, iron, aluminum) bind tetracyclines into poorly absorbed chelates, markedly lowering oral doxycycline bioavailability.",
  "clinical_evidence_fr": "Aucun essai randomisé factoriel n'a isolé l'effet synergique de la vitamine D3 ajoutée à la doxycycline faible dose versus la doxycycline seule. Toutefois, un essai randomisé en double aveugle de 2 ans (n = 128 femmes ménopausées ostéopéniques avec parodontite) a administré quotidiennement du calcium et de la vitamine D en traitement de fond dans les deux bras (doxycycline 20 mg 2×/j vs placebo), montrant une réduction des marqueurs de collagénase/MMP-8, de hs-CRP médiane (-18 %) et de MMP-9 sérique sans signal d'interaction délétère. La notice FDA d'Oracea (40 mg) ne mentionne pas la vitamine D dans les interactions, mais alerte sur la chélation par les cations (antacides, fer) et la photosensibilité. Un essai croisé (n = 9) a montré -30 % d'absorption moyenne de la doxycycline avec du lait, illustrant le risque lié au calcium.",
  "clinical_evidence_en": "No randomized factorial human trial has isolated whether adding vitamin D3 produces synergistic benefit beyond subantimicrobial-dose doxycycline alone. However, a 2-year double-masked RCT (n = 128 postmenopausal osteopenic women with periodontitis) provided baseline daily calcium and vitamin D across both study arms alongside SDD (20 mg twice daily vs placebo), demonstrating reductions in gingival collagenase/MMP-8, median hs-CRP (-18%), and serum MMP-9 with no reported adverse vitamin-drug interaction. Official FDA labeling for Oracea (40 mg) lists no vitamin D interaction, focusing instead on impaired absorption with calcium/aluminum/magnesium antacids and iron, plus photosensitivity. A crossover PK study (n = 9) confirmed a mean 30% drop (range 9–53%) in doxycycline absorption with milk, illustrating the cation-chelation risk.",
  "guidance_fr": "La doxycycline sous-antimicrobienne est un médicament sur ordonnance : toute prise concomitante ou modification de supplémentation doit être discutée avec le médecin prescripteur ou le pharmacien (aucun schéma posologique personnel n'est prescrit ici). Points à vérifier en consultation : contrôler l'étiquette du complément pour distinguer une vitamine D3 pure d'une formule combinée calcium/magnésium/fer ou d'un multivitamine (susceptibles de réduire l'absorption de la doxycycline en l'absence d'espacement adapté, sachant que la forme 40 mg à libération modifiée est usuellement prise à jeun). Étant donné les précautions de photoprotection sous doxycycline, un éventuel suivi du statut en 25(OH)D peut aussi être abordé avec le clinicien.",
  "guidance_en": "Low-dose (subantimicrobial) doxycycline is a prescription medication; combining it with any supplement or adjusting regimens should be reviewed solely with the prescribing physician or pharmacist (this summary provides no personal dosing advice). Key discussion points include checking the exact supplement label to distinguish pure vitamin D3 from calcium-, magnesium-, iron-, or multivitamin-combined tablets (which require appropriate timing separation to avoid chelation, noting that 40 mg modified-release doxycycline is normally taken on an empty stomach per FDA labeling). Because doxycycline carries a photosensitivity warning prompting sun avoidance, discussing whether periodic serum 25(OH)D monitoring is appropriate can also be helpful.",
  "pmids": [
    "17716313",
    "18672990",
    "20348487",
    "21357860",
    "20937388",
    "27009489",
    "2767766",
    "34866992"
  ],
  "refs": [
    {
      "label": "FDA DailyMed: ORACEA (doxycycline 40 mg) Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=aa15c93a-ff4c-447a-8a21-96da506d8997"
    },
    {
      "label": "Payne et al. (2007) J Clin Periodontol - SDD 2-yr RCT (PMID 17716313)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17716313/"
    },
    {
      "label": "Payne et al. (2011) J Am Dent Assoc - hs-CRP/MMP-9 RCT (PMID 21357860)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21357860/"
    },
    {
      "label": "Golub et al. (2016) Int Dent J - Host-modulating SDD review (PMID 27009489)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27009489/"
    },
    {
      "label": "Meyer et al. (1989) Infection - Milk & doxycycline PK (PMID 2767766)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2767766/"
    },
    {
      "label": "Eljaaly et al. (2021) Saudi J Biol Sci - DTCC chelation (PMID 34866992)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34866992/"
    }
  ]
}
```