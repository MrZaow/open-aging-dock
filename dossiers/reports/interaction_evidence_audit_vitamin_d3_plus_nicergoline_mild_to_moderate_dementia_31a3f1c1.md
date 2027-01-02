<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_nicergoline_mild_to_moderate_dementia | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Evidence Audit: Vitamin D3 + Nicergoline (Mild-to-Moderate Dementia)

**Classification:** `NEUTRAL` (Severity: `1/4`) — *Physician/pharmacist discussion framing only; no personal dosing advice.*

### 1. Direct Combination Evidence
NCBI PubMed searches returned **zero** human randomized controlled trials, cohort studies, pharmacokinetic interaction studies, or case reports evaluating cholecalciferol (vitamin D3) co-administered with nicergoline. Neither additive toxicity nor cognitive synergy has been directly demonstrated.

### 2. Pharmacokinetic Assessment
- **Nicergoline (Rx ergot derivative):** Rapidly hydrolyzed to MMDL, then N-demethylated to its major metabolite MDL **predominantly via CYP2D6** (not CYP2C19). After a single 30 mg oral dose (n=15; PMID: 8971425), CYP2D6 poor metabolizers had markedly higher MMDL exposure (mean Cmax 356 vs 59 nmol/L; AUC 10,512 vs 144 nmol·h/L), with MDL below quantification.
- **Vitamin D3 (cholecalciferol):** Activated via CYP2R1/CYP27A1 and CYP27B1 to calcitriol, and inactivated by CYP24A1 and secondarily CYP3A4 (PMID: 29461981). Calcitriol induces CYP3A4 via VDR in vitro (PMID: 18364084), but clinically relevant modulation of CYP2D6 by vitamin D3 is not established.
- **Transporters & absorption:** No P-gp, UGT, chelation, or GI absorption conflict is documented.
- **Key PK takeaway:** Actionable CYP2D6 risk stems from concomitant *strong CYP2D6 inhibitor drugs* or poor-metabolizer phenotype, not vitamin D3.

### 3. Pharmacodynamic & Individual Efficacy Assessment
- **Nicergoline monotherapy:** In the 2001 Cochrane review (14 RCTs; PMID: 11687175), nicergoline modestly improved SCAG (−5.18 pts; n=814), 12-month MMSE (+2.86; n=261), and global clinical impression (Peto OR 3.33; n=921), whereas ADAS-Cog in Alzheimer's disease was non-significant (−1.64, 95% CI −4.62 to 1.34; n=342) and adverse events increased mildly (OR 1.51, 95% CI 1.10–2.07; n=1,427). A 2024 Bayesian network meta-analysis in vascular dementia (194 RCTs; PMID: 39239652) ranked nicergoline top five for activities of daily living (ADL), not MMSE.
- **Vitamin D3 monotherapy:** Although observational data link vitamin D exposure to lower incident dementia (PMID: 36874594; NACC, n=12,388, HR 0.60; subject to confounding), the randomized SYNERGIC trial in MCI (n=175, 10,000 IU three times weekly for 20 weeks; PMID: 37471089) found **no significant vitamin D effect** on ADAS-Cog-13. A 2022 PRISMA review (PMID: 35268010) also deemed vitamin D trials inconclusive for cognition.
- **Hemodynamic & bleeding profile:** Nicergoline blocks α1A-adrenoceptors (PMID: 25243157) and inhibits platelet aggregation (PMID: 18666801); vitamin D3 lacks both actions. In a meta-analysis of 8 studies (n=16,326 older adults, mean age 75.5 yrs; PMID: 34628636), vitamin D *deficiency* was associated with orthostatic hypotension (OR 1.36, 95% CI 1.14–1.63), while vitamin D supplementation correlated inversely with orthostasis (coeff. −0.12, p<0.001).

### 4. Safety, Regulatory Status & Physician/Pharmacist Guidance
- **Safety & EMA context:** A 2014 meta-analysis of 29 RCTs (15 cerebrovascular, 8 dementia; PMID: 25079927) found no significant differences vs placebo in withdrawals (RR 0.92), any AEs (RR 1.05), or serious AEs (RR 0.85), and **no reported fibrosis or ergotism**; hypotension and hot flushes were slightly, non-significantly higher. In 2013 (Article 31 referral, CHMP opinion 27 June 2013), the EMA restricted ergot derivatives—removing non-dementia memory/circulation and migraine-prevention indications over class fibrosis/ergotism risks—while retaining indications such as dementia (including Alzheimer's disease) where nationally authorized (PMID: 25243157).
- **Clinical discussion points (Rx framing):** Decisions to start, continue, adjust, or pair nicergoline with vitamin D3 belong strictly with a **physician or pharmacist**: verify local regulatory status and indication, review polypharmacy (CYP2D6 inhibitors, antihypertensives, antiplatelets/anticoagulants), monitor orthostatic blood pressure and fall risk, and base any vitamin D3 supplementation on serum 25(OH)D and calcium for bone health rather than unproven cognitive synergy.

```json
{
  "id": "vitamin_d3_plus_nicergoline_mild_to_moderate_dementia",
  "pair_a": "Vitamin D3",
  "pair_b": "Nicergoline (Mild-to-Moderate Dementia)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Nicergoline (démence légère à modérée)",
  "name_en": "Vitamin D3 + Nicergoline (Mild-to-Moderate Dementia)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe documentée ; synergie cognitive non démontrée chez l'humain.",
  "subtitle_en": "No documented direct pharmacokinetic or pharmacodynamic interaction; cognitive synergy remains unproven in human trials.",
  "verdict_fr": "Association jugée neutre (gravité 1/4) faute d'interaction directe documentée ou de synergie clinique prouvée entre le cholécalciférol (vitamine D3) et la nicergoline. Aucun essai humain n'a évalué leur co-administration dans la démence légère à modérée. Sur le plan métabolique, leurs voies principales divergent (CYP2D6 pour la nicergoline ; hydroxylases CYP2R1/CYP27B1/CYP24A1 et secondairement CYP3A4 pour la vitamine D3). La surveillance porte avant tout sur la nicergoline elle-même (prescription médicale, co-médicaments CYP2D6, tension orthostatique, statut réglementaire européen des dérivés de l'ergot) et sur la correction encadrée d'un éventuel déficit en vitamine D.",
  "verdict_en": "Classified as neutral (severity 1/4) based on no documented direct interaction or proven clinical synergy between cholecalciferol (vitamin D3) and nicergoline. No human trial has evaluated their co-administration in mild-to-moderate dementia. Their primary metabolic pathways do not overlap (CYP2D6 for nicergoline versus CYP2R1/CYP27B1/CYP24A1 and secondary CYP3A4 for vitamin D3). Clinical attention should focus on nicergoline's own prescribing profile—including CYP2D6 co-medications, orthostatic blood pressure, and European ergot-derivative restrictions—alongside medically guided evaluation of any vitamin D deficiency rather than expecting additive cognitive efficacy.",
  "mechanism_fr": "La nicergoline est rapidement hydrolysée en MMDL, puis N-déméthylée en métabolite majeur MDL principalement par le CYP2D6 (et non le CYP2C19) : chez les métaboliseurs lents CYP2D6, l'ASC du MMDL passe de 144 à 10 512 nmol·h/L après 30 mg (PMID 8971425). La vitamine D3 (cholécalciférol) est activée en 25(OH)D puis 1,25(OH)2D3 (calcitriol) via CYP2R1/CYP27B1 et catabolisée par CYP24A1 et CYP3A4. Le calcitriol peut induire CYP3A4 in vitro via le récepteur VDR, mais aucune inhibition ni induction cliniquement pertinente du CYP2D6 par la vitamine D3 n'est démontrée. Aucun conflit d'absorption, de chélation, de P-gp ou de récepteurs (blocage α1A-adrénergique) n'est identifié ; la vitamine D3 ne majore pas le risque d'hypotension orthostatique.",
  "mechanism_en": "Nicergoline is rapidly hydrolyzed to MMDL and then N-demethylated to its major metabolite MDL predominantly by CYP2D6 (not CYP2C19); in CYP2D6 poor metabolizers given a 30 mg oral dose, mean MMDL AUC rose from 144 to 10,512 nmol·h/L with MDL undetectable (PMID 8971425). Vitamin D3 (cholecalciferol) undergoes 25- and 1α-hydroxylation via CYP2R1/CYP27B1 and clearance via CYP24A1 and CYP3A4. Although calcitriol induces CYP3A4 via VDR in vitro, no clinically relevant modulation of CYP2D6 by vitamin D3 is established. No absorption, chelation, P-gp, or α1A-adrenergic receptor conflict is identified, and vitamin D3 does not compound orthostatic blood-pressure lowering.",
  "clinical_evidence_fr": "Aucun essai ni cas clinique direct n'évalue le duo vitamine D3 + nicergoline. Pour la nicergoline seule, la revue Cochrane 2001 (14 ECR ; PMID 11687175) montre un gain modeste sur SCAG (-5,18 pts) et MMSE (+2,86 à 12 mois), sans significativité sur ADAS-Cog dans Alzheimer (-1,64) et avec plus d'effets indésirables (OR 1,51). Une méta-analyse 2014 (29 ECR ; PMID 25079927) ne rapporte ni fibrose ni ergotisme, et juge l'écart d'hypotension non significatif. En 2024, une méta-analyse en réseau dans la démence vasculaire (194 ECR ; PMID 39239652) classe la nicergoline dans le top 5 pour les AVQ, non pour le MMSE. Côté vitamine D, l'ECR SYNERGIC (n=175 ; 10 000 UI 3×/sem. ; PMID 37471089) est négatif sur ADAS-Cog-13 et la revue 2022 (PMID 35268010) reste non concluante. Un déficit en vitamine D s'associe à l'hypotension orthostatique (OR 1,36 ; PMID 34628636).",
  "clinical_evidence_en": "No direct clinical trial or case report evaluates vitamin D3 combined with nicergoline. For nicergoline alone, the 2001 Cochrane review (14 RCTs; PMID 11687175) found modest gains on SCAG (-5.18 points) and MMSE (+2.86 at 12 months), non-significant ADAS-Cog change in Alzheimer's disease (-1.64), and higher adverse event odds (OR 1.51). A 2014 meta-analysis (29 RCTs; PMID 25079927) found no fibrosis or ergotism reports and non-significant differences for hypotension and hot flushes. A 2024 vascular dementia network meta-analysis (194 RCTs; PMID 39239652) ranked nicergoline top-five for ADL, not MMSE. For vitamin D alone, the SYNERGIC RCT (n=175, 10,000 IU three times weekly; PMID 37471089) showed no ADAS-Cog-13 benefit, and a 2022 systematic review (PMID 35268010) remained inconclusive. Separately, vitamin D deficiency correlates with orthostatic hypotension (OR 1.36; PMID 34628636).",
  "guidance_fr": "La nicergoline étant un médicament de prescription, toute initiation, poursuite, adaptation ou association avec la vitamine D3 doit être discutée avec le médecin ou le pharmacien (aucun conseil posologique individuel). Vérifier le statut d'autorisation locale : en 2013, l'EMA a restreint les dérivés de l'ergot en raison d'un risque de classe de fibrose et d'ergotisme, tout en maintenant l'indication démence/Alzheimer là où elle reste autorisée (PMID 25243157). Passer en revue la polymédication, notamment les inhibiteurs puissants du CYP2D6 (susceptibles d'élever l'exposition au MMDL) et les antiagrégants ou antihypertenseurs. Surveiller cliniquement la tension orthostatique et le risque de chute, et n'envisager la vitamine D3 qu'après bilan médical (25(OH)D et calcémie selon contexte) pour la santé osseuse plutôt qu'une synergie cognitive non prouvée.",
  "guidance_en": "Because nicergoline is a prescription drug, starting, continuing, adjusting, or pairing it with vitamin D3 should be discussed strictly with a physician or pharmacist (no personal dosing advice). Confirm local regulatory status: in 2013, the EMA restricted ergot derivatives over class fibrosis and ergotism concerns, while retaining indications such as dementia and Alzheimer's disease where authorized (PMID 25243157). Review concomitant medications—especially strong CYP2D6 inhibitors that can raise MMDL exposure, plus antiplatelet or antihypertensive drugs that may compound bleeding or orthostatic risks. Monitor orthostatic blood pressure and fall risk clinically, and guide any vitamin D3 use by physician assessment of serum 25(OH)D and calcium for bone health rather than expecting unproven cognitive synergy.",
  "pmids": [
    "8971425",
    "11687175",
    "25079927",
    "25243157",
    "39239652",
    "37471089",
    "35268010",
    "34628636"
  ],
  "refs": [
    {
      "label": "PubMed — CYP2D6 in Nicergoline Metabolism (PMID 8971425)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8971425/"
    },
    {
      "label": "Cochrane Review — Nicergoline in Dementia (PMID 11687175)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11687175/"
    },
    {
      "label": "BMJ Open — Nicergoline Adverse Event Meta-Analysis (PMID 25079927)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25079927/"
    },
    {
      "label": "Front Pharmacol — Vascular Dementia Network Meta-Analysis (PMID 39239652)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39239652/"
    },
    {
      "label": "JAMA Netw Open — SYNERGIC Vitamin D MCI Trial (PMID 37471089)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37471089/"
    },
    {
      "label": "EMA — Article 31 Referral on Ergot Derivatives (2013)",
      "url": "https://www.ema.europa.eu/en/medicines/human/referrals/ergot-derivatives"
    }
  ]
}
```