<!-- task_key=generics_evidence_audit:trimipramine_primary_insomnia | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## Translational Clinical Audit: Trimipramine (Primary Insomnia) — TIER_4

> **Rx-Only — Doctor-Discussion Summary.** Strictly for clinician discussion; **no personal dosing or self-medication advice**. Trimipramine is **not approved** for primary insomnia (FDA/EMA/national agencies); sleep use is **off-label**.

### Verdict: `TIER_4` (Unfavorable Aging / Longevity Profile)
Trimipramine is an atypical tertiary-amine tricyclic antidepressant (TCA) historically used off-label in Europe for insomnia because it spares REM sleep. In longevity medicine, the net risk-benefit is unfavorable:
- **Weak RCT base:** Only **one** double-blind placebo-controlled primary insomnia RCT (n=55, 4 weeks), which **missed its primary endpoint (TST)**.
- **Zero longevity data:** No human lifespan, healthspan, or mortality RCTs exist.
- **High geriatric harm:** Strong anticholinergic, H1, α1, and D2 antagonism drives Beers avoidance (≥65y), delirium/falls, class dementia association, QTc prolongation, and narrow acute toxicity margins.

### Human Clinical Trials & Guidelines
- **Riemann et al., 2002 (PMID 12237787) — Sole Double-Blind RCT:** 55 outpatients (placebo- and lormetazepam-controlled). *Observed trial regimen:* mean ~100 mg/d for 4 weeks (not dosing advice). Improved PSG and subjective **sleep efficiency** **without REM suppression** or rebound; **total sleep time (primary endpoint) missed significance**. Marginal 4-week side effects; authors called for a larger sample.
- **Hohagen et al., 1994 (PMID 7948056) — Pilot:** Single-blind ambulatory-EEG (n=19 enrolled, 15 completed); mean 166 ± 48 mg/d. Increased sleep efficiency, TST, and stage 2%; dry mouth; no group-mean rebound (subgroup TST below baseline).
- **Everitt et al., 2018 (PMID 29761479) — Cochrane Review:** Across 23 RCTs (n=2,806), 6 TCA-vs-placebo RCTs (n=812) comprised **5 doxepin and 1 trimipramine (Riemann 2002)**. Pooled TCAs showed modest short-term gains (quality SMD −0.39, 95% CI −0.56 to −0.21; SE MD +6.29%; TST MD +22.88 min; latency NS −4.27 min), **no long-term data**, and uncertain safety.
- **Riemann et al., 2023 (PMID 38016484) — European Guideline:** CBT-I is first-line (Grade A). Low-dose sedating antidepressants as a class receive **Grade B** only for short-term (≤4 weeks) second-line use; prolonged-release melatonin (≥55y, B) and daridorexant (A) are targeted options. Unlike ultra-low-dose doxepin (3–6 mg, H1-selective), trimipramine's ~100 mg/d trial regimen carries heavy anticholinergic load.

### Pharmacokinetics, Pharmacogenetics & Liver
- **PK (Abernethy et al., 1984; PMID 6697642):** IV t½ **23 ± 1.9 h**, Vd **30.9 ± 3.5 L/kg**, protein binding **94.9%**, oral bioavailability **41.4% (17.8–62.7%)** — risking carryover sedation and accumulation in older adults.
- **CYP2D6/CYP2C19 (Kirchheiner et al., 2003; PMID 14520122; Musa, 1989; PMID 2778096):** In CYP2D6 poor metabolizers (75 mg single dose, n=42), median oral clearance fell ~8-fold (**36 vs. 276 L/h**, P<0.001), bioavailability rose ≥3×, and desmethyltrimipramine (DMT) AUC jumped **40-fold**. Steady-state DMT rises disproportionately between 75 and 150 mg/d (26.3 vs. 133.8 ng/mL).
- **Liver (LiverTox NBK547855):** No excess aminotransferase elevations in trials and no confirmed clinically apparent acute liver injury reported.

### Safety, Contraindications & Physician Monitoring
- **Beers & Dementia:** Strong anticholinergic TCAs should be **avoided in ≥65y** (AGS 2023 Beers Criteria, PMID 37139824). Cumulative exposure (>1,095 TSDDs, 1–11y) to strong anticholinergic antidepressants correlated with **AOR 1.29 (95% CI 1.24–1.34)** for dementia (Coupland et al., 2019; n=284,343; PMID 31233095; observational, non-causal).
- **Cardiac & Overdose:** In 230 monointoxications (Gutscher et al., 2013; PMID 22642681), CNS depression (79.2%), tachycardia (19.1%), and **QTc prolongation (13.9%)** led to 3 fatal collapses; minimal toxic dose **250 mg** (moderate) and **850 mg** (severe). Fatal toxicity index mirrors amitriptyline/imipramine (Taylor et al., 2024; PMID 38827015). D2 blockade raises prolactin (Sonntag et al., 1996; PMID 9160649).
- **Contraindications:** MAOIs (concurrent or ≤14d), acute post-MI recovery, hypersensitivity, severe conduction block/long QT, narrow-angle glaucoma, urinary retention/BPH, high overdose risk.
- **Monitoring (with MD):** **12-lead ECG (QTc/QRS/PR)**, **orthostatic BP**, **`eGFR`**, **electrolytes (`K+`, `Mg2+`, `Na+`)**, **lipids & `HbA1c`**, **weight/BMI**, **`ALT`/`AST`**, urinary/cognitive checks, and **CYP2D6/CYP2C19 testing or TDM** if indicated.

```json
{
  "id": "trimipramine_primary_insomnia",
  "tier": 4,
  "category": "brain",
  "rx": true,
  "name_fr": "Trimipramine (insomnie primaire)",
  "name_en": "Trimipramine (Primary Insomnia)",
  "subtitle_fr": "ATC sédatif hors AMM • Preuve courte limitée, risque anticholinergique et cardiaque élevé",
  "subtitle_en": "Off-label sedating TCA • Limited short-term RCT data, high anticholinergic and cardiac risk",
  "verdict_fr": "TIER 4 — Déconseillé en longévité et ≥65 ans (bénéfice/risque défavorable)",
  "verdict_en": "TIER 4 — Avoid for longevity and adults ≥65y (unfavorable risk-benefit)",
  "profile_fr": "Antidépresseur tricyclique (ATC) atypique de type amine tertiaire, historiquement utilisé hors AMM en Europe pour l'insomnie primaire car il épargne le sommeil paradoxal (REM) tout en augmentant l'efficacité du sommeil. Sur le plan pharmacologique, il bloque fortement les récepteurs H1, muscariniques (anticholinergiques), alpha-1 adrénergiques et D2 (hausse de prolactine observée, PMID 9160649), avec une inhibition faible de la recapture monoaminergique. Sur le marché, le princeps Surmontil est arrêté aux États-Unis et certains génériques subsistent en Europe, sans aucune AMM spécifique dans l'insomnie. En médecine de la longévité, aucune donnée de survie ou de géroprotection n'existe, et le profil de sécurité gériatrique (critères de Beers 2023) est défavorable.",
  "profile_en": "Atypical tertiary-amine tricyclic antidepressant (TCA) historically used off-label in Europe for primary insomnia because it spares REM sleep while improving sleep continuity. Pharmacologically, it strongly antagonizes H1, muscarinic (anticholinergic), alpha-1 adrenergic, and D2 receptors (raising prolactin; PMID 9160649) with weak monoamine reuptake inhibition. Brand-name Surmontil is discontinued in the US while generics remain available in parts of Europe; no regulatory agency approves trimipramine for primary insomnia. From a translational longevity standpoint, zero lifespan or healthspan RCTs exist, and its heavy anticholinergic and cardiovascular liabilities yield an unfavorable risk-benefit profile in aging adults.",
  "dose_form_fr": "Discussion médicale uniquement — aucune posologie personnelle. Voie orale (comprimés/gouttes selon pays). Dans les essais publiés sur l'insomnie primaire, les schémas observés étaient : ~100 mg/jour en moyenne pendant 4 semaines (Riemann 2002, PMID 12237787) et 166 ± 48 mg/jour en pilote (Hohagen 1994, PMID 7948056). Contrairement à la doxépine ultra-faible dose (3–6 mg, sélective H1), ces expositions étudiées induisent un blocage anticholinergique et alpha-1 marqué. Des alternatives validées (TCC-I en 1re ligne, mélatonine à libération prolongée ≥55 ans, daridorexant) existent. Toute décision thérapeutique relève exclusivement du médecin prescripteur.",
  "dose_form_en": "Doctor discussion only — no personal dosing advice. Oral formulation (tablets or drops where marketed). Observed trial regimens in primary insomnia were: mean ~100 mg/day for 4 weeks (Riemann 2002, PMID 12237787) and 166 ± 48 mg/day in a single-blind pilot (Hohagen 1994, PMID 7948056). Unlike ultra-low-dose doxepin (3–6 mg, relatively H1-selective), these studied trimipramine exposures produce substantial anticholinergic and alpha-1 antagonism. Evidence-based alternatives exist (CBT-I first-line, prolonged-release melatonin ≥55y, daridorexant). Any off-label consideration rests strictly with a licensed clinician weighing comorbidities and safer options.",
  "safety_fr": "Médicament potentiellement inapproprié (PIM) à éviter chez les ≥65 ans (AGS Beers 2023, PMID 37139824). L'exposition cumulée aux antidépresseurs anticholinergiques (>1 095 doses journalières standardisées sur 1–11 ans) est associée à un OR ajusté de démence de 1,29 (IC 95 % 1,24–1,34 ; Coupland 2019, PMID 31233095, association observationnelle). Toxicité aiguë étroite : sur 230 intoxications (Gutscher 2013, PMID 22642681), dépression du SNC (79,2 %), tachycardie (19,1 %), allongement QTc (13,9 %) et 3 décès ; dose minimale modérée 250 mg, sévère 850 mg. Contre-indications : IMAO (≤14 jours), post-infarctus aigu, glaucome à angle fermé, rétention urinaire, bloc cardiaque/QT long. Suivi médical : ECG (QTc/QRS), PA orthostatique, K+/Mg2+/Na+, eGFR, lipides, HbA1c, poids, bilan hépatique et cognition.",
  "safety_en": "Flagged as a potentially inappropriate medication (PIM) to avoid in adults ≥65y (AGS Beers 2023, PMID 37139824). Cumulative exposure to strong anticholinergic antidepressants (>1,095 TSDDs over 1–11y) correlates with higher dementia odds (AOR 1.29, 95% CI 1.24–1.34; Coupland 2019, PMID 31233095; observational). Narrow acute toxicity: across 230 monointoxications (Gutscher 2013, PMID 22642681), CNS depression (79.2%), tachycardia (19.1%), QTc prolongation (13.9%), and 3 fatal collapses occurred; minimal dose for moderate toxicity was 250 mg and severe 850 mg. Contraindications: MAOIs (within 14d), acute post-MI, narrow-angle glaucoma, urinary retention, severe conduction block/long QT. Monitoring: ECG (QTc/QRS), orthostatic BP, K+/Mg2+/Na+, eGFR, lipids, HbA1c, weight, ALT/AST, and cognition.",
  "human_evidence_fr": "Un seul ECR en double aveugle contre placebo et lormétazépam dans l'insomnie primaire (Riemann 2002, n=55, 4 semaines, PMID 12237787) : amélioration significative de l'efficacité du sommeil (polysomnographie et subjective), sans suppression du REM ni effet rebond à l'arrêt, mais critère principal (temps total de sommeil) non significatif et échantillon modeste. Une étude pilote en simple aveugle (Hohagen 1994, n=15 analysés, PMID 7948056) note une sécheresse buccale sans rebond moyen. La revue Cochrane (Everitt 2018, PMID 29761479) regroupe 6 ECR ATC (5 doxépine, 1 trimipramine) avec gain modeste à court terme (efficacité +6,29 %, TST +22,9 min) mais aucune donnée à long terme. La recommandation européenne 2023 (PMID 38016484) place la TCC-I en 1re ligne (A) et les antidépresseurs sédatifs à faible dose en option courte ≤4 semaines (B).",
  "human_evidence_en": "Only one double-blind placebo- and lormetazepam-controlled RCT exists in primary insomnia (Riemann 2002, n=55, 4 weeks, PMID 12237787): PSG and subjective sleep efficiency improved significantly without REM suppression or rebound insomnia, but total sleep time (primary endpoint) missed significance and authors noted a larger sample was needed. One single-blind pilot (Hohagen 1994, n=15 completers, PMID 7948056) reported improved sleep with dry mouth and no group-mean rebound. The Cochrane review (Everitt 2018, PMID 29761479) included 6 TCA RCTs (5 doxepin, 1 trimipramine): modest short-term pooled efficacy (+6.29% sleep efficiency, +22.9 min TST), zero long-term evidence, and uncertain safety. The 2023 European Guideline (PMID 38016484) rates CBT-I first-line (A) and low-dose sedating antidepressants Grade B for ≤4 weeks only.",
  "pk_liver_fr": "Demi-vie d'élimination IV moyenne de 23 ± 1,9 h, volume de distribution 30,9 ± 3,5 L/kg, liaison protéique 94,9 % et biodisponibilité orale variable de 41,4 % (17,8–62,7 % ; Abernethy 1984, PMID 6697642), exposant à une sédation résiduelle diurne. Métabolisme fortement polymorphe dépendant du CYP2D6 (hydroxylation) et des CYP2C19/CYP2C9 (déméthylation) : chez les métaboliseurs lents CYP2D6 (dose unique 75 mg, Kirchheiner 2003, PMID 14520122), la clairance orale médiane chute de 276 à 36 L/h (P<0,001), la biodisponibilité triple et l'AUC de la desméthyltrimipramine est multipliée par 40. Cinétique non linéaire entre 75 et 150 mg/j (Musa 1989, PMID 2778096). Foie (LiverTox NBK547855) : pas de hausse significative des transaminases dans les essais ni de cas confirmé d'hépatite aiguë cliniquement apparente.",
  "pk_liver_en": "Mean IV elimination half-life is 23 ± 1.9 h, Vd 30.9 ± 3.5 L/kg, plasma protein binding 94.9%, and variable oral bioavailability 41.4% (range 17.8–62.7%; Abernethy 1984, PMID 6697642), predisposing older adults to daytime sedation and accumulation. Metabolism is strongly polymorphic via CYP2D6 (hydroxylation) and CYP2C19/CYP2C9 (demethylation): in CYP2D6 poor metabolizers (75 mg single dose, Kirchheiner 2003, PMID 14520122), median oral clearance dropped from 276 to 36 L/h (P<0.001), bioavailability rose ≥3-fold, and desmethyltrimipramine AUC surged 40-fold. Nonlinear saturation kinetics occur between 75 and 150 mg/day (Musa 1989, PMID 2778096). Liver (LiverTox NBK547855): no excess aminotransferase elevations in trials and no confirmed clinically apparent acute liver injury reported.",
  "pmids": [
    "12237787",
    "7948056",
    "29761479",
    "38016484",
    "37139824",
    "31233095",
    "14520122",
    "22642681"
  ],
  "refs": [
    {
      "label": "Riemann et al., 2002 — Primary Insomnia RCT (PMID 12237787)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12237787/"
    },
    {
      "label": "Everitt et al., 2018 — Cochrane Review (PMID 29761479)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29761479/"
    },
    {
      "label": "Riemann et al., 2023 — European Insomnia Guideline (PMID 38016484)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38016484/"
    },
    {
      "label": "Coupland et al., 2019 — Anticholinergics & Dementia (PMID 31233095)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31233095/"
    },
    {
      "label": "Gutscher et al., 2013 — Acute Poisoning Toxicity (PMID 22642681)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22642681/"
    },
    {
      "label": "NIDDK LiverTox — Trimipramine Monograph (NBK547855)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547855/"
    }
  ]
}
```