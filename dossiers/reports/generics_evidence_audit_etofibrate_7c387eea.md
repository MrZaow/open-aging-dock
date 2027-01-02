<!-- task_key=generics_evidence_audit:etofibrate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Etofibrate (Rx-Only, Doctor-Discussion Summary)

> **Scope & Safety Notice:** This summary reviews published human clinical data for **physician discussion only**. It provides **no** personal dosing, prescribing, or self-medication advice. Etofibrate is **not** approved or validated for human longevity.

## 1. Verdict: TIER_3 (Legacy Surrogate-Only Prodrug)

**Etofibrate** (`C18H18ClNO5`, MW 363.8, PubChem CID 65777, ATC `C10AB09`; legacy *Lipo-Merz* / *Lipo-Merz retard*) is an ethylene glycol diester prodrug releasing **clofibric acid** (PPAR-alpha fibrate) and **nicotinic acid** (niacin). Despite small legacy surrogate gains in lipids, Lp(a), and diabetic retinopathy, **no mortality, MACE, or longevity RCT exists for etofibrate itself**, **no human efficacy trials appear in PubMed after 2009**, **0 studies are listed on ClinicalTrials.gov**, and ChEMBL (`CHEMBL358150`) lists `max_phase = 2.0` with no `first_approval` date. Crucially, parent **clofibrate** was withdrawn in **2002** (PMID 27849333).

## 2. Human Clinical Trials & Class Evidence

- **Diabetic retinopathy RCT (PMID 19644802, 2009):** Largest double-blind, placebo-controlled trial (`n = 296` evaluable; 148/arm; 89% completed, 73% per-protocol). *Observed trial regimen:* 1,000 mg/day up to 12 months. Blinded ocular fundus pathology improved **46% vs 32%** (`p < 0.001`) at 12 months (43% vs 31% at 6 months), with improved TC, LDL-C, and HDL-C and no excess adverse events vs placebo. Microvascular surrogate only; no CV/mortality endpoints.
- **Type IIb dyslipidemia & Lp(a) (PMID 11175492, 2001):** Double-blind 16-week RCT (`n = 25`: etofibrate 500 mg BID `n = 14` vs controlled-release niacin 500 mg BID `n = 11`). Only etofibrate lowered **Lp(a) (-26%)** and **LDL-C (-23%)**.
- **Chylomicron kinetics in CAD (PMID 11166779, 2001):** Randomized double-blind placebo-controlled crossover (`n = 12`; *observed regimen:* 1 g/day for 1 month, 1-month washout). Enhanced post-heparin lipolytic activity (+62%), TG fractional clearance (+100%), and cholesteryl-ester remnant clearance (+260%).
- **Diabetic sd-LDL shift (PMID 14520596, 2003):** `n = 13` T2DM (*observed regimen:* 500 mg/day, 7–16 weeks). TG `-31 ± 60%`, HDL-C `+24 ± 22%`, relative sd-LDL `-19 ± 18%` (`p < 0.05`); LDL-C unchanged.
- **Hepatic LDL binding (PMID 19330175, 2009):** `n = 11` mixed hyperlipidemia (*observed regimen:* 500 mg BID, 6 weeks). In vivo hepatic `123I-LDL` binding **+16.1%**; LDL-C `-22.2%`, TC `-14.9%`, HDL-C `+10.9%`.
- **Other surrogate signals:** Mild antithrombotic/profibrinolytic postprandial shifts (`n = 21`, 10 treated 6 weeks, PMID 10390129); HDL-C increase up to 48% (~3× niacin alone) with etofibrate + niacin in low-HDL CAD (PMID 10073791).
- **Fibrate class meta-analysis (Cochrane 2016, PMID 27849333):** 6 primary-prevention RCTs (`n = 16,135`, mean 4.8 yr; **excluded clofibrate**). Lower CVD composite (**RR 0.84**, 95% CI 0.74–0.96, ARR <1%, moderate quality) and CHD death/MI (**RR 0.79**, 95% CI 0.68–0.92), but **neutral all-cause mortality (RR 1.01, 95% CI 0.81–1.26)** and **no statin add-on benefit** (2 trials).
- **Parent clofibrate mortality (PMID 6147641, *Lancet* 1984):** WHO Cooperative Trial final follow-up (13.2 yr, 208,000 man-years, 1,788 deaths): **+47% excess mortality during active treatment** (non-IHD causes) and **+11% overall** (70 extra deaths; +5% post-trial).

## 3. PK, Safety Monitoring & Contraindications

- **PK & biliary profile:** Hydrolyzed by plasma hydrolases to clofibric and nicotinic acids. In 10 healthy volunteers, sustained-release 500 mg vs immediate-release 600 mg gave delayed Tmax and lower Cmax with equivalent AUC and apparent elimination half-life (assayed as clofibric acid, PMID 6543315). In 6 post-cholecystectomy patients (5 days, 500 mg/day), biliary lithogenic index stayed stable (`0.89–1.69` to `0.78–1.51`), unlike bezafibrate (PMID 8582435).
- **Safety signals:** Tolerated over 12 months in retinopathy RCT (PMID 19644802), but a rare chronic mitochondrial myopathy case report followed repeated clofibrate/etofibrate therapy (PMID 4072624).
- **Class lab monitoring (physician-guided):** eGFR/creatinine (reversible fibrate rise), ALT/AST, CK, lipid panel/Lp(a), fasting glucose/HbA1c, uric acid, and K+; monitor for biliary symptoms.
- **Class contraindications:** Severe renal or hepatic impairment, gallbladder disease, pregnancy/lactation, prior fibrate myopathy/photoallergy, and caution with statins or anticoagulants.

```json
{
  "id": "etofibrate",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Étofibrate",
  "name_en": "Etofibrate",
  "subtitle_fr": "Prodrogue hybride acide clofibrique / niacine — preuves de longévité absentes",
  "subtitle_en": "Hybrid clofibric acid / niacin prodrug — no longevity outcomes proven",
  "verdict_fr": "Palier 3 (Rx uniquement) : amélioration de biomarqueurs lipidiques et de la rétinopathie diabétique dans de petits essais anciens, mais aucun essai de mortalité ni de longévité. Molécule mère (clofibrate) retirée en 2002. Résumé pour discussion médicale uniquement, hors indication longévité.",
  "verdict_en": "Tier 3 (Rx only): surrogate lipid and diabetic retinopathy improvements in legacy trials, but zero mortality or longevity RCTs. Parent clofibrate was withdrawn in 2002. Doctor-discussion summary only; unestablished for off-label longevity use.",
  "profile_fr": "L'étofibrate (CID PubChem 65777, ATC C10AB09, ex-Lipo-Merz) est un diester d'éthylène glycol combinant l'acide clofibrique (fibrate, agoniste PPAR-alpha) et l'acide nicotinique (niacine). Après hydrolyse progressive, il libère ses deux principes actifs pour cibler les triglycérides, le HDL-C, les LDL petites et denses et la Lp(a). Il n'a aucune indication validée en longévité et reste un médicament Rx ancien : 0 essai recensé sur ClinicalTrials.gov, aucun essai d'efficacité humain publié sur PubMed après 2009 et statut max_phase 2 dans ChEMBL (sans première approbation listée). Le clofibrate parent a été retiré du marché en 2002.",
  "profile_en": "Etofibrate (PubChem CID 65777, ATC C10AB09; legacy brand Lipo-Merz) is an ethylene glycol diester prodrug linking clofibric acid (a PPAR-alpha fibrate) and nicotinic acid (niacin). Gradual hydrolysis releases both moieties to target triglycerides, HDL-C, small-dense LDL, and Lp(a). It carries no longevity indication and represents a dated Rx compound: 0 studies on ClinicalTrials.gov, no new human efficacy trials in PubMed after 2009, and ChEMBL max_phase 2 (first_approval unlisted). Parent clofibrate was withdrawn from the market in 2002.",
  "dose_form_fr": "Résumé exclusivement descriptif des schémas étudiés (aucun conseil de posologie personnelle ni d'automédication). Les formulations historiques étaient orales à libération immédiate (ex. Lipo-Merz 600 mg) ou prolongée (ex. Lipo-Merz retard 500 mg). Dans les essais cliniques publiés, les schémas observés allaient de 500 mg/j (7–16 semaines pour les sous-fractions LDL, PMID 14520596 ; 5 jours biliaire, PMID 8582435) à 1 000 mg/j, soit 500 mg deux fois/j ou forme retard (1 mois en croisé coronarien, PMID 11166779 ; 6 semaines cinétique hépatique, PMID 19330175 ; 16 semaines dyslipidémie IIb, PMID 11175492 ; 12 mois rétinopathie, PMID 19644802). Toute décision thérapeutique relève exclusivement d'un médecin.",
  "dose_form_en": "Descriptive summary of observed trial regimens ONLY — NOT personal dosing or self-medication advice. Historical oral forms included immediate-release (Lipo-Merz 600 mg) and sustained-release (Lipo-Merz retard 500 mg). Observed clinical trial regimens ranged from 500 mg/day (7–16 weeks for LDL subfractions, PMID 14520596; 5-day biliary study, PMID 8582435) to 1,000 mg/day as 500 mg twice daily or retard form (1-month CAD crossover, PMID 11166779; 6-week hepatic LDL study, PMID 19330175; 16-week type IIb RCT, PMID 11175492; 12-month retinopathy RCT, PMID 19644802). Any prescribing decision belongs strictly to a licensed physician.",
  "safety_fr": "Aucun excès significatif d'événements indésirables n'a été rapporté vs placebo à 12 mois (n=296, PMID 19644802). Toutefois, sa fraction acide clofibrique impose une grande prudence : l'essai OMS du clofibrate a montré +47 % de mortalité pendant le traitement et +11 % sur 13,2 ans (PMID 6147641), menant au retrait du clofibrate en 2002 (PMID 27849333). Un cas de myopathie mitochondriale chronique a été décrit sous exposition clofibrate/étofibrate (PMID 4072624). Contre-indications de classe à discuter avec le médecin : insuffisance rénale ou hépatique sévère, lithiase biliaire, grossesse/allaitement, antécédent de myopathie aux fibrates. Suivi biologique de classe : eGFR/créatinine, transaminases, CK, bilan lipidique, glycémie/HbA1c, acide urique et ionogramme (K+).",
  "safety_en": "No clinically significant excess adverse events vs placebo appeared over 12 months (n=296, PMID 19644802). Yet its clofibric-acid moiety warrants serious caution: the WHO clofibrate trial showed +47% excess mortality during active treatment and +11% over 13.2 years (PMID 6147641), driving clofibrate's 2002 withdrawal (PMID 27849333). One case report linked repeated clofibrate/etofibrate exposure to chronic mitochondrial myopathy (PMID 4072624). Class contraindications to review with a physician: severe renal or hepatic impairment, gallbladder disease, pregnancy/lactation, and prior fibrate myopathy. Standard class lab monitoring: eGFR/creatinine, transaminases, CK, lipids, glucose/HbA1c, uric acid, and K+.",
  "human_evidence_fr": "Aucun essai contrôlé randomisé (ECR) de mortalité, de MACE ou de longévité n'existe pour l'étofibrate. Le plus grand ECR (n=296 évaluables, 12 mois, 1 000 mg/j) a montré une amélioration du fond d'œil dans la rétinopathie diabétique non proliférante (46 % vs 32 %, p<0,001, PMID 19644802) et des lipides. Les autres études sont petites (n=11–50, 1–4 mois) : en type IIb (n=25), baisse du LDL-C (-23 %) et de la Lp(a) (-26 %) vs niacine seule (PMID 11175492) ; chez le diabétique (n=13), TG -31 %, HDL-C +24 %, sd-LDL -19 % (PMID 14520596) ; en coronaropathie (n=12), clairance accrue des chylomicrons (PMID 11166779). Pour la classe fibrates (Cochrane 2016, n=16 135, hors clofibrate) : RR 0,84 événements CV mais mortalité globale neutre (RR 1,01) et aucun gain sur statine (PMID 27849333).",
  "human_evidence_en": "No mortality, MACE, or longevity RCT exists for etofibrate itself. The largest double-blind RCT (n=296 evaluable, 12 months, 1,000 mg/day) showed improved fundus pathology in non-proliferative diabetic retinopathy (46% vs 32%, p<0.001, PMID 19644802) plus better lipids. Other human trials are small (n=11–50, 1–4 months): type IIb (n=25) lowered LDL-C (-23%) and Lp(a) (-26%) vs controlled-release niacin (PMID 11175492); T2DM (n=13) shifted TG (-31%), HDL-C (+24%), and sd-LDL (-19%) (PMID 14520596); CAD crossover (n=12) accelerated chylomicron clearance (PMID 11166779). Class context (Cochrane 2016, n=16,135, excluding clofibrate): RR 0.84 CVD events, neutral all-cause mortality (RR 1.01), no statin add-on benefit (PMID 27849333).",
  "pk_liver_fr": "L'étofibrate est un diester rapidement hydrolysé par les estérases/hydrolases plasmatiques en acide clofibrique et en acide nicotinique (les demi-vies ultra-courtes de l'ester intact sont documentées chez le chien, pas directement extrapolables à l'homme). Chez 10 volontaires sains, Lipo-Merz retard 500 mg (dosé après hydrolyse en acide clofibrique) montre un Tmax retardé et un Cmax inférieur à la forme aiguë 600 mg, avec AUC et demi-vie apparente d'élimination comparables (PMID 6543315). Sur le plan hépatique, 6 semaines à 500 mg ×2/j augmentent la fixation hépatique in vivo des 123I-LDL de +16,1 % (n=11, PMID 19330175). Dans une étude post-cholécystectomie (n=6, 5 jours), l'indice lithogène biliaire reste stable (0,89–1,69 vs 0,78–1,51), contrairement au bézafibrate (PMID 8582435).",
  "pk_liver_en": "Etofibrate is a diester prodrug hydrolyzed by plasma hydrolases into clofibric acid and nicotinic acid (intact-ester ultra-short half-life is documented in dogs, not directly extrapolated to humans). In 10 healthy volunteers, sustained-release Lipo-Merz retard 500 mg (assayed as clofibric acid after hydrolysis) exhibited delayed Tmax and lower Cmax vs immediate-release 600 mg, with comparable AUC and apparent elimination half-life (PMID 6543315). Hepatically, 6 weeks of 500 mg twice daily raised in vivo 123I-LDL liver binding by +16.1% (n=11, PMID 19330175). In 6 post-cholecystectomy patients (5 days), the biliary lithogenic index stayed stable (0.89–1.69 to 0.78–1.51), unlike bezafibrate (PMID 8582435).",
  "pmids": [
    "27849333",
    "19644802",
    "11175492",
    "14520596",
    "11166779",
    "19330175",
    "6543315",
    "6147641"
  ],
  "refs": [
    {
      "label": "Cochrane 2016 — Fibrates primary prevention (PMID 27849333)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27849333/"
    },
    {
      "label": "RCT 2009 — Diabetic retinopathy (PMID 19644802)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19644802/"
    },
    {
      "label": "RCT 2001 — Type IIb lipids & Lp(a) (PMID 11175492)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11175492/"
    },
    {
      "label": "Study 2003 — LDL subfractions in T2DM (PMID 14520596)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14520596/"
    },
    {
      "label": "Lancet 1984 — WHO clofibrate mortality (PMID 6147641)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6147641/"
    },
    {
      "label": "PubChem CID 65777 — Etofibrate",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/65777"
    }
  ]
}
```