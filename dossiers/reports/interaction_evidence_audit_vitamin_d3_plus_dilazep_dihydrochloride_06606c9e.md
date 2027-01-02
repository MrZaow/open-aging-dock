<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_dilazep_dihydrochloride | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Vitamin D3 + Dilazep Dihydrochloride

## Executive Classification
- **Verdict / Interaction Type:** `NEUTRAL`
- **Severity:** `1 / 4` (no documented human clinical interaction; theoretical mechanisms unconfirmed)
- **Category:** OTC × Rx (fat-soluble secosteroid × coronary vasodilator / antiplatelet / ENT1 nucleoside-transport inhibitor)

## 1. Direct Human Clinical Evidence
Targeted live PubMed queries combining `dilazep` with vitamin D terms (`vitamin D`, `cholecalciferol`, `calcitriol`, `calcifediol`, `ergocalciferol`, `alfacalcidol`) returned **0 publications** in both title/abstract and all-field searches. No clinical trial, pharmacokinetic interaction study, or case report documents a direct interaction between oral cholecalciferol and dilazep dihydrochloride.

## 2. Pharmacokinetic Evaluation (PK)
- **Human PK baseline of dilazep:** In hypertensive patients receiving a 600 mg oral dose (`n=6`, Sambhi et al., 1989; PMID 2724090), dilazep showed rapid absorption (`tmax` 1.40 ± 0.82 h), monoexponential elimination (`t1/2` 3.04 ± 1.34 h), and a steady-state plasma concentration of `25.6 ng/mL` during chronic 300 mg/day dosing (100 mg TID).
- **Bidirectional ABCB1 (P-gp) theoretical axis:**
  - *In vitro*, dilazep inhibited P-gp-mediated `[3H]vinblastine` efflux in `CH(R)C5`, `LLC-PK1`, and `OK` cell monolayers (Leung & Bendayan, 1999; PMID 10543726).
  - Separately, ABCB1 mediates enterocytic efflux and transintestinal excretion of cholecalciferol and `25(OH)D3` in cell models and `Abcb1-/-` mice, and the `ABCB1` variant `rs17064` correlated with fasting `25(OH)D3` in 39 healthy men (Margier et al., 2019; PMID 30222077).
  - Conversely, active `1,25(OH)2D3` transcriptionally induces human intestinal `ABCB1` via VDR/RXR binding to the `-7.8 kb` NURREM region in LS174T cells (Tachibana et al., 2009; PMID 19460946).
  - **Clinical translation gap:** No human data test whether oral dilazep (low systemic `Css`) alters vitamin D3 absorption or whether vitamin D3 repletion modifies dilazep disposition via intestinal ABCB1 induction.
- **CYP3A4 context:** In a 2-phase human probe study (Tuey et al., 2022; PMID 35678297), cholecalciferol repletion increased oral midazolam clearance in healthy controls (`n=5`, median `+10.5 L/h`, IQR `0.62–16.7 L/h`) but produced no change in CKD patients (`n=14`). Dilazep is not clinically established as a major CYP3A4-perpetrator or narrow-index CYP3A4 substrate, so clinical relevance remains unproven.
- **Chelation / ENT1:** No physicochemical chelation or equilibrative nucleoside transporter (ENT1) competition is documented with cholecalciferol.

## 3. Pharmacodynamic Evaluation (PD)
- **Not diltiazem (critical distinction):** Dilazep should not be confused with the benzothiazepine calcium-channel blocker diltiazem. In isolated blood-perfused dog atrium (Kobayashi et al., 1986; PMID 3485962), dilazep displayed weaker negative inotropic (`verapamil > diltiazem > bepridil = dilazep`) and negative chronotropic (`diltiazem > verapamil > AQ-A 39 > dilazep`) calcium-antagonistic effects, with no significant sinoatrial conduction delay. In humans titrated up to 900 mg/day, oral dilazep produced no significant changes in heart rate, blood pressure, or ventricular indices (PMID 2724090). Routine vitamin D3 repletion has no demonstrated hemodynamic antagonism with dilazep.
- **Antiplatelet profile:** Dilazep is prescribed for antiplatelet and vasodilatory effects; cholecalciferol has no established additive bleeding risk with dilazep.
- **Renal population overlap (not synergy):** Dilazep (300 mg/day) has human clinical studies in early diabetic nephropathy (`n=37`, Koide et al., 1995; PMID 8583701) and ADPKD microalbuminuria (`n=12` normotensive, `n=10` hypertensive, Nakamura et al., 2001; PMID 11340355), where 6 months lowered urinary albumin excretion from `130 ± 52` to `46 ± 26 μg/min` (`p < 0.01`) only in normotensive ADPKD patients. Although vitamin D deficiency frequently coexists with CKD, no human trial tested the combination; overlapping renal indications do **not** establish pharmacologic synergy.

## 4. Clinical Safety Framing (Physician / Pharmacist Discussion Only)
Because dilazep dihydrochloride is a prescription medication, any vitamin D3 supplementation—or substitution with active prescription vitamin D analogs (calcitriol, alfacalcidol)—should be discussed with the prescribing physician or pharmacist. Routine clinical review is particularly sensible when underlying CKD is present (calcium/mineral monitoring and renal function context), and product names should be double-checked to avoid confusing dilazep with diltiazem. No personal dosing advice is provided here.

```json
{
  "id": "vitamin_d3_plus_dilazep_dihydrochloride",
  "pair_a": "Vitamin D3",
  "pair_b": "Dilazep Dihydrochloride",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Chlorhydrate de dilazep",
  "name_en": "Vitamin D3 + Dilazep Dihydrochloride",
  "subtitle_fr": "Aucune interaction clinique documentée ; chevauchement théorique ABCB1/P-gp non confirmé chez l'humain.",
  "subtitle_en": "No documented clinical interaction; theoretical ABCB1/P-gp overlap remains unconfirmed in humans.",
  "verdict_fr": "Neutre (gravité 1/4) : aucune étude clinique, pharmacocinétique ou observation humaine ne documente d'interaction directe entre la vitamine D3 (cholécalciférol) et le chlorhydrate de dilazep. Un chevauchement préclinique via la P-glycoprotéine (ABCB1) et une faible activité antagoniste calcique du dilazep restent strictement théoriques et ne constituent ni une contre-indication ni une synergie démontrée.",
  "verdict_en": "Neutral (severity 1/4): no human clinical, pharmacokinetic, or case-report evidence documents a direct interaction between vitamin D3 (cholecalciferol) and dilazep dihydrochloride. Preclinical overlap at P-glycoprotein (ABCB1) and dilazep's weak calcium-antagonistic activity remain purely theoretical and represent neither a contraindication nor a proven synergy.",
  "mechanism_fr": "Aucun conflit de chélation ni d'inhibition directe du transporteur nucléosidique ENT1 n'est connu. Sur le plan théorique, le dilazep inhibe la P-gp (ABCB1) in vitro, tandis que l'ABCB1 participe à l'efflux intestinal du cholécalciférol et du 25(OH)D3 et que le 1,25(OH)2D3 induit son expression via VDR/RXR. La réplétion en vitamine D3 a aussi augmenté la clairance du midazolam (sonde CYP3A4) chez des témoins sains, mais pas en maladie rénale chronique (MRC), sans rôle clinique majeur établi pour le dilazep sur le CYP3A4. Contrairement au diltiazem, le dilazep présente une action calcique très modérée et n'a pas d'effet tensionnel significatif chez l'humain.",
  "mechanism_en": "No chemical chelation or direct ENT1 nucleoside-transporter conflict is known. Theoretically, dilazep inhibits P-gp (ABCB1) in vitro, whereas ABCB1 mediates intestinal efflux of cholecalciferol and 25(OH)D3 and 1,25(OH)2D3 induces ABCB1 transcription via VDR/RXR. Vitamin D3 repletion also increased oral midazolam (CYP3A4 probe) clearance in healthy controls but not in chronic kidney disease (CKD); however, dilazep has no established major clinical CYP3A4 role. Unlike diltiazem, dilazep exerts only weak calcium-channel blockade without significant blood pressure or heart rate changes in humans.",
  "clinical_evidence_fr": "Une recherche PubMed ciblée sur la paire vitamine D / dilazep ne retourne aucune publication (0 résultat). Chez l'humain, le dilazep oral (t1/2 3,04 h ; concentration d'équilibre 25,6 ng/mL à 300 mg/j) n'a pas modifié la pression artérielle ni la fréquence cardiaque jusqu'à 900 mg/j (PMID 2724090). Les données ABCB1 (PMID 10543726, 30222077, 19460946) et CYP3A4 (PMID 35678297) sont indirectes et mécanistiques. Le dilazep (300 mg/j) a été étudié séparément dans la néphropathie diabétique précoce (n=37, PMID 8583701) et la polykystose rénale autosomique dominante (n=12 normotendus, n=10 hypertendus, PMID 11340355), sans essai combiné avec la vitamine D3.",
  "clinical_evidence_en": "Targeted PubMed searches for the vitamin D / dilazep pair yield 0 publications. In humans, oral dilazep (t1/2 3.04 h; steady-state concentration 25.6 ng/mL at 300 mg/day) produced no significant blood pressure or heart rate changes up to 900 mg/day (PMID 2724090). Available ABCB1 (PMID 10543726, 30222077, 19460946) and CYP3A4 (PMID 35678297) findings are indirect mechanistic or probe studies. Dilazep (300 mg/day) has been evaluated separately in early diabetic nephropathy (n=37, PMID 8583701) and ADPKD (n=12 normotensive, n=10 hypertensive, PMID 11340355), with no combined trial assessing vitamin D3.",
  "guidance_fr": "Le chlorhydrate de dilazep étant un médicament sur ordonnance, toute supplémentation en vitamine D3 (en vente libre) doit être discutée avec le médecin prescripteur ou le pharmacien, sans recommandation posologique personnalisée. Vérifier le nom exact du traitement pour éviter toute confusion avec le diltiazem. En cas de maladie rénale chronique associée — indication fréquente du dilazep — un suivi médical du bilan phosphocalcique et rénal est pertinent, en distinguant bien le cholécalciférol des analogues actifs sur ordonnance (calcitriol, alfacalcidol).",
  "guidance_en": "Because dilazep dihydrochloride is a prescription medication, any OTC vitamin D3 supplementation should be reviewed with the prescribing physician or pharmacist; no personal dosing advice is provided. Confirm the exact drug name to avoid confusion with diltiazem. When underlying chronic kidney disease is present—a common clinical context for dilazep—physician-directed calcium and renal monitoring is appropriate, distinguishing OTC cholecalciferol from active prescription vitamin D analogs (calcitriol, alfacalcidol).",
  "pmids": [
    "2724090",
    "10543726",
    "30222077",
    "19460946",
    "35678297",
    "3485962",
    "8583701",
    "11340355"
  ],
  "refs": [
    {
      "label": "Sambhi et al. (1989) - Dilazep oral pharmacokinetics & hemodynamics (PMID 2724090)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2724090/"
    },
    {
      "label": "Leung & Bendayan (1999) - Dilazep & P-gp inhibition in vitro (PMID 10543726)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10543726/"
    },
    {
      "label": "Margier et al. (2019) - ABCB1 efflux of vitamin D3 & 25(OH)D3 (PMID 30222077)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30222077/"
    },
    {
      "label": "Tachibana et al. (2009) - VDR induction of human intestinal ABCB1 (PMID 19460946)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19460946/"
    },
    {
      "label": "Tuey et al. (2022) - Cholecalciferol repletion & CYP3A4 midazolam PK (PMID 35678297)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Koide et al. (1995) - Dilazep in early diabetic nephropathy (PMID 8583701)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8583701/"
    }
  ]
}
```