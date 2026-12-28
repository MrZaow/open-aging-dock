<!-- task_key=generics_evidence_audit:micronized_progesterone | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## 1. Verdict & Scope (`TIER_2`)

Micronized progesterone (bioidentical oral capsules or vaginal formulations; Rx-only, off-patent) earns **TIER_2**: *moderate/mixed or indication-specific RCT evidence with well-characterized risk and monitoring*. It does **not** meet `TIER_1` because zero large RCTs show reductions in mortality, MACE, fractures, or dementia for micronized progesterone itself. In postmenopausal women, indication-specific RCTs support endometrial, vasomotor, and sleep-onset endpoints, placing it above Tier 3 early pilots—while **standalone longevity/anti-aging use remains strictly off-label** (including in asymptomatic adults or men).

Primary category is **`brain`**: hepatic/CNS conversion to **allopregnanolone** (a GABA-A positive allosteric modulator) mediates its distinctive sleep and neurosteroid effects, whereas vascular outcomes in combined MHT trials are confounded by estradiol co-therapy.

## 2. Hard Endpoints vs. Surrogates

| Domain | Key Study | Result Summary | Strength |
| :--- | :--- | :--- | :--- |
| **Endometrium** | PEPI (1995, n=875, 3 y; PMID `7807658`) | CEE + cyclic MP 200 mg/d (12 d/mo) prevented adenomatous/atypical hyperplasia (1% vs 34% unopposed CEE; hysterectomy 1% vs 6%). | Strong RCT |
| **Lipids / CVD** | PEPI (1995); KEEPS (2014, n=727, 4 y; PMID `25069991`) | PEPI: HDL-C +0.11 mmol/L (+4.1 mg/dL) with CEE+MP vs +0.03–0.04 MPA. KEEPS: neutral CIMT (+0.007 mm/y) and CAC; t-E2+MP improved insulin resistance. | Surrogate |
| **Vascular timing** | ELITE (2016, n=643, 5 y; PMID `27028912`) | Oral E2 + vaginal P gel 45 mg (10 d/mo) slowed CIMT if <6 y postmenopause (+0.0044 vs +0.0078 mm/y, P=0.008), not ≥10 y (P=0.29); CT plaque/CAC null. | Surrogate (E2-conf.) |
| **Cognition / Mood** | KEEPS-Cog (2015, n=693; PMID `26035291`) | Neutral cognition (2.85 y mean). o-CEE+MP improved POMS depression (ES=0.49) and anxiety (ES=0.26, P<0.001); t-E2+MP null. | Moderate RCT |
| **Vasomotor** | Hitchcock & Prior (2012, n=133, 12 wk; PMID `22453200`) | Oral MP 300 mg bedtime monotherapy cut VMS score vs placebo (adj. diff −4.3, 95% CI −6.6 to −1.9). | Small–mod RCT |
| **Sleep** | Nolan et al. (2021, 9 RCTs, n=388; PMID `33245776`) | 4-trial MA improved sleep onset latency (ES 7.10, 95% CI 1.30–12.91); TST (20.72, −0.16 to 41.59) and efficiency (1.31, −2.09 to 4.70) null. | Mixed MA |
| **Mortality / MACE** | None specific to MP | No standalone randomized hard-endpoint trials. | Evidence gap |

## 3. Comparative Safety: Breast Cancer & VTE

- **Lower observational signal vs. synthetic progestins:** In E3N (n=80,377, 8.1 y; PMID `17333341`), E+MP breast cancer RR was 1.00 (0.83–1.22) vs 1.69 (1.50–1.91) for E+other progestagens. Asi et al. (2016, n=86,881; PMID `27456847`) found RR 0.67 (0.55–0.81) for MP vs synthetic progestins (moderate bias; no CV event data). In ESTHER (PMID `17309934`), MP showed no VTE excess (OR 0.7, 0.3–1.9) vs norpregnanes (OR 3.9, 1.5–10.0).
- **Cautionary counterbalance:** The *Lancet* 2019 IPD meta-analysis (108,647 cases; PMID `31474332`) confirmed duration-dependent excess breast cancer risk for systemic estrogen-progestagen MHT overall (RR 1.60 years 1–4; RR 2.08 years 5–14; daily 2.30 vs intermittent 1.93), persisting >10 y after stopping. Because micronized progesterone was not consistently separated across cohorts, zero long-term breast risk cannot be assumed.

## 4. PK, Interactions & Monitoring

- **PK/Elimination:** Micronization aids GI dissolution; food markedly raises oral bioavailability. Extensive first-pass metabolism (<10% fasting oral bioavailability) via **CYP3A4**, 5α/5β-reductases, and 3α-HSD produces **allopregnanolone** (sedation/somnolence) and **pregnanediol** conjugates excreted mainly renally (minor biliary/fecal route). Parent clearance is rapid; apparent terminal half-life appears prolonged by absorption and tissue redistribution.
- **Contraindications & DDIs (FDA label):** Peanut allergy (peanut oil capsule vehicle), undiagnosed abnormal genital bleeding, breast cancer history/suspicion, active/prior DVT/PE or arterial thromboembolism, liver disease, pregnancy outside fertility care. Ketoconazole inhibits CYP3A4 in vitro (CYP3A4 inhibitors/inducers may alter exposure).
- **Monitoring:** Blood pressure, mammography/breast exams, evaluation of abnormal uterine bleeding, LFTs (ALT/AST), lipids, fasting glucose/HbA1c, eGFR/creatinine (no formal renal-impairment PK trials; monitor closely), and VTE risk review. Native progesterone lacks strong K+-sparing action (unlike drospirenone), though baseline metabolic labs remain prudent.

*Physician-discussion evidence summary only — not personal dosing, self-medication advice, or a prescription.*

```json
{
  "id": "micronized_progesterone",
  "tier": 2,
  "category": "brain",
  "rx": true,
  "name_fr": "Progestérone micronisée",
  "name_en": "Micronized Progesterone",
  "subtitle_fr": "Neurostéroïde endogène (sommeil, bouffées de chaleur, protection endométriale) — hors AMM en longévité",
  "subtitle_en": "Bioidentical neurosteroid (sleep onset, VMS, endometrial protection) — off-label for longevity",
  "verdict_fr": "Niveau 2 (sur ordonnance uniquement) : des essais randomisés ciblés chez la femme ménopausée démontrent la protection endométriale, la réduction des symptômes vasomoteurs et une amélioration de la latence d’endormissement, avec un profil observationnel mammaire et thrombotique plus favorable que certains progestatifs synthétiques. En revanche, aucun grand essai randomisé ne démontre une réduction de la mortalité, des événements cardiovasculaires majeurs ou de la démence ; tout usage à visée longévité hors indication ménopausique reste strictement hors AMM.",
  "verdict_en": "Tier 2 (prescription-only): indication-specific postmenopausal RCTs establish endometrial protection, vasomotor symptom relief, and modest sleep-onset improvement, alongside more favorable observational breast and VTE signals than several synthetic progestins. However, no large RCT demonstrates reductions in all-cause mortality, MACE, or dementia; standalone use for healthy aging or longevity in asymptomatic adults (or men) remains strictly off-label and unestablished.",
  "profile_fr": "La progestérone micronisée est une hormone stéroïde bio-identique sur ordonnance (ex. capsules orales ou gel vaginal). Au-delà de son rôle clé de protection de l’endomètre associée aux estrogènes en traitement hormonal de la ménopause (THM), sa métabolisation en alloprégnanolone (modulateur allostérique positif des récepteurs GABA-A) lui confère des effets centraux sédatifs et potentiellement apaisants. Elle n’a aucun effet anabolisant ni bénéfice prouvé de longévité globale en dehors des indications gynécologiques et ménopausiques validées.",
  "profile_en": "Micronized progesterone is an off-patent, prescription-only bioidentical steroid hormone available as oral oil-filled capsules and vaginal formulations. Beyond opposing estrogen-driven endometrial proliferation during menopausal hormone therapy (MHT), hepatic and CNS conversion to allopregnanolone (a positive allosteric modulator of GABA-A receptors) mediates central sedative and sleep-related effects. It has no proven systemic anti-aging or lifespan-extension effect outside validated gynecologic and menopausal indications.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin uniquement, aucune recommandation personnelle) : dans PEPI (n=875), KEEPS (n=727) et KEEPS-Cog (n=693), progestérone orale micronisée séquentielle 200 mg/j pendant 12 jours/mois associée à un estrogène. Dans ELITE (n=643), gel vaginal séquentiel de progestérone 45 mg 10 jours/mois. En monothérapie des bouffées de chaleur (Hitchcock & Prior, n=133), 300 mg par voie orale au coucher pendant 12 semaines. La prise orale le soir reflète la sédation induite par les métabolites GABAergiques.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only — not personal dosing advice): cyclic oral micronized progesterone 200 mg/day for 12 days/month paired with estrogen in PEPI (n=875), KEEPS (n=727), and KEEPS-Cog (n=693); sequential vaginal progesterone gel 45 mg for 10 days/month in ELITE (n=643); and oral monotherapy 300 mg at bedtime for 12 weeks for vasomotor symptoms (Hitchcock & Prior, n=133). Evening oral timing reflects somnolence from GABAergic metabolites; clinical formulations typically supply 100 mg or 200 mg capsules.",
  "safety_fr": "Statut hors AMM pour toute indication « longévité/vieillissement » ; strictement sur ordonnance. Contre-indications FDA : allergie à l’arachide (huile d’arachide excipient des capsules type Prometrium), saignements génitaux inexpliqués, cancer du sein connu/suspecté ou antécédent, thrombose veineuse/embolie pulmonaire ou maladie thromboembolique artérielle active/antérieure, insuffisance hépatique, grossesse (hors fertilité). Effets fréquents : somnolence, vertiges. Suivi médical requis : tension artérielle, examen mammaire/mammographie, exploration de tout saignement utérin anormal, bilan hépatique (ALT/AST), lipides, glycémie/HbA1c, fonction rénale (DFG/créatinine ; prudence en insuffisance rénale) et évaluation du risque thromboembolique.",
  "safety_en": "Strictly prescription-only and off-label for longevity or general aging indications. FDA contraindications: peanut allergy (peanut oil vehicle in standard capsules), undiagnosed abnormal genital bleeding, known/suspected/prior breast cancer, active or prior DVT/PE or arterial thromboembolism (stroke, MI), known liver disease, and pregnancy (outside fertility protocols). Common adverse effects include somnolence and dizziness. Clinical monitoring: blood pressure, guideline mammography/breast exams, prompt evaluation of abnormal uterine bleeding, LFTs (ALT/AST), lipid panel, fasting glucose/HbA1c, eGFR/creatinine (caution in renal impairment), and VTE risk review. Unlike drospirenone, it lacks strong potassium-sparing diuretic action, though baseline metabolic labs remain prudent.",
  "human_evidence_fr": "Essais randomisés pivots (surtout femmes ménopausées) : PEPI (n=875, 3 ans) montre un maintien du HDL (+0,11 mmol/L vs +0,03–0,04 sous MPA) et une prévention de l’hyperplasie endométriale (1 % vs 34 % sous estrogène seul). KEEPS (n=727, 4 ans) et KEEPS-Cog (n=693) sont neutres sur l’IMT carotidienne, le calcium coronaire et la cognition (humeur améliorée uniquement sous CEE+MP). ELITE (n=643, 5 ans) ralentit l’IMT en ménopause précoce (<6 ans : +0,0044 vs +0,0078 mm/an, p=0,008), sans effet au-delà de 10 ans ni sur le scanner coronaire. Hitchcock & Prior (n=133) réduit les bouffées de chaleur (différence ajustée −4,3 ; IC95 % −6,6 à −1,9). Méta-analyse Nolan (2021, 9 ECR, n=388) : latence d’endormissement améliorée (ES 7,10 ; IC95 % 1,30–12,91), sans gain significatif sur la durée totale ni l’efficacité du sommeil.",
  "human_evidence_en": "Landmark RCTs (postmenopausal women): PEPI (n=875, 3 y) showed CEE plus cyclic MP preserved HDL-C (+0.11 mmol/L vs +0.03–0.04 with MPA) and prevented endometrial hyperplasia (1% vs 34% unopposed CEE). KEEPS (n=727, 4 y) and KEEPS-Cog (n=693) were neutral on CIMT, CAC, and cognition (mood improved only with o-CEE+MP). ELITE (n=643, median 5 y) slowed CIMT in early (<6 y: +0.0044 vs +0.0078 mm/y, P=0.008) but not late (≥10 y) postmenopause, with null cardiac CT plaque/CAC. Hitchcock & Prior (n=133, 12 wk) lowered VMS scores (adjusted diff −4.3, 95% CI −6.6 to −1.9). Nolan et al. (2021, 9 RCTs, n=388) improved sleep onset latency (ES 7.10, 95% CI 1.30–12.91), while total sleep time and sleep efficiency remained non-significant. Breast cancer risk rises with prolonged systemic MHT (Lancet 2019), though lower vs synthetic progestins in observational cohorts (Asi 2016: RR 0.67).",
  "pk_liver_fr": "Absorption orale augmentée par la nourriture (forte variabilité interindividuelle). Très fort effet de premier passage intestinal et hépatique (biodisponibilité orale faible à jeun, <10 %) avec une demi-vie d’élimination courte de la molécule mère (apparente prolongée selon la formulation et la redistribution tissulaire). Métabolisme hépatique via CYP3A4 et réductases 5α/5β + 3α-HSD générant l’alloprégnanolone (active sur GABA-A) puis des conjugués du prégnanediol. Élimination principalement rénale (urinaire) et partiellement biliaire/fécale. Aucune étude PK formelle en insuffisance rénale ou hépatique : contre-indiqué en maladie hépatique et prudence en insuffisance rénale. Interactions : le kétoconazole inhibe son métabolisme CYP3A4 in vitro ; les inhibiteurs/inducteurs puissants de CYP3A4 peuvent modifier l’exposition.",
  "pk_liver_en": "Oral micronization enhances dissolution and absorption, and food substantially increases bioavailability. Extensive intestinal and hepatic first-pass metabolism yields low fasting oral bioavailability (<10%) and rapid parent clearance (apparent terminal half-life appears prolonged by sustained GI absorption and tissue redistribution). Hepatic metabolism proceeds via CYP3A4 oxidation plus 5α/5β-reductases and 3α-HSD to neuroactive allopregnanolone and conjugated pregnanediol metabolites. Excretion is primarily renal (urine) with secondary biliary/fecal elimination. Formal renal-impairment PK studies are lacking (use caution and monitor in renal dysfunction); hepatic disease is a contraindication. Drug interactions: ketoconazole inhibits CYP3A4 metabolism in vitro, so strong CYP3A4 inhibitors may raise exposure and strong inducers may reduce efficacy.",
  "pmids": [
    "7807658",
    "25069991",
    "26035291",
    "27028912",
    "22453200",
    "33245776",
    "27456847",
    "31474332"
  ],
  "refs": [
    {
      "label": "Nolan et al. (2021) — Sleep RCT Meta-analysis (JCEM)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33245776/"
    },
    {
      "label": "PEPI Trial (1995) — HDL & Endometrial Hyperplasia (JAMA)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7807658/"
    },
    {
      "label": "KEEPS Trial (2014) — CIMT & CVD Markers (Ann Intern Med)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25069991/"
    },
    {
      "label": "KEEPS-Cog (2015) — Cognition & Mood RCT (PLoS Med)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26035291/"
    },
    {
      "label": "ELITE Trial (2016) — Early vs Late CIMT (NEJM)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27028912/"
    },
    {
      "label": "FDA Label — Prometrium (Micronized Progesterone, DailyMed)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=29a8a3ee-7667-4638-8c11-0ee8d8d73db7"
    }
  ]
}
```