<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pramipexole | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Pramipexole (OTC×Rx)

**Overall Classification:** `NEUTRAL` (Severity: `1/4`)  
**Clinical Summary:** No direct pharmacokinetic (PK) or pharmacodynamic (PD) interaction is documented between vitamin D3 (cholecalciferol) and pramipexole in official prescribing information or peer-reviewed literature. Existing evidence supports compatibility at usual supplemental intakes, with physician/pharmacist oversight focused on renal function and avoiding chronic vitamin D3 excess.

---

### 1. Pharmacokinetic Profile & Mechanism Evaluation

| Pathway | Vitamin D3 (Cholecalciferol) | Pramipexole (D2/D3 Agonist) | Interaction Risk |
| :--- | :--- | :--- | :--- |
| **Absorption** | Lipophilic; micellar lipid absorption in small intestine | Hydrophilic weak base; bioavailability >90%; hOCT3/possible hOCT2 (`PMID 20496886`) | None (no chelation or shared carrier competition) |
| **Protein Binding** | Vitamin D-binding protein (DBP) / albumin | Low (<15% per FDA label) | None (displacement unlikely) |
| **Hepatic Metabolism** | Hepatic 25-hydroxylation & 24-hydroxylase catabolism (`PMID 30294301`) | Minimal (<10% metabolized; negligible CYP1A2/2C9/2C19/2D6/3A4 role) | None clinically relevant |
| **Renal Elimination** | Urinary excretion of polar metabolites | ~90% unchanged via GFR + active tubular secretion via **OCT2** (basolateral, Kt = 15.4 µM) and **MATE1/MATE2-K** (apical) (`PMID 20496886`, `PMID 26360835`) | None at standard doses; indirect risk only with hypercalcemic nephropathy |

- Classic pramipexole PK interactions involve **OCT2/MATE inhibitors** such as cimetidine (decreasing renal clearance / increasing pramipexole AUC ~50% per FDA labeling) and reduced glomerular filtration.
- Age and renal function markedly alter pramipexole exposure: in a real-world Parkinson's disease cohort (n = 91 on pramipexole, `PMID 30446407`), the median concentration-to-dose ratio (C/D) was **68% higher in patients >65 years** vs ≤65 years (158 vs 94, p < 0.001).

---

### 2. Pharmacodynamic Overlap & Clinical Evidence

- **No direct PD conflict:** Pramipexole is a selective non-ergot D2/D3 dopamine agonist (`PMID 21892895`) with very low affinity for 5-HT2A/2B and D1 receptors. Vitamin D3 does not introduce additive CNS depression, hypotension, dopaminergic antagonism, serotonergic toxicity, QT prolongation, or bleeding risk.
- **No direct pair co-administration RCT:** No published human trial directly tested vitamin D3 + pramipexole as an interacting or synergistic pair.
- **Restless Legs Syndrome (RLS) context (`PMID 40063620`):** A 2025 systematic review and meta-analysis (59 observational studies + 4 RCTs, Xu et al.) found lower serum vitamin D in primary (p = 0.009) and secondary (p = 0.003) RLS, **yet oral vitamin D supplementation did not significantly improve primary RLS symptoms (p = 0.05)**. Pramipexole appeared solely as a comparator against vitamin C (equivalent to 0.18 mg pramipexole, p = 0.81), not co-administered with vitamin D3.
- **Parkinson's Disease (PD) context (`PMID 23485413`):** A 12-month double-blind RCT (Suzuki et al., 2013, n = 114; vitamin D3 1,200 IU/day vs placebo) reported short-term prevention of modified Hoehn & Yahr stage deterioration vs placebo (p = 0.005), modified by VDR *FokI* genotype (TT/CT subgroups). This supports addressing vitamin D deficiency broadly in PD, not a specific pharmacologic synergy with pramipexole.

---

### 3. Indirect Safety Caveat (Excess Vitamin D3 & Renal Function)

- Both the **EFSA NDA Panel (2023, `PMID 37560437`)** and **NIH ODS** maintain the adult tolerable upper intake level (UL) for vitamin D at **100 µg/day (4,000 IU/day)** from all sources combined (EFSA based the UL on persistent hypercalciuria, LOAEL 250 µg/day, uncertainty factor 2.5).
- Chronic supraphysiologic vitamin D3 toxicity (hallmark serum 25(OH)D >150 ng/mL / 375 nmol/L, `PMID 30294301`) causes hypercalcemia, dehydration, and potential renal injury, which could theoretically reduce GFR and impair renal clearance of pramipexole.

---

### 4. Practical Discussion Points (Physician / Pharmacist Only)

- Review any vitamin D3 supplement and 25(OH)D monitoring with the prescribing physician or pharmacist rather than self-initiating high-dose regimens.
- Maintain extra clinical vigilance in adults >65 years or with renal impairment, where pramipexole exposure is inherently elevated.
- Report symptoms of hypercalcemia or heightened dopaminergic exposure (nausea, vomiting, polydipsia, polyuria, confusion, unusual somnolence) promptly for medical evaluation.

```json
{
  "id": "vitamin_d3_plus_pramipexole",
  "pair_a": "Vitamin D3",
  "pair_b": "Pramipexole",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pramipexole",
  "name_en": "Vitamin D3 + Pramipexole",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe connue ; vigilance rénale indirecte uniquement en cas d'excès de vitamine D3.",
  "subtitle_en": "No known direct pharmacokinetic or pharmacodynamic interaction; indirect renal caution only with excessive vitamin D3 intake.",
  "verdict_fr": "NEUTRE (sévérité 1/4) — Aucune interaction directe établie entre la vitamine D3 (cholécalciférol) et le pramipexole aux apports nutritionnels ou suppléments usuels. Les deux molécules empruntent des voies d'absorption, de liaison protéique, de métabolisme et d'élimination distinctes, sans chevauchement pharmacodynamique connu (pas de sédation additive, ni d'antagonisme dopaminergique, ni de risque hémorragique ou sérotoninergique). Aucun essai clinique direct ne démontre toutefois une synergie spécifique de l'association. Comme pour tout traitement sur ordonnance, l'ajout d'un complément relève d'une validation avec le médecin ou le pharmacien.",
  "verdict_en": "NEUTRAL (severity 1/4) — No direct interaction is established between vitamin D3 (cholecalciferol) and pramipexole at usual dietary or supplemental intakes. The two agents rely on distinct absorption, plasma-binding, metabolic, and elimination pathways, with no known pharmacodynamic overlap (no additive sedation, dopaminergic antagonism, bleeding, or serotonergic risk). However, no direct clinical trial demonstrates specific therapeutic synergy for the combination itself. As with any prescription medication, adding a supplement warrants discussion with a physician or pharmacist.",
  "mechanism_fr": "Le pramipexole est un agoniste dopaminergique D2/D3 non ergoté, hydrophile et faiblement basique (biodisponibilité >90 %, liaison protéique <15 %, métabolisme hépatique CYP <10 %). Environ 90 % sont éliminés sous forme inchangée dans les urines par filtration glomérulaire et sécrétion tubulaire active via OCT2 (captation basolatérale, Kt = 15,4 µM) puis MATE1/MATE2-K (efflux apical), d'où les interactions classiques avec la cimétidine. La vitamine D3 est une prohormone liposoluble métabolisée dans le foie et les reins (catabolisme par la 24-hydroxylase), sans chélation intestinale commune ni inhibition connue d'OCT2/MATE. Seule une intoxication chronique sévère à la vitamine D3 (hypercalcémie, hypercalciurie, atteinte rénale) pourrait indirectement réduire la clairance rénale du pramipexole.",
  "mechanism_en": "Pramipexole is a hydrophilic, weakly basic non-ergot D2/D3 dopamine agonist (>90% oral bioavailability, <15% protein binding, <10% hepatic CYP metabolism). Roughly 90% is excreted unchanged in urine via glomerular filtration and active tubular secretion mediated by basolateral OCT2 (Kt = 15.4 µM) and apical MATE1/MATE2-K, explaining classic interactions with inhibitors such as cimetidine. Vitamin D3 is a fat-soluble prohormone metabolized hepatically and renally (24-hydroxylase catabolism), with no shared intestinal chelation and no known OCT2/MATE inhibition. Only severe chronic vitamin D3 toxicity causing hypercalcemia, hypercalciuria, or renal injury could indirectly impair pramipexole renal clearance.",
  "clinical_evidence_fr": "Aucun essai contrôlé randomisé ni aucune monographie officielle ne rapporte d'interaction clinique directe entre vitamine D3 et pramipexole. Les études portent sur les pathologies traitées par pramipexole : dans le syndrome des jambes sans repos (SJSR), une méta-analyse 2025 (59 études + 4 ECR, Xu et al.) observe une vitamine D sérique plus basse (p = 0,009 primaire ; p = 0,003 secondaire) mais aucune amélioration significative du SJSR primaire sous vitamine D (p = 0,05) ; le pramipexole y était comparateur de la vitamine C, non co-administré à la D3. Dans la maladie de Parkinson, un ECR (Suzuki et al., 2013, n = 114, 1 200 UI/j sur 12 mois) a rapporté une stabilisation à court terme du stade Hoehn et Yahr versus placebo (p = 0,005, sous-groupes VDR FokI TT/CT), sans tester d'interaction spécifique avec le pramipexole.",
  "clinical_evidence_en": "No randomized controlled trial or official prescribing label reports a direct clinical interaction between vitamin D3 and pramipexole. Existing clinical data examine the underlying indications: in restless legs syndrome (RLS), a 2025 meta-analysis (59 studies + 4 RCTs, Xu et al.) found lower serum vitamin D in primary (p = 0.009) and secondary (p = 0.003) RLS, yet vitamin D supplementation did not significantly improve primary RLS (p = 0.05); pramipexole served only as a comparator against vitamin C, not co-administered with D3. In Parkinson's disease, a 12-month RCT (Suzuki et al., 2013, n = 114, 1,200 IU/day) reported short-term stabilization of Hoehn & Yahr stage vs placebo (p = 0.005, VDR FokI TT/CT subgroups), without testing a pramipexole-specific interaction.",
  "guidance_fr": "Discuter systématiquement de tout apport en vitamine D3 avec le médecin prescripteur ou le pharmacien dans le cadre du suivi du traitement par pramipexole, notamment en cas d'insuffisance rénale ou chez les sujets >65 ans (rapport concentration/dose du pramipexole ~68 % plus élevé vs ≤65 ans). Ne pas dépasser sans encadrement médical la limite supérieure de sécurité adulte fixée à 100 µg/j (4 000 UI/j, toutes sources confondues) par l'EFSA (2023) et le NIH ODS, afin d'éviter hypercalciurie, hypercalcémie et retentissement rénal pouvant majorer l'exposition au pramipexole. Consulter en cas de nausées, vomissements, soif excessive, polyurie, confusion ou somnolence inhabituelle. Aucun ajustement posologique personnel sans avis médical.",
  "guidance_en": "Discuss any vitamin D3 supplementation with the prescribing physician or pharmacist when taking pramipexole, especially with renal impairment or age >65 years (where pramipexole concentration-to-dose ratios are ~68% higher). Avoid exceeding the adult tolerable upper intake level of 100 µg/day (4,000 IU/day from all sources) set by EFSA (2023) and NIH ODS without medical supervision, to prevent hypercalciuria, hypercalcemia, and renal injury that could indirectly raise pramipexole exposure. Seek medical review for nausea, vomiting, excessive thirst, polyuria, confusion, or unusual somnolence. Never alter prescription dosing or initiate high-dose regimens without clinician guidance.",
  "pmids": [
    "40063620",
    "20496886",
    "26360835",
    "30446407",
    "21892895",
    "23485413",
    "30294301",
    "37560437"
  ],
  "refs": [
    {
      "label": "Xu et al., PLoS One 2025 — Vitamins in RLS pathogenesis & treatment (meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40063620/"
    },
    {
      "label": "Knop et al., Eur J Pharm Sci 2015 — Renal tubular secretion of pramipexole (OCT2/MATE)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26360835/"
    },
    {
      "label": "Suzuki et al., Am J Clin Nutr 2013 — Vitamin D3 RCT in Parkinson disease",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23485413/"
    },
    {
      "label": "EFSA NDA Panel, EFSA J 2023 — Tolerable upper intake level for vitamin D (100 ug/day)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "DailyMed (NLM) — Pramipexole FDA Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?labeltype=human&query=pramipexole"
    }
  ]
}
```