<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_ultra_low_dose_doxepin | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict — `NEUTRAL` (Severity 1/4)

No direct human clinical trial, pharmacokinetic interaction study, or adverse-event case report documents an interaction between oral **creatine monohydrate** and prescription **ultra-low-dose doxepin** (3–6 mg at bedtime for sleep maintenance). Their clearance pathways and primary pharmacological targets are largely orthogonal. Because ultra-low-dose doxepin is a prescription hypnotic, any concurrent supplement use should be discussed with the prescribing physician or pharmacist rather than adjusted independently.

### Direct PubMed Literature Audit

- **Direct pair hits (`creatine AND doxepin`)**: Zero relevant interaction studies were found. The single PubMed record matching both terms (`PMID 3348106`, *Acta Med Scand*, 1988; verified live) reports rhabdomyolysis and acute renal failure with markedly elevated serum *creatine phosphokinase* after an intentional overdose of **1,250 mg doxepin** and 250 mg nitrazepam — unrelated to creatine supplementation or 3–6 mg hypnotic dosing.
- **Tricyclic class check**: Other hits (`PMID 42999903`, `PMID 37542369`) likewise refer to creatine kinase (muscle enzyme) in overdose/NMS reports rather than oral creatine monohydrate.

### Pharmacokinetic Assessment (CYP / UGT / Transporters / Renal / Food Effect)

- **Doxepin metabolism**: Doxepin undergoes extensive hepatic oxidative metabolism primarily via polymorphic **CYP2D6** and **CYP2C19**, with minor contributions from CYP1A2 and CYP2C9. The CPIC 2016 guideline (`PMID 27997040`) highlights how CYP2D6/CYP2C19 phenotypes alter tricyclic antidepressant exposure and clearance.
- **Creatine disposition**: Oral creatine monohydrate is actively absorbed via intestinal sodium/chloride-dependent transporters (SLC6A8), distributed predominantly into skeletal muscle (a finite, saturable depot), degraded non-enzymatically to **creatinine**, and eliminated renally (`PMID 12793840`). It is not a substrate, inducer, or inhibitor of CYP450 enzymes, UGT glucuronidation, or P-glycoprotein efflux, so **no direct CYP2D6/CYP2C19 interaction is expected**.
- **Food-vehicle timing caveat**: Per FDA-approved Silenor (doxepin 3 mg / 6 mg) labeling, a high-fat meal delays Tmax by ~3 hours and raises AUC by ~41%, increasing next-day somnolence risk; labeling therefore instructs avoiding dosing within 3 hours of a meal. Pure creatine in plain water is non-caloric, but creatine blended into a caloric protein/carbohydrate or high-fat evening shake near bedtime would trigger that food effect.
- **Renal lab interpretation**: While creatine monohydrate is well tolerated in healthy individuals (`PMID 28615996`), non-enzymatic conversion to creatinine can modestly elevate serum creatinine and artificially depress creatinine-based eGFR estimates. Clinicians monitoring renal function on prescription therapy should be aware of supplement use.

### Pharmacodynamic Assessment

- **Sleep & H1 selectivity**: Randomized controlled trials (`PMID 18041488`, `PMID 21966075`) and a systematic review of nine RCTs (`PMID 25047681`) show that doxepin 3–6 mg improves sleep maintenance and duration via selective H1 antagonism, with minimal anticholinergic, serotonergic, or next-day residual sedative effects compared with antidepressant doses (25–300 mg/day).
- **Bioenergetics & mood caveats**: Creatine acts via intracellular phosphocreatine/ATP buffering rather than monoamine, histamine, or ion-channel receptors. No bleeding, serotonergic toxicity, QT-prolongation, or additive H1 sedation mechanism overlaps with creatine. However, two mood-disorder trials warrant awareness in psychiatric populations: adjunctive creatine (5 g/day) accelerated SSRI response in women with major depressive disorder (`PMID 22864465`), and in a 6-week bipolar depression proof-of-concept RCT (6 g/day, `PMID 29177955`), **2 of 17 creatine-treated patients switched to hypomania/mania early in the trial**. Although ultra-low-dose doxepin is used for insomnia rather than depression, patients with bipolar vulnerability should discuss creatine strictly with their prescriber.

### Practical Physician / Pharmacist Discussion Points

- Confirm ultra-low-dose doxepin indication, concomitant CYP2D6/CYP2C19 inhibitors (e.g., certain SSRIs or cimetidine), and any underlying mood-disorder history before initiating creatine.
- Avoid consuming creatine in a caloric shake or meal within **3 hours** of bedtime doxepin.
- Disclose creatine supplementation prior to serum creatinine/eGFR laboratory testing so benign biochemical elevation is not misinterpreted as renal impairment.
- Do not change prescription doxepin dosing or stop therapy without prescriber supervision.

```json
{
  "id": "creatine_monohydrate_plus_ultra_low_dose_doxepin",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Ultra-low-dose doxepin",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Créatine monohydrate + Doxépine à très faible dose",
  "name_en": "Creatine Monohydrate + Ultra-low-dose doxepin",
  "subtitle_fr": "Aucune interaction pharmacocinétique CYP2D6/2C19 ni pharmacodynamique directe documentée",
  "subtitle_en": "No direct CYP2D6/2C19 pharmacokinetic or pharmacodynamic interaction documented",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe n'est documentée entre la créatine monohydrate et la doxépine à très faible dose (3 à 6 mg/j, hypnotique sur ordonnance). Les voies métaboliques et cibles réceptorielles sont distinctes. En pratique, toute association avec un médicament sur ordonnance relève d'une validation avec le médecin prescripteur ou le pharmacien, en tenant compte de l'horaire des prises caloriques, de l'interprétation de la créatinine sérique et des antécédents thymiques.",
  "verdict_en": "No direct pharmacokinetic or pharmacodynamic interaction is documented between creatine monohydrate and prescription ultra-low-dose doxepin (3 to 6 mg/day for sleep maintenance). Their clearance pathways and primary molecular targets do not overlap. Because doxepin is a prescription medication, concurrent use should still be reviewed with a physician or pharmacist, considering meal-vehicle timing, serum creatinine interpretation, and underlying mood-disorder history.",
  "mechanism_fr": "La doxépine subit un métabolisme hépatique majeur via les enzymes polymorphes CYP2D6 et CYP2C19 (contributions mineures de CYP1A2/CYP2C9). À très faible dose (3–6 mg), elle agit surtout comme antagoniste sélectif des récepteurs H1, avec un effet anticholinergique, sérotoninergique ou résiduel minimal. La créatine est absorbée activement (transporteur SLC6A8), captée par le muscle squelettique, convertie non enzymatiquement en créatinine puis éliminée par voie rénale, sans passer par CYP450, UGT ni modulation connue de la P-gp. Aucun conflit direct de métabolisme ou de récepteur n'est attendu.",
  "mechanism_en": "Doxepin undergoes hepatic clearance primarily via polymorphic CYP2D6 and CYP2C19 (minor CYP1A2/CYP2C9 pathways). At ultra-low doses (3–6 mg), it acts predominantly as a selective H1 receptor antagonist with minimal anticholinergic, serotonergic, or next-day sedative activity. Oral creatine is actively absorbed via SLC6A8 transporters, stored saturably in skeletal muscle, non-enzymatically degraded to creatinine, and renally excreted, without hepatic CYP450 metabolism, UGT conjugation, or known P-gp modulation. No direct metabolic or receptor-level clash is expected.",
  "clinical_evidence_fr": "Aucun essai clinique, aucune étude pharmacocinétique ni aucun cas rapporté d'interaction entre créatine orale et doxépine (3–6 mg) n'existe chez l'humain. Les essais randomisés et une revue systématique confirment l'efficacité et le profil tolérable de la doxépine 3–6 mg sur le maintien du sommeil (PMID 18041488, 21966075, 25047681), tandis que le CPIC encadre le rôle de CYP2D6/CYP2C19 (PMID 27997040). La créatine est jugée sûre chez les sujets sains (PMID 28615996 ; cinétique PMID 12793840). Un essai pilote dans la dépression bipolaire (6 g/j) a noté 2 virages hypomaniaques/maniaques sur 17 patients (PMID 29177955) et un essai avec escitalopram a montré une réponse dépressive plus rapide (PMID 22864465).",
  "clinical_evidence_en": "No human clinical trial, pharmacokinetic interaction study, or adverse-event case report exists for oral creatine combined with ultra-low-dose doxepin (3–6 mg). Randomized trials and a systematic review confirm that doxepin 3–6 mg improves sleep maintenance with low next-day residual effects (PMID 18041488, 21966075, 25047681), while CPIC defines CYP2D6/CYP2C19 pharmacogenetics (PMID 27997040). Creatine demonstrates strong safety in healthy adults (PMID 28615996; kinetics PMID 12793840). In mood-disorder trials, adjunctive creatine accelerated SSRI response (PMID 22864465) and was linked to 2/17 hypomanic/manic switches in bipolar depression (PMID 29177955).",
  "guidance_fr": "Parlez-en au médecin prescripteur ou au pharmacien avant d'associer ce complément à la doxépine sur ordonnance ; aucun ajustement posologique personnel ne doit être décidé seul. Points utiles à vérifier en consultation : éviter de prendre la créatine dans un shake calorique ou un repas dans les 3 heures précédant la doxépine (un repas riche en graisses retarde le Tmax d'environ 3 h et augmente l'ASC d'environ 41 %, majorant la somnolence matinale) ; signaler toute prise de créatine lors d'un bilan rénal (légère hausse physiologique de la créatinine sérique) ; redoubler de prudence en cas de trouble bipolaire ou de co-médication inhibant CYP2D6/CYP2C19.",
  "guidance_en": "Discuss this combination with the prescribing physician or pharmacist before starting; do not alter prescription dosing independently. Key points for clinical review include avoiding caloric shakes or meals with creatine within 3 hours before bedtime doxepin (a high-fat meal delays Tmax by ~3 hours and raises AUC by ~41%, increasing next-day somnolence risk), disclosing creatine before kidney labs because it can modestly raise serum creatinine independently of renal injury, and exercising extra clinical caution in patients with bipolar spectrum history or concomitant CYP2D6/CYP2C19 inhibitors.",
  "pmids": [
    "21966075",
    "18041488",
    "25047681",
    "27997040",
    "28615996",
    "12793840",
    "22864465",
    "29177955"
  ],
  "refs": [
    {
      "label": "Krystal et al. (2011) — Doxepin 3 & 6 mg 35-day RCT (Sleep)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21966075/"
    },
    {
      "label": "Yeung et al. (2015) — Doxepin for insomnia systematic review (Sleep Med Rev)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25047681/"
    },
    {
      "label": "Hicks et al. (2017) — CPIC guideline CYP2D6/CYP2C19 & TCAs (Clin Pharmacol Ther)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27997040/"
    },
    {
      "label": "Kreider et al. (2017) — ISSN position stand on creatine safety (JISSN)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28615996/"
    },
    {
      "label": "Persky et al. (2003) — Creatine pharmacokinetics (Clin Pharmacokinet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12793840/"
    },
    {
      "label": "Toniolo et al. (2018) — Creatine in bipolar depression RCT (J Neural Transm)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29177955/"
    }
  ]
}
```