<!-- task_key=interaction_evidence_audit:nattokinase_plus_anticoagulants | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Interaction Evidence Audit: Nattokinase + Anticoagulants

**Classification:** `CAUTION` (Severity **4 / 4** — Major Caution; avoid unsupervised co-administration)

### 1. Pharmacological & Mechanistic Profile
- **Pharmacodynamics (Primary Risk):** Nattokinase is a *Bacillus subtilis*-derived fibrinolytic serine protease that degrades fibrin and modifies multiple hemostatic pathways in humans. In an open-label 2-month study (`PMID 19358933`, n = 45, 2 × 2,000 FU/day), plasma fibrinogen decreased by 7–10%, factor VII by 7–14%, and factor VIII by 17–19% across healthy, cardiovascular-risk, and dialysis cohorts (p = 0.003 for fibrinogen; p < 0.001 for FVII/FVIII). A double-blind crossover trial (`PMID 26109079`, n = 12) confirmed acute single-dose (2,000 FU NSK-SD) elevations in fibrin/fibrinogen degradation products (4 h), D-dimer (6–8 h), and antithrombin (2–4 h), reduced factor VIII (4–6 h), and prolonged aPTT (2–4 h), all remaining within normal reference ranges. Overlapping these effects with VKAs (warfarin), DOACs (apixaban, rivaroxaban, edoxaban, dabigatran), heparins, or fondaparinux creates an unpredictable additive bleeding risk.
- **Direct Heparin Interaction:** Surface plasmon resonance (`PMID 26412225`) shows nattokinase binds heparin with ~250 nM affinity (minimum hexasaccharide chain; dependent on 6-O-sulfo and N-sulfo groups) and interferes with heparin–antithrombin binding.
- **Pharmacokinetics & Vitamin K2 Confounder:** No human clinical evidence establishes CYP450, P-gp, UGT, or intestinal chelation interactions for nattokinase. However, while the EU-authorized fermented soybean extract (NSK-SD) removes vitamin K2, unpurified natto supplements may retain variable vitamin K2 levels capable of antagonizing warfarin and destabilizing INR.

### 2. Human Clinical & Safety Evidence
- **Reassuring vs. Null Data:** An observational vascular surgery study (`PMID 34199189`, n = 153, oral nattokinase 100 mg/day) co-administered nattokinase with fondaparinux (DVT) or enoxaparin (phlebitis) in anticoagulation-naïve patients and reported improved symptoms without adverse drug reactions or interactions. Crucially, the authors emphasized clinical follow-up, INR monitoring, and frequent dose adjustments as safety prerequisites; the study lacked randomization, blinding, and warfarin/DOAC arms. Separately, a 3-year double-blind RCT in low-risk healthy adults (`PMID 33843667`, n = 265, 2,000 FU/day) found no significant changes in carotid atherosclerosis or coagulation/fibrinolysis biomarkers.
- **Comparative Context:** A 2024 narrative review (`PMID 39199344`) contrasts prescription NOACs—backed by rigorous thromboembolic outcomes and fixed dosing—with food-derived nattokinase, which lacks comparable efficacy or safety validation in clinical anticoagulation.
- **Severe Hemorrhage & Substitution Signals:**
  - Acute cerebellar hemorrhage occurred after adding nattokinase 400 mg/day for 7 days to aspirin in a patient with cerebral microbleeds (`PMID 18310985`).
  - Fatal hemoperitoneum was reported in an elderly woman associated with over-the-counter nattokinase (`PMID 35003944`).
  - Mechanical aortic valve thrombosis requiring repeat valve replacement occurred after a patient self-substituted nattokinase for warfarin for nearly one year (`PMID 25552810`).

### 3. Why `CAUTION` (Severity 4) Rather Than `NEUTRAL` or Blanket Ban
Given `PMID 34199189` (no ADRs in 153 monitored hospital patients) and the EU regulatory framing (**Commission Implementing Decision (EU) 2017/115**, following EFSA Journal 2016;14(7):4541, evaluating up to 100 mg/day for healthy adults while mandating labelling that *"persons taking medication should only consume the product under medical supervision"*), an absolute universal prohibition overstates the evidence under specialist inpatient monitoring, whereas anything below severity 4 understates documented fatal bleeding and thrombosis signals.

### 4. Clinical Safety Framing (Physician / Pharmacist Only)
- Never initiate, combine, or discontinue nattokinase or a prescribed anticoagulant without guidance from the prescribing physician or pharmacist.
- Do not self-medicate with nattokinase alongside warfarin, DOACs, or heparins—particularly with cerebral microangiopathy, bleeding history, advanced age, or planned surgery.
- Never substitute nattokinase for prescribed anticoagulation.
- Any individualized risk–benefit decision, laboratory monitoring (e.g., INR tracking or bleeding evaluation), or perioperative pause must be directed exclusively by the treating clinician.

```json
{
  "id": "nattokinase_plus_anticoagulants",
  "pair_a": "Nattokinase",
  "pair_b": "Anticoagulants",
  "interaction_type": "CAUTION",
  "severity": 4,
  "name_fr": "Nattokinase + Anticoagulants",
  "name_en": "Nattokinase + Anticoagulants",
  "subtitle_fr": "Double action fibrinolytique et anticoagulante : risque hémorragique majeur sans supervision médicale, et danger critique en cas de substitution d'un anticoagulant prescrit.",
  "subtitle_en": "Overlapping fibrinolytic and anticoagulant activity: major bleeding risk without medical supervision, and critical thrombosis danger if replacing a prescribed anticoagulant.",
  "verdict_fr": "Prudence majeure (4/4) : association déconseillée hors suivi médical spécialisé. Malgré l'absence d'événement indésirable dans une série observationnelle hospitalière sous fondaparinux ou énoxaparine (n = 153), la nattokinase est une enzyme fibrinolytique non standardisée dont le cumul pharmacodynamique avec les anticoagulants (AVK, AOD, héparines) expose à un risque hémorragique potentiellement grave, sans essai randomisé de sécurité. Ne jamais remplacer un anticoagulant prescrit par la nattokinase (risque thrombotique catastrophique documenté). Discussion obligatoire avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Major caution (4/4): avoid combining without specialist medical supervision. Although one open-label hospital cohort reported no adverse events alongside fondaparinux or enoxaparin (n = 153), nattokinase is an unstandardized fibrinolytic supplement whose pharmacodynamic overlap with prescription anticoagulants (VKAs, DOACs, heparins) creates potentially serious bleeding risk, with no randomized safety trials confirming co-administration. Never substitute nattokinase for a prescribed anticoagulant due to documented catastrophic thrombosis risk. Always consult the prescribing physician or pharmacist.",
  "mechanism_fr": "Interaction principalement pharmacodynamique. La nattokinase (sérine protéase issue de la fermentation du soja) dégrade directement la fibrine et modifie l'hémostase chez l'humain : baisse du fibrinogène, des facteurs VII et VIII, hausse de l'antithrombine, des D-dimères et allongement transitoire du TCA. Ces effets s'additionnent à l'inhibition de la coagulation par les AVK (warfarine), les AOD (apixaban, rivaroxaban, édoxaban, dabigatran) ou les héparines. In vitro (résonance plasmonique de surface), la nattokinase se lie à l'héparine (affinité ~250 nM, chaîne minimale hexasaccharidique) et interfère avec le complexe héparine-antithrombine. Aucune interaction clinique CYP450, P-gp, UGT ou de chélation n'est documentée. Si l'extrait autorisé UE (NSK-SD) est dépourvu de vitamine K2, des extraits non purifiés peuvent en contenir et perturber l'INR sous AVK.",
  "mechanism_en": "Primarily a pharmacodynamic interaction. Nattokinase (a serine protease from fermented soy) directly degrades fibrin and alters human hemostasis—lowering fibrinogen, factor VII, and factor VIII while elevating antithrombin and D-dimer and transiently prolonging aPTT. These effects overlap with VKAs (warfarin), DOACs (apixaban, rivaroxaban, edoxaban, dabigatran), and heparins. In vitro surface plasmon resonance shows nattokinase binds heparin (~250 nM affinity; minimum hexasaccharide length) and interferes with heparin–antithrombin interactions. No human clinical CYP450, P-gp, UGT, or chelation interactions are established. While the EU-authorized extract (NSK-SD) removes vitamin K2, unpurified natto extracts may retain variable vitamin K2 that can destabilize VKA (warfarin) INR control.",
  "clinical_evidence_fr": "Preuves humaines directes limitées et contrastées. Deux études montrent un effet hémostatique : à 2 × 2 000 FU/j pendant 2 mois (n = 45, essai ouvert), baisse du fibrinogène (7–10 %), du facteur VII (7–14 %) et du facteur VIII (17–19 %) ; une dose unique de 2 000 FU (essai croisé randomisé, n = 12) élève D-dimères, PDF et antithrombine, abaisse le facteur VIII et prolonge le TCA dans les normes. Un essai randomisé sur 3 ans (n = 265, 2 000 FU/j, sujets sains) n'a toutefois montré aucun effet sur la coagulation ni l'athérosclérose. Une cohorte hospitalière (n = 153, 100 mg/j avec fondaparinux ou énoxaparine) n'a signalé aucun effet indésirable, sous surveillance de l'INR et ajustements posologiques. Des cas graves alertent : hémorragie cérébelleuse avec aspirine (400 mg/j × 7 j), hémopéritoine fatal associé à la nattokinase et thrombose de valve mécanique après arrêt de la warfarine.",
  "clinical_evidence_en": "Direct human evidence is limited and mixed. Two trials confirm hemostatic activity: open-label 2 × 2,000 FU/day for 2 months (n = 45) reduced fibrinogen (7–10%), factor VII (7–14%), and factor VIII (17–19%); a double-blind crossover single 2,000 FU dose (n = 12) raised D-dimer, FDP, and antithrombin, lowered factor VIII, and prolonged aPTT within normal limits. However, a 3-year RCT in low-risk healthy adults (n = 265, 2,000 FU/day) found no significant coagulation biomarker or atherosclerosis changes. One hospital observational study (n = 153, 100 mg/day with fondaparinux or enoxaparin) recorded no adverse events but stressed INR monitoring and dose adjustment. Severe case reports underscore hazards: cerebellar hemorrhage with aspirin (400 mg/day for 7 days, cerebral microbleeds), fatal hemoperitoneum associated with OTC nattokinase, and mechanical aortic valve thrombosis after substituting nattokinase for warfarin.",
  "guidance_fr": "Ne jamais débuter, associer ni arrêter la nattokinase ou un anticoagulant prescrit sans l'accord préalable du médecin prescripteur ou du pharmacien. La décision d'exécution (UE) 2017/115 (suite à l'avis EFSA 2016) impose d'ailleurs la mention que les personnes sous traitement médicamenteux ne doivent consommer l'extrait fermenté de soja que sous surveillance médicale. En pratique clinique, éviter tout ajout en automédication sous AVK, AOD ou héparine, particulièrement en cas de microangiopathie cérébrale, d'antécédent hémorragique ou d'intervention programmée. Ne jamais utiliser la nattokinase comme substitut d'un anticoagulant. Toute évaluation de bénéfice/risque, de suivi biologique éventuel (INR, signes cliniques de saignement) ou de fenêtre d'arrêt péri-opératoire relève exclusivement du médecin.",
  "guidance_en": "Never start, combine, or discontinue nattokinase or a prescribed anticoagulant without prior consultation with the prescribing physician or pharmacist. Consistently, EU Commission Implementing Decision (EU) 2017/115 (following the 2016 EFSA opinion) mandates labelling stating that persons taking medication should consume fermented soybean extract only under medical supervision. Avoid unsupervised self-medication alongside VKAs, DOACs, or heparins—especially with cerebral microbleeds, prior bleeding, or upcoming procedures. Never substitute nattokinase for prescribed anticoagulation. Any risk–benefit assessment, laboratory monitoring (such as INR surveillance or bleeding symptom review), or perioperative management plan belongs strictly to the treating clinician.",
  "pmids": [
    "39199344",
    "34199189",
    "26412225",
    "18310985",
    "25552810",
    "19358933",
    "26109079",
    "35003944"
  ],
  "refs": [
    {
      "label": "Biomolecules 2024 — NOACs vs. Nattokinase Review (PMID 39199344)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39199344/"
    },
    {
      "label": "Nutrients 2021 — Real-Life Vascular Safety Cohort (PMID 34199189)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34199189/"
    },
    {
      "label": "Glycoconj J 2015 — Nattokinase & Heparin/GAGs Binding (PMID 26412225)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26412225/"
    },
    {
      "label": "Nutr Res 2009 — Fibrinogen, Factor VII & VIII Trial (PMID 19358933)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19358933/"
    },
    {
      "label": "Intern Med 2008 — Cerebellar Hemorrhage Case Report (PMID 18310985)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18310985/"
    },
    {
      "label": "Proc BUMC 2015 — Valve Thrombosis After Warfarin Substitution (PMID 25552810)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25552810/"
    }
  ]
}
```