<!-- task_key=generics_evidence_audit:pyritinol_degenerative_vascular_dementia | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Evidence Audit: Pyritinol (Degenerative & Vascular Dementia)

> **Rx-Only / Doctor-Discussion Summary:** Clinician discussion aid only — NOT personal dosing or self-medication advice.

## 1. Verdict: `TIER_3` (Legacy Symptomatic Data; Unfavorable Longevity Risk-Benefit)

Pyritinol (pyrithioxine, EMD 21657, PubChem CID 14190; `C16H20N2O4S2`, MW 368.5 g/mol) is a disulfide-linked dimer of two pyridoxine molecules without classical vitamin B6 activity. Pre-modern European trials reported short-term symptomatic gains in mild-to-moderate senile dementia of Alzheimer type (SDAT) and multi-infarct dementia (MID), yet **no modern Phase 3 dementia RCT, no dementia meta-analysis, and no dementia efficacy trial has appeared since 1994**. Combined with rare, severe immune-mediated organ toxicities linked to its disulfide/thiol-like scaffold, pyritinol is unsuitable for preventive longevity or healthy brain aging (`TIER_3`).

## 2. Human Clinical Trials

| Trial (PMID) | Design / Population | Observed Trial Regimen | Key Outcomes & Limits |
| :--- | :--- | :--- | :--- |
| **Fischhof 1992** (`1475039`) | 183 screened, 164 randomized, 156 completed; SDAT/MID; 12-wk DB RCT | 200 mg pyritinol·2HCl·H2O TID (600 mg/d) vs placebo | Superior on CGI item 2, SKT, SCAG cognitive factor, EEG vigilance. Pre-modern criteria; 12-wk inpatient trial. |
| **Herrmann 1986** (`3534901`) | 120 geriatric patients (107 analyzed); chronic brain syndrome; 2-wk washout + 12-wk DB RCT | 200 mg coated tablet TID (600 mg/d) vs placebo | Significant SCAG (social behavior), BGP, GI, SKT, and ZVT-G gains; both groups improved. |
| **Heiss 1994** (`8038871`) | 70 probable AD, 4-arm 6-mo RCT (n=17 pyritinol + cognitive training); EEG/FDG-PET | 2 × 600 mg/d (1,200 mg/d) + cognitive training | No durable 6-mo disease-modifying signal; symptomatic effects in the active phosphatidylserine arm faded after 8–16 wk. |
| **Knezevic 1989** (`2687355`) | 26 mild-to-moderate SDAT; DB crossover RCT | Pyritinol vs placebo | Cognitive gain and normalized activation rCBF pattern; tiny cohort. |
| **Otomo 1981** (`7030354`) | 432 cerebrovascular patients (50 hospitals); 8-wk DB RCT | 600 mg/d vs 3 g/d GABA vs placebo | GABA outperformed pyritinol & placebo. **AEs: 20% vs 5% (GABA) vs 8% (placebo); abnormal labs: 8% vs 2% vs 4%.** |
| **Lemmel 1993** (`8495257`) | 1-yr RA multicentre DB RCT (n=139 evaluable pyritinol vs n=142 auranofin) | 600 mg/d × 12 mo | 44% dropout (vs 31%); 64% AEs (36% mucocutaneous, 30% GI); proteinuria, hepatic, and hematologic cases. |

Other indexed human data: Cooper & Magnus (1980, `7001490`; n=40, 800 mg/d × 3 mo) showed Crichton gains; later studies showed no benefit in neonatal post-asphyxial encephalopathy (2009, `19279367`; n=108) and tested vinpocetine+pyritinol hemorheology (2014, `25548768`; n=30).

## 3. Safety, Autoimmunity & Contraindications

Analogous to D-penicillamine, pyritinol's disulfide/thiol-like chemistry drives rare severe idiosyncratic immune-mediated reactions:
- **Hepatotoxicity:** Severe cholestatic hepatitis (*BMJ* 2004, `15001508`), explicitly warning against use for minor complaints; acute hepatitis (`1568548`).
- **Pancreatitis:** Immune-mediated acute pancreatitis with single-dose rechallenge and activated CD4/CD8 lymphocytes (*Gastroenterology* 1998, `9679051`).
- **Endocrine / Hematologic / Renal / Autoimmune:** Autoimmune hypoglycemia with anti-insulin IgG (`3066650`, `2978305`), agranulocytosis (`1288303`), nephrotic syndrome/proteinuria (`7135333`, `8495257`), superficial pemphigus (`736425`), erythema multiforme-like eruption/severe headache (`8324277`), and drug-induced myasthenia (`7443460`).

**Contraindications / Cautions:** Liver disease, autoimmune disorders (RA, myasthenia gravis, pemphigus), cytopenias, proteinuric/renal disease, prior acute pancreatitis, and thiol/disulfide hypersensitivity.

**Lab Monitoring (supervised Rx only):** Baseline/periodic **AST/ALT, ALP, bilirubin, GGT, CBC, creatinine/eGFR, urine protein**, and **fasting glucose/HbA1c** (insulin/C-peptide & anti-insulin antibodies if hypoglycemia develops); urgent **lipase/amylase** for abdominal pain.

## 4. PK/Liver & Regulatory Status

- **PK/Liver:** No FDA label exists; modern oral bioavailability, half-life, and CYP450 panels are unestablished. A 1969 `35S`-tracer paper lacks an indexed abstract. Repeated dosing (600 mg/d PO × 4 wk or 5 mg/kg IV × 5 d) mildly, reversibly increased urinary D-glucaric acid (`6526537`), suggesting transient microsomal induction, whereas a 1970 study noted enzyme inhibition.
- **Regulatory Status:** **Not FDA-approved** (OpenFDA Drugs@FDA returned no approval). Historically prescription-only in parts of Europe/Asia for symptomatic organic brain syndromes/dementia; **off-label and unvalidated** for longevity or healthy aging.

```json
{
  "id": "pyritinol_degenerative_vascular_dementia",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Pyritinol (démences dégénérative et vasculaire)",
  "name_en": "Pyritinol (Degenerative & Vascular Dementia)",
  "subtitle_fr": "Dimère disulfure de pyridoxine (Rx historique) — preuves anciennes limitées et risques immuno-médiés",
  "subtitle_en": "Pyrithioxine disulfide B6 dimer (legacy Rx) — dated trials and immune-mediated toxicity risks",
  "verdict_fr": "Preuve clinique de niveau 3 (faible / datée) : gains symptomatiques à court terme (12 sem.) dans des essais anciens, sans bénéfice de longévité ni modification de la maladie, avec un rapport bénéfice/risque défavorable hors cadre médical strict.",
  "verdict_en": "Tier 3 (weak / dated evidence): short-term symptomatic gains (12 wk) in pre-modern trials, no longevity or disease-modification data, and an unfavorable risk-benefit profile outside strict specialist supervision.",
  "profile_fr": "Le pyritinol (pyrithioxine, C16H20N2O4S2, 368,5 g/mol, PubChem CID 14190) est un dimère de deux molécules de pyridoxine reliées par un pont disulfure, dépourvu d'activité vitaminique B6 classique. Historiquement commercialisé sur prescription dans certains pays d'Europe (hors approbation FDA), il était proposé dans les syndromes cérébraux organiques chroniques et les démences légères à modérées. Les mécanismes évoqués incluent une modulation du métabolisme énergétique/glucosé cérébral, une hausse de vigilance EEG (baisse des ondes lentes, hausse alpha/bêta rapides) et des effets hémorhéologiques mineurs. En longévité, aucune donnée de mortalité, de prévention du déclin cognitif sain ou de modification de la maladie d'Alzheimer n'existe.",
  "profile_en": "Pyritinol (pyrithioxine, C16H20N2O4S2, 368.5 g/mol, PubChem CID 14190) is a disulfide-linked dimer of two pyridoxine molecules without classical vitamin B6 activity. Historically marketed as a prescription agent in select European countries (not FDA-approved), it targeted chronic organic brain syndromes and mild-to-moderate dementia. Proposed mechanisms include modulation of cerebral glucose/energy metabolism, EEG vigilance shifts (reduced slow waves, increased fast alpha/beta), and modest hemorheological effects. No human data support longevity, healthy cognitive enhancement, primary prevention, or Alzheimer's disease modification.",
  "dose_form_fr": "Document de discussion médicale uniquement — aucun conseil de posologie personnelle ni d'automédication. Schémas observés exclusivement dans les essais cliniques publiés : comprimés enrobés de chlorhydrate monohydraté de pyritinol à 200 mg, 3 fois/jour (600 mg/jour) pendant 8 à 12 semaines (Fischhof 1992, Herrmann 1986, Otomo 1981) ou 1 an en polyarthrite rhumatoïde (Lemmel 1993) ; 800 mg/jour pendant 3 mois (Cooper 1980) ; 2 × 600 mg/jour (1 200 mg/jour) pendant 6 mois avec entraînement cognitif (Heiss 1994). Hors AMM pour la longévité et la prévention ; non approuvé par la FDA.",
  "dose_form_en": "Doctor-discussion summary only — NOT personal dosing or self-medication advice. Regimens observed strictly in published clinical trials: pyritinol dihydrochloride-monohydrate coated tablets at 200 mg three times daily (600 mg/day) for 8–12 weeks (Fischhof 1992, Herrmann 1986, Otomo 1981) or 1 year in rheumatoid arthritis (Lemmel 1993); 800 mg/day for 3 months (Cooper 1980); and 2 × 600 mg/day (1,200 mg/day) for 6 months alongside cognitive training (Heiss 1994). Off-label/unvalidated for longevity or healthy aging; not FDA-approved.",
  "safety_fr": "Son motif disulfure expose à des toxicités immuno-médiées rares mais graves (analogie D-pénicillamine) : hépatite cholestatique sévère (BMJ 2004, PMID 15001508) et hépatite aiguë ; pancréatite aiguë lymphocytaire CD4/CD8 (PMID 9679051) ; hypoglycémie auto-immune ; agranulocytose ; pemphigus superficiel, érythème polymorphe ; syndrome néphrotique/protéinurie ; myasthénie induite. Essai PR à 1 an (PMID 8495257) : 64 % d'EI et 44 % d'arrêts. Contre-indications de prudence : hépatopathie, maladies auto-immunes (PR, myasthénie, pemphigus), cytopénies, néphropathie, allergie aux thiols/disulfures. Suivi biologique Rx : ASAT/ALAT, PAL, bilirubine, GGT, NFS, créatinine/DFGe, protéinurie, glycémie/HbA1c (risque hypoglycémique), lipase si douleur abdominale.",
  "safety_en": "Its disulfide/thiol-like scaffold carries rare, severe immune-mediated toxicities (D-penicillamine analogy): severe cholestatic hepatitis (BMJ 2004, PMID 15001508) and acute hepatitis; CD4/CD8-mediated acute pancreatitis (PMID 9679051); autoimmune hypoglycemia; agranulocytosis; superficial pemphigus, erythema multiforme-like rash; nephrotic syndrome/proteinuria; and myasthenia. In the 1-year RA RCT (PMID 8495257): 64% AEs, 44% dropout. Cautions/contraindications: liver disease, autoimmune disorders (RA, myasthenia, pemphigus), cytopenias, kidney disease, thiol/disulfide allergy. Rx lab monitoring: AST/ALT, ALP, bilirubin, GGT, CBC, creatinine/eGFR, urine protein, fasting glucose/HbA1c, and lipase if abdominal pain occurs.",
  "human_evidence_fr": "Aucun essai de phase 3 moderne, aucune méta-analyse ni essai démence après 1994. Les essais historiques (1980–1994) montrent des effets symptomatiques modestes à court terme mais des limites majeures : Fischhof 1992 (PMID 1475039, n=164 inclus / 156 terminés, SDAT/MID, 600 mg/j × 12 sem.) rapporte une supériorité sur CGI, SKT, SCAG et vigilance EEG ; Herrmann 1986 (PMID 3534901, n=107 analysés, 12 sem.) note un gain SCAG/SKT ; Knezevic 1989 (PMID 2687355, n=26, cross-over SDAT) améliore le débit sanguin cérébral activé. En revanche, Heiss 1994 (PMID 8038871, n=70 AD, 6 mois, TEP-FDG) ne démontre pas d'effet durable modifiant la maladie pour le bras pyritinol (n=17), et Otomo 1981 (PMID 7030354, n=432, 50 hôpitaux, 8 sem.) trouve le GABA supérieur au pyritinol avec davantage d'EI (20 % vs 5 %) et d'anomalies biologiques (8 % vs 2 %).",
  "human_evidence_en": "No modern Phase 3 dementia RCT, no dementia meta-analysis, and no dementia efficacy trial since 1994. Older trials (1980–1994) suggest modest short-term symptomatic gains but major methodological limits: Fischhof 1992 (PMID 1475039; n=164 randomized, 156 completed; SDAT/MID, 600 mg/d × 12 wk) improved CGI, SKT, SCAG, and EEG vigilance; Herrmann 1986 (PMID 3534901; n=107 analyzed, 12 wk) favored pyritinol on SCAG/SKT; Knezevic 1989 (PMID 2687355; n=26 crossover SDAT) normalized activation rCBF. Conversely, Heiss 1994 (PMID 8038871; n=70 probable AD, 6 mo FDG-PET) showed no durable disease-modifying effect for pyritinol (n=17), and Otomo 1981 (PMID 7030354; n=432, 50-hospital 8-wk RCT) found GABA superior to pyritinol with higher AE rates (20% vs 5%) and abnormal lab tests (8% vs 2%).",
  "pk_liver_fr": "Pharmacocinétique humaine moderne peu caractérisée : sans autorisation FDA, aucune biodisponibilité orale absolue, demi-vie plasmatique ni panel CYP450 n'est validé sur notice américaine. Une étude humaine de 1969 à la pyrithioxine 35S existe sans résumé indexé. Sur le foie, les données enzymatiques sont anciennes et contrastées : hausse légère et réversible de l'acide D-glucarique urinaire chez des volontaires sains (600 mg/j PO × 4 sem. ou 5 mg/kg IV × 5 j), évoquant une induction microsomale discrète et transitoire, face à une inhibition enzymatique in vitro/préclinique rapportée en 1970. L'hépatite cholestatique sévère impose un arrêt immédiat devant tout ictère ou cytolyse/cholestase. Suivi rénal (DFGe, protéinurie) prudent.",
  "pk_liver_en": "Modern human PK characterization is limited: lacking FDA approval, no standardized oral bioavailability, terminal half-life, or CYP450 panel is established in US labeling. An early 1969 human 35S-pyrithioxine tracer study exists without an indexed abstract. Hepatic enzyme data are sparse and mixed: repeated dosing (600 mg/d PO × 4 wk in 5 women; 5 mg/kg IV × 5 d in 3 men) slightly, reversibly raised urinary D-glucaric acid, suggesting mild transient microsomal induction, whereas a 1970 biochemical study reported hepatic enzyme inhibition. Severe idiosyncratic cholestatic hepatitis (BMJ 2004) warrants immediate discontinuation for jaundice or liver-enzyme elevation; renal monitoring (eGFR, proteinuria) is prudent.",
  "pmids": [
    "1475039",
    "8038871",
    "3534901",
    "7030354",
    "2687355",
    "8495257",
    "15001508",
    "9679051"
  ],
  "refs": [
    {
      "label": "Fischhof et al. (1992) — SDAT & MID 12-wk RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1475039/"
    },
    {
      "label": "Heiss et al. (1994) — AD 6-mo PET/EEG RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8038871/"
    },
    {
      "label": "Otomo et al. (1981) — Cerebrovascular RCT n=432 (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7030354/"
    },
    {
      "label": "Maria et al. (2004) — Cholestatic hepatitis, BMJ (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15001508/"
    },
    {
      "label": "Gastroenterology (1998) — Immune pancreatitis (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9679051/"
    },
    {
      "label": "PubChem CID 14190 — Pyritinol (NCBI)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/14190"
    }
  ]
}
```