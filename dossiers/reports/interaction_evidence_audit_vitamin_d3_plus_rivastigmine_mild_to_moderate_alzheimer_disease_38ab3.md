<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_rivastigmine_mild_to_moderate_alzheimer_disease | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Rivastigmine (Mild-to-Moderate Alzheimer Disease)

**Classification:** `NEUTRAL` — **Severity:** `1/4` (benign / no established interaction)

### 1. Pharmacokinetic Assessment
- **Rivastigmine clearance:** Unlike donepezil and galantamine (metabolized via CYP2D6 and CYP3A4), rivastigmine is a pseudo-irreversible dual acetylcholinesterase (AChE) and butyrylcholinesterase (BuChE) inhibitor metabolized mainly by cholinesterase/esterase-mediated hydrolysis in the liver and intestine (*Clin Pharmacokinet*, 2013, PMID 23408070; Khoury et al., 2018, PMID 29492246; Ortner et al., 2020, PMID 32848364). It has a short plasma half-life (~1–2 h) with prolonged enzymatic inhibition (~8.5 h AChE, ~3.5 h BuChE), low plasma protein binding (~40%), and rapid renal excretion of metabolites (>90% within 24 h).
- **CYP450 / P-gp independence:** FDA Exelon labeling indicates rivastigmine does not inhibit CYP1A2, 2D6, 3A4/5, 2C9, 2C19, 2C8, 2B6, or 2E1, and its metabolism is unaffected by CYP inducers or inhibitors. Although vitamin D3 (cholecalciferol) is activated via CYP2R1 (minor CYP3A4) and CYP27B1 and calcitriol can transcriptionally induce CYP3A4 *in vitro*, this pathway is not clinically relevant to rivastigmine exposure—neither orally nor via transdermal patch.
- **Absorption / formulation:** No chelation, pH conflict, or transporter competition is established between cholecalciferol and rivastigmine. Oral rivastigmine capsules are recommended with food to blunt peak concentrations and reduce GI intolerance, which aligns cleanly with fat-soluble vitamin D3 absorption.

### 2. Pharmacodynamic & Human Clinical Evidence
- **Direct pair evidence:** No dedicated human randomized controlled trial (RCT) has evaluated adjunctive vitamin D3 specifically combined with rivastigmine in mild-to-moderate Alzheimer disease (AD). Thus, classifying the pair as clinically proven `SYNERGY` is not supported by human interventional data (preclinical rat models and memantine–vitamin D protocols/pilots cannot substitute for rivastigmine RCTs).
- **Direct observational studies:** Rizi et al. (2024, PMID 39112893; n=118 AD patients, 97 controls) examined *VDR* rs11568820 polymorphisms in rivastigmine-treated patients and found the C allele protective (P=0.003) and CC genotype linked to milder AD (especially with APOE ε4), without administering vitamin D3. Shah et al. (2012, PMID 22876849) found lower serum 25(OH)D2 in untreated AD (n=26) versus AChEI-treated patients (donepezil, rivastigmine, or galantamine; n=44) and controls (n=35), with no correlation between MMSE, calcium, and any vitamin D form.
- **Broader AD vitamin D RCTs:** Evidence is conflicting. One 12-month double-blind RCT in 210 AD patients (Jia et al., 2019, PMID 31296588; 800 IU/day vitamin D vs placebo) reported significant improvements in full-scale IQ/subtests and blood Aβ-related biomarkers (Aβ42, APP, BACE1). However, a meta-analysis of 9 RCTs (Du et al., 2020, PMID 33395056; n=2,345) found no statistically significant cognitive benefit on MMSE (SMD −0.05; 95% CI −0.51 to 0.41), verbal fluency, verbal memory, visual ability, or attention.

### 3. Safety Boundaries & Geriatric Comedication Context
- **No intrinsic pair toxicity, but excess vitamin D matters:** EFSA NDA Panel (2023, PMID 37560437) maintained the adult tolerable upper intake level (UL) at **100 µg VDE/day (4,000 IU/day)** based on persistent hypercalciuria as the critical endpoint (matching the NIH ODS adult UL of 4,000 IU/day). Chronic excessive vitamin D3 intake risks hypercalcemia, nausea, vomiting, anorexia, confusion, or arrhythmias—symptoms that can mimic or compound oral rivastigmine's cholinergic GI adverse events and weight loss.
- **Rivastigmine-specific & polypharmacy review:** Key established rivastigmine interactions involve anticholinergics, cholinomimetics/succinylcholine, and beta-blockers (additive bradycardia/syncope), plus accidental simultaneous patch application causing overdose (PMID 29492246). Key NIH ODS vitamin D interactions involve thiazide diuretics (hypercalcemia risk), corticosteroids, orlistat, and certain statins (atorvastatin, lovastatin, simvastatin).

### 4. Clinical Framing (Physician / Pharmacist Discussion Only)
For any patient prescribed rivastigmine for mild-to-moderate AD, vitamin D3 supplementation—whether to address documented deficiency or support bone health—should be reviewed solely with the prescribing physician, neurologist, or pharmacist. Never start high-dose OTC vitamin D3 or adjust prescribed rivastigmine independently.

```json
{
  "id": "vitamin_d3_plus_rivastigmine_mild_to_moderate_alzheimer_disease",
  "pair_a": "Vitamin D3",
  "pair_b": "Rivastigmine (mild-to-moderate Alzheimer disease)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Rivastigmine (maladie d’Alzheimer légère à modérée)",
  "name_en": "Vitamin D3 + Rivastigmine (mild-to-moderate Alzheimer disease)",
  "subtitle_fr": "Absence d’interaction pharmacocinétique connue ; pas de synergie clinique directe démontrée chez l’humain",
  "subtitle_en": "No known pharmacokinetic interaction; no direct human clinical synergy established",
  "verdict_fr": "Interaction neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n’est établie entre la vitamine D3 (cholécalciférol) et la rivastigmine aux apports standards. La rivastigmine n’utilise pas le système CYP450, et aucun essai clinique humain ne démontre à ce jour de synergie cognitive spécifique entre les deux agents. La vigilance porte surtout sur l’évitement d’un excès chronique de vitamine D3 (>100 µg/j, soit 4 000 UI/j chez l’adulte selon l’EFSA 2023 et le NIH ODS) et sur la polymédication gériatrique. Toute supplémentation doit être validée avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Neutral interaction (severity 1/4): no clinically significant pharmacokinetic or pharmacodynamic interaction is established between vitamin D3 (cholecalciferol) and rivastigmine at standard intakes. Rivastigmine bypasses major CYP450 metabolism, and no dedicated human randomized trial demonstrates cognitive synergy specifically for this pairing. Practical vigilance mainly concerns avoiding chronic excess vitamin D3 (>100 mcg/day, i.e., 4,000 IU/day in adults per EFSA 2023 and NIH ODS) and reviewing geriatric comedications. Any supplementation should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "La rivastigmine est un inhibiteur « pseudo-irréversible » de l’acétylcholinestérase et de la butyrylcholinestérase, métabolisé quasi exclusivement par hydrolyse estérase intestinale et hépatique (demi-vie plasmatique 1–2 h ; inhibition enzymatique ~8,5 h pour l’AChE et ~3,5 h pour la BuChE), faiblement lié aux protéines (~40 %) et éliminé par voie rénale (>90 % en 24 h). Elle n’inhibe pas les principaux isoenzymes CYP450 (CYP1A2, 2D6, 3A4/5, 2C9, 2C19, 2C8, 2B6, 2E1) et n’est pas exposée à leurs inducteurs ou inhibiteurs. Le cholécalciférol suit une activation hépatique (CYP2R1, puis CYP3A4 mineur) et rénale (CYP27B1) vers le calcitriol (récepteur VDR). Bien que le calcitriol puisse induire CYP3A4 in vitro, cela n’affecte pas la clairance de la rivastigmine, ni sa voie transdermique. Aucune chélation ni interférence d’absorption n’est décrite ; la prise orale avec les repas convient aux deux.",
  "mechanism_en": "Rivastigmine is a pseudo-irreversible dual acetylcholinesterase (AChE) and butyrylcholinesterase (BuChE) inhibitor metabolized mainly by esterase-mediated hydrolysis in liver and intestine (plasma t1/2 1–2 h; enzyme blockade ~8.5 h for AChE, ~3.5 h for BuChE), weakly protein-bound (~40%), and renally excreted as metabolites (>90% within 24 h). It does not inhibit major CYP450 enzymes (CYP1A2, 2D6, 3A4/5, 2C9, 2C19, 2C8, 2B6, 2E1) and is not meaningfully altered by CYP inducers or inhibitors. Cholecalciferol undergoes hepatic 25-hydroxylation (primarily CYP2R1, minor CYP3A4) and renal 1-alpha-hydroxylation (CYP27B1) to calcitriol, acting via VDR. Although calcitriol can transcriptionally induce intestinal CYP3A4 in vitro, this does not impact rivastigmine clearance or transdermal delivery. No chelation or absorption interference is known; taking oral forms with food suits both.",
  "clinical_evidence_fr": "Aucun essai contrôlé randomisé humain n’a évalué spécifiquement l’ajout de vitamine D3 à la rivastigmine dans la maladie d’Alzheimer (MA) légère à modérée. Les données directes sont observationnelles : une étude pharmacogénétique (Rizi et al., 2024 ; PMID 39112893 ; n=118 MA) relie le variant VDR rs11568820 à une sévérité moindre (génotype CC) sans tester de supplémentation, et une étude transversale LC-MS/MS (Shah et al., 2012 ; PMID 22876849) retrouve une 25(OH)D2 plus basse chez les patients non traités (n=26) que sous inhibiteurs de cholinestérase (n=44), sans lien avec le MMSE. Plus largement, un essai de 12 mois à 800 UI/j (Jia et al., 2019 ; n=210 ; PMID 31296588) a amélioré des scores cognitifs et biomarqueurs Aβ, mais la méta-analyse de 9 ECR (Du et al., 2020 ; n=2 345 ; PMID 33395056) ne retrouve aucun bénéfice significatif sur le MMSE (SMD −0,05 ; IC95 % −0,51 à 0,41).",
  "clinical_evidence_en": "No dedicated human randomized controlled trial (RCT) has tested adding vitamin D3 specifically to rivastigmine in mild-to-moderate Alzheimer disease (AD). Direct literature is observational: a pharmacogenetic study (Rizi et al., 2024; PMID 39112893; n=118 AD patients) linked VDR rs11568820 genotype CC to milder AD severity without testing vitamin D3 dosing, and a cross-sectional LC-MS/MS study (Shah et al., 2012; PMID 22876849) noted lower 25(OH)D2 in untreated AD (n=26) versus AChEI-treated patients (n=44) with no MMSE correlation. Broader AD evidence is conflicting: one 12-month RCT at 800 IU/day (Jia et al., 2019; n=210; PMID 31296588) reported improvements in IQ subtests and Aβ-related biomarkers, whereas a meta-analysis of 9 RCTs (Du et al., 2020; n=2,345; PMID 33395056) found no significant benefit on MMSE (SMD -0.05; 95% CI -0.51 to 0.41) or other cognitive domains.",
  "guidance_fr": "Discuter systématiquement de toute prise de vitamine D3 avec le médecin prescripteur, le neurologue ou le pharmacien avant initiation ou ajustement, sans modifier seul le traitement par rivastigmine. Ne pas considérer la vitamine D3 comme un amplificateur prouvé de la rivastigmine, mais vérifier l’éventuelle carence (dosage 25[OH]D) dans le cadre du suivi gériatrique et osseux. Respecter la limite supérieure tolérable chez l’adulte (100 µg/j, soit 4 000 UI/j ; EFSA 2023 / NIH ODS) : un excès peut provoquer hypercalciurie, hypercalcémie, nausées, anorexie, confusion ou troubles du rythme pouvant mimer ou aggraver les effets indésirables cholinergiques de la rivastigmine. Vérifier les autres traitements (diurétiques thiazidiques, corticoïdes, statines, orlistat, anticholinergiques, bêtabloquants) et éviter la superposition de patchs de rivastigmine.",
  "guidance_en": "Discuss any vitamin D3 supplementation with the prescribing physician, neurologist, or pharmacist before starting or adjusting it; never alter prescribed rivastigmine independently. Do not treat vitamin D3 as a proven efficacy booster for rivastigmine; instead, evaluate vitamin D status (serum 25[OH]D) as part of routine geriatric and bone health care. Stay within the adult tolerable upper intake level (100 mcg/day, or 4,000 IU/day per EFSA 2023 / NIH ODS), because chronic excess can cause hypercalciuria, hypercalcemia, nausea, anorexia, confusion, or arrhythmias that could mimic or compound cholinergic adverse effects of rivastigmine. Review concurrent drugs (e.g., thiazide diuretics, corticosteroids, statins, orlistat, anticholinergics, beta-blockers) and ensure safe single-patch rivastigmine use when transdermal therapy is prescribed.",
  "pmids": [
    "39112893",
    "22876849",
    "23408070",
    "29492246",
    "32848364",
    "31296588",
    "33395056",
    "37560437"
  ],
  "refs": [
    {
      "label": "Rizi et al. (2024) J Mol Neurosci — VDR rs11568820 and rivastigmine response in AD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39112893/"
    },
    {
      "label": "Khoury et al. (2018) Ther Adv Drug Saf — Rivastigmine safety and non-CYP profile",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29492246/"
    },
    {
      "label": "Clin Pharmacokinet (2013) — Pharmacokinetics of Alzheimer's disease drugs",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23408070/"
    },
    {
      "label": "Jia et al. (2019) J Neurol Neurosurg Psychiatry — Vitamin D RCT in AD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31296588/"
    },
    {
      "label": "Du et al. (2020) Am J Ther — Vitamin D for AD meta-analysis (9 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33395056/"
    },
    {
      "label": "EFSA NDA Panel (2023) — Vitamin D tolerable upper intake level (100 mcg/day)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```