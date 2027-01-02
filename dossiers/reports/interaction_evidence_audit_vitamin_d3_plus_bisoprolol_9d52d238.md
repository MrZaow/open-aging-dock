<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_bisoprolol | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Interaction Evidence Audit: Vitamin D3 + Bisoprolol (OTC x Rx)

## Classification
- **Interaction Type:** NEUTRAL
- **Severity:** 1 (mild/benign; no established direct clinical interaction)
- **Pair:** Vitamin D3 (cholecalciferol, OTC) + Bisoprolol (cardioselective beta-1 blocker, Rx)

## 1. Direct Evidence Search
Targeted PubMed queries yielded no human clinical interaction trials or case reports showing a direct pharmacokinetic (PK) or pharmacodynamic (PD) interaction between cholecalciferol and bisoprolol. Because bisoprolol is a prescription cardiovascular drug, all decisions regarding supplementation or monitoring belong strictly to physician/pharmacist discussion rather than self-adjustment.

## 2. Pharmacokinetic Evaluation (CYP3A4 & Dual Clearance)
Bisoprolol exhibits predictable PK: ~90% oral bioavailability with minimal first-pass extraction (~10%), low plasma protein binding (~30%), a 10–11 hour elimination half-life, and balanced dual clearance (~50% unchanged renal excretion and ~50% hepatic metabolism to inactive metabolites; Leopold 1986, PMID 2439789). Per prescribing information, its hepatic oxidative metabolism proceeds predominantly via CYP3A4 (minor CYP2D6).

The theoretical PK overlap arises because active vitamin D/VDR signaling can modestly upregulate CYP3A4 expression in liver and intestine. Two human studies support mild CYP3A4 induction on CYP3A4-sensitive substrates:
- **Atorvastatin (PMID 18754003):** In 16 patients receiving vitamin D 800 IU/day for 6 weeks, atorvastatin and active metabolite concentrations decreased significantly (P < 0.001), alongside lower LDL and total cholesterol (P < 0.005).
- **Oral midazolam (PMID 35678297):** Cholecalciferol repletion (up to 16 weeks from baseline 25(OH)D <30 ng/mL) increased midazolam oral clearance in all 5 healthy controls (median +10.5 L/h, IQR 0.62–16.7 L/h), with no PK shift in 14 chronic kidney disease (CKD) patients.

Crucially, bisoprolol is far less sensitive to CYP3A4 induction than oral midazolam or atorvastatin. In 6 healthy volunteers (Kirch et al. 1986, PMID 2877885), even the potent inducer rifampicin (600 mg/day for 14 days) only lowered bisoprolol steady-state AUC from 597 to 397 ng·h/mL (~33%), Cssmax from 55.5 to 43.0 ng/mL (~23%), and half-life from 10.1 to 6.2 h—concluding the effect was probably clinically unimportant—while cimetidine had no significant impact. Routine physiological vitamin D3 supplementation is therefore unlikely to meaningfully reduce bisoprolol exposure.

## 3. Pharmacodynamic Evaluation (BP, Heart Failure & Calcium)
- **Blood pressure:** An individual-patient-data (IPD) meta-analysis of 46 RCTs (n = 4,541; IPD 27 RCTs, n = 3,092; Beveridge et al. 2015, PMID 25775274) found no BP-lowering effect (trial-level SBP 0.0 mmHg [95% CI -0.8 to 0.8]; DBP -0.1 mmHg [-0.6 to 0.5]; IPD SBP -0.5 mmHg [-1.3 to 0.4]). Antihypertensive synergy or additive hypotension with bisoprolol is not supported.
- **Heart failure (where bisoprolol is core GDMT):** Results are mixed and non-synergistic on hard outcomes. In VINDICATE (Witte et al. 2016, PMID 27058906; n = 229, 4,000 IU/day for 1 year), 6-minute walk distance did not improve, though LVEF rose +6.07% (95% CI 3.20–8.95, P < 0.0001). In the larger EVITA trial (Zittermann et al. 2017, PMID 28498942; n = 400, 4,000 IU/day for 3 years), mortality was unchanged (19.6% vs 17.9%, HR 1.09, P = 0.726), while mechanical circulatory support implants rose (15.4% vs 9.0%; HR 1.96, 95% CI 1.04–3.66, P = 0.031) and hypercalcemia trended higher (6.2% vs 3.1%, P = 0.192). A 2019 meta-analysis (Wang et al., PMID 31032644) confirmed no mortality, natriuretic peptide, or 6-minute walk benefit, noting QoL/CRP gains and LVEF improvement in trials without calcium co-supplementation.

## 4. Safety Framing & Nuances
Routine vitamin D3 intakes below the NIH ODS adult upper limit (4,000 IU [100 mcg]/day from all sources) show no documented interaction hazard with bisoprolol. Nuances for physician/pharmacist review include avoiding prolonged unmonitored high-dose vitamin D3 in advanced heart failure (EVITA MCS signal), monitoring serum calcium and kidney function in CKD or alongside calcium, thiazide, or digoxin co-therapy, and reviewing bisoprolol response only if a potent CYP3A4 modulator is added.

## Limitations
No RCT directly measured bisoprolol plasma concentrations before and after cholecalciferol repletion; PK inference rests on bisoprolol's rifampicin sensitivity profile and CYP3A4 probe/statin studies.

```json
{
  "id": "vitamin_d3_plus_bisoprolol",
  "pair_a": "Vitamin D3",
  "pair_b": "Bisoprolol",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Bisoprolol",
  "name_en": "Vitamin D3 + Bisoprolol",
  "subtitle_fr": "Aucune interaction clinique documentée ; clairance mixte rassurante et vigilance sur les fortes doses prolongées.",
  "subtitle_en": "No documented clinical interaction; dual clearance buffers CYP3A4 effects, with caution on prolonged high doses.",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement pertinente n'est démontrée entre le cholécalciférol (vitamine D3) à dose usuelle et le bisoprolol. Leur association ne justifie pas d'ajustement systématique, mais reste à valider avec le médecin ou le pharmacien dans le cadre du suivi cardiovasculaire.",
  "verdict_en": "Neutral (severity 1/4): no clinically meaningful pharmacokinetic or pharmacodynamic interaction is established between standard-dose cholecalciferol (vitamin D3) and bisoprolol. Routine adjustment is not indicated, though any supplementation alongside prescription bisoprolol should be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Le bisoprolol présente une biodisponibilité d'environ 90 %, un faible effet de premier passage (~10 %), une liaison protéique basse (~30 %) et une élimination équilibrée (~50 % rénale inchangée, ~50 % hépatique via CYP3A4, CYP2D6 mineur). La vitamine D active peut induire modestement le CYP3A4 via le récepteur VDR, mais la double clairance du bisoprolol tamponne largement cet effet : même un inducteur puissant comme la rifampicine n'abaisse l'ASC que d'un tiers.",
  "mechanism_en": "Bisoprolol has ~90% oral bioavailability, minimal first-pass extraction (~10%), low protein binding (~30%), and balanced elimination (~50% unchanged renal, ~50% hepatic via CYP3A4, minor CYP2D6). Active vitamin D can modestly induce CYP3A4 through VDR signaling, yet bisoprolol's dual clearance buffers this effect: even potent CYP3A4 induction with rifampicin lowers bisoprolol AUC by only about one third.",
  "clinical_evidence_fr": "Aucune étude clinique directe n'a évalué l'association vitamine D3 + bisoprolol. Chez l'humain, la vitamine D réduit l'exposition à l'atorvastatine (PMID 18754003) et augmente la clairance du midazolam oral chez des sujets sains (PMID 35678297), sans effet chez l'insuffisant rénal chronique, tandis que la rifampicine a un impact jugé probablement non pertinent cliniquement sur le bisoprolol (PMID 2877885). Sur la tension artérielle, la méta-analyse IPD (46 essais, n = 4 541 ; PMID 25775274) est neutre. Dans l'insuffisance cardiaque, VINDICATE (PMID 27058906) montre +6,07 % de FEVG à 1 an sans gain à la marche, mais EVITA (n = 400, 4 000 UI/j sur 3 ans ; PMID 28498942) est neutre sur la mortalité avec plus d'assistances circulatoires (15,4 % vs 9,0 %, p = 0,031).",
  "clinical_evidence_en": "No human trial directly tested vitamin D3 with bisoprolol. On CYP3A4-sensitive probes, vitamin D lowered atorvastatin concentrations (PMID 18754003) and increased oral midazolam clearance in healthy controls (PMID 35678297) without shifting CKD kinetics, whereas even rifampicin produced a likely clinically unimportant reduction in bisoprolol exposure (PMID 2877885). An IPD meta-analysis (46 RCTs, n = 4,541; PMID 25775274) found no blood pressure effect. In heart failure, VINDICATE (PMID 27058906) showed +6.07% LVEF without walk-distance gain, while EVITA (n = 400, 4,000 IU/day for 3 years; PMID 28498942) found neutral mortality and more mechanical circulatory support implants (15.4% vs 9.0%, P = 0.031).",
  "guidance_fr": "À discuter avec le médecin ou le pharmacien avant toute supplémentation, sans modifier soi-même le bisoprolol. Les apports usuels en vitamine D3 restent compatibles, en évitant de dépasser sans suivi médical la limite supérieure adulte NIH ODS (4 000 UI / 100 µg/j toutes sources confondues). En cas d'insuffisance cardiaque avancée, d'insuffisance rénale chronique ou de co-prise de calcium/digoxine/thiazidiques, une vigilance particulière et un contrôle biologique (calcémie, fonction rénale) relèvent du prescripteur.",
  "guidance_en": "Discuss supplementation with a physician or pharmacist and never adjust prescription bisoprolol independently. Routine vitamin D3 intakes are compatible; avoid exceeding the NIH ODS adult upper limit (4,000 IU / 100 mcg daily from all sources) without medical supervision. In advanced heart failure, chronic kidney disease, or concomitant calcium, digoxin, or thiazide use, any dosing choice and monitoring (serum calcium, renal function) should be guided by the prescribing clinician.",
  "pmids": [
    "2439789",
    "2877885",
    "18754003",
    "35678297",
    "25775274",
    "27058906",
    "28498942",
    "31032644"
  ],
  "refs": [
    {
      "label": "Leopold 1986 - Bisoprolol balanced pharmacokinetics (PMID 2439789)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2439789/"
    },
    {
      "label": "Kirch 1986 - Bisoprolol with rifampicin/cimetidine (PMID 2877885)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2877885/"
    },
    {
      "label": "Tuey 2022 - Cholecalciferol and midazolam CYP3A4 PK (PMID 35678297)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Schwartz 2009 - Vitamin D and atorvastatin PK (PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Beveridge 2015 - Vitamin D and blood pressure IPD meta-analysis (PMID 25775274)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Zittermann 2017 - EVITA trial, 4000 IU/d vitamin D in HF (PMID 28498942)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28498942/"
    }
  ]
}
```