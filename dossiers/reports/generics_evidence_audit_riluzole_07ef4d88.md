<!-- task_key=generics_evidence_audit:riluzole | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Riluzole (`riluzole`, Rx-only)

**Verdict: TIER_3 — Exploratory neuroprotection signal; unproven for healthy aging or longevity (off-label, doctor-discussion summary only).**

Riluzole is an off-patent Rx benzothiazole glutamate modulator approved by the FDA and EMA for amyotrophic lateral sclerosis (ALS). It draws geroscience interest because age-related glutamatergic hyperexcitability contributes to synaptic dysfunction and neurodegeneration. However, **no randomized trials have tested riluzole for healthy aging, healthspan, or all-cause mortality outside ALS**, and monitoring demands preclude casual off-label use.

## 1. Landmark Human RCTs & Meta-Analyses

- **Alzheimer's disease — Phase 2a pilot (PMID 34145880, Matthews et al., *Brain* 2021):** 6-month double-blind RCT in probable mild AD (MMSE 19–27, age 50–95; 50 randomized, 22 riluzole vs 20 placebo completed; 50 mg BID). FDG-PET glucose metabolism declined significantly less in prespecified regions (most robustly posterior cingulate; plus precuneus, lateral temporal, right hippocampus, frontal cortex). Posterior cingulate MRS glutamate showed a group × visit interaction suggesting target engagement. **N-acetylaspartate (NAA) showed no group effect**, and the pilot lacked power for clinical cognitive endpoints.
- **ALS survival benchmark (PMID 22419278, Cochrane 2012; PMID 8676624, *Lancet* 1996):** Cochrane pooled 4 RCTs (974 riluzole vs 503 placebo): tracheostomy-free survival improved modestly (HR 0.84, 95% CI 0.698–0.997, p=0.046; 1-yr survival 58% vs 49%; median 14.8 vs 11.8 mo). Three-fold ALT rise was more frequent (MD 2.62, 95% CI 1.59–4.31). The dose-ranging RCT (n=959) established 100 mg/day as the optimal benefit-risk regimen (adjusted risk 0.65, p=0.002 vs placebo; 200 mg/day increased adverse events).
- **Acute cervical SCI — RISCIS (PMID 37279301, *J Neurotrauma* 2023):** Halted early (COVID-19) at n=193/351 planned; 100 mg BID × 24 h then 50 mg BID × 13 days. **Primary endpoint missed** (180-day upper-extremity motor score +1.76, 95% CI −2.54 to 6.06). Secondary AIS A/B/C analyses suggested recovery signals; no drug-related SAEs.
- **Cerebellar ataxia — mixed (PMID 26321318, *Lancet Neurol* 2015; PMID 35063116, ATRIL 2022):** In mixed hereditary ataxia (n=55 ITT, 50 mg BID × 12 mo), ≥1-pt SARA improvement occurred in 50% vs 11% (OR 8.00, 95% CI 1.95–32.83, p=0.002). In SCA2 (ATRIL, n=45, 50 mg BID × 12 mo), **primary endpoint failed** (32% vs 39%, p=0.75) with no MRI benefit.
- **Depressive disorder (PMID 31958711, *Psychiatry Res* 2020):** Meta-analysis of 7 RCTs found **no antidepressant efficacy vs placebo** in monotherapy or ketamine-combined regimens, with favorable tolerability.

## 2. Observed Formulations & Trial Regimens (No Personal Dosing Advice)

Approved ALS and chronic non-ALS trials (AD, ataxia, SCA2) studied **50 mg orally twice daily (100 mg/day)** taken fasting (≥1 h before or 2 h after meals; high-fat meals cut Cmax ~45% and AUC ~20%). Formulations: tablets, oral suspension, and oral dissolving film. A 2026 real-world ALS cohort (PMID 43074978, n=138) reported higher oral numbness with oral film vs suspension or tablets (54.4% vs 14.3% vs 13.2%, p<0.001).

## 3. Pharmacokinetics, Hepatic Clearance & Interactions

Bioavailability ~60% (~90% absorbed), protein binding ~96–97%, mean half-life ~12 h (9–15 h); ~90% excreted renally mostly as glucuronides (~2% unchanged), with little PK change in moderate-to-severe chronic renal impairment. Hepatic metabolism is primarily **CYP1A2**: AUC rises ~1.7× in Child-Pugh A and ~3× in Child-Pugh B (Child-Pugh C unstudied). CYP1A2 inhibitors (fluvoxamine, ciprofloxacin) raise levels; inducers (omeprazole, rifampicin) and **smoking** (+~20% clearance) lower exposure.

## 4. Safety, Contraindications & Lab Monitoring

- **Contraindications:** Severe hypersensitivity (FDA/EMA). **EMA SmPC also contraindicates hepatic disease, baseline ALT/AST > 3× ULN, pregnancy, and breastfeeding.** FDA advises against use if baseline aminotransferases > 5× ULN.
- **Key risks:** Drug-induced liver injury/hepatitis, severe neutropenia (ANC < 500/mm³, typically first 2 mo), and interstitial lung disease (ILD) / hypersensitivity pneumonitis.
- **Monitoring:** **Mandatory ALT/AST (+ bilirubin)** at baseline, **monthly × 3 mo**, then periodically (stop if ALT > 5× ULN or bilirubin rises). Urgent **CBC/ANC** for fever; **chest evaluation** for unexplained dry cough or dyspnea. Baseline eGFR is prudent; label requires **no specific lipids, HbA1c, or K+ monitoring**.

## 5. Off-Label Status

All longevity, brain-aging, AD, ataxia, SCI, and mood uses are **off-label**. Without healthy-aging RCTs and given liver, hematologic, and ILD monitoring demands, riluzole remains a Tier 3 exploratory research agent restricted to specialist care or trials.

```json
{
  "id": "riluzole",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Riluzole",
  "name_en": "Riluzole",
  "subtitle_fr": "Modulateur glutamatergique Rx (hors AMM pour le vieillissement cérébral)",
  "subtitle_en": "Rx glutamate modulator (off-label for brain aging & neuroprotection)",
  "verdict_fr": "Niveau 3 — Signal neuroprotecteur exploratoire ; non prouvé en longévité saine, suivi hépatique obligatoire.",
  "verdict_en": "Tier 3 — Exploratory neuroprotection signal; unproven for healthy longevity, requires strict liver monitoring.",
  "profile_fr": "Le riluzole est un benzothiazole Rx hors brevet approuvé (FDA/EMA) dans la sclérose latérale amyotrophique (SLA). Il réduit la libération présynaptique de glutamate, bloque certains canaux sodiques voltage-dépendants et soutient la clairance astrocytaire du glutamate. En géroscience, il est étudié comme piste neuroprotectrice contre l'excitotoxicité liée à l'âge, mais aucun essai randomisé n'a évalué son impact sur le vieillissement sain, la longévité globale ou la mortalité toutes causes hors SLA. Son usage hors AMM reste strictement réservé à la discussion médicale spécialisée ou aux essais cliniques.",
  "profile_en": "Riluzole is an off-patent Rx benzothiazole approved (FDA/EMA) for amyotrophic lateral sclerosis (ALS). It dampens presynaptic glutamate release, inhibits voltage-gated sodium channels, and supports astrocytic glutamate clearance. In geroscience, it attracts interest for targeting age-related excitotoxicity, yet no randomized trials have assessed healthy aging, human longevity, or all-cause mortality outside ALS. Any off-label exploration remains strictly limited to specialist physician discussion or controlled clinical trials.",
  "dose_form_fr": "Aucune posologie personnelle n'est recommandée ici. Formulations Rx approuvées dans la SLA : comprimés pelliculés, suspension buvable et film orodispersible. Schéma observé dans les essais de référence (SLA, Alzheimer phase 2a, ataxies, SCA2) : 50 mg par voie orale deux fois par jour (100 mg/j). Dans l'essai de phase 3 RISCIS (lésion médullaire aiguë), un schéma transitoire de 100 mg × 2/j pendant 24 h puis 50 mg × 2/j pendant 13 jours a été testé. Les repas riches en graisses réduisant fortement l'absorption (Cmax −45 %, AUC −20 %), la prise dans les notices se fait à jeun (1 h avant ou 2 h après un repas). Un suivi réel de 2026 (n=138) rapporte davantage d'engourdissement buccal avec le film oral (54,4 %) qu'avec la suspension (14,3 %) ou le comprimé (13,2 %).",
  "dose_form_en": "No personal dosing advice is provided here. Approved Rx ALS formulations include film-coated tablets, oral suspension, and oral dissolving film. The regimen consistently studied across landmark trials (ALS, Phase 2a AD, hereditary ataxia, SCA2) is 50 mg orally twice daily (100 mg/day). In acute cervical SCI (RISCIS), an acute loading regimen of 100 mg BID for 24 h followed by 50 mg BID for 13 days was studied. Because high-fat meals substantially reduce absorption (Cmax −45%, AUC −20%), labeling specifies fasting administration (1 h before or 2 h after meals). A 2026 real-world ALS study (n=138) noted markedly more oral numbness with oral film (54.4%) than suspension (14.3%) or tablets (13.2%).",
  "safety_fr": "Contre-indications : hypersensibilité sévère (FDA/EMA) ; le RCP EMA contre-indique aussi toute hépatopathie, des transaminases > 3× LSN à l'inclusion, la grossesse et l'allaitement (la FDA déconseille l'usage si > 5× LSN). Risques majeurs : hépatite/atteinte hépatique médicamenteuse, neutropénie sévère (< 500/mm³, souvent dans les 2 premiers mois) et pneumopathie interstitielle. Surveillance biologique obligatoire : ALAT/ASAT et bilirubine avant initiation, chaque mois pendant 3 mois puis périodiquement (arrêt si ALAT > 5× LSN ou cholestase). NFS en urgence en cas de fièvre ; évaluation thoracique si toux sèche ou dyspnée inexpliquée. Un DFG de base est prudent, mais ni lipides, ni HbA1c, ni kaliémie ne font l'objet d'un suivi imposé par la notice.",
  "safety_en": "Contraindications: severe hypersensitivity (FDA/EMA); the EU SmPC additionally contraindicates hepatic disease, baseline ALT/AST > 3× ULN, pregnancy, and breastfeeding (FDA advises against use if > 5× ULN). Major risks: drug-induced liver injury/hepatitis, severe neutropenia (ANC < 500/mm³, typically first 2 months), and interstitial lung disease. Mandatory labs: ALT/AST and bilirubin at baseline, monthly for 3 months, then periodically (stop if ALT > 5× ULN or bilirubin rises). Obtain urgent CBC/ANC for any febrile illness and chest evaluation for unexplained dry cough or dyspnea. Baseline eGFR is reasonable before systemic Rx; lipids, HbA1c, and K+ have no label-mandated monitoring.",
  "human_evidence_fr": "Dans la SLA, la revue Cochrane 2012 (4 ECR, n=1 477) confirme un gain modeste de survie sans trachéotomie (HR 0,84, IC 95 % 0,698–0,997 ; médiane 14,8 vs 11,8 mois) et un excès d'élévation d'ALAT ×3 (DM 2,62). L'essai dose-effet Lancet 1996 (n=959) retient 100 mg/j comme meilleur compromis bénéfice-risque. Hors SLA, un pilote phase 2a dans la maladie d'Alzheimer légère (Brain 2021, n=50 randomisés, 6 mois) a ralenti le déclin du métabolisme glucidique cérébral au FDG-PET avec signal glutamatergique MRS, sans effet sur le NAA ni puissance pour des critères cognitifs définitifs. Ailleurs, les résultats sont mitigés : positif dans les ataxies héréditaires mixtes (2015, n=55, OR 8,00), négatif dans la SCA2 (ATRIL 2022, n=45, p=0,75), critère primaire non atteint dans RISCIS (2023, n=193) et sans efficacité en monothérapie dans la dépression (méta-analyse 2020, 7 ECR).",
  "human_evidence_en": "In ALS, the 2012 Cochrane review (4 RCTs, n=1,477) confirmed a modest tracheostomy-free survival gain (HR 0.84, 95% CI 0.698–0.997; median 14.8 vs 11.8 mo) with more 3× ALT elevations (MD 2.62). The 1996 Lancet dose-ranging RCT (n=959) established 100 mg/day as the optimal balance. Outside ALS, a 6-month Phase 2a mild Alzheimer's pilot (Brain 2021, n=50 randomized) slowed FDG-PET cerebral glucose metabolism decline with MRS glutamate engagement, but showed no NAA effect and lacked power for definitive cognitive outcomes. Other CNS trials were mixed: positive in mixed hereditary ataxia (2015, n=55, OR 8.00), negative in SCA2 (ATRIL 2022, n=45, p=0.75), primary endpoint missed in acute SCI (RISCIS 2023, n=193), and no monotherapy benefit in MDD (2020 meta-analysis, 7 RCTs).",
  "pk_liver_fr": "Biodisponibilité orale absolue ~60 % (absorption ~90 %), liaison aux protéines plasmatiques ~96–97 %, demi-vie d'élimination moyenne ~12 h (9–15 h) après doses répétées. Excrétion urinaire ~90 %, surtout sous forme de glucuronides (~2 % inchangé) ; l'insuffisance rénale chronique modérée à sévère modifie peu la pharmacocinétique. Métabolisme hépatique majeur via CYP1A2 : l'exposition (AUC) augmente de ~1,7× en insuffisance hépatique légère (Child-Pugh A) et ~3× en modérée (Child-Pugh B) ; le stade C n'est pas étudié. Les inhibiteurs du CYP1A2 (fluvoxamine, ciprofloxacine) majorent l'exposition, tandis que les inducteurs (oméprazole, rifampicine) et le tabagisme (+~20 % de clairance) la réduisent.",
  "pk_liver_en": "Absolute oral bioavailability is ~60% (~90% absorbed), plasma protein binding ~96–97%, and mean elimination half-life ~12 h (9–15 h) after repeat dosing. Renal excretion accounts for ~90%, mostly as glucuronides (~2% unchanged); moderate-to-severe chronic renal impairment does not markedly alter PK. Extensive hepatic metabolism proceeds primarily via CYP1A2: AUC rises ~1.7-fold in mild hepatic impairment (Child-Pugh A) and ~3-fold in moderate impairment (Child-Pugh B); Child-Pugh C is unstudied. CYP1A2 inhibitors (fluvoxamine, ciprofloxacin) increase exposure, whereas inducers (omeprazole, rifampicin) and cigarette smoking (+~20% clearance) lower systemic levels.",
  "pmids": [
    "34145880",
    "22419278",
    "8676624",
    "37279301",
    "35063116",
    "26321318",
    "31958711",
    "43074978"
  ],
  "refs": [
    {
      "label": "Matthews et al., Brain 2021 — Phase 2 AD RCT (PMID 34145880)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34145880/"
    },
    {
      "label": "Miller et al., Cochrane 2012 — ALS Meta-Analysis (PMID 22419278)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22419278/"
    },
    {
      "label": "Lacomblez et al., Lancet 1996 — ALS Dose-Ranging RCT (PMID 8676624)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8676624/"
    },
    {
      "label": "Fehlings et al., J Neurotrauma 2023 — RISCIS Trial (PMID 37279301)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37279301/"
    },
    {
      "label": "Coarelli et al., Lancet Neurol 2022 — ATRIL SCA2 Trial (PMID 35063116)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35063116/"
    },
    {
      "label": "DailyMed (NLM/FDA) — Riluzole Film-Coated Tablet Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ccead445-970c-46a1-9532-2848cc2aa3b6"
    }
  ]
}
```