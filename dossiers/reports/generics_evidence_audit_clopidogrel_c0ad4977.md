<!-- task_key=generics_evidence_audit:clopidogrel | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Clopidogrel — Off-Patent Rx Longevity Evidence Audit

> **Physician-discussion summary only.** Clopidogrel is a prescription-only P2Y12 antiplatelet generic. This audit never provides personal dosing, self-medication, or prescribing advice. Longevity, healthy-aging, and primary-prevention use is **strictly off-label and unsupported**.

## Verdict: TIER_2 (Indication-Specific Secondary Prevention Only)

Clopidogrel has strong, replicated RCT and individual patient data (IPD) meta-analysis evidence for **secondary prevention** in established coronary artery disease (CAD), acute coronary syndrome (ACS), post-PCI stenting, prior ischemic stroke, and symptomatic peripheral arterial disease (PAD). It does **not** qualify as a general longevity drug (`TIER_1` rejected) because:

- Monotherapy trials vs aspirin show **no all-cause mortality reduction**.
- **No RCT** establishes benefit for primary prevention, frailty, dementia, cancer, or cellular aging biomarkers in healthy adults.
- Dual therapy (clopidogrel + aspirin) in asymptomatic patients with multiple risk factors showed **no benefit and higher CV death** in CHARISMA.

## Landmark Human Trials & Meta-Analyses

| Study | PMID | Design & Population | Key Hard Endpoints |
| :--- | :--- | :--- | :--- |
| **Valgimigli et al.** (*Lancet* 2025) | `40902613` | IPD, 7 RCTs, CAD (n=28,982), clopidogrel vs aspirin, median 2.3 yr | MACCE (5.5 yr): 2.61 vs 2.99/100 PY (**HR 0.86**, 0.77–0.96, p=0.0082). Mortality & major bleeding (HR 0.94, 0.74–1.21, p=0.64) did not differ. |
| **SMART-CHOICE 3** (*Lancet* 2025) | `40174599` | High-risk post-PCI (n=5,506), 75 mg vs aspirin 100 mg, median 2.3 yr | 3-yr death/MI/stroke: 4.4% vs 6.6% (**HR 0.71**, 0.54–0.93, p=0.013); MI HR 0.54 (0.33–0.90); all-cause death HR 0.71 (0.49–1.02). |
| **PANTHER** (*JACC* 2023) | `37407118` | IPD, 7 RCTs, CAD (n=24,325), P2Y12 (62% clopidogrel) vs aspirin, 2 yr | CV death/MI/stroke: **HR 0.88** (0.79–0.97, p=0.012); MI HR 0.77 (p<0.001); major bleeding HR 0.87 (p=0.23). |
| **HOST-EXAM Extended** (*Circulation* 2023) | `36342475` | Post-DES (n=4,717 PP of 5,438; 24-mo *Lancet* 2021 `34010616`), median 5.8 yr | Net composite: 12.8% vs 16.9% (**HR 0.74**, 0.63–0.86, p<0.001); BARC ≥2 bleed HR 0.74 (p=0.016); death **HR 1.04** (0.82–1.31, p=0.742). |
| **CHARISMA** (*NEJM* 2006) | `16531616` | CVD or multiple risk factors (n=15,603), DAPT vs aspirin, median 28 mo | Overall RR 0.93 (p=0.22). **Asymptomatic subgroup**: RR 1.20 (p=0.20); **CV death 3.9% vs 2.2% (p=0.01)**. |
| **CURE** (*NEJM* 2001) | `11519503` | NSTE-ACS (n=12,562), 300 mg load + 75 mg/d + aspirin, 3–12 mo | CV death/MI/stroke: 9.3% vs 11.4% (**RR 0.80**, 0.72–0.90, p<0.001); major bleed 3.7% vs 2.7% (RR 1.38, p=0.001). |
| **CAPRIE** (*Lancet* 1996) | `8918275` | Stroke/MI/PAD (n=19,185), 75 mg vs aspirin 325 mg, mean 1.91 yr | Annual stroke/MI/vascular death: 5.32% vs 5.83% (**RRR 8.7%**, 0.3–16.5, p=0.043); GI bleed 0.52% vs 0.72%. |

## Hard Aging Endpoints vs Surrogates

- **Cardiovascular morbidity:** Clearly reduced in secondary prevention (recurrent MI and stroke).
- **All-cause mortality:** Neutral vs aspirin monotherapy (HOST-EXAM Extended HR 1.04; Valgimigli 2025 no difference).
- **Dementia, cancer, frailty, T2DM, renal function, aging clocks:** No confirmed RCT benefit; primary-prevention antiplatelet therapy shifts net risk toward bleeding in healthy older adults.

## Pharmacokinetics, CYP2C19 & Safety Monitoring

- **ADME (FDA DailyMed PLAVIX, 2025):** Oral absorption ≥50%; ~85% of circulating metabolites are an inactive esterase-hydrolyzed carboxylic acid. Two-step hepatic CYP bioactivation (CYP1A2, CYP2B6, CYP3A, and **CYP2C19**) forms the active thiol metabolite (t½ ~30 min; parent t½ ~6 h). Platelet inhibition lasts 7–10 days. Five-day excretion: ~50% urine, ~46% feces.
- **Organ impairment:** Severe hepatic impairment shows similar platelet inhibition to healthy subjects. Moderate-to-severe renal impairment (CrCl 5–60 mL/min) shows low (25%) ADP-induced platelet inhibition; clinical data remain limited.
- **Pharmacogenetics & Interactions:** **FDA boxed warning** and **CPIC 2022** (`35034351`) flag CYP2C19 intermediate/poor metabolizers for reduced platelet inhibition and higher MACCE risk. **Avoid omeprazole and esomeprazole** (CYP2C19 inhibition). Review **repaglinide** (CYP2C8), CYP2C19 inducers, anticoagulants, NSAIDs, and SSRIs/SNRIs.
- **Contraindications & Monitoring:** Active pathological bleeding (peptic ulcer, intracranial hemorrhage), severe hypersensitivity, rare TTP, and thrombotic rebound upon premature stop (label advises stopping 5 days before elective major-bleeding-risk surgery under clinician guidance). Monitoring: CBC (hemoglobin, platelets), eGFR/creatinine, ALT/AST, BP, bleeding signs, interaction review, and CYP2C19 genotyping where indicated.

```json
{
  "id": "clopidogrel",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Clopidogrel (générique de Plavix)",
  "name_en": "Clopidogrel (generic Plavix)",
  "subtitle_fr": "Inhibiteur P2Y12 en prévention cardiovasculaire secondaire — non indiqué pour la longévité de l’adulte sain",
  "subtitle_en": "P2Y12 antiplatelet for secondary cardiovascular prevention — not indicated for healthy-adult longevity",
  "verdict_fr": "Niveau 2 (preuve ciblée, sur ordonnance uniquement). Le clopidogrel réduit de façon reproductible les événements cardiovasculaires majeurs (MACE/MACCE) chez les patients atteints d’athérosclérose avérée ou après angioplastie coronaire avec stent, surpassant l’aspirine seule sur l’infarctus et l’AVC sans surcroît d’hémorragies majeures dans les méta-analyses récentes. En revanche, aucun essai randomisé ne démontre de gain de mortalité globale ni de bénéfice anti-âge, cognitif ou anticancéreux chez l’adulte sain ; toute utilisation à visée longévité est hors AMM et expose à un risque hémorragique injustifié. À discuter strictement avec un médecin en contexte de prévention secondaire.",
  "verdict_en": "Tier 2 (indication-specific evidence, Rx only). Clopidogrel reproducibly lowers major adverse cardiovascular and cerebrovascular events (MACE/MACCE) in patients with established atherosclerosis or after coronary stenting, outperforming aspirin monotherapy on MI and stroke without excess major bleeding in recent meta-analyses. However, no randomized trial establishes an all-cause mortality benefit or anti-aging, cognitive, or cancer-prevention effect in healthy adults; longevity use is strictly off-label and imposes unwarranted bleeding risk. Strictly a physician-discussion summary for secondary prevention contexts.",
  "profile_fr": "Thiénopyridine de deuxième génération (prodrogue), inhibiteur irréversible du récepteur plaquettaire P2Y12 à l’ADP. Hors brevet depuis des années, disponible en générique peu coûteux. Mécanisme purement antithrombotique (prévention de l’agrégation plaquettaire et des thromboses artérielles) sans action directe démontrée sur les biomarqueurs cellulaires du vieillissement humain (sénescence, épigénétique, mTOR ou fragilité). Cible clinique : adultes avec maladie coronarienne, antécédent d’infarctus, d’AVC ischémique, d’artériopathie oblitérante périphérique symptomatique ou pose récente de stent coronaire.",
  "profile_en": "Second-generation thienopyridine prodrug that irreversibly blocks the platelet ADP P2Y12 receptor. Long off-patent and widely available as an inexpensive generic. Its mechanism is antithrombotic (preventing platelet aggregation and arterial thrombosis) with no proven direct activity on human cellular aging hallmarks (senescence, epigenetic clocks, mTOR, or frailty). Clinical target population: adults with established coronary artery disease, prior myocardial infarction, ischemic stroke, symptomatic peripheral arterial disease, or prior coronary stenting.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin uniquement, aucune recommandation posologique personnelle) : comprimés oraux filmés. En maintenance à long terme en monothérapie (CAPRIE, HOST-EXAM, SMART-CHOICE 3), le schéma évalué était de 75 mg une fois par jour. Dans les essais de syndrome coronarien aigu avec bithérapie (CURE), le protocole évaluait une dose de charge de 300 mg suivie de 75 mg/jour en association avec l’aspirine pendant 3 à 12 mois. Toute adaptation ou interruption (notamment avant chirurgie programmée, classiquement 5 jours avant selon le RCP) relève exclusivement du prescripteur.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only; not personal dosing advice): oral film-coated tablets. Long-term monotherapy maintenance trials (CAPRIE, HOST-EXAM, SMART-CHOICE 3) studied 75 mg once daily. In acute coronary syndrome dual-therapy trials (CURE), protocols studied a 300 mg loading dose followed by 75 mg once daily alongside aspirin for 3 to 12 months. Any initiation, adjustment, or interruption (e.g., typically 5 days before major elective surgery per FDA labeling) must be managed solely by the prescribing clinician.",
  "safety_fr": "Statut hors AMM : l’usage du clopidogrel pour la longévité, le vieillissement en bonne santé ou la prévention primaire est strictement hors AMM et déconseillé (balance bénéfice-risque défavorable). Risques majeurs : hémorragies (digestives, intracrâniennes, sévères), purpura thrombotique thrombocytopénique (PTT, rare mais grave), réactivité croisée entre thiénopyridines et rebond thrombotique en cas d’arrêt prématuré. Contre-indications : saignement pathologique actif, hypersensibilité sévère. Surveillance clinique et biologique recommandée selon le médecin : numération formule sanguine (hémoglobine, plaquettes), créatinine/DFGe, bilan hépatique (ALAT/ASAT), pression artérielle, recherche de signes hémorragiques, et discussion d’un génotypage CYP2C19 (encadré d’alerte FDA pour métaboliseurs lents) ainsi qu’une revue des interactions médicamenteuses.",
  "safety_en": "Off-label status: use of clopidogrel for longevity, healthy aging, or primary prevention is strictly off-label and unsupported (unfavorable risk-benefit balance). Key risks: bleeding (GI, intracranial, severe), rare but life-threatening thrombotic thrombocytopenic purpura (TTP), thienopyridine cross-reactivity, and thrombotic rebound upon premature discontinuation. Contraindications: active pathological bleeding and severe hypersensitivity. Monitoring to discuss with a physician: CBC (hemoglobin, platelets), renal function (eGFR/creatinine), liver enzymes (ALT/AST), blood pressure, bleeding symptoms, and potential CYP2C19 genotyping (FDA boxed warning for poor metabolizers) plus comprehensive drug-interaction review.",
  "human_evidence_fr": "Preuves solides en prévention secondaire uniquement : CAPRIE (1996, n=19 185) a montré -8,7 % de risque relatif AVC/IDM/décès vasculaire vs aspirine 325 mg (p=0,043). CURE (2001, n=12 562, SCA ST-) : -20 % avec aspirine (9,3 % vs 11,4 %, RR 0,80, p<0,001), hémorragies majeures accrues (3,7 % vs 2,7 %). HOST-EXAM Extended (2023, 5,8 ans) : critère net réduit (12,8 % vs 16,9 %, HR 0,74, p<0,001), mortalité inchangée (HR 1,04, p=0,742). SMART-CHOICE 3 (2025, n=5 506) : HR 0,71 (p=0,013). Méta-analyse IPD Valgimigli (Lancet 2025, 7 ECR, n=28 982) : MACCE réduit (HR 0,86, p=0,0082), mortalité et hémorragies majeures similaires (HR 0,94, p=0,64). Alerte prévention primaire : CHARISMA (2006, n=15 603) neutre (RR 0,93, p=0,22), surmortalité CV chez les asymptomatiques (3,9 % vs 2,2 %, p=0,01). Aucune preuve ECR sur démence, cancer ou fragilité.",
  "human_evidence_en": "Strong evidence exclusively in secondary prevention: CAPRIE (1996, n=19,185) showed an 8.7% relative reduction in ischemic stroke/MI/vascular death vs aspirin 325 mg (p=0.043). CURE (2001, n=12,562, NSTE-ACS) cut CV events by 20% with aspirin (9.3% vs 11.4%, RR 0.80, p<0.001), raising major bleeding (3.7% vs 2.7%). HOST-EXAM Extended (2023, median 5.8 yr) cut net events (12.8% vs 16.9%, HR 0.74, p<0.001) without changing all-cause death (HR 1.04, p=0.742). SMART-CHOICE 3 (2025, n=5,506): HR 0.71 (p=0.013). Valgimigli IPD meta-analysis (Lancet 2025, 7 RCTs, n=28,982): lower MACCE (HR 0.86, p=0.0082), similar mortality and major bleeding (HR 0.94, p=0.64). Primary-prevention warning: CHARISMA (2006, n=15,603) was neutral (RR 0.93, p=0.22) with higher CV death in asymptomatic patients (3.9% vs 2.2%, p=0.01). No RCT evidence for dementia, cancer, or frailty.",
  "pk_liver_fr": "Absorption orale ≥ 50 % ; environ 85 % des métabolites circulants correspondent à un dérivé acide carboxylique inactif hydrolysé par des estérases. Bioactivation hépatique CYP en 2 étapes (CYP1A2, CYP2B6, CYP3A et CYP2C19) en métabolite thiol actif (demi-vie ~30 min ; molécule mère ~6 h). Inhibition plaquettaire durant la vie des plaquettes (7–10 jours). Excrétion sur 5 jours : ~50 % urinaire, ~46 % fécale. Insuffisance hépatique sévère : inhibition similaire au sujet sain ; insuffisance rénale modérée à sévère (ClCr 5–60 mL/min) : inhibition plaquettaire faible (25 %, données limitées). Interactions majeures : éviter oméprazole/ésoméprazole (CYP2C19), surveiller répaglinide (CYP2C8), inducteurs CYP2C19, anticoagulants, AINS et ISRS/IRSN (saignement additif). CPIC 2022 signale un surrisque de MACCE et renforce le guidage génotypique chez les métaboliseurs lents/intermédiaires CYP2C19.",
  "pk_liver_en": "Oral absorption is at least 50%; ~85% of circulating metabolites are an inactive esterase-hydrolyzed carboxylic acid derivative. Two-step hepatic CYP bioactivation (CYP1A2, CYP2B6, CYP3A, and CYP2C19) yields the active thiol metabolite (t½ ~30 min; parent t½ ~6 h). Platelet inhibition persists for the platelet lifespan (7–10 days). Five-day excretion: ~50% urine, ~46% feces. Severe hepatic impairment shows similar platelet inhibition to healthy subjects; moderate-to-severe renal impairment (CrCl 5–60 mL/min) shows low (25%) ADP-induced platelet inhibition with limited clinical data. Major interactions: avoid omeprazole/esomeprazole (CYP2C19); monitor repaglinide (CYP2C8), CYP2C19 inducers, anticoagulants, NSAIDs, and SSRIs/SNRIs (additive bleeding). CPIC 2022 flags increased MACCE risk and strengthens genotype-guided recommendations for CYP2C19 intermediate/poor metabolizers.",
  "pmids": [
    "40902613",
    "40174599",
    "37407118",
    "36342475",
    "16531616",
    "11519503",
    "8918275",
    "35034351"
  ],
  "refs": [
    {
      "label": "Valgimigli et al. — Clopidogrel vs aspirin IPD meta-analysis (Lancet 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40902613/"
    },
    {
      "label": "SMART-CHOICE 3 — Clopidogrel vs aspirin post-PCI (Lancet 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40174599/"
    },
    {
      "label": "PANTHER — P2Y12 inhibitor vs aspirin monotherapy (JACC 2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37407118/"
    },
    {
      "label": "CHARISMA — Dual antiplatelet therapy neutral/harm subgroup (NEJM 2006)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16531616/"
    },
    {
      "label": "CPIC 2022 Guideline — CYP2C19 genotype and clopidogrel therapy",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35034351/"
    },
    {
      "label": "FDA DailyMed — PLAVIX (clopidogrel) prescribing information (2025)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227"
    }
  ]
}
```