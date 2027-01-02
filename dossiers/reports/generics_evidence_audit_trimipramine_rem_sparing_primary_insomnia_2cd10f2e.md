<!-- task_key=generics_evidence_audit:trimipramine_rem_sparing_primary_insomnia | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Trimipramine (REM-Sparing Primary Insomnia) — Clinical Audit

**Verdict:** `TIER_3` (Limited/Mixed Evidence; Off-Label Rx Only — Doctor Discussion Summary)
**Status:** FDA-labeled solely for **depression** (DailyMed `326ef804-8d3a-425e-8513-8c9811856aa0`). **Primary insomnia** use is **off-label**, with no longevity indication. In German GePaRD claims (*n*=263,276 older users; PMID 32986874), **65.9%** of trimipramine prescriptions in adults ≥65 y were off-label (highest among TCAs).

> **Scope:** Published trial regimens and safety for physician-patient discussion only — **no personal dosing or self-medication advice**.

## 1. Human Clinical Evidence

- **Riemann et al., 2002 (PMID 12237787):** Sole double-blind placebo- and lormetazepam-controlled PSG RCT in primary insomnia (*n*=55, 4 wk, mean observed dose **100 mg/day**). **Primary endpoint missed:** total sleep time (TST) did not significantly improve vs placebo. **Secondary:** PSG sleep efficiency and subjective sleep improved, **REM was preserved**, **no rebound** occurred after placebo switch, and side effects were marginal; authors noted high variance and need for larger trials.
- **Hohagen et al., 1994 (PMID 7948056):** Single-blind ambulatory EEG pilot (*n*=19 enrolled, 15 completers; mean observed dose **166±48 mg/day**). Improved sleep efficiency, TST, and stage 2% SPT; reduced wake and stage 1%; dry mouth predominated. No group-mean rebound at days 4/14 (a subgroup dipped below baseline TST without subjective worsening).
- **Everitt et al., 2018 — Cochrane (PMID 29761479):** Across 23 RCTs (*n*=2,806), 6 TCA vs placebo trials (*n*=812) included **5 doxepin and only 1 trimipramine trial** (Riemann 2002). Pooled TCAs improved subjective sleep quality (SMD −0.39, 95% CI −0.56 to −0.21; *n*=518), sleep efficiency (+6.29 pp, 3.17–9.41; *n*=510), and TST (+22.88 min, 13.17–32.59; *n*=510), with little/no latency effect (−4.27 min, −9.01 to 0.48) and AE RR 1.02 (0.86–1.21; low certainty). **Zero long-term insomnia evidence.**
- **De Crescenzo et al., 2022 — Lancet NMA (PMID 35843245):** 170 trials (*n*=47,950). Unlicensed drugs showed no overall material benefit; doxepin was tolerated but efficacy data remained scarce.
- **Indirect & Longevity Gap:** Depression RCTs confirmed REM-sparing sleep effects vs imipramine (Ware 1989, PMID 2688037; Sonntag 1996, PMID 9160649, *n*=20, ↓cortisol, ↑prolactin) and geriatric depression vs fluoxetine (Wolf 2001, PMID 11302565, *n*=19). **No longevity or dementia-prevention RCTs exist**; mortality data in depressed ≥65 y cohorts (Kollhorst 2019, PMID 30986235) are confounded.

## 2. PK, Pharmacogenomics & Liver

- **Human PK (Abernethy 1984, PMID 6697642; *n*=9):** IV *t*½ **23±1.9 h**, Vd **30.9±3.5 L/kg**, clearance **15.9±1.5 mL/min/kg**, protein binding **94.9%**, *T*max **3.1±0.6 h**, absolute oral bioavailability **41.4±4.4%** (17.8–62.7%).
- **CYP2D6/2C19/2C9 (Kirchheiner 2003, PMID 14520122; *n*=42, 75 mg PO):** Oral clearance dropped from **276 L/h** (EMs) to **36 L/h** in CYP2D6 PMs (*P*<0.001, ~7.7× lower), ≥3× bioavailability, **40× higher** desmethyltrimipramine AUC. CPIC 2016 (PMID 27997040) covers CYP2D6 and CYP2C19.
- **DDIs & Liver:** Co-medication raised venlafaxine +154% (*P*=0.002) and halved ODV/VEN ratio (Kowalewski 2019, PMID 31094902; erratum 31789756); MAOIs, cimetidine, alcohol, catecholamines, and anticholinergics also interact. LiverTox (NBK547855, PMID 31643192) reports no excess aminotransferase rise or apparent DILI, though FDA labeling urges caution in hepatic impairment.

## 3. Safety, Contraindications & Monitoring

- **FDA Contraindications:** MAOIs within 14 days (incl. linezolid, IV methylene blue), TCA hypersensitivity, **acute post-MI recovery**. Boxed warning: suicidality (≤24 y).
- **Key Risks:** Angle-closure glaucoma, urinary retention, seizures, hyperthyroidism, conduction defects/arrhythmias, anticholinergic confusion/falls in ≥65 y (AGS Beers PIM framework, PMID 37139824), SIADH, rare agranulocytosis, glucose shifts.
- **Overdose Toxicity:** Taylor 2024 (PMID 38827015) found fatal toxicity indices **10¹–10²** across most TCAs incl. trimipramine and urged minimizing use. Hauser 2026 (PMID 42007940) flagged **seizures at low relative overdose (2.8× max daily dose; ratio 1.4)**.
- **Monitoring to Discuss:** **ECG** (advised >2.5 mg/kg/day), orthostatic BP, eGFR, Na⁺/K⁺/Mg²⁺, LFTs, glucose/HbA1c, lipids, CBC if febrile, CYP2D6/2C19 or TDM, and gradual taper.

## 4. Verdict (`TIER_3`)

REM-sparing PSG effects are notable, yet primary-insomnia evidence rests on **one small 4-week RCT missing its TST primary endpoint**, with no long-term or longevity trials and major TCA hazards. **Not a longevity generic**; consider only via individualized physician discussion after safer first-line options.

```json
{
  "id": "trimipramine_rem_sparing_primary_insomnia",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Trimipramine (insomnie primaire, épargne REM)",
  "name_en": "Trimipramine (REM-Sparing Primary Insomnia)",
  "subtitle_fr": "Antidépresseur tricyclique atypique hors AMM — preuve limitée (1 seul ECR, n=55)",
  "subtitle_en": "Off-label atypical TCA — limited evidence (single primary-insomnia RCT, n=55)",
  "verdict_fr": "Tier 3 — Preuve limitée et hors AMM ; profil anticholinergique/surdosage incompatible avec un usage longévité",
  "verdict_en": "Tier 3 — Limited off-label evidence; anticholinergic & overdose risks preclude routine longevity use",
  "profile_fr": "Antidépresseur tricyclique (ATC) atypique hors brevet, sur ordonnance uniquement (autorisé pour la dépression, pas pour l'insomnie). Contrairement aux ATC/ISRS classiques, son action ne repose pas sur une forte inhibition de la recapture de la sérotonine ou de la noradrénaline ; son profil récepteur rappelle plutôt la clozapine (antagonisme H1, D2 et anticholinergique), avec un effet sédatif préservant le sommeil paradoxal (REM). Aucune étude clinique de longévité humaine n'existe.",
  "profile_en": "Off-patent atypical tricyclic antidepressant (Rx-only, approved solely for depression, not insomnia). Unlike conventional TCAs/SSRIs, its clinical action is not explained by strong serotonin or norepinephrine reuptake inhibition; its receptor affinity profile resembles clozapine more than classical TCAs (incl. H1, D2, and anticholinergic activity), sparing REM sleep on polysomnography. No human longevity or healthspan trials exist.",
  "dose_form_fr": "Forme orale sur ordonnance (ex. gélules de maléate de trimipramine autorisées par la FDA uniquement dans la dépression). Schémas observés dans les essais (AUCUN conseil de posologie personnelle) : moyenne de 100 mg/j sur 4 semaines (ECR insomnie primaire, PMID 12237787) et 166 ± 48 mg/j (pilote EEG, PMID 7948056). Forte utilisation hors AMM en Europe (65,9 % des prescriptions ≥65 ans en Allemagne). Toute initiation ou arrêt progressif relève exclusivement du médecin prescripteur.",
  "dose_form_en": "Prescription-only oral formulation (e.g., FDA-labeled trimipramine maleate capsules indicated for depression only, not insomnia). Observed trial regimens (NOT personal dosing advice): mean 100 mg/day for 4 weeks in the primary-insomnia PSG RCT (PMID 12237787) and 166 ± 48 mg/day in the ambulatory-EEG pilot (PMID 7948056). Widely prescribed off-label in Europe (65.9% off-label among older German users). Any use or taper must be individualized and supervised exclusively by a physician.",
  "safety_fr": "Contre-indications (label FDA) : IMAO dans les 14 jours (linézolide, bleu de méthylène IV), hypersensibilité aux ATC, phase aiguë post-infarctus. Avertissement encadré : suicidalité ≤24 ans. Risques majeurs : charge anticholinergique (confusion/chutes chez les ≥65 ans, glaucome à angle fermé, rétention urinaire), hypotension orthostatique, arythmies/conduction, SIADH/hyponatrémie, variations glycémiques, agranulocytose rare. Toxicité en surdosage comparable aux autres ATC (FTI 10¹–10²) ; convulsions dès 2,8× la dose max (ratio 1,4). Suivi médical à discuter : ECG (surtout >2,5 mg/kg/j), TA orthostatique, eGFR, Na+/K+/Mg2+, bilan hépatique, glycémie/HbA1c, lipides, NFS si fièvre, CYP2D6/TDM.",
  "safety_en": "Contraindications (FDA label): MAOIs within 14 days (incl. linezolid/IV methylene blue), TCA hypersensitivity, acute post-MI recovery. Boxed warning: suicidality ≤24 y. Key risks: heavy anticholinergic burden (confusion/falls in adults ≥65 y, angle-closure glaucoma, urinary retention), orthostatic hypotension, conduction defects/arrhythmias, SIADH/hyponatremia, glucose shifts, rare agranulocytosis. Overdose lethality mirrors most TCAs (FTI 10¹–10²; PMID 38827015), with seizures at 2.8× max daily dose (ratio 1.4; PMID 42007940). Discuss monitoring with a physician: ECG (advised >2.5 mg/kg/day), orthostatic BP, eGFR, Na+/K+/Mg2+, LFTs, HbA1c/glucose, lipids, CBC if febrile, and CYP2D6/TDM.",
  "human_evidence_fr": "Un seul ECR en double aveugle vs placebo et lormétazépam dans l'insomnie primaire (Riemann 2002, n=55, 4 sem., PMID 12237787) : critère principal MANQUÉ (temps de sommeil total non amélioré vs placebo), mais efficacité du sommeil (PSG) et qualité subjective améliorées, sans suppression du REM ni rebond à l'arrêt. Un pilote simple aveugle (Hohagen 1994, n=15 éval., PMID 7948056) note une bouche sèche. Revue Cochrane 2018 (PMID 29761479) : 6 ECR ATC (5 doxépine, 1 trimipramine) ; amélioration modérée regroupée mais aucune preuve à long terme. Méta-analyse en réseau Lancet 2022 (PMID 35843245) : les médicaments non autorisés n'ont pas démontré de bénéfice global notable. Aucune preuve clinique de longévité.",
  "human_evidence_en": "Only ONE double-blind placebo- and lormetazepam-controlled PSG RCT in primary insomnia (Riemann 2002, n=55, 4 wk, PMID 12237787): primary endpoint MISSED (no significant gain in total sleep time vs placebo), though PSG sleep efficiency and subjective sleep improved with preserved REM sleep and no rebound on switch to placebo. One single-blind pilot (Hohagen 1994, n=15 completers, PMID 7948056) reported dry mouth. Cochrane 2018 (PMID 29761479): 6 TCA RCTs (5 doxepin, 1 trimipramine); moderate pooled short-term sleep-quality gains, zero long-term insomnia evidence. Lancet 2022 NMA (PMID 35843245): unlicensed drugs showed no overall material benefit. Indirect depression RCTs cannot establish longevity utility.",
  "pk_liver_fr": "PK humaine (n=9, PMID 6697642) : demi-vie IV 23 ± 1,9 h, volume de distribution 30,9 ± 3,5 L/kg, liaison protéique 94,9 %, biodisponibilité orale 41,4 ± 4,4 % (17,8–62,7 %), Tmax 3,1 h. Forte dépendance au CYP2D6 (n=42, PMID 14520122) : clairance orale médiane de 276 L/h (EM) à 36 L/h (PM CYP2D6, P<0,001, ~7,7× moindre) et AUC de desméthyltrimipramine ×40 ; CYP2C19/CYP2C9 participent à la déméthylation (directive CPIC). Inhibe le métabolisme de la venlafaxine (+154 %, P=0,002 ; PMID 31094902). LiverTox (NBK547855) : aucun excès de transaminases ni hépatotoxicité aiguë avérée, mais prudence recommandée en insuffisance hépatique/rénale.",
  "pk_liver_en": "Human PK (n=9, PMID 6697642): IV elimination t½ 23 ± 1.9 h, Vd 30.9 ± 3.5 L/kg, plasma protein binding 94.9%, oral bioavailability 41.4 ± 4.4% (range 17.8–62.7%), Tmax 3.1 h. Strong CYP2D6 dependence (n=42, PMID 14520122): median oral clearance drops from 276 L/h (EMs) to 36 L/h in CYP2D6 poor metabolizers (P<0.001, ~7.7× lower) with ≥3× higher bioavailability and 40× higher desmethyltrimipramine AUC; CYP2C19/2C9 contribute to demethylation (CPIC). TDM study shows venlafaxine +154% when co-administered (PMID 31094902). LiverTox (NBK547855): no excess aminotransferase elevations or clinically apparent DILI reported, though label urges caution in hepatic/renal impairment.",
  "pmids": [
    "12237787",
    "7948056",
    "29761479",
    "35843245",
    "14520122",
    "6697642",
    "38827015",
    "42007940"
  ],
  "refs": [
    {
      "label": "Riemann et al. 2002 — Primary Insomnia PSG RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12237787/"
    },
    {
      "label": "Everitt et al. 2018 — Cochrane: Antidepressants for Insomnia",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29761479/"
    },
    {
      "label": "De Crescenzo et al. 2022 — Lancet Insomnia NMA",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35843245/"
    },
    {
      "label": "Taylor et al. 2024 — TCA Cardiovascular & Overdose Safety",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38827015/"
    },
    {
      "label": "FDA Label — Trimipramine Maleate (DailyMed)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=326ef804-8d3a-425e-8513-8c9811856aa0"
    },
    {
      "label": "NCBI LiverTox — Trimipramine (NBK547855)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547855/"
    }
  ]
}
```