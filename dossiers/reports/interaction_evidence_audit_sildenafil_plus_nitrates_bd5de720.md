<!-- task_key=interaction_evidence_audit:sildenafil_plus_nitrates | type=interaction_evidence_audit | verdict=CONTRAINDICATION | by=@MrZaow (gemini-pro) -->

## Clinical Audit: Sildenafil + Nitrates

**Classification:** `CONTRAINDICATION` | **Severity:** `4 / 4` (Major, potentially life-threatening)

### 1. Executive Assessment
Co-administration of **sildenafil** (a selective phosphodiesterase type 5 [PDE5] inhibitor) with **organic nitrates or nitric oxide (NO) donors** — regularly or intermittently, by any route (sublingual, spray, oral, transdermal, IV, or inhaled nitrites) — is an **absolute contraindication** in FDA/EMA labeling and ACC/AHA consensus guidelines (Cheitlin et al., 1999, PMID 9884398; Cheitlin, 2003, PMID 15319586; Wu et al., 2022, PMID 35841932).

### 2. Pharmacological Mechanism
- **Pharmacodynamic synergy (primary):** Organic nitrates (glyceryl trinitrate [GTN], isosorbide mononitrate [ISMN], isosorbide dinitrate [ISDN]) supply exogenous NO, activating soluble guanylate cyclase to raise intracellular cGMP and relax vascular smooth muscle. Sildenafil inhibits PDE5-mediated cGMP breakdown. Dual action causes disproportionate cGMP accumulation and severe systemic vasodilation, risking profound hypotension and impaired coronary perfusion.
- **Pharmacokinetic context (secondary):** No primary direct CYP-mediated PK interaction exists between sildenafil and organic nitrates. However, sildenafil (`t1/2` ~4 h) is metabolized via CYP3A4; strong CYP3A4 inhibitors (e.g., protease inhibitors noted in Wu et al., 2022, PMID 35841932) elevate exposure and prolong the window of hypotensive vulnerability.

### 3. Human Clinical Evidence
- **Healthy volunteer RCT (Webb et al., 1999, PMID 10078539):** In a double-blind crossover trial, sildenafil (25 mg TID × 4 days) reduced IV GTN tolerance (`>25 mm Hg` BP drop or symptomatic hypotension, `p < 0.01`). On day 5, sublingual GTN (500 µg) triggered a **4-fold greater systolic BP drop** vs placebo, with negligible heart-rate change.
- **Stable angina RCTs (Webb et al., 2000, PMID 10898408):** Two double-blind crossover trials evaluated single-dose sildenafil (50 mg):
  - Oral ISMN (20 mg BID; `n = 16`): standing mean max BP drop **-52/-29 mm Hg** vs **-25/-15 mm Hg** with placebo (`p < 0.001`).
  - Sublingual GTN (500 µg; `n = 15`): sitting mean max BP drop **-36/-21 mm Hg** vs **-26/-12 mm Hg** with placebo (`p < 0.01`).
- **CAD cohort (Trolle Lagerros et al., 2024, PMID 38233015):** Swedish registries (2006–2013; men with prior MI or revascularization, `n = 55,777` nitrates alone vs `n = 5,710` nitrates + PDE5i, ≥2 prescriptions each) linked co-use to higher all-cause mortality (HR **1.39**, 95% CI 1.28–1.51), CV mortality (HR **1.34**, 95% CI 1.11–1.62), non-CV mortality (HR **1.40**, 95% CI 1.27–1.54), MI (HR **1.72**, 95% CI 1.55–1.90), heart failure (HR **1.67**, 95% CI 1.48–1.90), revascularization (HR **1.95**, 95% CI 1.78–2.13), and MACE (HR **1.70**, 95% CI 1.58–1.83). Residual confounding cannot be ruled out in observational data, yet the signal reinforces strict caution.
- **Washout window (Kloner et al., 2003, PMID 14642699; FDA labeling):** ACC/AHA guidelines advise withholding nitrates for **24 hours** after sildenafil (`t1/2` ~4 h), vs 48 hours after tadalafil (`t1/2` ~17.5 h). Official FDA labeling notes safe nitrate administration at exactly 24 hours has not been established for every patient.

### 4. OTC & Real-World Nuances
- **Adulterated OTC herbal products (Moser et al., 2022, PMID 35286987):** Screening detected undeclared sildenafil (**0.5% to 18%**) in **3 of 12** purported herbal ED formulations, creating concealed risk in nitrate users.
- **Organic vs dietary inorganic nitrates:** Prescription organic nitrates and inhaled nitrites ("poppers") carry the acute contraindication; dietary inorganic nitrates (e.g., beetroot) act via a slower enterosalivary pathway, though concentrated supplements merit physician/pharmacist review.

### 5. Safety Guidance
Strictly educational; no personal dosing advice. Patients taking prescription sildenafil, pulmonary hypertension NO-pathway therapy, or nitrates must discuss options exclusively with a physician or pharmacist, and must immediately disclose recent sildenafil or herbal ED supplement use to emergency clinicians if chest pain occurs.

```json
{
  "id": "sildenafil_plus_nitrates",
  "pair_a": "Sildenafil",
  "pair_b": "Nitrates",
  "interaction_type": "CONTRAINDICATION",
  "severity": 4,
  "name_fr": "Sildénafil + Dérivés nitrés",
  "name_en": "Sildenafil + Nitrates",
  "subtitle_fr": "Contre-indication absolue : accumulation synergique de GMPc et risque d'hypotension sévère potentiellement fatale.",
  "subtitle_en": "Absolute contraindication: synergistic cGMP accumulation risking severe, potentially fatal hypotension.",
  "verdict_fr": "Contre-indication absolue (sévérité 4/4). L'association du sildénafil (inhibiteur de la PDE5) aux dérivés nitrés organiques ou donneurs de monoxyde d'azote (NO) — en usage régulier ou intermittent, quelle que soit la voie (sublinguale, spray, orale, patch, IV ou nitrites inhalés type « poppers ») — expose à une chute tensionnelle brutale et potentiellement mortelle. Les essais cliniques croisés montrent une potentialisation majeure de l'hypotension et une cohorte suédoise de 2024 relie la co-prescription à une hausse de la mortalité et des événements cardiovasculaires majeurs.",
  "verdict_en": "Absolute contraindication (severity 4/4). Combining sildenafil (a PDE5 inhibitor) with organic nitrates or nitric oxide (NO) donors—regularly or intermittently, by any route (sublingual, spray, oral, patch, IV, or inhaled nitrites such as 'poppers')—risks sudden, severe, and potentially fatal hypotension. Crossover clinical trials show marked potentiation of blood pressure drops, and a 2024 Swedish cohort links co-prescription to higher mortality and major adverse cardiovascular events.",
  "mechanism_fr": "Interaction pharmacodynamique synergique majeure : les dérivés nitrés organiques libèrent du NO exogène, qui active la guanylate cyclase soluble et augmente la production de GMPc dans le muscle lisse vasculaire. Le sildénafil bloque la dégradation du GMPc en inhibant la phosphodiestérase de type 5 (PDE5). Cette double action provoque une accumulation massive et prolongée de GMPc, entraînant une vasodilatation artérielle et veineuse excessive pouvant compromettre la perfusion coronaire. Sur le plan pharmacocinétique, il n'existe pas d'interaction directe majeure, mais le sildénafil (demi-vie ~4 h) est métabolisé par le CYP3A4 : ses inhibiteurs puissants (ex. inhibiteurs de protéase) majorent l'exposition et prolongent le risque.",
  "mechanism_en": "Major synergistic pharmacodynamic interaction: organic nitrates supply exogenous NO, activating soluble guanylate cyclase to raise vascular smooth muscle cGMP. Sildenafil blocks cGMP breakdown by inhibiting phosphodiesterase type 5 (PDE5). Together they cause excessive, sustained cGMP accumulation, triggering profound arterial and venous vasodilation that can compromise coronary perfusion. Pharmacokinetically, there is no primary direct CYP interaction with nitrates themselves, though sildenafil (half-life ~4 h) is cleared via CYP3A4; strong CYP3A4 inhibitors (e.g., protease inhibitors) raise sildenafil exposure and prolong the window of hypotensive risk.",
  "clinical_evidence_fr": "Chez des volontaires sains (Webb 1999, PMID 10078539), le sildénafil (25 mg x3/j) a réduit la tolérance à la trinitrine IV (p < 0,01) et quadruplé la baisse de PAS après trinitrine sublinguale (500 µg). Chez des hommes avec angor stable (Webb 2000, PMID 10898408), le sildénafil (50 mg) a amplifié la chute tensionnelle maximale debout sous mononitrate d'isosorbide (n=16 : -52/-29 vs -25/-15 mm Hg, p < 0,001) et assis sous trinitrine (n=15 : -36/-21 vs -26/-12 mm Hg, p < 0,01). Dans les registres suédois (Trolle Lagerros 2024, PMID 38233015 ; n=55 777 nitrés seuls, n=5 710 nitrés + iPDE5), la co-utilisation était associée à une hausse de la mortalité globale (HR 1,39 ; IC95% 1,28-1,51), d'infarctus (HR 1,72) et de MACE (HR 1,70), bien que ces données observationnelles puissent refléter des biais résiduels. Trois compléments « plantes » sur 12 testés contenaient du sildénafil caché (0,5-18 %, Moser 2022).",
  "clinical_evidence_en": "In healthy men (Webb 1999, PMID 10078539), sildenafil (25 mg TID) lowered IV GTN tolerance (p < 0.01) and caused a 4-fold greater SBP fall after sublingual GTN (500 µg). In men with stable angina (Webb 2000, PMID 10898408), sildenafil (50 mg) amplified max BP reductions with oral ISMN (n=16, standing: -52/-29 vs -25/-15 mm Hg, p < 0.001) and sublingual GTN (n=15, sitting: -36/-21 vs -26/-12 mm Hg, p < 0.01). In Swedish registries (Trolle Lagerros 2024, PMID 38233015; n=55,777 nitrates alone, n=5,710 nitrates + PDE5i), co-use was associated with higher all-cause mortality (HR 1.39; 95% CI 1.28-1.51), MI (HR 1.72), and MACE (HR 1.70); residual confounding cannot be ruled out in observational data. Notably, 3/12 alleged herbal OTC ED products contained undeclared sildenafil (0.5-18%, Moser 2022).",
  "guidance_fr": "Information éducative uniquement : toute décision thérapeutique relève exclusivement d'un médecin ou d'un pharmacien. Le sildénafil et les dérivés nitrés organiques (y compris les donneurs de NO récréatifs) ne doivent pas être associés. Les recommandations ACC/AHA (Cheitlin 1999 ; Kloner 2003) préconisent de différer les nitrés pendant 24 h après le sildénafil, mais la sécurité individuelle à ce délai n'est pas garantie, notamment sous inhibiteurs du CYP3A4 ou en cas d'insuffisance hépatique/rénale. Évitez les compléments « stimulants » OTC non contrôlés pouvant contenir du sildénafil caché. Les nitrates alimentaires inorganiques (betterave) suivent une cinétique différente, mais tout complément concentré doit être validé avec un clinicien. En cas de douleur thoracique, sollicitez les urgences et signalez immédiatement toute prise récente.",
  "guidance_en": "Educational information only: all treatment decisions must be discussed exclusively with a physician or pharmacist. Sildenafil and organic nitrates (including recreational NO donors) must not be combined. ACC/AHA consensus guidelines (Cheitlin 1999; Kloner 2003) advise withholding nitrates for 24 hours after sildenafil, though individual safety at that exact mark is not guaranteed—especially with CYP3A4 inhibitors or hepatic/renal impairment. Avoid unregulated herbal OTC sexual-enhancement supplements that may conceal undeclared sildenafil. Dietary inorganic nitrates (e.g., beetroot) follow a slower pathway, yet concentrated nitrate supplements warrant physician or pharmacist review. If chest pain occurs, seek emergency medical care and immediately disclose any recent sildenafil or supplement exposure.",
  "pmids": [
    "38233015",
    "10898408",
    "10078539",
    "9884398",
    "35841932",
    "35286987",
    "14642699",
    "15319586"
  ],
  "refs": [
    {
      "label": "Trolle Lagerros et al., J Am Coll Cardiol 2024 (Swedish CAD cohort)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38233015/"
    },
    {
      "label": "Webb et al., J Am Coll Cardiol 2000 (ISMN/GTN stable angina RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10898408/"
    },
    {
      "label": "Webb et al., Am J Cardiol 1999 (GTN IV/SL crossover RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10078539/"
    },
    {
      "label": "Cheitlin et al., Circulation 1999 (ACC/AHA Expert Consensus)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9884398/"
    },
    {
      "label": "Wu et al., Chest 2022 (PAH NO-pathway drug interactions)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35841932/"
    },
    {
      "label": "Moser et al., J Pharm Biomed Anal 2022 (OTC herbal adulteration)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35286987/"
    }
  ]
}
```