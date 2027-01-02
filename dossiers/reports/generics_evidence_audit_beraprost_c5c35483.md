<!-- task_key=generics_evidence_audit:beraprost | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Beraprost — Translational Clinical Evidence Audit (TIER_3)

> **Doctor-Discussion Summary Only (`rx: true`).** Beraprost sodium is regionally approved in Japan/Asia and **unapproved by the US FDA and EMA**. For physician discussion only—never personal dosing or self-medication.

## 1. Verdict & Regulatory Status
- **Verdict:** **TIER_3** — limited, inconsistent disease-specific evidence; zero human longevity RCTs; non-trivial bleeding and vasodilatory risks.
- **Approvals:** PMDA-approved in Japan (1992 chronic arterial occlusive disease; 1999 PAH) and marketed in parts of Asia (IR *Dorner*/*Procylin*; SR *Careload LA*/TRK-100STP).
- **FDA/EMA & Longevity:** **Not approved** by FDA or EMA (where epoprostenol, treprostinil, iloprost, and selexipag are authorized). Zero human RCTs test lifespan, healthspan, epigenetic clocks, or frailty; longevity use is unvalidated and off-label (unapproved in US/EU).

## 2. Mechanism
Chemically stable oral prostacyclin (PGI₂) analogue. IP-receptor agonism raises intracellular cAMP and lowers Ca²⁺, causing vasodilation, platelet inhibition, smooth muscle antiproliferation, and endothelial cytoprotection—without durable hard-endpoint gains in confirmatory Phase III trials.

## 3. Landmark Human RCTs & Meta-Analyses
Regimens below are **observed trial protocols only**—not dosing advice.

- **PAD — BERCI-2 (Lièvre 2000; PMID 10908215):** *n* = 422 randomized, **40 µg TID** × 6 mo. Success 43.5% vs 33.3% (*p* = 0.036); PFWD +81.5% vs +52.5% (*p* = 0.001); MWD +60.1% vs +35.0% (*p* = 0.004); critical CV events 4.8% vs 8.9%.
- **PAD — US Phase III (Mohler 2003; PMID 12767646):** *n* = 897 randomized (385 vs 377 analyzed), **40 µg TID** × 12 mo. **Failed primary endpoint:** MWD +16.7% vs +14.6% (NS); PFWD/QoL NS; critical CV events 7.3% vs 11.4% (NS). Exploratory CV death+MI drop (*p* = 0.01) unconfirmed.
- **PAD — Bayesian NMA (Zhang 2026; PMID 43138266):** 15 RCTs (*n* = 4,286). Cilostazol leads (MWD +69.5 m, moderate certainty); beraprost is **low to very low certainty**.
- **PAH — ALPHABET (Galiè 2002; PMID 11985913):** *n* = 130 NYHA II–III, median **80 µg QID** × 12 wk. 6MWD +25.1 m (*p* = 0.036), Borg −0.94 (*p* = 0.009); **no hemodynamic/NYHA gain**.
- **PAH — 12-Mo RCT (Barst 2003; PMID 12821234):** *n* = 116 WHO II–III, median **120 µg QID** × 12 mo. Less progression at 6 mo (*p* = 0.002) and 6MWD +22 m (3 mo)/+31 m (6 mo), **lost at 9–12 mo**. Phase IV EXCEL (Tamura 2024; PMID 38794126) examined switching from beraprost to selexipag.
- **CKD — CASSIOPEIR (Nakamoto 2020; PMID 31119846):** *n* = 892 non-diabetic CKD; TRK-100STP **120 or 240 µg/day** ≤4 yr. **Negative primary renal composite** (*p* = 0.5674; HR 0.98, 0.91).
- **Diabetes Meta-Analysis (Nowrouzi-Sohrabi 2022; PMID 34019221):** 7 trials; lowered BUN (−5.62) and cystatin C (−0.57); **null on HbA1c, fasting glucose, lipids, BP, creatinine**.

## 4. PK, Interactions & Monitoring
- **PK:** Oral bioavailability ~50–70%, Tmax ~0.5–1 h, IR t½ ~35–40 min, unchanged urinary excretion <1%. Cleared via hepatic β-oxidation and glucuronidation; minor CYP2C8 role and low CYP interaction potential in vitro (PMID 18827466).
- **Renal Impairment:** Single-dose TRK-100STP 120 µg PK across CKD stages 1–4 (Shimamura 2017; PMID 27681484): Cmax 240.2 vs 84.9 pg/mL and AUC 1,766 vs 978 pg·h/mL (stage 4 vs 1).
- **Monitoring:** CBC/platelets, hemoglobin, eGFR/creatinine/cystatin C, AST/ALT, INR (if anticoagulated), BP/HR/orthostatics, SpO₂ in cardiopulmonary disease, plus baseline lipids, HbA1c, and K⁺ for general CV context.

## 5. Contraindications & Safety
- **Contraindications (PMDA):** Active bleeding/hemorrhagic disorders (hemophilia, capillary fragility, GI/urinary/vitreous bleed), pregnancy or suspected pregnancy, hypersensitivity.
- **Risks:** Headache, flushing, nausea, diarrhea, dizziness, hypotension, tachycardia, bleeding (epistaxis, purpura, GI/ocular/intracranial); additive bleeding with anticoagulants/antiplatelets. Severe V/Q mismatch may worsen hypoxemia (ventilator weaning failure case report, Obayashi 2026; PMID 42245490).

## 6. Bottom Line
Failed US PAD and CASSIOPEIR CKD trials, waning 12-mo PAH efficacy, lack of FDA/EMA approval, bleeding/vasodilatory risks, and zero longevity RCTs justify **TIER_3**: not supported for healthy-aging repurposing.

```json
{
  "id": "beraprost",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Béraprost",
  "name_en": "Beraprost",
  "subtitle_fr": "Analogue oral de la prostacycline (PGI₂) — artériopathie et HTAP (non approuvé FDA/EMA)",
  "subtitle_en": "Oral prostacyclin (PGI₂) analogue — PAD and PAH (unapproved by FDA/EMA)",
  "verdict_fr": "Tier 3 — Preuves humaines mitigées ; zéro donnée de longévité ; non approuvé UE/US",
  "verdict_en": "Tier 3 — Mixed human disease data; zero longevity evidence; unapproved by FDA/EMA",
  "profile_fr": "Le béraprost sodique (BPS) est un analogue synthétique chimiquement stable et actif par voie orale de la prostacycline (PGI₂), développé au Japon (autorisé PMDA en 1992 pour l’artériopathie oblitérante chronique et en 1999 pour l’hypertension artérielle pulmonaire). Il active les récepteurs membranaires IP, élève l’AMP cyclique intracellulaire et réduit le Ca²⁺ intracellulaire, induisant vasodilatation, inhibition de l’agrégation plaquettaire, effet antiprolifératif sur le muscle lisse vasculaire et cytoprotection endothéliale. Il n’est approuvé ni par la FDA ni par l’EMA. Ce résumé vise uniquement la discussion médicale ; il ne recommande aucune automédication.",
  "profile_en": "Beraprost sodium (BPS) is a chemically stable, orally active synthetic analogue of prostacyclin (PGI₂) developed in Japan (PMDA-approved in 1992 for chronic arterial occlusive disease and in 1999 for pulmonary arterial hypertension). By activating membrane IP receptors, it increases intracellular cAMP and lowers intracellular Ca²⁺, producing vasodilation, inhibition of platelet aggregation, vascular smooth muscle antiproliferation, and endothelial cytoprotection. It is NOT approved by the US FDA or the European Medicines Agency (EMA). This summary is strictly for physician discussion—not personal dosing or self-medication.",
  "dose_form_fr": "Formes commercialisées en Asie (ex. Dorner/Procylin à libération immédiate ; Careload LA / TRK-100STP à libération prolongée). Aucune posologie personnelle n’est fournie ici : les schémas ci-dessous décrivent uniquement ceux observés dans les essais cliniques publiés. Claudication intermittente : 40 µg trois fois par jour pendant 6 à 12 mois (BERCI-2, PMID 10908215 ; essai US, PMID 12767646). HTAP : titration jusqu’à la dose maximale tolérée, médiane 80 µg 4×/j sur 12 semaines (ALPHABET, PMID 11985913) ou 120 µg 4×/j sur 12 mois (PMID 12821234). MRC non diabétique : TRK-100STP 120 ou 240 µg/j jusqu’à 4 ans (CASSIOPEIR, PMID 31119846). Toute prescription relève strictement d’un médecin spécialiste dans une juridiction où le produit est autorisé.",
  "dose_form_en": "Formulations marketed in Asia include immediate-release tablets (e.g., Dorner/Procylin) and sustained-release TRK-100STP (Careload LA). No personal dosing advice is provided here; regimens below reflect observed clinical trial protocols only. Intermittent claudication: 40 µg TID for 6–12 months (BERCI-2, PMID 10908215; US trial, PMID 12767646). PAH: titrated to maximal tolerated dose, median 80 µg QID for 12 weeks (ALPHABET, PMID 11985913) or 120 µg QID for 12 months (PMID 12821234). Non-diabetic CKD: sustained-release TRK-100STP 120 or 240 µg/day for up to 4 years (CASSIOPEIR, PMID 31119846). Any prescribing belongs exclusively to a licensed specialist in approved jurisdictions.",
  "safety_fr": "Effets indésirables fréquents liés à la vasodilatation et à l’inhibition plaquettaire : céphalées, bouffées vasomotrices, nausées, diarrhée, vertiges, hypotension, tachycardie et risque hémorragique (épistaxis, purpura, saignements digestifs, oculaires ou cérébraux). Contre-indications majeures (notices PMDA) : hémorragie active ou trouble hémorragique (hémophilie, ulcère digestif actif, fragilité capillaire, hémorragie vitréenne), grossesse ou suspicion de grossesse, hypersensibilité. Prudence avec anticoagulants/antiagrégants, insuffisance rénale ou hépatique sévère, hypotension et trouble V/Q sévère (cas rapporté d’échec de sevrage ventilatoire avec hypoxémie, PMID 42245490). Suivi biologique médical : NFS/plaquettes, hémoglobine, eGFR/créatinine/cystatine C, ASAT/ALAT, INR si anticoagulant, TA/FC et SpO₂ ; bilan lipidique, HbA1c et K⁺ selon le risque cardiovasculaire global.",
  "safety_en": "Common vasodilatory and antiplatelet adverse effects include headache, flushing, nausea, diarrhea, dizziness, hypotension, tachycardia, and bleeding tendency (epistaxis, purpura, GI, ocular, or intracranial hemorrhage). Key contraindications (PMDA labeling): active bleeding or hemorrhagic disorders (hemophilia, active GI ulcer, capillary fragility, vitreous hemorrhage), pregnancy or suspected pregnancy, and hypersensitivity. Caution is required with anticoagulants/antiplatelets, severe renal or hepatic impairment, severe hypotension, and severe V/Q mismatch (case report of ventilator weaning failure/hypoxemia, PMID 42245490). Clinician monitoring includes CBC/platelets, hemoglobin, eGFR/creatinine/cystatin C, AST/ALT, INR if anticoagulated, BP/HR, and SpO₂, plus baseline lipids, HbA1c, and K⁺ for general CV risk context.",
  "human_evidence_fr": "Zéro ECR humain de longévité ou vieillissement biologique n’est publié. En AOMI, BERCI-2 (n = 422 randomisés, PMID 10908215) améliore la marche à 6 mois (succès 43,5 % vs 33,3 %, p = 0,036), mais l’essai US phase III (n = 897, PMID 12767646) échoue à 12 mois (+16,7 % vs +14,6 %, NS). La méta-analyse bayésienne 2026 (15 ECR, n = 4 286, PMID 43138266) classe la preuve faible à très faible vs cilostazol. En HTAP, ALPHABET (n = 130, 12 sem., PMID 11985913) gagne +25,1 m au TM6 sans effet hémodynamique, et l’ECR 12 mois (n = 116, PMID 12821234) perd le bénéfice après 6 mois. Dans la MRC non diabétique, CASSIOPEIR (n = 892, 4 ans, PMID 31119846) est négatif (p = 0,5674). Chez le diabétique (7 essais, PMID 34019221), baisse urée/cystatine C mais zéro effet sur HbA1c, lipides ou TA.",
  "human_evidence_en": "Zero human RCTs test beraprost for longevity, healthspan, or biological aging. In PAD intermittent claudication, BERCI-2 (n = 422 randomized, PMID 10908215) improved 6-month walking distance (43.5% vs 33.3% success, p = 0.036), whereas the larger US phase III trial (n = 897, PMID 12767646) failed its primary endpoint (MWD +16.7% vs +14.6%, NS; exploratory CV death/MI reduction p = 0.01). A 2026 Bayesian network meta-analysis (15 RCTs, n = 4,286, PMID 43138266) rates beraprost evidence low to very low certainty versus cilostazol. In PAH, ALPHABET (n = 130, 12 wk, PMID 11985913) increased 6MWD by 25.1 m without hemodynamic benefit; a 12-month RCT (n = 116, PMID 12821234) lost efficacy after 6 months. In non-diabetic CKD, CASSIOPEIR (n = 892, up to 4 yr, PMID 31119846) was negative (p = 0.5674). A 7-trial diabetes meta-analysis (PMID 34019221) showed lower BUN and cystatin C but no effect on HbA1c, lipids, BP, or creatinine.",
  "pk_liver_fr": "Après prise orale à jeun, la biodisponibilité atteint environ 50–70 % et le pic plasmatique (Tmax) survient rapidement (0,5–1 h). La demi-vie d’élimination de la forme à libération immédiate est très courte (~35–40 min), motivant des prises répétées ou la formulation prolongée TRK-100STP. L’élimination rénale sous forme inchangée est très faible (< 1 %) : la clairance repose principalement sur le métabolisme hépatique par β-oxydation et glucuroconjugaison, avec une contribution mineure du CYP2C8 et un faible potentiel d’interaction CYP in vitro (PMID 18827466). Dans l’étude PK rénale (TRK-100STP 120 µg, PMID 27681484), la Cmax et l’ASC augmentent nettement avec la sévérité de la MRC (Cmax : 240,2 pg/mL au stade 4 vs 84,9 pg/mL au stade 1). Une insuffisance hépatique sévère peut ralentir la clairance : prudence clinique et suivi ASAT/ALAT.",
  "pk_liver_en": "Oral bioavailability is roughly 50–70% with rapid absorption (Tmax ~0.5–1 h). Terminal elimination half-life of immediate-release beraprost is very short (~35–40 min), prompting frequent dosing or the sustained-release TRK-100STP formulation. Unchanged renal excretion is minimal (<1%); clearance occurs primarily via hepatic β-oxidation and glucuronidation, with minor CYP2C8 involvement and low CYP-mediated drug-interaction potential in vitro (PMID 18827466). In a single-dose PK study of TRK-100STP 120 µg across CKD stages 1–4 (PMID 27681484), Cmax and AUC rose substantially with renal impairment (Cmax 240.2 pg/mL in stage 4 vs 84.9 pg/mL in stage 1; AUC 1,766 vs 978 pg·h/mL), warranting caution in CKD despite acceptable single-dose tolerability. Severe hepatic impairment may reduce clearance and merits AST/ALT and clinical monitoring.",
  "pmids": [
    "10908215",
    "12767646",
    "43138266",
    "11985913",
    "12821234",
    "31119846",
    "34019221",
    "27681484"
  ],
  "refs": [
    {
      "label": "BERCI-2 PAD RCT — Lièvre et al., Circulation 2000 (PMID 10908215)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10908215/"
    },
    {
      "label": "US Phase III PAD RCT — Mohler et al., JACC 2003 (PMID 12767646)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12767646/"
    },
    {
      "label": "PAD Bayesian NMA — Zhang et al., PLoS One 2026 (PMID 43138266)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43138266/"
    },
    {
      "label": "PAH 12-Month RCT — Barst et al., JACC 2003 (PMID 12821234)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12821234/"
    },
    {
      "label": "CASSIOPEIR CKD RCT — Nakamoto et al., Ther Apher Dial 2020 (PMID 31119846)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31119846/"
    },
    {
      "label": "Renal PK Study — Shimamura et al., J Clin Pharmacol 2017 (PMID 27681484)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27681484/"
    }
  ]
}
```