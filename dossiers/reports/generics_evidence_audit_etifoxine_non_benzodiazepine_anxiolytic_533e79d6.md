<!-- task_key=generics_evidence_audit:etifoxine_non_benzodiazepine_anxiolytic | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Etifoxine — Translational Evidence Audit

**Verdict: TIER 3 (Symptomatic Rx Only — No Longevity Evidence)**
*Doctor-discussion summary only. Not personal dosing or self-medication advice.*

## 1. Status & Translational Framing
Etifoxine hydrochloride (benzoxazine, *Stresam*) is a prescription anxiolytic approved in France/selected EU and non-US markets for psychosomatic manifestations of anxiety. It is **not FDA-approved** and is **strictly off-label and unvalidated** for longevity, healthspan, aging delay, or neurodegeneration. Zero human longevity, mortality, healthspan, or disease-modifying neurodegeneration RCTs exist.

## 2. Human Clinical Trials
- **ADWA vs lorazepam (PMID 16625522, Nguyen et al., 2006):** Double-blind RCT (n=191, 28 d), etifoxine 50 mg TID vs lorazepam (0.5–0.5–1 mg/d). Non-inferior (HAM-A −54.6% vs −52.3%, p=0.0006), more responders (p=0.03), and less rebound anxiety 1 week post-stop (1 vs 8, p=0.034).
- **ADWA vs alprazolam (PMID 25620535, Stein, 2015):** Multicenter double-blind RCT (n=202 enrolled, 177 completed, 28 d + 7-d washout), etifoxine 150 mg/d vs alprazolam 1.5 mg/d. Day-28 HAM-A slightly favored alprazolam (diff 1.78, 90% CI 0.23–3.33), but post-cessation etifoxine kept improving while alprazolam rebounded (day 28–35 p=0.019), with fewer CNS AEs.
- **Anxiety disorders vs clonazepam (PMID 33009629, Vicente et al., 2020):** Double-blind RCT (n=179; 87 completed 12 wk, 70 at 24-wk follow-up), etifoxine 150 mg/d vs clonazepam 1 mg/d (TID). Non-inferior at 12 wk (SMD 0.407, 95% CI 0.069–0.746) and 24 wk (SMD 0.484, 95% CI 0.163–0.806), with fewer side effects (SMD 0.58, 95% CI 0.287–0.889).
- **GAD with somatic symptoms vs alprazolam (PMID 41763071, Prabhakar & Ganesan, 2026):** Phase 3 double-blind RCT (n=260, 4 wk), etifoxine 50 mg TID vs alprazolam 0.5 mg TID. Day-28 HAM-A: −13.5 ± 4.21 vs −13.4 ± 4.64 (adjusted diff −0.18, 95% CI −1.08 to 0.72), confirming non-inferiority; mild TEAEs 10% vs 7.7%.
- **Elderly alertness & cognition (PMID 30135030, Deplanque et al., 2018):** Double-blind 3-way crossover (n=30, ages 65–75 y). Single-dose etifoxine 100 mg preserved reaction time (744 ± 146 ms vs placebo 770 ± 153 ms, p=1.00) and cognitive scores, whereas lorazepam 2 mg impaired alertness (957 ± 251 ms, p<0.0001) with 3-fold more AEs.

*Efficacy caveat:* The placebo-controlled AMETIS study failed superiority vs placebo (as did lorazepam, suggesting assay-sensitivity limitations), triggering the 2021–2022 EU Article 31 referral.

## 3. Human PK & Mechanistic Reality Check
- **Sub-therapeutic TSPO occupancy (PMID 35524344, Owen et al., 2022):** Oral etifoxine 50 mg TID yielded a predicted unbound Cmax of 0.31 nM vs measured human brain TSPO Ki of 7.8 μM (95% CI 4.5–14.6 μM)—too low for central TSPO-mediated anti-inflammatory or neurosteroidogenic effects.
- **No peripheral pregnenolone surge (PMID 42628937, Riebel et al., 2026):** Crossover study (n=29 healthy men, 150 mg/d × 5 d) found *lower* plasma pregnenolone (p<0.005), unmediated by thrombocyte TSPO (p=0.276).

Standard PK: rapid oral absorption (~90% bioavailability, Tmax 2–3 h), 88–95% protein binding, hepatic CYP metabolism to active diethyletifoxine (t1/2 ~6 h parent, ~20 h metabolite), mainly renal metabolite excretion.

## 4. Safety, Contraindications & Lab Monitoring
- **Pharmacovigilance (PMID 26588183, Cottin et al., 2016):** French database (2000–2012, 350 ICSRs; 123 [35%] serious) logged 24 severe toxidermias (5 DRESS, 10 erythema multiforme, 5 SJS), 34 liver disorders including 25 acute hepatitis cases (16 cytolytic), 16 reversible metrorrhagia (5 positive rechallenge), and 3 biopsy-proven microscopic colitis cases.
- **EMA 2022 Article 31 review:** Maintained anxiety indication only in selected patients, contraindicating use after prior etifoxine-induced severe skin reactions (DRESS, SJS, generalized exfoliative dermatitis) or severe/cytolytic hepatitis. Discontinue permanently at first rash or liver sign.
- **Other SmPC contraindications:** Hypersensitivity, shock, severe hepatic or renal impairment, myasthenia gravis, galactosemia/lactase deficiency/glucose-galactose malabsorption (lactose excipient).
- **Lab monitoring:** Baseline and ~1-month LFTs (AST, ALT, ALP, GGT, total bilirubin) in patients at hepatic risk (e.g., older adults, viral hepatitis history); baseline eGFR/creatinine; CBC/eosinophils if rash/systemic symptoms occur. No etifoxine-specific trial signal requires HbA1c, lipid, or potassium monitoring.

## 5. Observed Trial Regimens (Context Only)
RCTs studied **150 mg/day** (50 mg TID) for 4–12 weeks or single **100 mg** doses in acute elderly testing. This is **not** a personal prescription. Given rare severe DILI/DRESS risks and zero aging endpoints, chronic preventive off-label use is not supported.

```json
{
  "id": "etifoxine_non_benzodiazepine_anxiolytic",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Étifoxine (anxiolytique non benzodiazépine)",
  "name_en": "Etifoxine (Non-Benzodiazepine Anxiolytic)",
  "subtitle_fr": "Rx (hors AMM longévité) · Alternative anxiolytique sans sédation · Risques hépatiques/cutanés rares",
  "subtitle_en": "Rx (off-label for longevity) · Non-sedating anxiolytic alternative · Rare severe liver/skin risks",
  "verdict_fr": "TIER 3 — Symptomatique uniquement, aucune preuve en longévité ; occupation TSPO humaine trop faible et risques DILI/DRESS rares.",
  "verdict_en": "TIER 3 — Symptomatic-only, zero longevity evidence; sub-therapeutic human TSPO occupancy and rare DILI/DRESS risks.",
  "profile_fr": "Anxiolytique de prescription (benzoxazine, Stresam), autorisé en France/UE pour les manifestations psychosomatiques de l'anxiété mais non approuvé par la FDA. Hors AMM pour la longévité, la santé cérébrale préventive ou les maladies neurodégénératives. Contrairement aux benzodiazépines, il préserve la vigilance aiguë chez le sujet âgé sans rebond ni dépendance marquée. En revanche, aucun essai humain de longévité ou de mortalité n'existe, et la pharmacocinétique humaine montre une occupation TSPO insuffisante aux schémas oraux étudiés. À discuter uniquement avec un médecin pour une anxiété aiguë ciblée.",
  "profile_en": "Prescription benzoxazine anxiolytic (Stresam), approved in France/EU markets for psychosomatic manifestations of anxiety but not FDA-approved. Strictly off-label for longevity, preventive brain health, or neurodegeneration. Unlike benzodiazepines, it preserves acute alertness in older adults with minimal rebound or dependence. However, zero human longevity, mortality, or aging-endpoint RCTs exist, and human PK shows insufficient brain TSPO occupancy at studied oral regimens. Relevant strictly for physician-guided discussion of short-term situational anxiety, not chronic geroprotection.",
  "dose_form_fr": "Gélules Rx (50 mg chlorhydrate d'étifoxine, excipient lactose monohydraté). Schémas observés en essais cliniques uniquement (aucun conseil de posologie personnelle) : 150 mg/j (50 mg ×3/j) pendant 4 semaines dans les troubles d'adaptation/TAG (PMID 16625522, 25620535, 41763071) ou 12 semaines dans les troubles anxieux (PMID 33009629) ; dose unique de 100 mg dans le test cognitif gériatrique (PMID 30135030). Aucun schéma chronique ou préventif validé en longévité ; réévaluation médicale impérative.",
  "dose_form_en": "Rx oral capsules (50 mg etifoxine hydrochloride; lactose monohydrate excipient). Observed clinical trial regimens only (NOT personal dosing advice): 150 mg/day (50 mg TID) for 4 weeks in adjustment disorder or GAD (PMID 16625522, 25620535, 41763071) or 12 weeks in anxiety disorders (PMID 33009629); single 100 mg dose in acute elderly cognitive testing (PMID 30135030). No chronic or preventive longevity regimen is established; prescription oversight is mandatory.",
  "safety_fr": "Alerte EMA 2022 (réévaluation Article 31) : risques rares mais graves de toxidermies sévères (DRESS, Stevens-Johnson, dermatite exfoliative) et d'hépatite aiguë cytolytique. En pharmacovigilance française (PMID 26588183, 350 cas, 35 % graves) : 24 toxidermies sévères (5 DRESS, 5 SJS), 25 hépatites aiguës (16 cytolytiques), 16 métrorragies réversibles et 3 colites microscopiques. Contre-indications : antécédent cutané/hépatique grave sous étifoxine, insuffisance hépatique ou rénale sévère, état de choc, myasthénie, galactosémie/malabsorption glucose-galactose. Arrêt immédiat et définitif dès éruption ou signe hépatique. Bilan biologique : ASAT/ALAT/PAL/GGT/bilirubine avant initiation et à ~1 mois chez les sujets à risque, créatinine/DFGe initial, NFS/éosinophiles si réaction cutanée.",
  "safety_en": "EMA 2022 Article 31 safety review highlighted rare but severe cutaneous reactions (DRESS, Stevens-Johnson syndrome, generalized exfoliative dermatitis) and acute cytolytic hepatitis. French pharmacovigilance (PMID 26588183; 350 ICSRs, 35% serious) logged 24 severe toxidermias (5 DRESS, 5 SJS), 25 acute hepatitis cases (16 cytolytic), 16 reversible metrorrhagia, and 3 microscopic colitis cases. Contraindicated in prior etifoxine-related severe skin/liver injury, severe hepatic or renal impairment, shock, myasthenia gravis, and galactose/lactose intolerance. Stop permanently at first rash or liver symptom. Monitoring: baseline and ~1-month LFTs (AST/ALT/ALP/GGT/bilirubin) in at-risk patients, baseline eGFR/creatinine, CBC/eosinophils if rash occurs.",
  "human_evidence_fr": "Aucun ECR humain de longévité, mortalité ou déclin cognitif chronique. En anxiété : non-infériorité vs lorazépam (n=191, 28 j, HAM-A -54,6 % vs -52,3 %, moins de rebond p=0,034 ; PMID 16625522), vs alprazolam en trouble d'adaptation (n=202, meilleur maintien après arrêt J28-J35 p=0,019 ; PMID 25620535), vs clonazépam (n=179, 12 sem, suivi 24 sem, moins d'effets indésirables ; PMID 33009629) et vs alprazolam en TAG somatique (n=260, phase 3, diff -0,18 [-1,08; 0,72] ; PMID 41763071). Chez 30 adultes âgés (65-75 ans), 100 mg préserve la vigilance (RTI 744 vs 770 ms placebo, p=1,00 ; lorazépam 957 ms, p<0,0001 ; PMID 30135030). Limite : essai AMETIS non supérieur au placebo (sensibilité d'essai limitée) et baisse de la prégnénolone plasmatique chez 29 hommes sains (PMID 42628937).",
  "human_evidence_en": "Zero human RCTs for longevity, mortality, or chronic cognitive decline. In anxiety: non-inferior to lorazepam (n=191, 28 d, HAM-A -54.6% vs -52.3%, less rebound p=0.034; PMID 16625522), alprazolam in ADWA (n=202, superior post-stop trajectory day 28-35 p=0.019; PMID 25620535), clonazepam (n=179, 12 wk with 24-wk follow-up, fewer AEs; PMID 33009629), and alprazolam in somatic GAD (n=260, phase 3, diff -0.18 [-1.08, 0.72]; PMID 41763071). In 30 older adults (65-75 y), single-dose 100 mg preserved alertness (RTI 744 vs 770 ms placebo, p=1.00; lorazepam 957 ms, p<0.0001; PMID 30135030). Caveats: AMETIS failed superiority vs placebo (assay sensitivity issue), and plasma pregnenolone fell in 29 healthy men (PMID 42628937).",
  "pk_liver_fr": "Absorption orale rapide (biodisponibilité ~90 %, Tmax 2-3 h), forte liaison protéique (88-95 %), métabolisme hépatique CYP avec métabolite actif diéthylétifoxine (demi-vie ~6 h pour la molécule mère, ~20 h pour le métabolite) et élimination majoritairement rénale des métabolites. Point translationnel clé (PMID 35524344) : à 50 mg ×3/j, la concentration libre maximale prédite (0,31 nM) reste très inférieure au Ki humain cérébral pour TSPO (7,8 μM ; IC 95 % 4,5-14,6 μM), infirmant un engagement TSPO pertinent à dose clinique. Risque hépatique idiosyncrasique (hépatite aiguë cytolytique) imposant prudence et bilan ASAT/ALAT/bilirubine chez les sujets à risque. Aucune interaction métabolique spécifique documentée pour HbA1c, lipides ou potassium.",
  "pk_liver_en": "Rapid oral absorption (bioavailability ~90%, Tmax 2-3 h), high plasma protein binding (88-95%), extensive hepatic CYP metabolism to active diethyletifoxine (t1/2 ~6 h parent, ~20 h metabolite), and predominantly renal metabolite excretion. Key translational finding (PMID 35524344): oral 50 mg TID yields predicted unbound Cmax of 0.31 nM versus measured human brain TSPO Ki of 7.8 μM (95% CI 4.5-14.6 μM), indicating occupancy is too low for central TSPO-mediated effects. Idiosyncratic acute cytolytic hepatitis risk warrants baseline and ~1-month LFT monitoring in at-risk patients. No specific clinical signal links etifoxine to HbA1c, lipid, or potassium derangements.",
  "pmids": [
    "41763071",
    "33009629",
    "25620535",
    "16625522",
    "30135030",
    "35524344",
    "42628937",
    "26588183"
  ],
  "refs": [
    {
      "label": "Prabhakar & Ganesan 2026 — GAD Phase 3 RCT vs Alprazolam (PMID 41763071)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41763071/"
    },
    {
      "label": "Vicente et al. 2020 — Anxiety 12-wk RCT vs Clonazepam (PMID 33009629)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33009629/"
    },
    {
      "label": "Stein 2015 — ADWA RCT vs Alprazolam (PMID 25620535)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25620535/"
    },
    {
      "label": "Deplanque et al. 2018 — Elderly Alertness Crossover RCT (PMID 30135030)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30135030/"
    },
    {
      "label": "Owen et al. 2022 — Human PK & TSPO Ki (PMID 35524344)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35524344/"
    },
    {
      "label": "Cottin et al. 2016 — French Pharmacovigilance Survey (PMID 26588183)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26588183/"
    }
  ]
}
```