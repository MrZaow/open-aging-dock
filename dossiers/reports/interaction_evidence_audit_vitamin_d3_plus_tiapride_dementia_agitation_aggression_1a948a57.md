<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_tiapride_dementia_agitation_aggression | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Verdict — `CAUTION` (Severity 2 / 4)

No direct pharmacokinetic (PK) interaction or contraindication is documented between **vitamin D3 (cholecalciferol)** and **tiapride** (a substituted benzamide D2/D3 antagonist used for agitation and aggression in dementia). A direct PubMed search (`tiapride` AND vitamin D terms) yielded **0 human clinical studies**, so **no behavioral synergy is established**. The `CAUTION` (severity 2) rating reflects **indirect geriatric monitoring considerations** rather than a direct drug-supplement clash.

### 1. Pharmacokinetic Assessment (No Direct Clash Expected)

- **Tiapride clearance & metabolism:** Steady-state PK data show no observed plasma protein binding and no glucuronide, sulfate, or acetyl conjugation, with ~**50% excreted unchanged renally** and a half-life of `229 ± 41 min` (Roos et al., *Eur J Clin Pharmacol* 1986; PMID `2948825`). Single-dose data similarly recovered **51% unmetabolized in urine over 24 h** (Norman et al., 1987; PMID `2958291`).
- **Renal sensitivity:** A 2026 population PK study in **71 predominantly elderly patients** showed kidney function is the key determinant of tiapride exposure, with **~5-fold higher exposure** and prolonged elimination in severe renal impairment (Halouzková et al., *Ann Med* 2026; PMID `42391036`).
- **Implication:** Physiological vitamin D3 supplementation carries **low potential for direct CYP/UGT or protein-binding PK interactions** with tiapride.

### 2. Pharmacodynamic & Clinical Considerations in Dementia

1. **Hypercalcemia, confusion & renal load (avoid excess):** Vitamin D toxicity (`25(OH)D > 150 ng/mL` / `375 nmol/L`) causes severe hypercalcemia with **confusion, apathy, vomiting, polyuria, polydipsia, and dehydration** (Marcinowska-Suchowierska et al., *Front Endocrinol* 2018; PMID `30294301`; Walker & Shane, *JAMA* 2022; PMID `36282253`). In frail dementia patients on tiapride, this can both **mimic or worsen agitation** and **impair renal clearance**, indirectly raising tiapride exposure.
2. **Intermittent high-dose bolus fall risk:** A meta-analysis of **15 RCTs** found intermittent or single high-dose vitamin D did **not** prevent falls (`RR 1.03`, 95% CI `0.98–1.09`) or fractures (`RR 0.99`, 95% CI `0.87–1.14`), and high-dose vitamin D3 showed a borderline rise in falls (`RR 1.06`, 95% CI `0.99–1.15`, `p = 0.051`) (Myung & Cho, *Osteoporos Int* 2023; PMID `37120684`). Avoid unmonitored megadoses in patients taking an antipsychotic.
3. **QTc / torsades de pointes context:** The **ARITMO** spontaneous-reporting analysis flagged **tiapride** among 5 potential new torsadogenicity/QT signals (Raschi et al., *Drug Saf* 2016; PMID `26446144`), though *I*_Kr inhibition in vitro occurred well above therapeutic plasma levels (Jo & Lee, 2010; PMID `21165329`). Because **hypocalcemia prolongs QTc** via delayed calcium-dependent inactivation of L-type calcium channels (Tang & Rabkin, *Cardiology* 2022; PMID `35078204`), preventing severe vitamin D/calcium deficiency supports cardiac safety.
4. **Bone health under D2 blockade:** Chronic tiapride elevates prolactin (L'Hermite et al., 1979; PMID `494989`). Consensus guidance on antipsychotic-induced hyperprolactinemia recommends **baseline prolactin, gonadal hormones, and vitamin D** checks given bone density loss and fracture risk (Montejo et al., *Rev Psiquiatr Salud Ment* 2016; PMID `26927534`).
5. **Efficacy evidence gap:** A systematic review included **6 RCTs** of tiapride (2 in elderly dementia agitation) with **moderate-to-high risk of bias**, concluding solid efficacy evidence remains limited (Zangani et al., *Hum Psychopharmacol* 2022; PMID `35313032`). No RCT proves vitamin D3 augments tiapride for agitation or aggression.

### 3. Clinical Safety Framing (Physician / Pharmacist Discussion Only)

Because tiapride is a prescription antipsychotic in a vulnerable older population, **no personal dosing advice is provided**. Discuss with the prescribing physician or pharmacist:
- Baseline and periodic **25(OH)D, serum calcium, renal function/hydration**, and (when warranted) **ECG/QTc and prolactin**.
- Whether physiological repletion is indicated while avoiding unmonitored high-dose OTC supplementation or intermittent megadoses.
- Prompt reassessment if new **confusion, lethargy, vomiting, polyuria, falls, or syncope** appear.

```json
{
  "id": "vitamin_d3_plus_tiapride_dementia_agitation_aggression",
  "pair_a": "Vitamin D3",
  "pair_b": "Tiapride (Dementia Agitation & Aggression)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Tiapride (agitation et agressivité dans la démence)",
  "name_en": "Vitamin D3 + Tiapride (Dementia Agitation & Aggression)",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe connue, mais prudence clinique indirecte liée au risque rénal, calcique, de chutes et de QT",
  "subtitle_en": "No known direct pharmacokinetic interaction, with indirect clinical caution around renal, calcium, fall, and QT factors",
  "verdict_fr": "Aucune contre-indication ni interaction pharmacocinétique directe n’est documentée entre la vitamine D3 et le tiapride. La classification Prudence (2/4) reflète des enjeux cliniques indirects chez le sujet âgé dément : éviter les fortes doses non surveillées (hypercalcémie, déshydratation, déclin rénal pouvant majorer l’exposition au tiapride, et risque possible de chutes sous bolus intermittents), tout en corrigeant une carence avérée pour protéger l’os et limiter l’hypocalcémie (allongement du QT). Toute supplémentation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "No contraindication or direct pharmacokinetic interaction is documented between vitamin D3 and tiapride. The Caution (2/4) rating reflects indirect clinical factors in older adults with dementia: avoiding unmonitored high-dose intake (hypercalcemia, dehydration, or kidney injury that can raise tiapride exposure, plus possible fall risk with intermittent boluses), while appropriately addressing true deficiency to support bone health and prevent hypocalcemia (QT prolongation). Discuss any supplementation with the prescribing physician or pharmacist.",
  "mechanism_fr": "Le tiapride est un benzamide substitué antagoniste sélectif D2/D3, sans liaison protéique ni conjugaison (glucuronide, sulfate, acétyle) observées ; environ 50 % de la dose est éliminée sous forme inchangée par le rein et l’exposition quintuple en insuffisance rénale sévère (Halouzková 2026 ; Roos 1986). La vitamine D3 ne présente donc pas de conflit métabolique direct attendu. En revanche, une toxicité à la vitamine D entraîne une hypercalcémie (25(OH)D > 150 ng/mL [375 nmol/L]) avec confusion, apathie et déshydratation (Marcinowska-Suchowierska 2018), susceptibles d’aggraver une agitation ou d’altérer la clairance rénale du tiapride. À l’inverse, une hypocalcémie sévère allonge l’intervalle QTc (Tang 2022), s’ajoutant à un signal pharmacovigilance de torsadogénicité du tiapride (Raschi 2016).",
  "mechanism_en": "Tiapride is a substituted benzamide selective D2/D3 antagonist with no observed plasma protein binding or glucuronide, sulfate, or acetyl conjugation; about 50% is excreted unchanged by the kidneys, and drug exposure is roughly fivefold higher in severe kidney impairment (Halouzková 2026; Roos 1986). Thus, no direct CYP/conjugation metabolic clash with vitamin D3 is expected. Indirectly, vitamin D toxicity causes severe hypercalcemia (25(OH)D > 150 ng/mL [375 nmol/L]) with confusion, apathy, and dehydration (Marcinowska-Suchowierska 2018), which may mimic or worsen agitation and impair renal tiapride clearance. Conversely, severe hypocalcemia prolongs the QTc interval (Tang 2022), compounding a pharmacovigilance QT/torsades signal reported for tiapride (Raschi 2016).",
  "clinical_evidence_fr": "La recherche PubMed directe « tiapride + vitamine D » ne retourne aucun essai clinique (0 résultat) ; aucune synergie clinique prouvée n’existe donc pour l’agitation ou l’agressivité de la démence. Pour le tiapride, une revue systématique (6 essais randomisés, dont 2 dans la démence) souligne un niveau de preuve d’efficacité limité avec un risque de biais modéré à élevé (Zangani 2022). Sur le plan osseux, un consensus multidisciplinaire sur l’hyperprolactinémie sous antipsychotiques recommande de doser la prolactine, les hormones gonadiques et la vitamine D dès l’instauration (Montejo 2016). Enfin, une méta-analyse de 15 essais randomisés montre que les fortes doses intermittentes ou uniques de vitamine D ne préviennent ni les chutes (RR 1,03) ni les fractures (RR 0,99), avec un signal limite de hausse des chutes sous vitamine D3 (RR 1,06 ; p = 0,051 ; Myung 2023).",
  "clinical_evidence_en": "A direct PubMed search for tiapride plus vitamin D returned zero human clinical studies (0 hits); no clinical synergy is proven for dementia-related agitation or aggression. For tiapride itself, a systematic review of 6 randomized trials (2 in elderly dementia agitation) found moderate-to-high risk of bias and limited solid efficacy evidence (Zangani 2022). For bone safety, a multidisciplinary consensus on antipsychotic-induced hyperprolactinemia recommends checking baseline prolactin, gonadal hormones, and vitamin D because D2 blockade lowers bone mineral density (Montejo 2016). Conversely, a meta-analysis of 15 randomized trials found intermittent or single high-dose vitamin D did not prevent falls (RR 1.03) or fractures (RR 0.99), with a borderline higher fall risk in the high-dose vitamin D3 subgroup (RR 1.06; p = 0.051; Myung 2023).",
  "guidance_fr": "Pour tout patient sous tiapride, ne jamais initier ni ajuster de vitamine D3 (notamment à fortes doses ou en bolus) sans avis médical ou pharmaceutique. Discuter avec le médecin de l’intérêt d’un bilan biologique de référence et de suivi comprenant la 25(OH)D, la calcémie, la fonction rénale (et l’hydratation), ainsi qu’un ECG/QTc et la prolactine si le traitement se prolonge. En cas de symptômes nouveaux (confusion, apathie, vomissements, polyurie, chutes répétées ou malaise), consulter rapidement : ils peuvent évoquer une hypercalcémie, une déshydratation ou une accumulation rénale du tiapride. Aucun conseil posologique personnel n’est donné ici : seul le prescripteur adapte la supplémentation et le tiapride.",
  "guidance_en": "For any patient taking tiapride, do not start or adjust vitamin D3 (especially high-dose or intermittent bolus regimens) without physician or pharmacist guidance. Discuss baseline and follow-up monitoring with the prescriber, including serum 25(OH)D, calcium, kidney function (and hydration), as well as ECG/QTc and prolactin when therapy continues. Seek prompt medical evaluation for new confusion, apathy, vomiting, polyuria, repeated falls, or syncope, which may signal hypercalcemia, dehydration, or renal accumulation of tiapride. No personal dosing advice is provided here; only the prescribing clinician should individualize vitamin D3 repletion and tiapride therapy.",
  "pmids": [
    "42391036",
    "2948825",
    "35313032",
    "26446144",
    "26927534",
    "37120684",
    "30294301",
    "35078204"
  ],
  "refs": [
    {
      "label": "Halouzková et al., Ann Med 2026 — Tiapride renal PK (PMID 42391036)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42391036/"
    },
    {
      "label": "Roos et al., Eur J Clin Pharmacol 1986 — Tiapride PK & excretion (PMID 2948825)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2948825/"
    },
    {
      "label": "Zangani et al., Hum Psychopharmacol 2022 — Tiapride systematic review (PMID 35313032)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35313032/"
    },
    {
      "label": "Raschi et al., Drug Saf 2016 — ARITMO QT/torsades signal (PMID 26446144)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26446144/"
    },
    {
      "label": "Montejo et al., Rev Psiquiatr Salud Ment 2016 — Antipsychotic hyperprolactinaemia (PMID 26927534)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26927534/"
    },
    {
      "label": "Myung & Cho, Osteoporos Int 2023 — High-dose vitamin D falls meta-analysis (PMID 37120684)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37120684/"
    }
  ]
}
```