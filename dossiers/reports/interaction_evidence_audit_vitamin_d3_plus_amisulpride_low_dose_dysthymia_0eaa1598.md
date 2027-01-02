<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_amisulpride_low_dose_dysthymia | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Synthesis — Vitamin D3 + Amisulpride (Low-Dose, Dysthymia)

**Verdict: `NEUTRAL` (Severity `1/4`)** — *Physician/pharmacist discussion framing only (no personal dosing instructions).*

#### 1. Context & Direct Evidence Gap
Amisulpride is a selective dopamine D2/D3 antagonist whose low-dose regimen (typically 50 mg/day) preferentially blocks presynaptic autoreceptors, enhancing dopaminergic transmission. A meta-analysis of 11 randomized controlled trials (n = 2,065) confirmed antidepressant efficacy of amisulpride 50 mg/day versus placebo in dysthymia (SMD -0.70, 95% CI -0.92 to -0.49; I² = 0%), comparable to SSRIs (Zangani et al., 2021; PMID 34727399). However, **no human randomized controlled trial directly tests adjunctive vitamin D3 specifically combined with low-dose amisulpride for dysthymia**.

#### 2. Pharmacokinetic Evaluation (CYP3A4, P-gp, Food Effect, Renal Clearance)
- **CYP450 / CYP3A4 induction:** Vitamin D status has been investigated for potential CYP3A4 induction affecting antipsychotic exposure. In a non-interventional cohort of 80 patients with schizophrenia (107 drug concentrations including amisulpride, aripiprazole, clozapine, olanzapine, quetiapine, and risperidone), inverse correlations between serum vitamin D and dose-adjusted concentrations were **particularly pronounced for CYP3A4-metabolized agents such as aripiprazole and quetiapine** (Gaebler et al., 2022; PMID 35380747). Critically, amisulpride exhibits minimal hepatic metabolism and is **predominantly eliminated unchanged in urine**, with ~48% oral bioavailability, 17% plasma protein binding, and an elimination half-life of ~12 h (Rosenzweig et al., 2002; PMID 12404702). Thus, vitamin D3-mediated CYP3A4 induction is **not expected to substantially lower amisulpride levels**.
- **P-glycoprotein (P-gp / ABCB1):** Amisulpride is an established P-gp substrate (Moons et al., 2011; PMID 21843066), though no human study demonstrates a clinically significant vitamin D3-amisulpride transporter interaction.
- **Food-effect timing:** A systematic review of nutritional factors affecting antipsychotic pharmacokinetics (48 studies) found that **food intake reduces amisulpride AUC by approximately 25%** (Schepp et al., 2026; PMID 42531688). Because fat-soluble vitamin D3 is commonly taken with a fatty meal, simultaneous ingestion could inadvertently reduce amisulpride exposure—an easily avoided timing confound.
- **Renal reserve:** Because amisulpride requires renal dose adjustment in impairment, avoiding excessive vitamin D3 intake (beyond the adult UL of 100 mcg / 4,000 IU per day per EFSA 2023 and NIH ODS) prevents hypercalciuria/hypercalcemia and potential indirect renal injury.

#### 3. Pharmacodynamic & Endocrine Context
- **Mood:** A dose-response meta-analysis of 31 RCTs (n = 24,189) found modest short-term reductions in depressive symptoms per 1,000 IU/day vitamin D3 (SMD -0.32 overall; -0.57 in symptomatic subgroups; stronger at ≤24 weeks), **attenuating to non-significance beyond 24–52 weeks** (SMD -0.13 at 24–52 weeks; +0.14 >52 weeks, p < 0.001) (Ghaemi et al., 2024; PMID 39552387). Evidence does not support labeling the combination an established `SYNERGY`.
- **Prolactin & Bone Health:** Even at 50 mg/day, amisulpride significantly increases prolactin in a small clinical series where most patients received co-medications (n = 10; mean 16 ± 6 to 113 ± 65 ng/mL, p = 0.027; higher in women than men, mean 160 vs 48 ng/mL; Kopecek et al., 2004; PMID 15665803). Prolactin-raising antipsychotics (including amisulpride) were linked to 1-year lumbar BMD loss in premenopausal women without bone interventions versus gain on prolactin-sparing olanzapine (p = 0.02; Meaney et al., 2007; PMID 17467954). Correcting documented vitamin D deficiency is therefore reasonable supportive care—not a proven standalone countermeasure.

#### 4. Clinical Discussion Points (Physician / Pharmacist)
1. **Check before supplementing:** Review baseline 25(OH)D status, renal function, serum calcium, and any concurrent medications affecting electrolytes or QTc (amisulpride carries a dose-dependent QTc warning).
2. **Upper intake safety:** Keep total vitamin D3 intake within clinician-approved limits and avoid exceeding 100 mcg (4,000 IU)/day chronically without supervision.
3. **Timing:** Discuss whether separating amisulpride from a lipid-rich meal taken with vitamin D3 makes sense to preserve consistent amisulpride absorption.
4. **Endocrine surveillance:** Ask the prescriber about monitoring prolactin symptoms and bone health during prolonged low-dose amisulpride therapy, particularly in premenopausal or at-risk patients.

```json
{
  "id": "vitamin_d3_plus_amisulpride_low_dose_dysthymia",
  "pair_a": "Vitamin D3",
  "pair_b": "Amisulpride (Low-Dose, Dysthymia)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Amisulpride (faible dose, dysthymie)",
  "name_en": "Vitamin D3 + Amisulpride (Low-Dose, Dysthymia)",
  "subtitle_fr": "Aucune interaction directe cliniquement significative ; vigilance sur l'horaire des repas et le suivi endocrinien/rénal.",
  "subtitle_en": "No clinically significant direct interaction; practical focus on meal timing and endocrine/renal monitoring.",
  "verdict_fr": "Interaction jugée NEUTRE (sévérité 1/4) aux apports nutritionnels standards de vitamine D3. Aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement majeure n'est démontrée avec l'amisulpride à faible dose (50 mg/j) utilisé dans la dysthymie. Contrairement aux antipsychotiques dépendants du CYP3A4, l'amisulpride est surtout éliminé sous forme inchangée par le rein et échappe à l'induction potentielle du CYP3A4 liée à la vitamine D. En revanche, aucun essai randomisé n'a testé spécifiquement cette association dans la dysthymie : tout usage ou ajustement relève d'une discussion avec le médecin ou le pharmacien.",
  "verdict_en": "Rated NEUTRAL (severity 1/4) at standard nutritional vitamin D3 intakes. No clinically major direct pharmacokinetic or pharmacodynamic interaction is established with low-dose amisulpride (50 mg/day) used in dysthymia. Unlike CYP3A4-dependent antipsychotics, amisulpride is predominantly excreted unchanged via the kidneys and largely bypasses potential vitamin D-mediated CYP3A4 induction. However, no randomized trial has directly tested this exact pair in dysthymia; supplementation or treatment changes should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "L'amisulpride (antagoniste D2/D3 sélectif) présente une biodisponibilité orale d'environ 48 %, une faible liaison protéique (17 %), une demi-vie de ~12 h et une élimination essentiellement rénale sous forme inchangée (Rosenzweig 2002). À la différence d'antipsychotiques métabolisés par le CYP3A4 (aripiprazole, quétiapine), il n'est pas sensible à l'induction enzymatique du CYP3A4 suggérée pour la vitamine D (Gaebler 2022). Bien que l'amisulpride soit substrat de la P-gp (Moons 2011), aucune interférence clinique avec la vitamine D3 n'est démontrée chez l'humain. Deux effets indirects méritent attention : un repas réduit l'AUC de l'amisulpride d'environ 25 % (Schepp 2026), d'où un possible facteur confondant si la vitamine D3 est prise simultanément avec un repas gras ; et un excès chronique de vitamine D3 peut induire hypercalciurie/hypercalcémie et fragiliser la fonction rénale.",
  "mechanism_en": "Amisulpride (selective D2/D3 antagonist) exhibits ~48% oral bioavailability, low plasma protein binding (17%), a ~12 h elimination half-life, and predominantly unchanged renal excretion (Rosenzweig 2002). Unlike CYP3A4-metabolized antipsychotics (aripiprazole, quetiapine), it is largely unaffected by potential vitamin D-mediated CYP3A4 induction (Gaebler 2022). Although amisulpride is a P-glycoprotein substrate (Moons 2011), no clinically relevant human P-gp interaction with vitamin D3 has been demonstrated. Two indirect mechanisms warrant awareness: food intake reduces amisulpride AUC by ~25% (Schepp 2026), creating a timing confound if co-ingested with a fatty meal to absorb vitamin D3; and excessive vitamin D3 intake can cause hypercalciuria/hypercalcemia, indirectly posing renal risk for a renally cleared drug.",
  "clinical_evidence_fr": "Aucun essai randomisé humain n'évalue directement l'ajout de vitamine D3 à l'amisulpride 50 mg/j dans la dysthymie. La méta-analyse de Zangani et al. (2021, 11 ECR, n=2 065) confirme l'efficacité de l'amisulpride 50 mg/j dans la dysthymie (SMD -0,70 vs placebo). Dans une cohorte de schizophrénie (Gaebler 2022, 107 dosages incluant l'amisulpride), l'association négative entre vitamine D et concentrations antipsychotiques était surtout marquée pour l'aripiprazole et la quétiapine (substrats CYP3A4). Sur le versant humeur, une méta-analyse dose-réponse (Ghaemi 2024, 31 ECR, n=24 189) observe une baisse modeste des symptômes dépressifs à court terme (≤24 semaines), qui s'atténue au-delà de 24-52 semaines. Enfin, même à 50 mg/j, l'amisulpride élève nettement la prolactine (Kopecek 2004, p=0,027), un mécanisme associé à une perte minérale osseuse (Meaney 2007), rendant pertinent un statut vitaminique D adéquat.",
  "clinical_evidence_en": "No human randomized trial directly evaluates adding vitamin D3 to amisulpride 50 mg/day for dysthymia. Zangani et al. (2021, 11 RCTs, n=2,065) support low-dose amisulpride (50 mg/day) efficacy versus placebo in dysthymia (SMD -0.70). In an observational schizophrenia cohort (Gaebler 2022, 107 antipsychotic levels including amisulpride), inverse vitamin D-concentration associations were particularly pronounced for CYP3A4 substrates (aripiprazole, quetiapine). For mood alone, a dose-response meta-analysis (Ghaemi 2024, 31 RCTs, n=24,189) reports modest short-term depressive symptom reduction (<=24 weeks) that attenuates beyond 24-52 weeks. Notably, even 50 mg/day amisulpride markedly elevates prolactin (Kopecek 2004, p=0.027), and prolactin-raising antipsychotics (including amisulpride) are linked to lumbar bone mineral density loss (Meaney 2007), making vitamin D sufficiency biologically relevant for bone health.",
  "guidance_fr": "Approche strictement encadrée par le médecin prescripteur ou le pharmacien (aucun conseil posologique individuel). Évoquer un dosage préalable de la 25(OH)D avant toute supplémentation, ainsi qu'un suivi adapté de la calcémie, de la fonction rénale (clairance déterminante pour l'amisulpride) et de la prolactine selon le terrain (risque osseux, notamment chez la femme). Éviter de dépasser la limite supérieure tolérable de l'adulte (100 µg/j, soit 4 000 UI/j, toutes sources confondues selon l'EFSA 2023 et le NIH ODS) sans supervision médicale, afin de prévenir hypercalciurie, hypercalcémie et retentissement rénal ou rythmique (amisulpride associé à un risque dose-dépendant d'allongement du QTc). Discuter de l'horaire de prise : séparer l'amisulpride d'un repas riche en graisses contenant la vitamine D3 peut limiter la baisse d'absorption liée à l'alimentation.",
  "guidance_en": "Strictly physician- or pharmacist-guided (no personal dosing advice). Discuss baseline 25(OH)D testing before starting supplementation, alongside appropriate monitoring of serum calcium, renal function (critical for amisulpride clearance), and prolactin as clinically indicated (especially given bone density concerns in women). Avoid exceeding the adult tolerable upper intake level (100 mcg / 4,000 IU per day from all sources per EFSA 2023 and NIH ODS) without medical supervision to prevent hypercalciuria, hypercalcemia, and secondary renal or cardiac risks (amisulpride carries a dose-dependent QTc prolongation warning). Discuss administration timing with the prescriber or pharmacist: avoiding co-ingestion of amisulpride with a high-fat meal taken for vitamin D3 may help prevent food-related reductions in amisulpride bioavailability.",
  "pmids": [
    "35380747",
    "42531688",
    "12404702",
    "21843066",
    "34727399",
    "15665803",
    "17467954",
    "39552387"
  ],
  "refs": [
    {
      "label": "Gaebler et al. (2022) - Br J Clin Pharmacol: Vitamin D & antipsychotic exposure (PMID 35380747)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35380747/"
    },
    {
      "label": "Schepp et al. (2026) - Psychiatry Res: Nutritional factors & antipsychotic PK (PMID 42531688)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42531688/"
    },
    {
      "label": "Rosenzweig et al. (2002) - Hum Psychopharmacol: Amisulpride PK/PD review (PMID 12404702)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12404702/"
    },
    {
      "label": "Zangani et al. (2021) - Hum Psychopharmacol: Amisulpride in dysthymia meta-analysis (PMID 34727399)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34727399/"
    },
    {
      "label": "Kopecek et al. (2004) - Neuro Endocrinol Lett: Low-dose amisulpride prolactin (PMID 15665803)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15665803/"
    },
    {
      "label": "NIH ODS - Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```