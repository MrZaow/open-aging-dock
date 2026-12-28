<!-- task_key=interaction_evidence_audit:st_john_s_wort_plus_antidepressants_cyp3a4 | type=interaction_evidence_audit | verdict=CONTRAINDICATION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: St. John's Wort + Antidepressants (CYP3A4)

**Classification:** `CONTRAINDICATION` | **Severity:** `4/4` (Major / Severe) | **Type:** Dual Pharmacokinetic (CYP3A4 / P-gp induction) + Pharmacodynamic (Serotonin toxicity)

### 1. Executive Summary
Combining over-the-counter St. John's wort (*Hypericum perforatum*, SJW) with prescription antidepressants—particularly CYP3A4 substrates and serotonergic agents—represents a textbook major herb–drug contraindication. Two compounding hazards act concurrently: (1) reduced antidepressant exposure and risk of therapeutic failure (or rebound plasma elevation on abrupt SJW cessation) driven by hyperforin-mediated enzyme induction, and (2) potentially fatal **serotonin syndrome** from additive central serotonergic activity.

### 2. Pharmacokinetic Mechanism (CYP3A4 & P-gp)
- **PXR/SXR activation:** The constituent **hyperforin** activates the nuclear steroid/pregnane X receptor (SXR/PXR), inducing hepatic and intestinal **CYP3A4** and the efflux transporter **P-glycoprotein (P-gp)** (hypericin has also been hypothesized to contribute to P-gp induction, though evidence is less conclusive) (PMID 15350151).
- **CYP3A4 vs. CYP2D6 selectivity:** In 12 healthy volunteers taking SJW 300 mg three times daily for 14 days, the CYP3A4 probe **alprazolam** showed a **2-fold decrease in AUC** and a **2-fold increase in clearance**, with elimination half-life shortened from **12.4 ± 3.9 h to 6.0 ± 2.4 h** (p < 0.001). The urinary **dextromethorphan** metabolic ratio (CYP2D6 probe) did not change significantly (0.006 ± 0.010 vs. 0.014 ± 0.025, p = 0.26) (PMID 13129991).
- **Hyperforin-dose dependence:** In a crossover study of 10 renal transplant patients using ciclosporin as a CYP3A4/P-gp probe, high-hyperforin SJW (900 mg/day, 14 days) produced a **45% lower AUC0–12** compared with low-hyperforin SJW (p < 0.0001) and a **52% drop vs. baseline** (PMID 15470332). Reviews indicate low-hyperforin extracts (<1%) do not produce clinically relevant enzyme induction (PMID 16477470). Importantly, low-hyperforin status **does not eliminate pharmacodynamic caution** because low-hyperforin extracts retain antidepressant activity.
- **Rebound hazard:** Discontinuing SJW abruptly without adjusting a co-administered antidepressant may unmask elevated plasma levels once CYP3A4/P-gp induction wanes.

### 3. Human Clinical Evidence on Antidepressants
- **Direct PK clinical study — Amitriptyline (TCA):** In 12 patients requiring steady-state extended-release amitriptyline (75 mg twice daily), adding SJW extract LI160 (900 mg/day for 14–16 days) significantly decreased **amitriptyline AUC by 22%** (p = 0.03) and its active metabolite **nortriptyline AUC by 41%** (p = 0.002), alongside hydroxylated metabolites (except 10-E-hydroxynortriptyline). Nortriptyline declined markedly as early as day 3 (PMID 11799342).
- **Systematic review & pharmacovigilance:** Izzo & Ernst (2009; 128 case reports/series and 80 clinical trials across 7 herbs) confirmed clinical-trial reductions in amitriptyline plasma concentrations and compiled **case reports/series** suggesting SJW interactions with **bupropion, buspirone, nefazodone, paroxetine, sertraline, tryptophan, and venlafaxine** (PMID 19719333).
- **Antidepressant interaction reviews:** Schellander & Donnerer (2010) highlight serotonin syndrome risk alongside SJW CYP induction lowering plasma levels of CYP substrates (PMID 20829645). Canenguez Benitez et al. (2022; 27 papers, 2011–2021) note short-term monotherapy efficacy in mild-to-moderate depression comparable to SSRIs/TCAs, but flag potentially fatal serotonin syndrome with serotonergic agents and CYP450 drug interactions as major safety drawbacks (PMID 36299970).
- **Regulatory framing:** Reviewing WHO and UK MHRA reports, Mannel (2004) advises restricting combinations of SJW with serotonergic agents and antidepressants to prescription-only oversight by experienced clinicians (PMID 15350151). NIH NCCIH warns that combining SJW with certain antidepressants can cause life-threatening serotonin excess and reduce drug efficacy via liver-enzyme induction.

### 4. Medical Safety Framing & Guidance
- **Physician/pharmacist oversight only:** Never start, combine, substitute, or adjust St. John's wort or any prescription antidepressant without consulting the **prescribing physician or pharmacist**; no personal dosing changes should be attempted.
- **Avoid abrupt cessation:** If co-administration is already occurring, seek medical advice before stopping either product (rebound antidepressant elevation vs. withdrawal/relapse risk).
- **Urgent warning signs:** Agitation, confusion, tremor, muscle rigidity, rapid heart rate, elevated blood pressure, sweating, or diarrhea warrant immediate medical evaluation for possible **serotonin syndrome**.

```json
{
  "id": "st_john_s_wort_plus_antidepressants_cyp3a4",
  "pair_a": "St. John's Wort",
  "pair_b": "Antidepressants (CYP3A4)",
  "interaction_type": "CONTRAINDICATION",
  "severity": 4,
  "name_fr": "Millepertuis + Antidépresseurs (CYP3A4)",
  "name_en": "St. John's Wort + Antidepressants (CYP3A4)",
  "subtitle_fr": "Induction puissante CYP3A4/P-gp (baisse d'efficacité) et risque majeur de syndrome sérotoninergique",
  "subtitle_en": "Potent CYP3A4/P-gp induction (loss of efficacy) and major serotonin syndrome risk",
  "verdict_fr": "Association contre-indiquée en automédication. Le millepertuis (Hypericum perforatum) cumule deux dangers majeurs avec les antidépresseurs prescrits : une baisse cliniquement significative de leur concentration plasmatique via l'induction du CYP3A4 et de la P-gp (risque d'échec thérapeutique ou de rebond toxique à l'arrêt), et un risque potentiellement grave de syndrome sérotoninergique par addition pharmacodynamique. Toute prise ou modification relève exclusivement d'un médecin ou d'un pharmacien.",
  "verdict_en": "Contraindicated for self-medication. St. John's wort (Hypericum perforatum) combines two major hazards with prescription antidepressants: clinically significant reductions in drug exposure via CYP3A4 and P-gp induction (risking treatment failure or rebound toxicity on abrupt withdrawal), and a potentially life-threatening risk of serotonin syndrome via additive pharmacodynamic effects. Any initiation, switch, or discontinuation requires physician or pharmacist supervision.",
  "mechanism_fr": "Double mécanisme. Pharmacocinétique : l'hyperforine active le récepteur nucléaire SXR/PXR, induisant fortement le CYP3A4 hépatique et intestinal ainsi que la glycoprotéine P (P-gp), ce qui accélère la clairance des antidépresseurs substrats (ex. amitriptyline, néfazodone) et réduit leur exposition plasmatique. À l'inverse, le CYP2D6 n'est pas significativement modifié. L'ampleur de l'induction dépend de l'hyperforine (faible sous 1 %). Pharmacodynamique : l'effet sérotoninergique additif expose au syndrome sérotoninergique; un extrait pauvre en hyperforine reste actif et n'annule pas cette prudence.",
  "mechanism_en": "Dual mechanism. Pharmacokinetic: hyperforin activates the nuclear receptor SXR/PXR, strongly inducing hepatic and intestinal CYP3A4 and the efflux transporter P-glycoprotein (P-gp), accelerating clearance of substrate antidepressants (e.g., amitriptyline, nefazodone) and reducing plasma exposure. CYP2D6 is not significantly altered. Induction magnitude tracks hyperforin content (minimal in <1% extracts). Pharmacodynamic: additive central antidepressant/serotonergic effects raise serotonin syndrome risk, and low-hyperforin extracts still retain antidepressant activity requiring caution.",
  "clinical_evidence_fr": "Chez 12 patients sous amitriptyline (75 mg 2×/j), l'ajout de millepertuis LI160 (900 mg/j, 14–16 j) réduit l'aire sous la courbe (ASC) de l'amitriptyline de 22 % (p=0,03) et de la nortriptyline de 41 % (p=0,002), cette dernière chutant dès le 3e jour (Johne 2002, PMID 11799342). Chez 12 volontaires sains, l'alprazolam (sonde CYP3A4) subit une baisse d'ASC d'un facteur 2 et une demi-vie réduite de 12,4 h à 6,0 h (p<0,001), sans effet CYP2D6 significatif (Markowitz 2003, PMID 13129991). Izzo & Ernst (2009, PMID 19719333) recensent des cas avec sertraline, paroxétine, venlafaxine, néfazodone, bupropion et tryptophane; une revue récente confirme le risque fatal de syndrome sérotoninergique (PMID 36299970).",
  "clinical_evidence_en": "In 12 patients stabilized on amitriptyline (75 mg BID), adding SJW extract LI160 (900 mg/day, 14–16 days) lowered amitriptyline AUC by 22% (p=0.03) and nortriptyline AUC by 41% (p=0.002), with nortriptyline declining by day 3 (Johne 2002, PMID 11799342). In 12 healthy volunteers, the CYP3A4 probe alprazolam showed a 2-fold AUC drop and half-life reduction from 12.4 to 6.0 h (p<0.001), with no significant CYP2D6 shift (Markowitz 2003, PMID 13129991). Izzo & Ernst (2009, PMID 19719333) compile case reports with sertraline, paroxetine, venlafaxine, nefazodone, bupropion, and tryptophan; recent reviews flag potentially fatal serotonin syndrome (PMID 36299970).",
  "guidance_fr": "Ne jamais associer ni substituer le millepertuis à un antidépresseur prescrit sans avis préalable du médecin prescripteur ou du pharmacien (aucun ajustement posologique personnel). En cas de co-administration déjà en cours, ne pas arrêter brutalement l'un des deux produits sans encadrement médical : l'arrêt soudain du millepertuis peut provoquer une hausse rebond des taux de l'antidépresseur et l'arrêt brusque de l'antidépresseur expose à un sevrage. Consulter en urgence devant agitation, confusion, tremblements, rigidité musculaire, tachycardie, sueurs ou diarrhée (syndrome sérotoninergique).",
  "guidance_en": "Never combine St. John's wort with—or substitute it for—a prescription antidepressant without consulting the prescribing physician or pharmacist; do not adjust doses independently. If both are already being taken, do not stop either abruptly without medical guidance: suddenly halting SJW can cause rebound rises in antidepressant levels, while abrupt antidepressant cessation risks withdrawal or relapse. Seek urgent medical care for agitation, confusion, tremor, muscle rigidity, rapid heart rate, elevated blood pressure, sweating, or diarrhea (possible serotonin syndrome).",
  "pmids": [
    "11799342",
    "13129991",
    "15350151",
    "15470332",
    "16477470",
    "19719333",
    "20829645",
    "36299970"
  ],
  "refs": [
    {
      "label": "Johne A et al., J Clin Psychopharmacol 2002 (PMID 11799342)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11799342/"
    },
    {
      "label": "Markowitz JS et al., JAMA 2003 (PMID 13129991)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/13129991/"
    },
    {
      "label": "Mannel M, Drug Saf 2004 (PMID 15350151)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15350151/"
    },
    {
      "label": "Madabushi R et al., Eur J Clin Pharmacol 2006 (PMID 16477470)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16477470/"
    },
    {
      "label": "Izzo AA & Ernst E, Drugs 2009 (PMID 19719333)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19719333/"
    },
    {
      "label": "NIH NCCIH - St. John's Wort and Depression: In Depth",
      "url": "https://www.nccih.nih.gov/health/st-johns-wort-and-depression-in-depth"
    }
  ]
}
```