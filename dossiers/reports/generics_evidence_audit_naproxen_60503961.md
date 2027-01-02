<!-- task_key=generics_evidence_audit:naproxen | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Naproxen (Off-Label Longevity Repurposing)

> **Scope:** Doctor-discussion summary only (`rx: true` for chronic/systemic repurposing; low-dose naproxen sodium is OTC in some countries). **No personal dosing or self-medication advice**—all doses reflect observed trial regimens only.

## Verdict: `TIER_4` (Unfavorable Chronic Risk-Benefit for General Longevity)

Despite mechanistic plausibility for dampening PGE2/COX-driven inflammaging and a relatively lower vascular risk than diclofenac, coxibs, or ibuprofen, **chronic systemic naproxen fails the risk-benefit bar for general healthy-aging prophylaxis**. Landmark prevention RCTs showed no cognitive or mortality benefit, while upper GI, heart failure, renal, and antiplatelet-interaction toxicities remain unacceptable in asymptomatic adults.

## 1. Landmark Human RCTs & Population Evidence

- **PRECISION** (PMID `27959716`, *N Engl J Med* 2016; `NCT00346216`; n=24,081 OA/RA at elevated CV risk; mean follow-up 34.1 mo; 68.8% discontinued drug): Observed mean daily doses were naproxen 852±103 mg, celecoxib 209±37 mg, ibuprofen 2,045±246 mg. Celecoxib was CV-noninferior to naproxen (ITT 2.3% vs 2.5%; HR 0.93, 95% CI 0.76–1.13; on-treatment HR 0.90, 95% CI 0.71–1.15). GI events were lower with celecoxib vs naproxen (P=0.01); renal events did not differ significantly (P=0.19).
- **CNT IPD Meta-Analysis** (PMID `23726390`, *Lancet* 2013; 280 placebo RCTs [n=124,513] + 474 active RCTs [n=229,296]): Naproxen did not significantly raise major vascular events (RR 0.93, 95% CI 0.69–1.27) or vascular death (RR 1.08, 99% CI 0.48–2.47, p=0.80). Yet **heart failure roughly doubled across all NSAIDs**, and **upper GI complications** rose sharply with naproxen (**RR 4.22**, 95% CI 2.71–6.56, p<0.0001). Trelle et al. (PMID `21224324`, *BMJ* 2011; 31 RCTs, n=116,429) similarly judged naproxen least harmful CV-wise, yet no NSAID appeared CV-safe.
- **INTREPAD** (PMID `30952794`, *Neurology* 2019; `NCT02702817`; n=195 cognitively intact, mean age 63 y, mITT n=160; 2 y): Naproxen sodium 220 mg BID vs placebo. **Class I negative result**: Alzheimer Progression Score rate ratio 1.16 (95% CI 0.64–1.96), no CSF/cognitive benefit, and a clear excess of adverse events.
- **ADAPT & ADAPT-FS** (PMID `17460158`, *Neurology* 2007; PMID `23562431`, *Alzheimers Dement* 2013; n=2,528 adults 70+): Naproxen sodium 220 mg BID halted Dec 2004 (on-treatment AD HR 2.35, 95% CI 0.95–5.77, p=0.06). Over ~7 y follow-up (median <1.5 y tx), naproxen showed **no AD prevention** (adj HR 0.92, 95% CI 0.62–1.35, p=0.66) and **no mortality benefit** (96 [13.4%] vs 143 [13.2%] deaths; HR 0.99, 95% CI 0.76–1.28, p=0.93).
- **2026 Danish Target Trial Emulation** (PMID `43145947`, *Eur Heart J Cardiovasc Pharmacother* 2026; 30-day follow-up; 7,143,555 ibuprofen vs 489,110 naproxen initiators): Ibuprofen vs naproxen adj HR was 1.18 (95% CI 1.02–1.37) for major vascular events and 1.28 (95% CI 1.04–1.49) for ischemic stroke, **but 0.51 (95% CI 0.43–0.61) for upper GI bleeding**—indicating ~2× higher short-term upper GI bleeding risk with naproxen.
- **Lynch Syndrome Phase Ib** (PMID `32641470`, *Gut* 2021; `NCT02052908`; n=80): Naproxen sodium 220 or 440 mg/day for 6 mo lowered colorectal mucosal PGE2 and activated resident immune cells with good short-term tolerance. Exploratory **hereditary-cancer interception** only, not general longevity proof.

## 2. Safety, PK/DILI, Monitoring & Off-Label Status

- **Boxed Warnings & Contraindications:** Class-wide FDA boxed warnings for fatal CV thrombotic events (MI/stroke) and GI bleeding/ulceration/perforation. Contraindicated in CABG, active peptic ulcer/GI bleed, severe heart failure, advanced CKD, NSAID-exacerbated respiratory disease, and 3rd-trimester pregnancy.
- **Aspirin Antagonism** (PMID `29198079`, *J Thromb Thrombolysis* 2018; `NCT02229461`): Naproxen sodium 220 mg QD/BID + 81 mg IR aspirin caused TxB2 inhibition <95% after 10 d regardless of timing separation, persisting post-discontinuation.
- **PK & Rare DILI:** ~95% bioavailability, >99% albumin-bound (higher free fraction in older/hypoalbuminemic adults), t1/2 ~12–17 h. Hepatic O-demethylation (with CYP2C9; CPIC review PMID `32189324`) and glucuronidation precede renal excretion. Rare DILI includes a 2026 CYP2C9 intermediate metabolizer case (>10× ULN transaminases, PMID `43264464`).
- **Lab Monitoring (Rx review):** eGFR/creatinine, K+, blood pressure, CBC/hemoglobin, ALT/AST, and interaction audit (anticoagulants, SSRIs, steroids, ACEi/ARB+diuretics, lithium, methotrexate).
- **Off-Label Status:** Approved for arthritis/inflammatory pain only; **not approved** for longevity, aging, AD/CV prevention, or Lynch syndrome chemoprevention.

```json
{
  "id": "naproxen",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Naproxène",
  "name_en": "Naproxen",
  "subtitle_fr": "AINS non sélectif (COX-1/COX-2) — prévention longévité non soutenue malgré un profil CV relatif moins défavorable",
  "subtitle_en": "Non-selective NSAID (COX-1/COX-2) — unsupported for longevity prophylaxis despite relatively lower CV risk vs peers",
  "verdict_fr": "TIER 4 — Balance bénéfice/risque défavorable pour la longévité générale (hors AMM ; échec des ECR de prévention cognitive et toxicités chroniques majeures). Signal exploratoire restreint au syndrome de Lynch (Phase Ib).",
  "verdict_en": "TIER 4 — Unfavorable chronic risk-benefit for general longevity (off-label; negative cognitive prevention RCTs and major organ toxicities). Exploratory signal restricted to Lynch syndrome (Phase Ib).",
  "profile_fr": "Le naproxène est un AINS dérivé de l'acide propionique inhibant COX-1 et COX-2, réduisant la synthèse de prostaglandines pro-inflammatoires (dont PGE2). Bien qu'il soit hors brevet et régulièrement étudié contre l'« inflammaging », la suppression systémique chronique des prostaglandines protectrices compromet l'intégrité gastrique, la perfusion rénale glomérulaire et l'équilibre hydrosodé. Son profil cardiovasculaire relatif paraît moins défavorable que le diclofénac, l'ibuprofène ou les coxibs dans plusieurs méta-analyses, mais il conserve un avertissement encadré FDA de classe (thrombose CV, saignement GI) et ne dispose d'aucune autorisation de mise sur le marché (AMM) pour le vieillissement, la longévité ou la prévention cardiovasculaire ou cognitive.",
  "profile_en": "Naproxen is an off-patent propionic-acid NSAID that inhibits both COX-1 and COX-2, suppressing pro-inflammatory prostaglandins such as PGE2. Although chronic inflammation ('inflammaging') motivates translational interest, sustained systemic COX blockade impairs cytoprotective mucosal and renal prostaglandins. Relative cardiovascular risk appears lower than with diclofenac, ibuprofen, or coxibs across major analyses, yet naproxen still carries class-wide FDA boxed warnings for fatal cardiovascular thrombotic and gastrointestinal bleeding events. It holds no regulatory approval for longevity, healthy aging, cardiovascular prevention, Alzheimer prevention, or cancer chemoprevention (all strictly off-label/investigational).",
  "dose_form_fr": "Résumé exclusivement destiné à la discussion médicale — aucune posologie personnelle ni incitation à l'automédication (disponible en OTC à faible dose dans certains pays, sur ordonnance à dose anti-inflammatoire et pour tout usage prolongé). Schémas observés uniquement dans les essais cliniques publiés : naproxène sodique 220 mg deux fois/jour dans INTREPAD (2 ans) et ADAPT ; 220 ou 440 mg/jour pendant 6 mois dans l'essai Phase Ib Lynch ; naproxène base à dose moyenne 852 ± 103 mg/jour dans PRECISION (durée moyenne 20,3 mois). Toute éventuelle prescription symptomatique repose sur la dose efficace la plus faible et la durée la plus courte possibles sous contrôle médical.",
  "dose_form_en": "Doctor-discussion summary only — NOT personal dosing or self-medication advice (low-dose naproxen sodium is OTC in some countries, while higher anti-inflammatory regimens and chronic use require physician oversight). Regimens strictly observed in published clinical trials: naproxen sodium 220 mg twice daily in INTREPAD (2 years) and ADAPT; 220 mg or 440 mg daily for 6 months in the Lynch syndrome Phase Ib trial; naproxen mean 852 ± 103 mg/day in PRECISION (mean treatment 20.3 months). Regulatory guidance limits indicated analgesic/arthritis therapy to the lowest effective dose for the shortest duration under medical supervision.",
  "safety_fr": "Avertissements encadrés FDA : événements thrombotiques CV graves (infarctus, AVC, potentiellement mortels) et ulcère/saignement/perforation GI haut parfois sans signe avant-coureur (RR 4,22 vs placebo, Lancet 2013). Risque d'insuffisance cardiaque environ doublé pour tous les AINS. Contre-indications majeures : pontage coronarien (CABG), ulcère/saignement GI actif, insuffisance cardiaque sévère, insuffisance rénale avancée, asthme induit par AINS, 3e trimestre de grossesse. Interaction majeure : antagonisme pharmacodynamique avec l'aspirine faible dose (inhibition TxB2 < 95 % après 10 jours même en espaçant les prises, NCT02229461). Suivi biologique médical : DFGe/créatinine, kaliémie (K+), tension artérielle, NFS/hémoglobine, transaminases (ALAT/ASAT) et revue des coprescriptions (IEC/ARA2 + diurétique, anticoagulants, ISRS, corticoïdes, lithium, méthotrexate).",
  "safety_en": "FDA boxed warnings: serious/fatal CV thrombotic events (MI, stroke) and GI bleeding, ulceration, or perforation (upper GI complications RR 4.22 vs placebo, Lancet 2013), often without warning. Heart failure risk is roughly doubled across all NSAIDs. Key contraindications: CABG surgery, active peptic ulcer/GI bleed, severe heart failure, advanced renal disease, NSAID-exacerbated respiratory disease, and third-trimester pregnancy. Major interaction: pharmacodynamic antagonism of low-dose aspirin antiplatelet effect (serum TxB2 inhibition <95% after 10 days regardless of timing separation, NCT02229461). Physician lab monitoring: eGFR/creatinine, K+, blood pressure, CBC/hemoglobin, liver transaminases (ALT/AST), and interaction review (ACEi/ARB + diuretics, anticoagulants, SSRIs, steroids, lithium, methotrexate).",
  "human_evidence_fr": "Les grands ECR en prévention primaire ou secondaire chez le sujet âgé sont négatifs : dans INTREPAD (2019, n=195, 2 ans, 220 mg ×2/j), le naproxène n'a pas ralenti la progression préclinique de la maladie d'Alzheimer (rate ratio APS 1,16 ; IC95 % 0,64–1,96) avec un net excès d'effets indésirables. ADAPT (2007) a été interrompu prématurément (HR AD sous traitement 2,35 ; IC95 % 0,95–5,77) et son suivi 7 ans ADAPT-FS (2013, n=2 528) n'a montré aucun bénéfice sur l'AD (HR 0,92 ; IC95 % 0,62–1,35) ni sur la mortalité globale (HR 0,99 ; IC95 % 0,76–1,28). Dans PRECISION (2016, n=24 081), le célécoxib était non inférieur au naproxène sur le risque CV (HR 0,93) avec moins d'événements GI (p=0,01). Une étude danoise 2026 (n=7,6M d'initiateurs) confirme moins d'événements vasculaires mais ~2× plus de saignements GI hauts vs ibuprofène. Seul signal positif ciblé : Phase Ib Lynch (2021, n=80) abaissant la PGE2 muqueuse.",
  "human_evidence_en": "Landmark human aging/prevention RCTs are negative. In INTREPAD (2019, n=195, 2 y, 220 mg BID), naproxen failed to slow presymptomatic AD progression (APS rate ratio 1.16; 95% CI 0.64–1.96) with a clear excess of adverse events. ADAPT (2007) halted early (on-treatment AD HR 2.35; 95% CI 0.95–5.77), and 7-year ADAPT-FS follow-up (2013, n=2,528) confirmed no reduction in AD (HR 0.92; 95% CI 0.62–1.35) or all-cause mortality (HR 0.99; 95% CI 0.76–1.28). In PRECISION (2016, n=24,081), moderate-dose celecoxib was CV-noninferior to naproxen (HR 0.93; 95% CI 0.76–1.13) with fewer GI events (P=0.01); CNT (2013) showed neutral major vascular events (RR 0.93) but RR 4.22 upper GI harm. A 2026 Danish target trial emulation confirmed lower MVE vs ibuprofen but roughly double upper GI bleeding. Only a disease-specific Phase Ib Lynch syndrome RCT (2021, n=80) showed mucosal PGE2 lowering.",
  "pk_liver_fr": "Absorption orale rapide et presque complète (biodisponibilité ~95 %), forte liaison à l'albumine (> 99 %) et demi-vie d'élimination plasmatique longue (~12–17 h), expliquant les schémas biquotidiens et une exposition accrue en fraction libre chez le sujet âgé ou hypoalbuminémique. Métabolisme hépatique par O-déméthylation (incluant CYP2C9) et glucuronidation acylique, suivi d'une élimination majoritairement rénale des métabolites ; toute baisse du DFGe accroît le risque d'insuffisance rénale aiguë et d'hyperkaliémie par blocage des prostaglandines vasodilatatrices. Les lésions hépatiques médicamenteuses (DILI) sont rares mais rapportées, y compris un cas récent chez un métaboliseur intermédiaire CYP2C9 (Transl Pediatr 2026), justifiant la vigilance hépatique lors d'un usage prolongé.",
  "pk_liver_en": "Oral naproxen is rapidly and nearly completely absorbed (~95% bioavailability), >99% albumin-bound, with a long elimination half-life (~12–17 h). In older or hypoalbuminemic adults, lower protein binding elevates the free (unbound) active fraction. Clearance relies on hepatic O-demethylation (with CYP2C9 involvement) and acyl glucuronidation, followed by predominantly renal metabolite excretion. Inhibition of renal prostaglandins predisposes older or volume-depleted adults to AKI, sodium retention, hypertension, and hyperkalemia. Drug-induced liver injury (DILI) is rare but documented, including a 2026 case report in a CYP2C9 intermediate metabolizer (transaminases >10x ULN), warranting ALT/AST vigilance during prolonged therapy.",
  "pmids": [
    "27959716",
    "23726390",
    "30952794",
    "17460158",
    "23562431",
    "32641470",
    "29198079",
    "43145947"
  ],
  "refs": [
    {
      "label": "PRECISION RCT — Nissen et al., NEJM 2016 (NCT00346216)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27959716/"
    },
    {
      "label": "CNT IPD Meta-Analysis — Bhala et al., Lancet 2013",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23726390/"
    },
    {
      "label": "INTREPAD RCT — Meyer et al., Neurology 2019 (NCT02702817)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30952794/"
    },
    {
      "label": "ADAPT-FS Follow-Up — Alzheimers Dement 2013",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23562431/"
    },
    {
      "label": "Lynch Syndrome Phase Ib RCT — Reyes-Uribe et al., Gut 2021",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32641470/"
    },
    {
      "label": "Ibuprofen vs Naproxen TTE — EHJ CVP 2026",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43145947/"
    }
  ]
}
```