<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_auranofin | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Assessment: Vitamin D3 + Auranofin (OTC × Rx)

**Classification:** `NEUTRAL` — **Severity:** `1 / 4` (no established direct human interaction)

Standard interaction references, FDA DailyMed labeling for Ridaura (auranofin), and the NIH ODS Vitamin D Health Professional Fact Sheet report **no clinically significant direct pharmacokinetic (PK) or pharmacodynamic (PD) interaction** between cholecalciferol (vitamin D3) and oral gold (auranofin). Because auranofin is a prescription DMARD with hematologic, renal, and gastrointestinal warnings, any concomitant supplement belongs strictly in a discussion with the prescribing physician, rheumatologist, or pharmacist.

### 1. Pharmacokinetic Evaluation
- **Vitamin D3 pathways:** Lipid-dependent intestinal absorption, hepatic 25-hydroxylation (primarily CYP2R1), renal/extra-renal 1α-hydroxylation (CYP27B1) to 1,25(OH)2D3, and catabolism via CYP24A1 (review: PMID `32911795`).
- **Auranofin profile:** Oral capsules (3 mg, ~29% gold) show ~25% absorption, rapid conversion to protein-bound gold species (plasma terminal half-life ~17–22 days), and predominantly fecal recovery of the total oral dose (~95% in early pharmacology data, PMID `6442062`), whereas ~60% of *absorbed* gold is eliminated renally.
- **CYP450 / P-gp / chelation:** Official labeling does not identify auranofin as a clinically relevant CYP450 (e.g., CYP3A4) or P-gp modulator. Related gold(I) mixed-ligand complexes benchmarked against auranofin showed no perturbation of CYP1A1, CYP1A2, or CYP3A4 expression or AhR/GR signaling in human hepatocytes/HepG2 (PMID `24157406`). No direct chelation with cholecalciferol is established. *(Pre-fetched PMID `17691586` tested iron(III)-hydroxide polymaltose uptake in rats separately exposed to auranofin or calcium phosphate + vitamin D3, not a direct pair interaction.)*

### 2. Indirect Clinical & Safety Considerations
- **Diarrhea / rapid gut transit:** Diarrhea occurs in up to 47% of auranofin patients and is a boxed-warning sign when persistent. In six RA patients with auranofin-induced diarrhea, whole-gut transit fell to ≤50% of control in five patients with doubled fecal weight and normal rectal biopsies (PMID `3081411`). Persistent diarrhea could theoretically lower fat-soluble vitamin D3 absorption.
- **Renal & hepatic surveillance:** Mandatory auranofin monitoring covers proteinuria, hematuria, cytopenias, and liver enzymes (PMID `3298922`; FDA label). Nephrotic proteinuria or declining renal function can impair vitamin D homeostasis (vitamin D-binding protein loss, reduced 1α-hydroxylation) and raise hypercalcemia sensitivity if high-dose vitamin D or calcium is co-used. Oral gold carries a low rate of mild serum enzyme elevations without established severe DILI synergy with nutritional vitamin D3.

### 3. Human Clinical Evidence vs. Preclinical Data
- **RA cohort (PMID `3621843`):** In 102 RA patients on gold salts, penicillamine, or glucocorticoids, mean serum 25(OH)D3 was lower than controls across groups (attributed to reduced sun exposure/functional class), while 1,25(OH)2D remained preserved in the gold group.
- **Phase 2 TB trial (PMID `33740465`, NCT02968927):** Tested auranofin and ergocalciferol (D2) in **separate** adjunctive arms, not combined. Neither improved FEV1 recovery; serious auranofin-attributable events included life-threatening thrombocytopenia and fatal intra-abdominal sepsis.
- **Preclinical PD signal (PMID `18500361`):** In HL-60 acute promyelocytic leukemia cells, auranofin enhanced differentiation induced by *active* 1,25(OH)2D3 (calcitriol) via histone acetylation at `p21` promoters. This in vitro finding provides no basis for human clinical synergy claims. *(Pre-fetched PMID `26931618` is a general dendritic-cell review without pair-specific data.)*

### 4. Prescriber & Pharmacist Discussion Points
No personal dosing advice applies. Any patient taking or prescribed auranofin should discuss vitamin D3 with their physician or pharmacist: review full supplement labels (added calcium, minerals, botanicals), promptly report persistent diarrhea, keep mandatory auranofin lab monitoring (CBC, urinalysis/protein, liver enzymes), and evaluate whether serum 25(OH)D testing is clinically warranted.

```json
{
  "id": "vitamin_d3_plus_auranofin",
  "pair_a": "Vitamin D3",
  "pair_b": "Auranofin",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Auranofine",
  "name_en": "Vitamin D3 + Auranofin",
  "subtitle_fr": "Aucune interaction clinique directe établie ; suivi digestif et rénal usuel de l'auranofine à discuter",
  "subtitle_en": "No established direct clinical interaction; discuss routine auranofin GI and renal monitoring",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'est établie chez l'humain entre la vitamine D3 (cholécalciférol) et l'auranofine (sel d'or oral). L'association est classée NEUTRE (sévérité 1/4) dans les référentiels standards. Des effets indirects théoriques méritent toutefois une discussion avec le médecin ou le pharmacien : la diarrhée fréquente sous auranofine peut limiter l'absorption des vitamines liposolubles, et l'apparition d'une protéinurie ou d'une atteinte rénale impose un suivi spécialisé. Aucune synergie thérapeutique clinique n'est démontrée.",
  "verdict_en": "No clinically significant pharmacokinetic or pharmacodynamic interaction is established in humans between vitamin D3 (cholecalciferol) and auranofin (oral gold DMARD). The pair is classified as NEUTRAL (severity 1/4) in standard interaction references. Indirect clinical considerations still merit physician or pharmacist review: auranofin-induced diarrhea can theoretically impair absorption of fat-soluble vitamins, and proteinuria or renal decline requires specialist monitoring. No human clinical therapeutic synergy has been demonstrated.",
  "mechanism_fr": "Les voies métaboliques ne se chevauchent pas de façon cliniquement établie. La vitamine D3 subit une absorption lipidique intestinale, une 25-hydroxylation hépatique (notamment CYP2R1), une activation en 1,25(OH)2D3 par la CYP27B1 (rénale et immunitaire) et un catabolisme via CYP24A1. L'auranofine est partiellement absorbée (~25 %), rapidement métabolisée en espèces auriques liées aux protéines, sans induction ni inhibition documentée des CYP450 ou de la P-gp sur le RCP FDA. Des complexes d'or(I) apparentés n'ont pas altéré CYP1A1/1A2/CYP3A4 ni AhR/GR in vitro. L'auranofine accélère toutefois nettement le transit intestinal (diarrhée fréquente) et comporte un risque rénal (protéinurie). En laboratoire, l'auranofine accroît l'acétylation des histones (p21) avec le calcitriol actif sur des cellules leucémiques HL-60.",
  "mechanism_en": "Metabolic pathways show no established clinically relevant overlap. Vitamin D3 undergoes lipid-dependent intestinal absorption, hepatic 25-hydroxylation (mainly CYP2R1), renal and immune activation to 1,25(OH)2D3 via CYP27B1, and catabolism by CYP24A1. Auranofin is only partially absorbed (~25%) and rapidly biotransformed into protein-bound gold metabolites, with no documented CYP450 or P-gp inhibition/induction in FDA labeling. Structurally related gold(I) complexes showed no perturbation of CYP1A1/1A2/CYP3A4 or AhR/GR signaling in human hepatocytes. Indirectly, auranofin markedly accelerates gut transit (frequent diarrhea) and carries renal toxicity risks (proteinuria) that can disturb vitamin D homeostasis. In vitro only, auranofin enhanced histone acetylation (p21) with active calcitriol in HL-60 leukemia cells.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a évalué l'administration conjointe de vitamine D3 et d'auranofine pour mesurer une interaction pharmacocinétique ou une synergie clinique. Dans une cohorte de 102 patients atteints de polyarthrite rhumatoïde (Clin Rheumatol, 1987), les taux sériques de 25(OH)D3 étaient abaissés sous sels d'or, pénicillamine et corticoïdes (attribué au manque d'exposition solaire/activité), mais le 1,25(OH)2D restait préservé sous sels d'or. L'essai de phase 2 NCT02968927 dans la tuberculose (Lancet Respir Med, 2021) a testé l'auranofine et l'ergocalciférol (D2) dans des bras séparés, pas en association, avec des événements graves sous auranofine (thrombopénie, sepsis) sans gain de VEMS. La synergie histone/différenciation décrite avec le 1,25(OH)2D3 (Br J Pharmacol, 2008) reste strictement in vitro.",
  "clinical_evidence_en": "No human clinical trial has evaluated co-administered vitamin D3 and auranofin to test pharmacokinetic interaction or clinical synergy. In an observational cohort of 102 rheumatoid arthritis patients (Clin Rheumatol, 1987), serum 25(OH)D3 was lower across gold salt, penicillamine, and glucocorticoid groups (attributed to reduced sun exposure/disease activity), while 1,25(OH)2D remained preserved in the gold group. The phase 2 tuberculosis trial NCT02968927 (Lancet Respir Med, 2021) evaluated auranofin and ergocalciferol (D2) in separate adjunctive arms rather than combined, noting serious auranofin adverse events (thrombocytopenia, fatal intra-abdominal sepsis) without FEV1 benefit. Histone acetylation and differentiation synergy with active 1,25(OH)2D3 (Br J Pharmacol, 2008) remains strictly in vitro.",
  "guidance_fr": "L'auranofine étant un traitement de fond sur ordonnance à marge de sécurité surveillée (risques hématologiques, rénaux, digestifs), toute supplémentation en vitamine D3 ou arrêt de produit doit être discuté au préalable avec le rhumatologue, le médecin prescripteur ou le pharmacien. Points de discussion utiles : vérifier la composition complète des compléments (calcium, minéraux ou plantes ajoutés), signaler sans délai une diarrhée persistante (qui peut être un signe de toxicité aurique et réduire l'absorption lipidique), et maintenir le suivi biologique obligatoire de l'auranofine (NFS, protéinurie, hématurie, fonction hépatique) ainsi que l'évaluation éventuelle du statut en 25(OH)D selon le contexte clinique. Ne jamais extrapoler les données précliniques oncologiques.",
  "guidance_en": "Because auranofin is a prescription DMARD requiring structured safety monitoring (hematologic, renal, and gastrointestinal risks), any decision to start, continue, or adjust vitamin D3 supplements should be discussed with the prescribing physician, rheumatologist, or pharmacist. Key topics to raise: review full supplement labels for co-formulated ingredients (such as calcium, minerals, or botanicals), promptly report persistent diarrhea (a boxed-warning sign of potential gold toxicity that may also impair fat-soluble absorption), and keep mandatory auranofin laboratory surveillance (CBC, proteinuria, hematuria, liver function) alongside any clinically indicated 25(OH)D assessment. Do not extrapolate preclinical leukemia cell data to patient care.",
  "pmids": [
    "18500361",
    "3621843",
    "33740465",
    "3081411",
    "3298922",
    "6442062",
    "24157406",
    "32911795"
  ],
  "refs": [
    {
      "label": "FDA DailyMed Label — Ridaura (auranofin)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=43ba3de1-ab2e-06f6-e054-00144ff8d46c"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "Br J Pharmacol (2008) — Auranofin + 1,25(OH)2D3 in HL-60 cells (PMID 18500361)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18500361/"
    },
    {
      "label": "Clin Rheumatol (1987) — Vitamin D metabolites in RA incl. gold salts (PMID 3621843)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3621843/"
    },
    {
      "label": "Lancet Respir Med (2021) — Phase 2 TB HDT trial, separate arms (PMID 33740465)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33740465/"
    },
    {
      "label": "Gut (1986) — Investigation of auranofin-induced diarrhoea (PMID 3081411)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3081411/"
    }
  ]
}
```