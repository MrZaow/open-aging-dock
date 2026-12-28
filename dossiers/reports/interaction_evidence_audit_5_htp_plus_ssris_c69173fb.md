<!-- task_key=interaction_evidence_audit:5_htp_plus_ssris | type=interaction_evidence_audit | verdict=CONTRAINDICATION | by=@MrZaow (gemini-pro) -->

### Verdict: CONTRAINDICATION (Severity 4 / 4 — Avoid Unsupervised OTC Co-Use)

Combining over-the-counter **5-hydroxytryptophan (5-HTP)** (commonly derived from *Griffonia simplicifolia* seeds) with prescription **selective serotonin reuptake inhibitors (SSRIs)**—fluoxetine, sertraline, paroxetine, citalopram, escitalopram, or fluvoxamine—should be **avoided outside specialist clinical supervision** due to the risk of **serotonin syndrome (serotonin toxicity)**, a potentially life-threatening emergency.

### 1. Mechanism (Pharmacodynamic vs. Pharmacokinetic)

- **Pharmacodynamic (PD) — Major risk:** 5-HTP crosses the blood-brain barrier and is directly decarboxylated to serotonin (5-HT) by aromatic L-amino acid decarboxylase (AADC), bypassing tryptophan hydroxylase 2 (TPH2), the rate-limiting enzyme of 5-HT synthesis. SSRIs simultaneously block the serotonin transporter (SERT), impairing synaptic reuptake. Together, they elevate extracellular 5-HT beyond either agent alone, risking excessive 5-HT2A and 5-HT1A receptor activation causing neuromuscular excitation, autonomic instability, and altered mental status (PMID 37309284, 31075831).
- **Pharmacokinetic (PK) — Minimal direct interaction:** 5-HTP is not primarily cleared by hepatic CYP450 enzymes, UGT conjugation, or P-glycoprotein, so direct CYP-mediated mutual clearance inhibition with SSRIs is not established. (SSRIs do inhibit select CYP isoforms, affecting other comedications rather than 5-HTP.)
- **Formulation & impurity factors:** OTC 5-HTP is immediate-release (IR), producing rapid absorption peaks and fluctuating plasma exposure rather than steady delivery (PMID 31035282). Supplements also carry potency variability and historical impurity concerns such as eosinophilia-myalgia syndrome (EMS) noted by MedlinePlus/NIH and toxicology reviews (PMID 33375373).

### 2. Human Clinical Evidence vs. Real-World Safety

A rigorous audit distinguishes **controlled research** from **unsupervised OTC use**:

- **Lowe et al., 2006 (PMID 16378695, RCT/neuroendocrine challenge, healthy Asian males):** Oral L-5-HTP (200 mg) significantly amplified prolactin and cortisol AUC(0-3h) responses to oral citalopram (20 mg), directly demonstrating additive/synergistic human central serotonergic activity.
- **Kious et al., 2017 (PMID 28787372, open-label pilot, n=15 women, SSRI/SNRI-resistant MDD):** 5-HTP (100 mg twice daily) plus creatine monohydrate (5 g/day) for 8 weeks reduced mean HAM-D from 18.9 to 7.5 (-60%, P < 0.00001), with no serious treatment-related adverse events reported. This study was small, open-label, uncontrolled, and confounded by creatine.
- **Yousefzadeh et al., 2020 (PMID 32541380, double-blind RCT, n=60, moderate-to-severe OCD):** Fluoxetine (20 mg/day weeks 1-4, then 60 mg/day) plus 5-HTP (100 mg twice daily) versus fluoxetine plus placebo over 12 weeks improved Y-BOCS scores (time x treatment P < 0.001) and partial (P = 0.032) and complete (P = 0.001) response rates. The abstract does not report adverse-event counts or systematic serotonin-toxicity screening.
- **Chaikali & Jacobsen, 2026 (PMID 41928689, review):** Synthesizes clinical and ancillary animal evidence that serotonin synthesis amplification can augment SRI efficacy, while noting 5-HTP's poor drug properties and that no FDA-approved SRI-adjunctive precursor drug exists.
- **Preclinical & toxicological context:** Mouse models show oral slow-release 5-HTP avoids rapid IR exposure spikes while enhancing SSRI serotonergic effects (PMID 31035282). Although isolated pure 5-HTP + SSRI monotherapy serotonin-syndrome case reports are scarce in PubMed, clinical toxicology reviews (PMID 37309284, 31075831) confirm serious risk from combining two serotonergic mechanisms—heightened by long-half-life SSRIs (e.g., fluoxetine), poly-supplementation, dose errors, or other serotonergic drugs (triptans, tramadol, MAOIs, St. John's wort, dextromethorphan).

### 3. Clinical Guidance

Patients prescribed an SSRI should **not self-initiate 5-HTP or *Griffonia simplicifolia*** without explicit prior approval and monitoring by their prescribing physician or psychiatrist, and should consult a pharmacist before adding any OTC mood or sleep product. Never stop or adjust an SSRI independently. Seek **urgent emergency care** for agitation, confusion, tremor, muscle rigidity or clonus, hyperreflexia, heavy sweating, fever, rapid heart rate, shivering, or severe diarrhea.

```json
{
  "id": "5_htp_plus_ssris",
  "pair_a": "5-HTP",
  "pair_b": "SSRIs",
  "interaction_type": "CONTRAINDICATION",
  "severity": 4,
  "name_fr": "5-HTP (Griffonia) + ISRS",
  "name_en": "5-HTP (Griffonia) + SSRIs",
  "subtitle_fr": "Risque de syndrome sérotoninergique : association déconseillée hors suivi médical spécialisé",
  "subtitle_en": "Serotonin syndrome risk: avoid unsupervised co-use outside specialist medical care",
  "verdict_fr": "Association contre-indiquée en automédication (gravité 4/4). Bien que de petits essais cliniques encadrés aient exploré l'ajout de 5-HTP sous ISRS, le cumul d'un complément en vente libre à libération immédiate avec un ISRS expose à un excès sérotoninergique et à un risque potentiellement grave de syndrome sérotoninergique. Ne jamais associer sans avis préalable du médecin prescripteur.",
  "verdict_en": "Contraindicated for unsupervised OTC use (severity 4/4). Although small supervised clinical trials have explored adjunct 5-HTP with SSRIs, combining an over-the-counter immediate-release supplement with a prescription SSRI creates excessive serotonergic activity and a potentially life-threatening risk of serotonin syndrome. Do not combine without explicit approval from the prescribing physician.",
  "mechanism_fr": "Interaction pharmacodynamique majeure, sans interaction pharmacocinétique CYP450/P-gp directe démontrée. Le 5-HTP traverse la barrière hémato-encéphalique et est directement décarboxylé en sérotonine (5-HT) par l'AADC, contournant l'enzyme limitante TPH2. Les ISRS bloquent simultanément le transporteur de recapture SERT. Le cumul élève nettement la 5-HT synaptique, exposant à une hyperstimulation des récepteurs 5-HT2A et 5-HT1A (signes neuromusculaires, végétatifs et neuropsychiques). La forme OTC à libération immédiate génère des pics plasmatiques rapides.",
  "mechanism_en": "Major pharmacodynamic interaction, with no established direct CYP450, UGT, or P-gp pharmacokinetic interaction. Oral 5-HTP crosses the blood-brain barrier and is rapidly decarboxylated to serotonin (5-HT) by AADC, bypassing the rate-limiting enzyme TPH2. SSRIs simultaneously block the serotonin transporter (SERT), impairing synaptic clearance. Co-administration markedly elevates extracellular 5-HT, risking excessive 5-HT2A and 5-HT1A stimulation (neuromuscular, autonomic, and mental-status toxicity). OTC immediate-release forms create sharp plasma spikes.",
  "clinical_evidence_fr": "Les données humaines encadrées montrent une réelle synergie sérotoninergique : chez des volontaires sains, 200 mg de L-5-HTP amplifient la réponse neuroendocrinienne au citalopram 20 mg (PMID 16378695). Un pilote ouvert (n=15, créatine + 5-HTP 100 mg × 2/j sous ISRS/IRSN) rapporte une baisse du HAM-D sans événement grave (PMID 28787372). Un essai randomisé double aveugle (n=60, TOC) montre un meilleur score Y-BOCS avec fluoxétine + 5-HTP vs placebo sur 12 semaines, sans taux d'effets indésirables détaillés dans le résumé (PMID 32541380). Une revue 2026 note l'absence de médicament approuvé (PMID 41928689). Hors essai, les revues toxicologiques confirment le risque grave d'accumulation sérotoninergique et la variabilité des compléments OTC.",
  "clinical_evidence_en": "Controlled human studies confirm potent serotonergic synergy: in healthy males, oral L-5-HTP 200 mg augmented prolactin and cortisol responses to citalopram 20 mg (PMID 16378695). An open-label pilot (n=15 women on SSRI/SNRI, 5-HTP 100 mg twice daily plus creatine) reported reduced HAM-D scores with no serious treatment-related adverse events (PMID 28787372). A 12-week double-blind RCT in OCD (n=60) showed greater Y-BOCS reduction with fluoxetine plus 5-HTP versus placebo, though the abstract omits adverse-event counts (PMID 32541380). A 2026 review notes no FDA-approved SRI-adjunctive precursor exists (PMID 41928689). Toxicology reviews highlight potentially fatal serotonin syndrome from dual serotonergic exposure and OTC supplement variability.",
  "guidance_fr": "En cas de traitement par ISRS (fluoxétine, sertraline, paroxétine, citalopram, escitalopram, fluvoxamine), ne commencez pas de complément contenant du 5-HTP ou du Griffonia simplicifolia sans en discuter au préalable avec votre médecin prescripteur ou votre pharmacien. Ne modifiez et n'arrêtez jamais un antidépresseur sans avis médical. Ce contenu est purement informatif et ne constitue pas une recommandation posologique individuelle. En cas d'agitation, confusion, tremblements, rigidité musculaire, fièvre, sueurs abondantes, tachycardie ou diarrhée après prise conjointe, consultez en urgence.",
  "guidance_en": "If taking any SSRI (fluoxetine, sertraline, paroxetine, citalopram, escitalopram, fluvoxamine), do not start OTC 5-HTP or Griffonia simplicifolia supplements without first discussing it with your prescribing physician or pharmacist. Never stop or adjust a prescription antidepressant on your own. This guidance is informational only and not personal dosing advice. Seek urgent emergency care if agitation, confusion, tremor, muscle rigidity, clonus, heavy sweating, fever, rapid heart rate, or severe diarrhea develops after combined intake.",
  "pmids": [
    "41928689",
    "32541380",
    "28787372",
    "16378695",
    "37309284",
    "31075831",
    "33375373",
    "31035282"
  ],
  "refs": [
    {
      "label": "MedlinePlus (NIH/NLM) — 5-HTP Monograph & Drug Interactions",
      "url": "https://medlineplus.gov/druginfo/natural/794.html"
    },
    {
      "label": "PubMed PMID 41928689 — Chaikali & Jacobsen (2026), J Clin Psychopharmacol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41928689/"
    },
    {
      "label": "PubMed PMID 32541380 — Yousefzadeh et al. (2020), Int Clin Psychopharmacol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32541380/"
    },
    {
      "label": "PubMed PMID 28787372 — Kious et al. (2017), J Clin Psychopharmacol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28787372/"
    },
    {
      "label": "PubMed PMID 16378695 — Lowe et al. (2006), Psychoneuroendocrinology",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16378695/"
    },
    {
      "label": "PubMed PMID 37309284 — Mikkelsen et al. (2023), Basic Clin Pharmacol Toxicol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37309284/"
    }
  ]
}
```