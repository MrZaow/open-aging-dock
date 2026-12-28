<!-- task_key=interaction_evidence_audit:vitamin_e_plus_clopidogrel | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Evidence Audit: Vitamin E + Clopidogrel

**Verdict:** `CAUTION` | **Severity:** `2 / 4` (moderate, dose-dependent)  
**Scope:** OTC supplement (α-tocopherol / tocotrienol) × Rx P2Y12 inhibitor (clopidogrel)

#### 1. Direct Pair Evidence
No large randomized controlled trial (RCT) has evaluated clinical bleeding endpoints specifically for **α-tocopherol plus clopidogrel**. Available direct evidence consists of:
- **Slivka et al., 2020 (*FASEB J*, PMID 32686874):** Phase II double-blind RCT in 150 stroke/TIA patients comparing placebo vs. 400 mg or 800 mg/day **tocotrienol** (a distinct vitamin E isoform) for 1 year alongside standard antiplatelet therapy. In patients taking **aspirin + clopidogrel**, aspirin resistance fell from 40% (placebo) to 9% (400 mg) and 25% (800 mg; *P* = 0.03) on light transmission aggregometry. However, this trial assessed a surrogate platelet marker with tocotrienol rather than clinical hemorrhage with α-tocopherol.
- **Mousa, 2010 (*Methods Mol Biol*, PMID 20617421):** Review citing the Natural Medicines Comprehensive Database, noting >120 dietary supplements—specifically including **vitamin E** (antiplatelet and high-dose vitamin K–antagonist properties)—that may interact with clopidogrel, aspirin, and dipyridamole.

#### 2. Pharmacodynamic & Pharmacokinetic Mechanisms
- **Additive Platelet Inhibition (Pharmacodynamic):** Clopidogrel irreversibly blocks the platelet P2Y12 ADP receptor. In human platelets and 15 healthy volunteers given **400–1,200 IU/day oral α-tocopherol**, platelet incorporation inhibited aggregation via a **protein kinase C (PKC)-dependent mechanism** (*r* = 0.67, *P* < 0.01; **Freedman et al., 1996, *Circulation*, PMID 8921785**). Combining distinct antiplatelet pathways raises plausible additive bleeding potential.
- **Vitamin K Antagonism at High Doses (Pharmacodynamic):** Across two 12-week RCTs of **1,000 IU/day RRR-α-tocopherol** (n = 38 rheumatoid arthritis; n = 32 healthy men), under-γ-carboxylated prothrombin (**PIVKA-II**) rose significantly from 1.7 to 11.9 ng/mL and from 1.8 to 5.3 ng/mL (both *P* < 0.001), indicating subclinical vitamin K antagonism (**Booth et al., 2004, *Am J Clin Nutr*, PMID 15213041**).
- **Hemorrhagic Stroke Meta-Analyses:**
  - **Schürks et al., 2010 (*BMJ*, PMID 21051774; 9 RCTs, n = 118,765):** Hemorrhagic stroke RR **1.22** (95% CI 1.00–1.48, *P* = 0.045; 1 additional event per 1,250 users), ischemic stroke RR 0.90 (95% CI 0.82–0.99, *P* = 0.02), total stroke RR 0.98 (95% CI 0.91–1.05, *P* = 0.53).
  - **Loh et al., 2021 (*Stroke Vasc Neurol*, PMID 33109618; 18 RCTs, n = 148,016, TSA):** Non-significant hemorrhagic stroke trend RR **1.17** (95% CI 0.98–1.39, *P* = 0.08), ischemic stroke RR 0.92 (95% CI 0.85–0.99, *P* = 0.04), total stroke RR 0.98 (95% CI 0.92–1.04, *P* = 0.57); TSA indicated additional trials are required.
- **Metabolic / CYP Interactions (Pharmacokinetic):** Clopidogrel is a prodrug bioactivated primarily by CYP2C19 (with CYP3A4 contributing). Despite preclinical PXR-mediated CYP3A4 induction hypotheses, a randomized human trial of **750 IU/day RRR-α-tocopherol for 3 weeks** (n = 12) doubled serum α-tocopherol (*P* = 0.002) and increased urinary metabolites 20-fold (*P* = 0.001) without altering IV **midazolam AUC** (**Clarke et al., 2009, *J Cardiovasc Pharmacol*, PMID 19755916**). Clinically meaningful CYP3A4 interference is therefore unsupported; dedicated human CYP2C19 interaction trials with α-tocopherol are absent.

#### 3. Regulatory Upper Limits & Risk Calibration
- **EFSA NDA Panel (2024, *EFSA J*, PMID 39099617):** Retained the adult Tolerable Upper Intake Level (UL) at **300 mg/day α-tocopherol** based on impaired coagulation/bleeding as the critical effect, and **explicitly excluded patients receiving anticoagulant or antiplatelet therapy** (e.g., aspirin), secondary CVD prevention patients, and those with vitamin K malabsorption.
- **NIH Office of Dietary Supplements:** Adult supplemental α-tocopherol UL is **1,000 mg/day** (1,500 IU natural / 1,100 IU synthetic), established on hemorrhagic effects, with explicit caution regarding anticoagulant/antiplatelet co-administration (noting potential interactions particularly above 400 IU/day).

#### 4. Clinical Safety Framing
**Dietary vitamin E** is generally safe and not restricted. However, any **supplementation**—especially high-dose α-tocopherol (≥400 IU/day or >300 mg/day) or tocotrienol products—should be **reviewed with the prescribing physician or pharmacist** before initiating, continuing, or stopping. Bleeding vigilance is especially important with dual antiplatelet therapy (aspirin + clopidogrel), prior GI/intracranial hemorrhage, or elective surgery. Patients must never stop clopidogrel independently without prescriber authorization.

```json
{
  "id": "vitamin_e_plus_clopidogrel",
  "pair_a": "Vitamin E",
  "pair_b": "Clopidogrel",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine E + Clopidogrel",
  "name_en": "Vitamin E + Clopidogrel",
  "subtitle_fr": "Risque hémorragique additif potentiel (antiagrégation plaquettaire et antagonisme de la vitamine K à forte dose)",
  "subtitle_en": "Potential additive bleeding risk (antiplatelet activity and high-dose vitamin K antagonism)",
  "verdict_fr": "Association à aborder avec prudence (risque modéré, dose-dépendant). Les apports alimentaires normaux en vitamine E ne posent pas de problème connu, mais la supplémentation à dose élevée peut majorer le risque hémorragique sous clopidogrel par addition d’effets antiplaquettaires et antagonisme de la vitamine K. Aucun grand essai randomisé n’a toutefois mesuré directement les saignements cliniques pour le duo α-tocophérol + clopidogrel.",
  "verdict_en": "Use with caution (moderate, dose-dependent risk). Normal dietary vitamin E intake poses no known hazard, but high-dose supplementation may increase bleeding risk alongside clopidogrel through additive antiplatelet effects and vitamin K antagonism. No large randomized trial has directly measured clinical bleeding outcomes specifically for α-tocopherol plus clopidogrel.",
  "mechanism_fr": "Le risque principal est pharmacodynamique. Le clopidogrel bloque de façon irréversible le récepteur plaquettaire P2Y12, tandis que l’α-tocophérol s’incorpore dans les plaquettes et freine leur agrégation via l’inhibition de la protéine kinase C (PKC). À forte dose (1 000 UI/j), la vitamine E antagonise aussi la vitamine K, élevant la PIVKA-II (prothrombine sous-carboxylée). Sur le plan pharmacocinétique, malgré une activation théorique de PXR, un essai humain (750 UI/j × 3 semaines) n’a montré aucune modification de l’activité du CYP3A4 (midazolam IV), et aucune donnée clinique n’étaye une inhibition pertinente du CYP2C19 (enzyme clé d’activation du clopidogrel).",
  "mechanism_en": "The primary mechanism is pharmacodynamic. Clopidogrel irreversibly inhibits the platelet P2Y12 receptor, while α-tocopherol incorporates into platelets and dampens aggregation through protein kinase C (PKC) inhibition. At high doses (1,000 IU/day), vitamin E also antagonizes vitamin K-dependent coagulation factors, raising PIVKA-II (undercarboxylated prothrombin). Pharmacokinetically, despite preclinical PXR signaling, a human RCT (750 IU/day for 3 weeks) showed no clinically relevant change in hepatic CYP3A4 activity (IV midazolam), and no human clinical data show meaningful CYP2C19 inhibition affecting clopidogrel bioactivation.",
  "clinical_evidence_fr": "Les preuves directes restent limitées : un essai de phase II (n = 150, AVC/AIT) a évalué le tocotriénol (400 ou 800 mg/j) avec des antiplaquettaires, réduisant la résistance à l’aspirine dans le sous-groupe aspirine + clopidogrel (de 40 % à 9–25 %, p = 0,03), sur un critère plaquettaire plutôt que des saignements cliniques. Pour l’α-tocophérol, un essai humain montre une inhibition PKC plaquettaire (400–1 200 UI/j), deux essais de 12 semaines (1 000 UI/j) une hausse de PIVKA-II (p < 0,001), et des méta-analyses un surrisque d’AVC hémorragique (Schürks 2010 : RR 1,22, p = 0,045, n = 118 765 ; Loh 2021 : RR 1,17, IC95 % 0,98–1,39, p = 0,08, n = 148 016). L’EFSA (2024) retient une limite supérieure à 300 mg/j sur le risque de saignement et en exclut explicitement les patients sous antiplaquettaires.",
  "clinical_evidence_en": "Direct pair evidence is limited: a phase II RCT (n = 150, stroke/TIA) tested tocotrienol (400 or 800 mg/day) alongside antiplatelets and lowered aspirin resistance in the aspirin + clopidogrel subgroup (40% to 9–25%, p = 0.03), using a laboratory endpoint rather than clinical bleeding. For α-tocopherol, human trials show PKC-mediated platelet inhibition (400–1,200 IU/day), two 12-week RCTs (1,000 IU/day) increased PIVKA-II (p < 0.001), and stroke meta-analyses report elevated hemorrhagic stroke risk (Schürks 2010: RR 1.22, p = 0.045, n = 118,765; Loh 2021: RR 1.17, 95% CI 0.98–1.39, p = 0.08, n = 148,016). EFSA (2024) retains a 300 mg/day adult UL based on bleeding risk and explicitly excludes patients on antiplatelet therapy.",
  "guidance_fr": "Avant de débuter, modifier ou arrêter un complément de vitamine E (notamment ≥ 400 UI/j ou > 300 mg/j) sous clopidogrel, discutez-en impérativement avec votre médecin ou pharmacien. Aucune posologie individuelle ne doit être adaptée sans avis médical. L’EFSA souligne que la limite supérieure standard (300 mg/j) ne s’applique pas aux personnes sous traitement antiplaquettaire, et la prudence est accrue en cas de bithérapie (ex. aspirine + clopidogrel), d’antécédent hémorragique ou avant une chirurgie. Signalez tout saignement inhabituel (ecchymoses étendues, épistaxis répétées, selles noires ou sang dans les urines) et n’interrompez jamais le clopidogrel sans accord du prescripteur.",
  "guidance_en": "Always discuss starting, changing, or stopping any vitamin E supplement (especially high-dose products such as ≥400 IU/day or >300 mg/day) with your prescribing physician or pharmacist while taking clopidogrel. Do not self-adjust doses of either agent. EFSA notes that its standard 300 mg/day adult UL does not apply to patients on antiplatelet therapy, and caution is heightened with dual antiplatelet regimens (e.g., aspirin plus clopidogrel), prior bleeding history, or planned surgery. Report unusual bruising, prolonged nosebleeds, black stools, or blood in urine promptly, and never discontinue clopidogrel without medical authorization.",
  "pmids": [
    "39099617",
    "21051774",
    "33109618",
    "32686874",
    "8921785",
    "15213041",
    "19755916",
    "20617421"
  ],
  "refs": [
    {
      "label": "EFSA NDA Panel (2024) — Tolerable upper intake level for vitamin E (PMID 39099617)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39099617/"
    },
    {
      "label": "Schürks et al. (2010, BMJ) — Vitamin E and stroke subtypes meta-analysis (PMID 21051774)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21051774/"
    },
    {
      "label": "Loh et al. (2021, Stroke Vasc Neurol) — Vitamin E and stroke TSA meta-analysis (PMID 33109618)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33109618/"
    },
    {
      "label": "Slivka et al. (2020, FASEB J) — Tocotrienol and platelet function with clopidogrel (PMID 32686874)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32686874/"
    },
    {
      "label": "Booth et al. (2004, Am J Clin Nutr) — Vitamin E and vitamin K status / PIVKA-II (PMID 15213041)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15213041/"
    },
    {
      "label": "NIH Office of Dietary Supplements — Vitamin E Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminE-HealthProfessional/"
    }
  ]
}
```