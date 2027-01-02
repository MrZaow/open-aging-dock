<!-- task_key=generics_evidence_audit:voglibose | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Translational Clinical Audit — Voglibose (rx: true, Verdict: TIER_3)

> **Disclaimer:** Doctor-discussion summary ONLY — never personal dosing or self-medication advice. Voglibose is unapproved in the US (FDA) and EU (EMA/ANSM).

### 1. Classification (TIER_3 — Cardiometabolic Signal, No Longevity Proof)
Voglibose is an off-patent oral alpha-glucosidase inhibitor (AGI) acting locally in the small intestine to delay carbohydrate cleavage and blunt postprandial hyperglycemia (PPG). Despite robust prediabetes prevention in Japan, it merits **TIER_3** because:
- **No human lifespan, mortality, or aging-biomarker RCTs** exist for voglibose (NIA ITP murine lifespan extension applies to *acarbose*, not voglibose).
- **Major cardiovascular outcomes are neutral** in both AGI meta-analysis and 10-year coronary follow-up.
- **No FDA or EMA/ANSM approval** exists; pivotal trials come primarily from East/South Asian high-carbohydrate cohorts.

### 2. Landmark Human RCTs & Meta-Analyses
- **IGT Prevention RCT (Kawamori et al., *Lancet* 2009; PMID:19395079):** Multicenter double-blind trial, n=1,780 Japanese IGT adults randomized to voglibose 0.2 mg TID (n=897) vs placebo (n=883) plus lifestyle. Stopped at interim analysis (mean 48.1 weeks): T2DM progression 50/897 vs 106/881 (**HR 0.595**, 95% CI 0.433–0.818, p=0.0014); reversion to normoglycemia 599/897 vs 454/881 (**HR 1.539**, 95% CI 1.357–1.746, p<0.0001). Funded by Takeda. Any AE: 90% vs 85%.
- **AGI Class Meta-Analysis (Coleman et al., *Cardiovasc Diabetol* 2019; PMID:31623625):** Trials with >=500 participants and/or >=100 endpoints. Incident T2DM (3 trials): **HR 0.77** (95% CI 0.67–0.88, p<0.0001; I²=0.03%). CV outcomes (4 trials): **neutral, HR 0.98** (95% CI 0.89–1.10, p=0.85; I²=0%).
- **Voglibose Metabolic Meta-Analysis (Nowrouzi-Sohrabi et al., *Pharmacol Res* 2020; PMID:32504833):** 8 T2DM trials. Modest **HbA1c drop** (WMD **−0.27%**, 95% CI −0.49 to −0.05, p=0.01, I²=64.8%), **unexpected LDL-C rise** (WMD **+5.97 mg/dL**, 95% CI 0.88–11.06, p=0.02, I²=0%), and no significant effect on fasting glucose (−7.43 mg/dL, p=0.11), insulin, BMI, weight (−0.42 kg, p=0.05), adiponectin, TG, total cholesterol, or HDL-C.
- **DIANA RCT & 10-Year Follow-Up (Kataoka et al., *Circ J* 2012, PMID:22240597; *J Diabetes Complications* 2023, PMID:36996727):** n=302 CAD patients with IGT/early T2DM randomized to lifestyle, voglibose 0.9 mg/day, or nateglinide 180 mg/day. At 1 year, voglibose increased normal glucose tolerance reversion without reducing quantitative coronary atheroma progression vs comparators. Over 10 years post-trial (n=243), **voglibose assignment did not reduce MACE** (**HR 1.07**, 95% CI 0.69–1.66, p=0.74). Post-hoc PPG improvement in IGT subjects (n=143) correlated with lower MACE (HR 0.44, p=0.01), regardless of drug arm.
- **Active Comparator RCT (Kawamori et al., *Diabetes Obes Metab* 2012; PMID:22145698):** n=561 Japanese T2DM patients. Linagliptin 5/10 mg beat voglibose 0.2 mg TID on 26-week HbA1c (−0.32% / −0.39%), with drug-related AEs higher on voglibose (18.5% vs 10.6–11.3%) and zero documented hypoglycemia.

### 3. Observed Trial Regimens & PK
- **Observed trial regimens (non-prescriptive):** 0.2 mg PO immediately before each of three main meals (Lancet 2009; DOM 2012) or 0.9 mg/day total (DIANA 2012).
- **PK/DDIs:** Poor GI absorption, local luminal action, negligible hepatic metabolism/renal clearance, fecal elimination (Kaku 2014, PMID:24798092; Khwaja & Arunagirinathan 2021, PMID:33334296). No clinically significant PK interaction with metformin (PMID:25161160) or dapagliflozin (PMID:23307267).

### 4. Safety, Contraindications & Lab Monitoring
- **GI/rare risks:** Flatulence, distension, diarrhea; rare ileus/obstruction and **pneumatosis cystoides intestinalis** (Shan et al., *Dtsch Arztebl Int* 2026; PMID:42093376).
- **Hepatic warning:** Japanese PMDA package insert flags rare **fulminant hepatitis** and severe hepatic dysfunction (marked AST/ALT/bilirubin elevation, fatal reports); one liver dysfunction SAE occurred in Lancet 2009.
- **Contraindications:** Hypersensitivity, severe chronic intestinal disorders/obstruction predisposition, diabetic ketoacidosis/coma, pregnancy/lactation; caution in severe renal/hepatic impairment. Treat insulin/sulfonylurea-associated hypoglycemia with **glucose/dextrose**, not sucrose.
- **Labs to discuss with a physician:** HbA1c, 2-h PPG/OGTT, AST/ALT/bilirubin, fasting lipids (**LDL-C**), eGFR and K+ (if co-medications or GI losses).

### 5. Regulatory Status
Approved in **Japan (PMDA, incl. IGT prevention)** and **India (CDSCO)**. **Not approved by the US FDA** and **not authorized by EMA / ANSM**.

```json
{
  "id": "voglibose",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Voglibose",
  "name_en": "Voglibose",
  "subtitle_fr": "Inhibiteur des alpha-glucosidases (non autorisé FDA/EMA) — prévention du DT2 validée au Japon, impact CV neutre et zéro essai longévité.",
  "subtitle_en": "Alpha-glucosidase inhibitor (not FDA/EMA approved) — T2DM prevention proven in Japan, neutral MACE, no longevity trials.",
  "verdict_fr": "Palier 3 — Signal glycémique prédiabète robuste au Japon, mais MACE neutre, hausse LDL-C modeste, non autorisé en Europe/US et aucune preuve longévité humaine.",
  "verdict_en": "Tier 3 — Strong IGT-to-T2DM prevention signal in Japan, but neutral MACE, modest LDL-C rise, unapproved by FDA/EMA, and no human longevity proof.",
  "profile_fr": "Le voglibose est un inhibiteur compétitif des alpha-glucosidases intestinales agissant localement dans la bordure en brosse pour ralentir la digestion des glucides et écrêter l'hyperglycémie postprandiale. Hors brevet et largement utilisé au Japon (PMDA, indication prévention du DT2 dans l'intolérance au glucose) et en Inde (CDSCO), il n'est autorisé ni par la FDA américaine ni par l'EMA/ANSM en Europe. En géroscience, son intérêt reste strictement hypothétique (réduction des pics glycémiques et potentiellement des AGE) : les données de longévité murine de l'ITP concernent l'acarbose et ne sont pas transposables au voglibose sans essai dédié. Résumé destiné exclusivement à la discussion médicale.",
  "profile_en": "Voglibose is a competitive small-intestinal alpha-glucosidase inhibitor that acts locally in the brush border to slow carbohydrate breakdown and blunt postprandial glucose excursions. Off-patent and widely approved in Japan (PMDA, including IGT-to-T2DM prevention) and India (CDSCO), it lacks marketing authorization from both the US FDA and EU EMA/ANSM. Its longevity rationale remains purely hypothetical (attenuating postprandial glycemic spikes and downstream glycation): NIA ITP murine lifespan findings apply to acarbose, not voglibose, and cannot be extrapolated without dedicated trials. Strictly a doctor-discussion summary.",
  "dose_form_fr": "Information médicale issue des essais uniquement — jamais de posologie personnelle ni d'automédication. Comprimés oraux (hors AMM en France/UE et aux États-Unis). Schémas observés dans les essais pivots : 0,2 mg immédiatement avant chacun des trois repas principaux (essai japonais de prévention IGT Lancet 2009 et comparatif linagliptine 2012) ou 0,9 mg/jour répartis avant les repas (essai coronaire DIANA 2012). En cas d'association avec insuline ou sulfamide, une hypoglycémie éventuelle se corrige par glucose pur/dextrose (et non saccharose, bloqué par le mécanisme). Tout usage hors région autorisée relève d'un avis médical spécialisé.",
  "dose_form_en": "Observed clinical-trial regimens for physician discussion only — never personal dosing or self-medication guidance. Oral tablets (unapproved in the US and EU). Studied regimens in landmark trials: 0.2 mg immediately before each of three daily meals (Lancet 2009 IGT prevention RCT and 2012 linagliptin comparator trial) or 0.9 mg/day divided before meals (DIANA 2012 CAD trial). If combined with insulin or sulfonylureas, hypoglycemia must be treated with pure glucose/dextrose rather than sucrose (blocked by sucrase inhibition). Any consideration outside approved jurisdictions requires specialist medical oversight.",
  "safety_fr": "Effets indésirables digestifs fréquents liés à la fermentation colique (flatulences, ballonnements, diarrhées : 90 % d'événements tous grades vs 85 % placebo dans Lancet 2009). Signaux rares mais graves : iléus/occlusion, pneumatose kystique intestinale (cas publié en 2026, PMID 42093376) et hépatite fulminante / atteinte hépatique sévère (avertissement officiel PMDA avec cas fatals rapportés). Contre-indications : hypersensibilité, pathologies intestinales chroniques sévères ou risque d'occlusion, acidocétose/coma diabétique, grossesse et allaitement ; prudence si insuffisance rénale ou hépatique sévère. Suivi biologique à discuter : HbA1c, glycémie postprandiale, ASAT/ALAT/bilirubine, bilan lipidique (LDL-C) et fonction rénale/kaliémie (DFGe, K+) selon le contexte.",
  "safety_en": "Frequent GI adverse events from colonic carbohydrate fermentation (flatulence, abdominal distension, diarrhea: 90% any AE vs 85% placebo in Lancet 2009). Rare serious risks include ileus/bowel obstruction, pneumatosis cystoides intestinalis (2026 case report, PMID 42093376), and fulminant hepatitis/severe hepatic injury (PMDA package-insert warning including fatal reports). Contraindications: hypersensitivity, severe chronic intestinal disorders or obstruction risk, diabetic ketoacidosis/coma, pregnancy/lactation; caution in severe renal or hepatic impairment. Lab monitoring to discuss with a physician: HbA1c, 2-h PPG, AST/ALT/bilirubin, fasting lipids (LDL-C), and eGFR/potassium (K+) if GI losses or co-medications apply.",
  "human_evidence_fr": "Essai pivot double aveugle (Kawamori, Lancet 2009, n=1 780 adultes japonais intolérants au glucose, moyenne 48,1 sem.) : réduction de la progression vers le DT2 (HR 0,595 ; IC 95 % 0,433-0,818 ; p=0,0014) et hausse du retour à la normoglycémie (HR 1,539 ; p<0,0001). Méta-analyse de classe AGI (Coleman 2019) : DT2 incident HR 0,77 (p<0,0001), mais événements CV neutres (HR 0,98 ; p=0,85). Essai coronaire DIANA (2012, n=302) et suivi à 10 ans (2023, n=243) : pas de réduction du MACE pour le bras voglibose (HR 1,07 ; IC 95 % 0,69-1,66 ; p=0,74). Méta-analyse dédiée (Nowrouzi-Sohrabi 2020, 8 essais) : HbA1c −0,27 % (p=0,01) et hausse du LDL-C +5,97 mg/dL (p=0,02), sans effet significatif sur insuline, poids (−0,42 kg, p=0,05) ni TG. Linagliptine supérieure sur l'HbA1c à 26 sem. (2012, n=561). Zéro essai humain de longévité/mortalité.",
  "human_evidence_en": "Landmark double-blind RCT (Kawamori, Lancet 2009; n=1,780 Japanese adults with IGT, mean 48.1 weeks): lower T2DM progression (HR 0.595, 95% CI 0.433-0.818, p=0.0014) and higher normoglycemia reversion (HR 1.539, p<0.0001). AGI class meta-analysis (Coleman 2019): incident T2DM HR 0.77 (p<0.0001), but neutral CV outcomes (HR 0.98, p=0.85). Coronary DIANA RCT (2012, n=302) and 10-year follow-up (2023, n=243): assigned voglibose did not reduce MACE (HR 1.07, 95% CI 0.69-1.66, p=0.74). Voglibose meta-analysis (Nowrouzi-Sohrabi 2020, 8 trials): HbA1c −0.27% (p=0.01) and LDL-C +5.97 mg/dL (p=0.02), with no significant effect on insulin, weight (−0.42 kg, p=0.05), or TG. Linagliptin beat voglibose on 26-week HbA1c (2012, n=561). Zero human longevity or mortality trials.",
  "pk_liver_fr": "Absorption digestive minimale et biodisponibilité systémique très faible : l'action thérapeutique est essentiellement intraluminale dans l'intestin grêle, avec une élimination fécale majoritaire sous forme inchangée (revue Kaku 2014). Le métabolisme hépatique systémique et la clairance rénale sont négligeables, limitant les interactions pharmacocinétiques systémiques. Malgré cette faible exposition plasmatique, la notice japonaise PMDA rapporte des cas rares mais potentiellement fatals d'hépatite fulminante et d'élévation marquée des transaminases/bilirubine (ainsi qu'un cas grave de dysfonction hépatique dans Lancet 2009), imposant une vigilance clinique et biologique (ASAT, ALAT, bilirubine) et un arrêt immédiat en cas d'ictère, d'asthénie ou d'anorexie.",
  "pk_liver_en": "Minimal gastrointestinal absorption and very low systemic bioavailability: therapeutic action occurs locally in the small-intestinal lumen, with primary fecal excretion of unabsorbed drug (Kaku 2014). Systemic hepatic metabolism and renal clearance are negligible, keeping systemic pharmacokinetic drug interactions low. Despite negligible plasma exposure, the Japanese PMDA package insert flags rare, potentially fatal fulminant hepatitis and severe AST/ALT/bilirubin elevations (alongside one serious liver dysfunction event in Lancet 2009). Periodic hepatic monitoring (AST, ALT, bilirubin) and immediate discontinuation upon jaundice, malaise, or anorexia are therefore warranted whenever discussed clinically.",
  "pmids": [
    "19395079",
    "31623625",
    "32504833",
    "36996727",
    "22240597",
    "22145698",
    "24798092",
    "42093376"
  ],
  "refs": [
    {
      "label": "Kawamori et al., Lancet 2009 (IGT RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19395079/"
    },
    {
      "label": "Coleman et al., Cardiovasc Diabetol 2019 (AGI meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31623625/"
    },
    {
      "label": "Nowrouzi-Sohrabi et al., Pharmacol Res 2020 (Meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32504833/"
    },
    {
      "label": "Kataoka et al., J Diabetes Complications 2023 (DIANA 10y)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36996727/"
    },
    {
      "label": "Kaku, Expert Opin Pharmacother 2014 (PK & efficacy review)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24798092/"
    },
    {
      "label": "Shan et al., Dtsch Arztebl Int 2026 (PCI case report)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42093376/"
    }
  ]
}
```