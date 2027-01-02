<!-- task_key=generics_evidence_audit:delapril | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Delapril (Rx-Only, Off-Label Summary)

> **Scope:** Doctor-discussion summary only — NOT personal dosing or self-medication advice. Delapril is an off-patent, Rx (`rx: true`) ACE inhibitor (ACEi) **not FDA-approved** (OpenFDA 404; marketed regionally e.g. Japan, Italy), with **no approval for aging or longevity**.

### Verdict: TIER_3 (Limited / Disease-Specific Evidence)
Delapril is a nonsulfhydryl, lipophilic ester prodrug ACEi (indanylglycine moiety) with high tissue ACE affinity and low reported cough incidence (PMID 23469905, 2009147). **No human longevity RCTs or large-scale mortality CVOTs** exist. Preclinical lifespan data are limited to salt-loaded stroke-prone hypertensive rats (SHRsp, PMID 9850429), not a normative aging model.

### Landmark Human RCTs & Meta-Analyses
- **DEMAND (PMID 21931073, *Hypertension* 2011; n=380, 3 yr):** Hypertensive T2DM with normo-/microalbuminuria randomized to manidipine/delapril (10/30 mg/d), delapril (30 mg/d), or placebo. **Primary endpoint negative:** monthly GFR decline 0.32 (combo), 0.36 (delapril), 0.30 mL/min/1.73 m² (placebo; P=0.87, P=0.53). **Secondary signals:** combo lowered MACE (HR 0.17, 95% CI 0.04–0.78, P=0.023; wide CI) and retinopathy (HR 0.27, P=0.048); neuropathy odds fell (combo OR 0.45, P=0.017; delapril OR 0.52, P=0.048). Clamp glucose disposal declined on placebo (P=0.03) but stayed stable on active arms.
- **Hyperfiltration Cohort (PMID 22773704, *Diabetes Care* 2012; n=600, 4.0 yr):** Pooled trandolapril/delapril T2DM trials (albuminuria <200 μg/min). Persistent hyperfiltration predicted albuminuria progression (HR 2.16, 95% CI 1.13–4.14), independent of ACE inhibition.
- **Meta-Analysis (PMID 23049265, *Int J Gen Med* 2012; 4 RCTs, n=1,272):** Delapril/indapamide vs ACEi/HCTZ improved BP normalization (P=0.024) and responders (P=0.002), with fewer AE withdrawals (2.3% vs 4.8%, P=0.018); overall AEs 10.4% vs 9.9%.
- **DRAMI (PMID 12851621, *Am Heart J* 2003; n=177, 3 mo):** Large acute MI; delapril vs lisinopril (± nitrate). Similar tolerability; 3-mo mortality 10.2% overall, no between-group difference (remodeling benefit from nitrate).
- **DEFIND (PMID 16912024, *Adv Ther* 2006; n=303, 8 wk):** 15 and 30 mg BID beat placebo and 30 mg QD on office/ambulatory BP; drug-related AEs 3.4%–6.7% vs 6.5% placebo.
- **Elderly T2DM & Microalbuminuria:** Ages 66–74 (48 wk, PMID 18360017; n=158): manidipine/delapril matched olmesartan/HCTZ on sitting BP with neutral HbA1c, lipids, uric acid, and K+, and less orthostatic DBP drop. 1-yr RCT (PMID 19330493; n=110) matched losartan/HCTZ on BP and microalbuminuria.
- **Metabolic Comparator (PMID 36540585, *Maedica* 2022; n=158, 12 wk):** In IFG + hypertension, telmisartan/amlodipine lowered HOMA-IR (-22.55%, P<0.01) vs a non-significant rise with delapril/manidipine (+12.65%, P=0.072; P<0.05 between groups).
- **Japan Cohort (PMID 2009147; n=1,008):** 73% BP response; AEs 7.9%, dry cough 1.1%.

### Observed Trial Regimens (Reference Only)
Trials evaluated oral delapril **30 mg QD** (alone or with manidipine 10 mg / indapamide 2.5 mg), **7.5–30 mg BID** (DEFIND), and **15 mg BID** (renal PK). Prescribing is strictly physician-directed.

### Pharmacokinetics & Organ Function
Rapidly hydrolyzed to active **delapril diacid** (t1/2 1.21 h; AUC 1859 ng·h/mL) and **5-hydroxy delapril diacid** (t1/2 1.40 h; AUC 948 ng·h/mL); parent t1/2 0.30 h (30 mg dose, PMID 3802709). ACE suppression lasts ~24 h. Mainly renally excreted: AUC and t1/2 rise markedly in renal impairment (correlates with 1/CrCl; PMID 2177631, 3345615). Modest exposure rise in older adults (PMID 13677245). **No hepatic-impairment PK studies found on PubMed.** Weak in vitro CYP2J2 inhibition vs manidipine (PMID 30965050).

### Lab Monitoring & Contraindications
- **Monitoring:** Seated/standing BP, eGFR/creatinine, K+, HbA1c/glucose, lipids, and urine ACR as indicated (re-check renal function/K+ after changes).
- **ACEi contraindications:** Pregnancy (fetotoxic), prior angioedema, bilateral renal artery stenosis, concomitant sacubitril/valsartan or aliskiren in diabetes/CKD, hyperkalemia, severe hypotension. EudraVigilance (45 eRMRs to 2016) flagged no delapril PRAC signals (PMID 28094583). In silico (Q)SAR predicted non-mutagenic/non-carcinogenic (PMID 37149094); experimental genotoxicity testing remains pending.

### Bottom Line
Insufficient evidence for off-label healthy aging. When RAS blockade is indicated, FDA/EMA-approved ACEis/ARBs offer far stronger hard-outcome mortality CVOTs.

```json
{
  "id": "delapril",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Délapril",
  "name_en": "Delapril",
  "subtitle_fr": "IEC prodrogue lipophile — données humaines cardiométaboliques, sans essai longévité",
  "subtitle_en": "Lipophilic prodrug ACE inhibitor — human cardiometabolic data, no longevity trials",
  "verdict_fr": "Preuves limitées / hors AMM (Palier 3)",
  "verdict_en": "Limited / disease-specific evidence (Tier 3)",
  "profile_fr": "Inhibiteur de l'enzyme de conversion (IEC) non sulfhydrylé et lipophile (générique sur ordonnance hors brevet, non approuvé par la FDA, commercialisé régionalement ex. Japon et Italie). Proposé comme piste théorique cardiovasculaire, son utilisation anti-âge est strictement hors AMM. Aucun essai clinique de longévité ni grand essai de mortalité toutes causes n'existe à ce jour, contrairement aux IEC ou sartans de référence.",
  "profile_en": "Nonsulfhydryl, highly lipophilic prodrug ACE inhibitor (off-patent Rx generic; not FDA-approved, marketed regionally e.g. Japan and Italy). While biologically plausible for vascular aging via tissue ACE inhibition, use for longevity is strictly off-label. No human longevity trials or large-scale all-cause mortality outcome trials exist, unlike established comparator ACE inhibitors or ARBs.",
  "dose_form_fr": "Schémas observés en essais cliniques uniquement (aucun conseil de posologie personnelle) : comprimés oraux étudiés en monothérapie (7,5 à 30 mg deux fois/j ou 30 mg/j dans DEFIND) ou en associations fixes avec manidipine (10/30 mg/j dans DEMAND) ou indapamide (30/2,5 mg/j). Toute prescription, indication ou adaptation relève exclusivement du médecin traitant, selon le profil tensionnel et rénal du patient.",
  "dose_form_en": "Observed clinical trial regimens only (NOT personal dosing advice): oral tablets studied as monotherapy (7.5 to 30 mg twice daily or 30 mg once daily in DEFIND) or fixed combinations with manidipine (10/30 mg/d in DEMAND) or indapamide (30/2.5 mg/d). Any clinical indication, choice of agent, or regimen belongs exclusively to a licensed physician based on individual cardiovascular and renal status.",
  "safety_fr": "Contre-indications de classe IEC : grossesse (risque fœtotoxique), antécédent d'angio-œdème, sténose bilatérale des artères rénales, hyperkaliémie, association à sacubitril/valsartan ou aliskiren chez le diabétique/IRC. Suivi médical recommandé : tension artérielle (incl. orthostatique), DFGe/créatinine, kaliémie, HbA1c, bilan lipidique et albuminurie. Toux sèche rapportée à faible fréquence (1,1 % au Japon) ; aucun signal PRAC EudraVigilance jusqu'en 2016.",
  "safety_en": "Standard ACE inhibitor contraindications: pregnancy (fetotoxic/teratogenic), prior angioedema, bilateral renal artery stenosis, hyperkalemia, and concomitant sacubitril/valsartan or aliskiren in diabetes/CKD. Clinical monitoring: seated/standing BP, eGFR/creatinine, serum K+, HbA1c, lipids, and urine albumin/creatinine ratio. Reported dry cough incidence is relatively low (1.1% in Japanese cohort); no EudraVigilance PRAC signals through 2016.",
  "human_evidence_fr": "Essai DEMAND (n=380, 3 ans, DT2 hypertendu) : critère principal rénal négatif (déclin du DFG similaire au placebo, P=0,53). Signaux secondaires avec manidipine/délapril : moins d'événements CV majeurs (HR 0,17 ; IC95 % 0,04–0,78), de rétinopathie (HR 0,27) et de neuropathie (OR 0,45–0,52). Méta-analyse délapril/indapamide (n=1 272) : meilleur contrôle tensionnel et moins d'arrêts vs IEC/HCTZ. DRAMI post-IDM (n=177) : tolérance proche du lisinopril. Étude 2022 (n=158) : moins favorable que telmisartan/amlodipine sur HOMA-IR.",
  "human_evidence_en": "DEMAND RCT (n=380, 3 yr, hypertensive T2DM) missed its primary renal endpoint (monthly GFR decline 0.36 vs 0.30 placebo, P=0.53). Secondary signals with manidipine/delapril showed fewer major CV events (HR 0.17, 95% CI 0.04–0.78), retinopathy (HR 0.27), and neuropathy (OR 0.45–0.52). Meta-analysis vs ACEi/HCTZ (n=1,272) favored delapril/indapamide on BP normalization and AE withdrawals. DRAMI post-MI (n=177) showed tolerability similar to lisinopril; a 2022 open-label RCT favored telmisartan/amlodipine on HOMA-IR.",
  "pk_liver_fr": "Prodrogue orale rapidement hydrolysée en deux métabolites actifs : diacide de délapril (t1/2 ~1,21 h) et 5-hydroxy-diacide de délapril (t1/2 ~1,40 h ; parent t1/2 0,30 h), avec inhibition de l'ECA maintenue ~24 h. Élimination majoritairement rénale : l'AUC et la demi-vie augmentent nettement en insuffisance rénale (corrélation avec 1/clairance de la créatinine). Hausse modeste d'exposition chez le sujet âgé. Aucune étude PK dédiée à l'insuffisance hépatique trouvée sur PubMed.",
  "pk_liver_en": "Oral ester prodrug rapidly hydrolyzed to two active metabolites: delapril diacid (t1/2 ~1.21 h) and 5-hydroxy delapril diacid (t1/2 ~1.40 h; parent t1/2 0.30 h), maintaining ACE inhibition for ~24 h. Predominantly renally excreted: AUC and half-life prolong significantly in renal impairment, correlating with 1/creatinine clearance. Steady-state exposure rises modestly in older adults. No dedicated hepatic-impairment PK studies were identified on PubMed.",
  "pmids": [
    "21931073",
    "23049265",
    "22773704",
    "12851621",
    "16912024",
    "18360017",
    "36540585",
    "3802709"
  ],
  "refs": [
    {
      "label": "DEMAND RCT — Ruggenenti et al., Hypertension 2011",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21931073/"
    },
    {
      "label": "Delapril/Indapamide Meta-Analysis — Circelli et al., 2012",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23049265/"
    },
    {
      "label": "DRAMI Post-MI RCT — Latini et al., Am Heart J 2003",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12851621/"
    },
    {
      "label": "DEFIND Dose-Ranging RCT — Otero et al., Adv Ther 2006",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16912024/"
    },
    {
      "label": "Elderly T2DM RCT — Fogari et al., Hypertens Res 2008",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18360017/"
    },
    {
      "label": "Human PK Study — Shionoiri et al., Clin Pharmacol Ther 1987",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3802709/"
    }
  ]
}
```