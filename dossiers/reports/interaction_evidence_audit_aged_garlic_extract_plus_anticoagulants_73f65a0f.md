<!-- task_key=interaction_evidence_audit:aged_garlic_extract_plus_anticoagulants | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Verdict: CAUTION (Severity 2/4)

Evidence for **Aged Garlic Extract (AGE) + Anticoagulants** requires distinguishing **AGE specifically** (water-soluble, standardized in S-allyl-cysteine) from raw garlic, garlic powder, or allicin-rich garlic oil, and distinguishing **warfarin** (where small prospective human studies exist) from **direct oral anticoagulants (DOACs)** and **heparins** (no dedicated human interaction trials). Overall, clinical data do **not** establish a contraindication, yet antiplatelet activity, narrow therapeutic indices, and unstudied DOAC transporter pathways support **moderate caution** with physician or pharmacist oversight.

### Pharmacodynamic & Pharmacokinetic Mechanisms
- **Antiplatelet pharmacodynamics:** In isolated human platelets (n=14; PMID 26764324), AGE inhibited ADP-induced aggregation across tested concentrations by increasing cyclic nucleotides (cAMP and cGMP), inhibiting fibrinogen binding to activated platelets (GPIIb/IIIa pathway), and preventing platelet shape change. Additive hemostatic effects with anticoagulants are therefore biologically plausible even without INR shifts.
- **CYP metabolism:** No AGE-specific human CYP cocktail study was identified. In a 28-day human probe-drug trial using **garlic oil** (n=12 healthy adults; PMID 12235448), CYP2E1 activity decreased by 39% (P=0.030), whereas CYP1A2, CYP2D6, and CYP3A4 showed no significant changes. Because garlic oil composition differs substantially from water-soluble AGE, direct CYP2C9/CYP3A4 modulation by AGE remains unproven in humans.
- **Drug transporters (P-gp / MRP2):** Preclinically, AGE stimulated P-glycoprotein (P-gp) and MRP2-mediated efflux in rat jejunum, though P-gp efflux of Rhodamine 123 was unchanged in Caco-2 monolayers (PMID 19336907). If translatable to humans, intestinal P-gp modulation could theoretically lower bioavailability of P-gp substrate DOACs (notably dabigatran etexilate and edoxaban, and potentially apixaban/rivaroxaban).

### Human Clinical Evidence
- **Warfarin pilot RCT (PMID 16484565):** Macan et al. (2006) screened 66 patients, randomized 52 on warfarin, and completed 48 (30 men, 18 women; mean age 56 ± 10 y). AGE 5 mL twice daily for 12 weeks produced **no evidence of increased hemorrhage** and no significant excess of minor adverse events (headache, fatigue, colds, dizziness) versus placebo.
- **Warfarin PK/PD crossover study (PMID 18516070):** In 12 healthy men (known CYP2C9/VKORC1 genotypes), 2 weeks of garlic pretreatment before a single 25 mg warfarin dose did not significantly alter S-/R-warfarin pharmacokinetics, plasma protein binding, INR AUC, platelet aggregation, or clotting factor activity (unlike cranberry, which raised INR AUC by 30%).
- **Antiplatelet combination crossover (PMID 21713089):** In type 2 diabetes patients (14 enrolled, 10 completed), 600 mg AGE inhibited platelet aggregation at 2 h after single and 7-day dosing, but coadministration with cilostazol (100 mg) did not further enhance antiplatelet activity over cilostazol alone. (Relevant as a pharmacodynamic proxy; cilostazol is a PDE3-inhibitor antiplatelet, not an anticoagulant.)
- **Observational warfarin TTR cohort (PMID 21558883):** Among 250 atrial fibrillation patients on warfarin (69 ± 10 y), frequent users of multiple herbal foods (>1 herb, ≥4 times/week; garlic reported by 80.4%, ginger 74.8%, papaya 55.2%, green tea 50.4%) had slightly lower optimal INR (2.0–3.0) time-in-range (51.1% vs 58.1%, P=0.046). Confounding by co-consumed herbs prevents attributing this solely to garlic or AGE.
- **Systematic review on platelet aggregation (PMID 36222178):** Across 12 RCTs (n=595) evaluating garlic supplementation, 6 trials showed reduced platelet aggregation, but heterogeneity and small sample sizes prevented a definitive quantitative conclusion.

### Clinical Guidance & Evidence Gaps
- **Key gaps:** No dedicated human RCT or PK trial has tested AGE with apixaban, rivaroxaban, edoxaban, dabigatran, unfractionated heparin, or LMWH. Larger adequately powered warfarin trials are also lacking.
- **Safety framing (physician/pharmacist discussion only):** Patients taking any prescription anticoagulant should consult their prescriber or pharmacist before adding, stopping, or changing AGE. For vitamin K antagonists, discuss maintaining consistent disclosed intake and whether closer INR monitoring is appropriate around initiation or cessation. For DOACs or heparins, discuss bleeding warning signs and disclose all garlic supplements to the surgical or dental team before planned procedures.

```json
{
  "id": "aged_garlic_extract_plus_anticoagulants",
  "pair_a": "Aged Garlic Extract",
  "pair_b": "Anticoagulants",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Extrait d'ail vieilli + Anticoagulants",
  "name_en": "Aged Garlic Extract + Anticoagulants",
  "subtitle_fr": "Prudence modérée : essai pilote rassurant sous warfarine, mais activité antiplaquettaire et absence de données cliniques avec les AOD.",
  "subtitle_en": "Moderate caution: reassuring warfarin pilot RCT, yet antiplatelet activity and no clinical interaction data with DOACs.",
  "verdict_fr": "Prudence modérée (niveau 2/4). Contrairement à l'ail cru ou aux huiles riches en allicine souvent incriminés, l'extrait d'ail vieilli (AGE) n'a pas augmenté les saignements dans un essai randomisé pilote chez des patients stables sous warfarine. Toutefois, la marge thérapeutique étroite des anticoagulants, l'inhibition plaquettaire démontrée de l'AGE, la stimulation préclinique de la P-gp et l'absence totale d'essais humains avec les AOD (apixaban, rivaroxaban, édoxaban, dabigatran) ou les héparines imposent une validation médicale préalable et une surveillance adaptée.",
  "verdict_en": "Moderate caution (severity 2/4). Unlike raw garlic or allicin-rich oils often cited in bleeding warnings, aged garlic extract (AGE) did not increase hemorrhage in a randomized pilot trial of stable warfarin patients. However, anticoagulants carry a narrow therapeutic window or high bleeding stakes; AGE exhibits reproducible antiplatelet effects, preclinical intestinal P-gp efflux stimulation, and zero human interaction trials with DOACs (apixaban, rivaroxaban, edoxaban, dabigatran) or heparins. Physician or pharmacist review and appropriate monitoring are therefore warranted.",
  "mechanism_fr": "L'interaction potentielle est surtout pharmacodynamique. L'AGE (riche en S-allyl-cystéine hydrosoluble) inhibe l'agrégation plaquettaire humaine en augmentant l'AMPc et le GMPc intraplaquettaires, en inhibant la liaison du fibrinogène aux plaquettes activées (voie du récepteur GPIIb/IIIa) et en bloquant le changement de forme des plaquettes. Sur le plan pharmacocinétique, l'huile d'ail réduit le CYP2E1 humain de 39 % sans effet significatif sur les CYP1A2, CYP2D6 ou CYP3A4 (aucun essai cocktail spécifique à l'AGE). En revanche, une étude préclinique sur jéjunum de rat (sans confirmation sur Caco-2) a montré une stimulation de l'efflux intestinal médié par la P-gp et MRP2 : un effet théorique sur l'absorption de substrats de la P-gp comme le dabigatran ou l'édoxaban ne peut être écarté.",
  "mechanism_en": "The potential interaction is primarily pharmacodynamic. Water-soluble AGE (rich in S-allyl-cysteine) inhibits human platelet aggregation by elevating intraplatelet cAMP and cGMP, inhibiting fibrinogen binding to activated platelets (GPIIb/IIIa pathway), and preventing platelet shape change. Pharmacokinetically, human cocktail data with garlic oil showed a 39% reduction in CYP2E1 without significant CYP1A2, CYP2D6, or CYP3A4 shifts (no AGE-specific CYP cocktail study exists). Preclinically, AGE stimulated P-gp and MRP2-mediated efflux in rat jejunum (though not P-gp efflux in Caco-2 cells), raising a theoretical absorption concern for P-gp substrate DOACs such as dabigatran and edoxaban.",
  "clinical_evidence_fr": "Dans l'essai pilote en double aveugle (Macan et al., 2006 ; 52 patients sous warfarine randomisés, 48 analysés), 5 mL d'AGE deux fois/jour pendant 12 semaines n'ont entraîné ni hausse des hémorragies ni excès d'effets indésirables mineurs face au placebo. Un essai croisé (n=12 hommes sains, dose unique de 25 mg de warfarine après 2 semaines d'ail) n'a retrouvé aucune modification pharmacocinétique (S-/R-warfarine) ni pharmacodynamique (ASC de l'INR). Dans le diabète de type 2 (n=10), 600 mg d'AGE ont inhibé l'agrégation plaquettaire à 2 h sans majorer l'effet du cilostazol sur 7 jours. À l'inverse, une étude observationnelle (n=250, FA sous warfarine) associe l'usage fréquent de plusieurs plantes culinaires (ail 80,4 %) à un INR dans la cible légèrement réduit (51,1 % vs 58,1 %, P=0,046). Une revue systématique de 12 ECR (n=595) reste non conclusive vu l'hétérogénéité.",
  "clinical_evidence_en": "In the dedicated double-blind pilot RCT (Macan et al., 2006; 52 warfarin patients randomized, 48 completed), AGE 5 mL twice daily for 12 weeks caused no increased hemorrhage and no excess minor adverse events versus placebo. An open-label crossover trial (n=12 healthy men; single 25 mg warfarin dose after 2 weeks of garlic) found no shift in S-/R-warfarin pharmacokinetics or INR AUC, unlike cranberry (+30%). In type 2 diabetes (n=10), 600 mg AGE inhibited platelet aggregation at 2 h alone without enhancing cilostazol activity over 7 days. Conversely, an observational cohort (n=250 AF patients on warfarin) linked frequent intake of multiple herbs (garlic 80.4%) to slightly lower time in INR range (51.1% vs 58.1%, P=0.046). A 2022 systematic review of 12 RCTs (n=595) noted 6/12 reduced platelet aggregation but deemed heterogeneity too high for firm conclusions.",
  "guidance_fr": "Ne jamais initier, interrompre ou ajuster un extrait d'ail vieilli ni un anticoagulant sans en discuter avec le médecin prescripteur ou le pharmacien. Sous antivitamine K (warfarine, acénocoumarol, fluindione), discuter avec l'équipe soignante du maintien d'une prise régulière et documentée ainsi que de la pertinence d'un contrôle rapproché de l'INR lors de l'introduction ou de l'arrêt du complément. Avec les AOD (apixaban, rivaroxaban, édoxaban, dabigatran) ou les héparines, l'absence de données cliniques directes justifie une prudence accrue et la vigilance vis-à-vis des signes hémorragiques (ecchymoses inhabituelles, saignements gingivaux, épistaxis, selles noires ou urines rouges). Avant toute chirurgie ou acte dentaire invasif, signaler systématiquement tout supplément à base d'ail à l'équipe médicale.",
  "guidance_en": "Do not start, stop, or adjust aged garlic extract or any anticoagulant without discussing it with your prescribing physician or pharmacist. For vitamin K antagonists (e.g., warfarin), discuss keeping intake consistent and whether closer INR monitoring is appropriate when starting or stopping the supplement. For DOACs (apixaban, rivaroxaban, edoxaban, dabigatran) or heparins, the absence of direct human interaction trials warrants heightened caution and awareness of bleeding signs (unusual bruising, gum bleeding, epistaxis, dark stools, or red urine). Always disclose garlic supplements to the surgical or dental team ahead of planned procedures; this content is educational and not individualized medical advice.",
  "pmids": [
    "16484565",
    "18516070",
    "21713089",
    "21558883",
    "36222178",
    "26764324",
    "19336907",
    "12235448"
  ],
  "refs": [
    {
      "label": "Macan et al. (2006) J Nutr — AGE safety pilot RCT with warfarin",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16484565/"
    },
    {
      "label": "Mohammed Abdul et al. (2008) Br J Pharmacol — Warfarin PK/PD with garlic",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18516070/"
    },
    {
      "label": "Mateen et al. (2011) Indian J Pharmacol — AGE + cilostazol crossover study",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21713089/"
    },
    {
      "label": "Mollahosseini et al. (2022) Phytother Res — Garlic & platelet aggregation SR",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36222178/"
    },
    {
      "label": "NIH NCCIH — Garlic: Usefulness and Safety",
      "url": "https://www.nccih.nih.gov/health/garlic"
    },
    {
      "label": "MSKCC — Garlic Herb-Drug Interactions Monograph",
      "url": "https://www.mskcc.org/cancer-care/integrative-medicine/herbs/garlic"
    }
  ]
}
```