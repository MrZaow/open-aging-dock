<!-- task_key=generics_evidence_audit:fingolimod | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Evidence Audit — Fingolimod (FTY720)

**Status:** Off-patent Rx molecule (US generics post-2022; FDA/EMA approved solely for relapsing MS).  
**Verdict:** **TIER_4** — *Unfavorable risk-benefit for off-label longevity.*  
**Scope:** Doctor-discussion summary ONLY — zero personal dosing or self-medication advice.

## 1. Rationale vs. Human Aging Gap
Fingolimod modulates S1PR1 and S1PR3–5 after phosphorylation to its active (S)-enantiomer, internalizing lymphocyte S1PR1 to trap lymphocytes in lymph nodes. In SAMP8 accelerated-aging mice, it improved spatial memory and reduced ferroptosis markers, soluble Aβ1–42, and p-tau/tau ratios (PMID 43257473). Yet **no human RCTs test fingolimod for longevity, healthspan, or primary dementia prevention in healthy adults**.

## 2. Landmark Human RCTs & Safety Meta-Analysis

| Study (PMID) | Cohort / Design | Observed Regimens | Key Efficacy | Key Safety |
| :--- | :--- | :--- | :--- | :--- |
| **FREEDOMS** (20089952) | RRMS, n=1,272, 24 mo, vs PBO | 0.5 or 1.25 mg PO daily | ARR 0.18 vs 0.40 (P<0.001); CDP HR 0.70 (P=0.02); MRI benefit | Bradycardia/AV block, ME, LFT↑, mild HTN |
| **TRANSFORMS** (20089954) | RRMS, n=1,292, 12 mo, vs IFN β-1a | 0.5 or 1.25 mg PO daily | ARR 0.16 vs 0.33 (P<0.001); no CDP gain | **2 fatal infections** (1.25 mg: VZV, HSV); skin cancer |
| **FREEDOMS II** (24685276) | RRMS, n=1,083, 24 mo, vs PBO | 0.5 or 1.25→0.5 mg daily | ARR 0.21 vs 0.40 (RR 0.52); PBVC −0.86% vs −1.28%; CDP HR 0.83 (NS) | Lymphopenia 8%, ALT↑ 8%, zoster 3%, **BCC 3% vs 1%** |
| **INFORMS** (26827074) | **PPMS**, n=970 (eff n=823), 3–5 yr | 0.5 mg daily (1.25→0.5 switch) | **Negative:** CDP 77.2% vs 80.3% (**HR 0.95**, 0.80–1.12, P=0.544) | Lymphopenia 6%, SAE 25% vs 24%, BCC 4% vs 2%, ME 2% |
| **Zhao 2021** (33763062) | 12 MS RCTs, n=8,448 | Pooled vs PBO/active | Safety meta-analysis | **Serious infection RR 1.49** (1.06–2.10); LRI RR 1.48; herpes RR 1.34 |

*Acute off-label note:* Five small acute ischemic stroke RCTs (n=228; PMID 35585652) reported day-90 mRS 0–1 RR 2.59 (1.48–4.56) with short-course inpatient add-on use — distinct from chronic preventive aging therapy.

## 3. PK, Liver & Pharmacodynamics
Human ADME (PMID 21045200) shows slow, near-complete oral absorption and endogenous-like hepatic metabolism: reversible phosphorylation, **CYP4F2** ω-hydroxylation/β-oxidation (secondary CYP3A4), and ceramide-analog conjugation, excreted mainly in urine as oxidized metabolites. Apparent half-life is **6–9 days** (~1–2 months washout). Healthy volunteers (n=39, 14 days; PMID 22071882) showed ~70% lymphocyte depletion and HR 10–15 bpm below placebo through day 14.

## 4. Harms, Contraindications & Pharmacovigilance
- **Infections:** No infection-risk sparing at 0.5 mg vs 1.25 mg (P_interaction=0.66). FAERS–JADER analysis (PMID 43259504; hypothesis-generating disproportionality, not incidence/causality) identifies the S1P–*Cryptococcus* CNS signal as dominated by fingolimod; cases report cryptococcal meningitis and cutaneous cryptococcosis (PMID 42592562, 43047895).
- **Ocular:** WHO VigiBase (5,083 ME cases; PMID 43079346) reports fingolimod had the **strongest adjusted association** with drug-induced macular edema.
- **Other risks:** First-dose bradyarrhythmia/AV block, basal-cell carcinoma, LFT elevation, hypertension, withdrawal rebound, and embryo-fetal toxicity.
- **Contraindications (FDA/EMA):** MI, unstable angina, stroke, TIA, decompensated or Class III/IV HF (<6 mo); Mobitz II/3rd-degree AV block, sick sinus syndrome, or SA block (no pacemaker); QTc ≥500 ms; Class Ia/III antiarrhythmics; hypersensitivity.

## 5. Monitoring Context
- **Label-required:** ≥6-h first-dose cardiac observation (hourly HR/BP, pre-/6-h ECG); baseline/periodic CBC, LFTs, VZV IgG, baseline + 3–4-mo ophthalmic/OCT exam, BP, and skin checks.
- **Aging panel (eGFR, K+, HbA1c, lipids):** Not primary label triggers; however, K+/Mg2+ informs QT risk and diabetes/HbA1c flags higher ME risk.

## 6. Conclusion
Negative PPMS neurodegeneration data (INFORMS) plus serious/opportunistic infection, cardiac conduction, macular edema, and skin-cancer risks warrant **TIER_4**: avoid for off-label longevity; restrict strictly to approved MS indications under specialist care.

```json
{
  "id": "fingolimod",
  "tier": 4,
  "category": "brain",
  "rx": true,
  "name_fr": "Fingolimod (FTY720)",
  "name_en": "Fingolimod (FTY720)",
  "subtitle_fr": "Modulateur S1PR sur ordonnance (SEP rémittente) — rapport bénéfice/risque défavorable hors AMM pour la longévité",
  "subtitle_en": "Prescription S1PR modulator (relapsing MS) — unfavorable off-label risk-benefit for healthy longevity",
  "verdict_fr": "Tier 4 — À éviter pour la longévité. Immunosuppresseur chronique sans essai humain anti-âge, négatif dans la SEP progressive primaire (INFORMS), et associé à des infections graves, bradyarythmies, œdèmes maculaires et cancers cutanés.",
  "verdict_en": "Tier 4 — Avoid for longevity. Chronic immunosuppressant with no human aging RCTs, a failed progressive MS trial (INFORMS), and serious infection, bradyarrhythmia, macular edema, and skin-cancer risks.",
  "profile_fr": "Le fingolimod (FTY720, générique hors brevet aux États-Unis depuis fin 2022) est un modulateur oral des récepteurs de la sphingosine-1-phosphate (S1PR1, 3, 4, 5) réservé sur ordonnance à la sclérose en plaques récurrente-rémittente (SEP-RR). Il séquestre les lymphocytes dans les ganglions pour freiner l'inflammation du SNC. Si des données précliniques sur souris SAMP8 suggèrent un effet cognitif et anti-ferroptose, aucune donnée clinique humaine ne soutient son usage en longévité ou vieillissement sain.",
  "profile_en": "Fingolimod (FTY720, off-patent generic in the US post-2022) is an oral sphingosine-1-phosphate receptor (S1PR1, 3, 4, 5) modulator approved strictly by prescription for relapsing multiple sclerosis. It sequesters lymphocytes in lymph nodes to limit CNS inflammation. Although preclinical SAMP8 mouse work suggests cognitive and anti-ferroptosis signals, no human clinical data support its use for healthy aging, geroprotection, or longevity.",
  "dose_form_fr": "Gélules orales (0,25 mg pédiatrique ≤40 kg et 0,5 mg adulte dans l'AMM SEP). Résumé strictement informatif pour discussion médicale, sans aucune recommandation de posologie personnelle ni d'automédication. Schémas observés dans les essais pivots de phase 3 (FREEDOMS, TRANSFORMS, FREEDOMS II, INFORMS) : 0,5 mg ou 1,25 mg/jour par voie orale ; la dose de 1,25 mg a été abandonnée en raison d'une toxicité accrue (dont des infections fatales) sans gain net d'efficacité.",
  "dose_form_en": "Oral capsules (0.25 mg pediatric ≤40 kg and 0.5 mg adult in approved MS labeling). Strictly educational physician-discussion summary—no personal dosing or self-medication advice. Observed regimens in landmark phase 3 trials (FREEDOMS, TRANSFORMS, FREEDOMS II, INFORMS) were 0.5 mg or 1.25 mg once daily; the 1.25 mg dose was abandoned/switched due to worse toxicity (including fatal infections) without meaningful efficacy advantage.",
  "safety_fr": "Contre-indications majeures : AVC, AIT, infarctus, angor instable ou insuffisance cardiaque décompensée/classe III-IV (<6 mois), blocs AV de 2e degré Mobitz II ou 3e degré, maladie du sinus (sans pacemaker), QTc ≥500 ms, antiarythmiques de classe Ia/III. Risques graves : infections opportunistes du SNC (signal Cryptococcus dominé par le fingolimod sur FAERS-JADER), zona/herpès, œdème maculaire (signal mondial VigiBase le plus fort), bradycardie initiale, hépatotoxicité, hypertension, carcinome basocellulaire, effet rebond à l'arrêt et tératogénicité. Surveillance : observation cardiaque ≥6 h à l'initiation (pouls/TA/ECG), NFS, bilan hépatique, sérologie VZV, fond d'œil/OCT (3-4 mois), peau. K+ (QTc) et HbA1c/diabète (risque maculaire) sont utiles en contexte clinique ; eGFR et lipides ne sont pas des cibles primaires.",
  "safety_en": "Key contraindications: MI, unstable angina, stroke, TIA, decompensated HF, or Class III/IV HF (<6 months); Mobitz II 2nd-degree or 3rd-degree AV block or sick sinus syndrome (without pacemaker); baseline QTc ≥500 ms; Class Ia/III antiarrhythmics. Major harms: CNS opportunistic infections (FAERS-JADER Cryptococcus signal dominated by fingolimod), herpes/VZV, macular edema (strongest adjusted global VigiBase signal), first-dose bradyarrhythmia, elevated LFTs, hypertension, basal-cell carcinoma, withdrawal rebound, and embryo-fetal toxicity. Required monitoring: ≥6-h first-dose cardiac observation (HR/BP/ECG), CBC, LFTs, VZV serology, baseline & 3–4-mo ophthalmic exam/OCT, BP, skin checks. K+ (QTc risk) and HbA1c/diabetes (macular edema risk) add useful context; eGFR/lipids are not primary label triggers.",
  "human_evidence_fr": "Aucun essai clinique randomisé (ECR) humain n'a évalué le fingolimod sur la longévité, le vieillissement sain ou la prévention cognitive. Dans la SEP-RR, FREEDOMS (n=1 272, 24 mois) et FREEDOMS II (n=1 083) ont réduit le taux annualisé de poussées (0,18 vs 0,40 ; 0,21 vs 0,40), tandis que TRANSFORMS (n=1 292) a battu l'IFN β-1a mais enregistré 2 infections fatales à 1,25 mg. Surtout, l'essai INFORMS dans la SEP progressive primaire (n=970, 3-5 ans) a échoué à ralentir la progression du handicap (HR 0,95 ; IC95% 0,80-1,12 ; p=0,544). Une méta-analyse de 12 ECR (n=8 448) montre un surrisque d'infections graves (RR 1,49) et respiratoires basses (RR 1,48).",
  "human_evidence_en": "No human RCT evaluates fingolimod for longevity, healthspan, or primary cognitive prevention. In relapsing MS, FREEDOMS (n=1,272, 24 mo) and FREEDOMS II (n=1,083) lowered annualized relapse rates (0.18 vs 0.40; 0.21 vs 0.40), and TRANSFORMS (n=1,292) outperformed IM IFN β-1a but reported 2 fatal infections at 1.25 mg. Crucially, the progressive-MS trial INFORMS (n=970, 3–5 yr) failed to slow 3-month confirmed disability progression (HR 0.95; 95% CI 0.80–1.12; P=0.544). A 12-RCT meta-analysis (n=8,448) confirmed excess serious infections (RR 1.49), lower respiratory (RR 1.48), and herpesvirus infections (RR 1.34).",
  "pk_liver_fr": "Absorption orale lente mais quasi complète (ADME humain). Métabolisme hépatique atypique suivant des voies endogènes : phosphorylation réversible en fingolimod-phosphate (énantiomère S actif), ω-hydroxylation principalement par CYP4F2 (contribution secondaire de CYP3A4) puis β-oxydation, et conjugaison en analogues de céramides. Excrétion majoritairement urinaire sous forme oxydée. Demi-vie d'élimination longue (~6 à 9 jours) : 1 à 2 mois sont nécessaires après l'arrêt pour la clairance systémique et la récupération lymphocytaire (baisse de ~70 % dès J14 chez le volontaire sain).",
  "pk_liver_en": "Slow, nearly complete oral absorption (human ADME). Unusual hepatic biotransformation mirroring endogenous lipid pathways: reversible phosphorylation to active (S)-fingolimod-phosphate, ω-hydroxylation predominantly via CYP4F2 (with secondary CYP3A4 involvement) followed by β-oxidation, and fatty-acid conjugation into ceramide analogs. Excretion is predominantly urinary as oxidized metabolites. Long apparent half-life (~6–9 days): ~1–2 months after stopping are required for systemic clearance and lymphocyte recovery (~70% drop observed by day 14 in healthy volunteers).",
  "pmids": [
    "20089952",
    "20089954",
    "24685276",
    "26827074",
    "33763062",
    "21045200",
    "43079346",
    "43259504"
  ],
  "refs": [
    {
      "label": "FDA Gilenya Label (NDA 022527, 2024)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/022527s042lbl.pdf"
    },
    {
      "label": "EMA EPAR — Gilenya (fingolimod)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/gilenya"
    },
    {
      "label": "FREEDOMS RCT — Kappos et al., NEJM 2010",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20089952/"
    },
    {
      "label": "INFORMS PPMS RCT — Lublin et al., Lancet 2016",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26827074/"
    },
    {
      "label": "Infection Meta-Analysis — Zhao et al., 2021",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33763062/"
    },
    {
      "label": "WHO VigiBase Macular Edema — Yamane et al., 2026",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43079346/"
    }
  ]
}
```