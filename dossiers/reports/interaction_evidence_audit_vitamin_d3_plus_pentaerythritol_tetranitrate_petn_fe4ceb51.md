<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pentaerythritol_tetranitrate_petn | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**Classification: NEUTRAL (Severity: 1/4 — mild/benign baseline; Rx clinician review required)**

Targeted PubMed searches yielded **no direct human clinical trial, pharmacokinetic interaction study, or case report** evaluating concomitant **Vitamin D3 (cholecalciferol, OTC)** and **Pentaerythritol Tetranitrate (PETN, Rx)**. Individual pharmacological and clinical evidence does not support clinically meaningful synergy, antagonism, or acute toxicity at standard nutritional vitamin D3 intakes.

### Pharmacokinetic Assessment (PK)
- **PETN bioactivation & clearance**: PETN is a long-acting organic nitrate prodrug sequentially denitrated to pentaerythritol trinitrate, dinitrate, and mononitrate metabolites. Human vascular bioactivation depends predominantly on **mitochondrial aldehyde dehydrogenase (ALDH-2)** rather than hepatic CYP3A4. In a randomized crossover study in 8 healthy male volunteers, single oral PETN (80 mg) produced brachial vasodilation comparable to glyceryl trinitrate (GTN, 0.8 mg; 15 ± 1%) while preserving leukocyte ALDH-2 activity — whereas GTN reduced ALDH-2 activity by 60% and nitrate bioactivation by 30% (PMID 19346443).
- **Vitamin D3 & VDR-CYP3A4 crosstalk**: Cholecalciferol is activated via CYP2R1/CYP27A1 and CYP27B1 to 1α,25-dihydroxyvitamin D3 (calcitriol), which binds the vitamin D receptor (VDR/RXRα) and can transcriptionally induce human **CYP3A4 and CYP3A5** (PMID 31867158). Although relevant for strong CYP3A4 substrates frequently co-prescribed in coronary disease (e.g., certain statins or calcium-channel blockers), no evidence links VDR-mediated CYP3A4 induction to altered PETN exposure or efficacy.

### Pharmacodynamic Assessment (PD)
- **Endothelial & nitric oxide pathways**: PETN donates nitric oxide (NO) to activate soluble guanylyl cyclase (sGC)/cGMP. In a randomized investigator-blind trial (n = 30 healthy volunteers, 6 days), oral PETN (80 mg/day) preserved endothelium-dependent flow-mediated dilation (FMD) after ischemia-reperfusion (7.9 ± 1.7% before vs 6.4 ± 5.3% after, P = ns; control fell from 5.8 ± 2.1% to 1.0 ± 2.1%, P < 0.01) without inhibiting endothelial ALDH (PMID 22298019).
- **Vitamin D3 vascular markers**: Two RCT meta-analyses found **no significant improvement** in macrovascular endothelial function: an IPD meta-analysis (31 trials, n = 2,751; D3 equivalents 900–5,000 IU/day) reported FMD +0.37% (95% CI -0.23 to 0.97) and PWV 0.00 m/s (95% CI -0.36 to 0.37; PMID 29848497); a 26-trial meta-analysis (n = 2,808) reported FMD MD +1.17% (95% CI -0.20 to 2.54, p = 0.095), PWV SMD -0.09 m/s, and AIx SMD 0.05% (PMID 31653512).
- **Hard CV events & hypercalcemia**: In **VITAL** (n = 25,871, D3 2,000 IU/day, median 5.3 years), major CV events were unchanged (HR 0.97, 95% CI 0.85–1.12, P = 0.69) with no excess hypercalcemia (PMID 30415629). In **D-Health** (n = 21,302 analyzed, 60,000 IU/month, median 5 years), MACE crossed null (HR 0.91, 95% CI 0.81–1.01; myocardial infarction HR 0.81, 95% CI 0.67–0.98; baseline CV-drug subgroup HR 0.84, 95% CI 0.74–0.97, P for interaction = 0.12; PMID 37380191).
- **No nitrate contraindication analogy**: Unlike PDE5 inhibitors or riociguat (severe cGMP-mediated hypotension), vitamin D3 produces no acute cGMP amplification or vasodepressor crisis.

### Safety Boundaries & Physician/Pharmacist Framing
- **Prescription status**: PETN is a prescription vasodilator (authorized nationally in Germany, e.g., Pentalong; withdrawn in the US). Any co-use with OTC vitamin D3 must be discussed with the prescribing physician or pharmacist; this audit offers no personal dosing advice.
- **EFSA 2023 Upper Limit**: Based on a human LOAEL of 250 µg/day for persistent hypercalciuria (UF 2.5), the EFSA NDA Panel (2023) established a tolerable upper intake level (UL) of **100 µg VDE/day (4,000 IU/day)** for adults (including pregnant/lactating women) and adolescents 11–17 years (PMID 37560437). Exceeding this without monitoring risks calcium dysregulation in coronary disease.
- **Co-medication review**: Patients prescribed PETN often take statins, beta-blockers, or calcium-channel blockers; reviewing the full regimen (including CYP3A4 substrates) remains prudent.

### Limitations
Direct PETN + vitamin D3 human PK/PD trials are absent; conclusions rely on mechanistic pharmacology, individual agent studies, and major cardiovascular vitamin D3 RCTs. Supraphysiological calcitriol analogs or severe hypercalcemia were not studied alongside PETN.

```json
{
  "id": "vitamin_d3_plus_pentaerythritol_tetranitrate_petn",
  "pair_a": "Vitamin D3",
  "pair_b": "Pentaerythritol Tetranitrate (PETN)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Tétranitrate de pentaérythritol (PETN)",
  "name_en": "Vitamin D3 + Pentaerythritol Tetranitrate (PETN)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe documentée à doses nutritionnelles ; avis médical requis pour ce nitrate sur ordonnance.",
  "subtitle_en": "No direct pharmacokinetic or pharmacodynamic interaction documented at nutritional doses; physician/pharmacist review required for prescription PETN.",
  "verdict_fr": "Interaction classée neutre (sévérité 1/4) aux apports nutritionnels standards. Aucun essai clinique ni signal de pharmacovigilance ne documente d'interaction directe, de synergie anti-angineuse ou d'antagonisme entre le cholécalciférol (vitamine D3, OTC) et le tétranitrate de pentaérythritol (PETN, nitrate organique sur ordonnance). Les seuls points de vigilance sont indirects : éviter tout excès chronique de vitamine D3 au-delà de la limite supérieure de sécurité (100 µg/j, soit 4 000 UI/j chez l'adulte selon l'EFSA 2023) pour prévenir hypercalciurie ou hypercalcémie, et vérifier l'ensemble des traitements cardiovasculaires associés avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as neutral (severity 1/4) at standard nutritional intakes. No clinical trial or pharmacovigilance signal documents a direct interaction, anti-anginal synergy, or antagonism between cholecalciferol (OTC vitamin D3) and pentaerythritol tetranitrate (PETN, a prescription organic nitrate). Caveats are strictly indirect: avoid chronic excess vitamin D3 above the adult tolerable upper intake level (100 µg/day, i.e., 4,000 IU/day per EFSA 2023) to prevent hypercalciuria or hypercalcemia, and review all concurrent cardiovascular medications with a physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, la bioactivation vasculaire du PETN en monoxyde d'azote (NO) dépend principalement de l'aldéhyde déshydrogénase mitochondriale (ALDH-2) et non du CYP3A4, contrairement à de nombreux médicaments cardiovasculaires. Le calcitriol (métabolite actif de la vitamine D3) active le récepteur nucléaire VDR/RXRα et peut induire l'expression transcriptionnelle de CYP3A4/CYP3A5 chez l'humain (Acta Pharm Sin B 2019), mais aucun effet sur l'exposition ou l'efficacité du PETN n'est démontré. Sur le plan pharmacodynamique, le PETN active la voie NO/cGMP sans provoquer l'inhibition aiguë d'ALDH-2 observée avec la trinitrine ; aucune potentialisation hypotensive aiguë comparable aux inhibiteurs de la PDE5 ni aucun bénéfice additif prouvé n'existent avec la vitamine D3.",
  "mechanism_en": "Pharmacokinetically, vascular bioactivation of PETN to nitric oxide (NO) depends primarily on mitochondrial aldehyde dehydrogenase (ALDH-2) rather than CYP3A4, unlike many other cardiovascular drugs. Calcitriol (active vitamin D3) binds the VDR/RXRα nuclear receptor and can transcriptionally induce human CYP3A4/CYP3A5 (Acta Pharm Sin B 2019), yet no impact on PETN exposure or efficacy has been demonstrated. Pharmacodynamically, PETN activates the NO/cGMP pathway without causing the acute ALDH-2 inhibition seen with glyceryl trinitrate; vitamin D3 neither produces acute hypotensive potentiation comparable to PDE5 inhibitors nor offers proven additive vasodilation.",
  "clinical_evidence_fr": "Aucun essai d'interaction pharmacocinétique ou clinique directe vitamine D3 + PETN n'a été identifié dans PubMed. Pour le PETN seul, des essais chez des volontaires sains montrent qu'une dose orale de 80 mg préserve l'activité ALDH-2 leucocytaire (contrairement à la trinitrine : -60 %, PMID 19346443) et maintient une protection endothéliale face à l'ischémie-reperfusion sur 6 jours (PMID 22298019). Pour la vitamine D3 seule, deux méta-analyses d'essais randomisés (31 et 26 essais) n'objectivent aucune amélioration significative de la fonction macrovasculaire (FMD, PWV, AIx ; PMID 29848497, 31653512). L'essai VITAL (2 000 UI/j, n=25 871) est neutre sur les événements CV (HR 0,97, IC 95 % 0,85–1,12 ; sans excès d'hypercalcémie, PMID 30415629) et D-Health (60 000 UI/mois, n=21 302) affiche un HR de 0,91 (IC 95 % 0,81–1,01 ; PMID 37380191).",
  "clinical_evidence_en": "No direct clinical or pharmacokinetic interaction trial of vitamin D3 plus PETN was found in PubMed. For PETN alone, healthy-volunteer trials show oral PETN (80 mg) preserves leukocyte ALDH-2 activity (unlike GTN: -60%, PMID 19346443) and maintains endothelial protection against ischemia-reperfusion over 6 days (PMID 22298019). For vitamin D3 alone, two RCT meta-analyses (31 and 26 trials) found no significant improvement in macrovascular endothelial markers (FMD, PWV, AIx; PMID 29848497, 31653512). VITAL (2,000 IU/day, n=25,871) showed no reduction in major CV events (HR 0.97, 95% CI 0.85–1.12) and no excess hypercalcemia (PMID 30415629); D-Health (60,000 IU/month, n=21,302) found HR 0.91 (95% CI 0.81–1.01; PMID 37380191).",
  "guidance_fr": "Le PETN étant un médicament vasodilatateur sur ordonnance (ex. Pentalong en Allemagne ; retiré aux États-Unis), toute association avec un complément de vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien — aucune recommandation posologique individuelle ne peut être fournie ici. En pratique clinique, éviter de dépasser sans suivi médical la limite supérieure tolérable fixée par l'EFSA (2023) à 100 µg/j (4 000 UI/j) chez l'adulte afin de limiter le risque d'hypercalciurie ou d'hypercalcémie persistante, particulièrement en présence d'une cardiopathie ischémique. Une revue complète de l'ordonnance est utile si d'autres médicaments cardiovasculaires métabolisés par CYP3A4 (statines, inhibiteurs calciques) sont coprescrits.",
  "guidance_en": "Because PETN is a prescription vasodilator (e.g., Pentalong in Germany; withdrawn in the US), adding vitamin D3 should be discussed with the prescribing physician or pharmacist; no personalized dosing advice is provided here. As a general safety boundary, avoid exceeding the EFSA (2023) adult tolerable upper intake level of 100 µg/day (4,000 IU/day) without medical supervision to prevent persistent hypercalciuria or hypercalcemia, especially in ischemic heart disease. A full medication review is warranted if other cardiovascular drugs metabolized by CYP3A4 (e.g., certain statins or calcium-channel blockers) are co-prescribed.",
  "pmids": [
    "19346443",
    "22298019",
    "31867158",
    "29848497",
    "31653512",
    "30415629",
    "37380191",
    "37560437"
  ],
  "refs": [
    {
      "label": "Wenzel et al. (2009) - ALDH-2 & PETN vs GTN in humans (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19346443/"
    },
    {
      "label": "Lisi et al. (2012) - Repeated PETN endothelial protection (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22298019/"
    },
    {
      "label": "Acta Pharm Sin B (2019) - VDR regulation of CYP3A expression (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31867158/"
    },
    {
      "label": "Manson et al. (2019) - VITAL trial, vitamin D3 & CVD (NEJM/PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415629/"
    },
    {
      "label": "Thompson et al. (2023) - D-Health trial, vitamin D3 & MACE (BMJ/PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37380191/"
    },
    {
      "label": "EFSA NDA Panel (2023) - Tolerable UL for vitamin D (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```