<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_picotamide | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Picotamide (OTC × Rx)

**Classification:** `NEUTRAL` (Severity: **1 / 4** — no clinically significant interaction established)

### 1. Direct Human Evidence
Live NCBI PubMed screening (`("vitamin D"[tiab] OR cholecalciferol[tiab]) AND picotamide[tiab]`) and Europe PMC title/abstract search returned **0 direct hits**. No human clinical trials, pharmacokinetic studies, or case reports evaluate co-administration of vitamin D3 (cholecalciferol) and picotamide.

### 2. Pharmacokinetic (PK) Assessment
- **Vitamin D3 (cholecalciferol):** Fat-soluble secosteroid undergoing sequential hepatic and renal hydroxylation, with catabolism involving CYP3A4 alongside vitamin D hydroxylases. Active vitamin D metabolites can modulate CYP3A4 via the vitamin D receptor (VDR). In a systematic review of 109 human reports, Robien et al. (2013, *Nutr Clin Pract*, PMID 23307906) noted predominantly low-grade (class C/D) evidence, flagging CYP3A4 substrates (e.g., atorvastatin) and thiazide plus calcium/vitamin D hypercalcemia risk in older or renally impaired patients.
- **Picotamide:** Oral non-prostanoid antiplatelet agent acting as a dual thromboxane A2 (TXA2) synthase inhibitor and TXA2/TP receptor antagonist (PMID 17583179). Published modern human CYP/UGT/P-gp interaction profiling is sparse; no clinical data identify picotamide as a strong CYP3A4 inhibitor, inducer, or sensitive substrate, or as interfering with fat-soluble vitamin absorption.
- **PK conclusion:** No established metabolic, transporter, or absorption interaction, though limited modern DDI characterization of picotamide precludes ruling out minor unstudied CYP-mediated effects.

### 3. Pharmacodynamic (PD) & Clinical Context
- **Picotamide efficacy and bleeding profile:**
  - **ADEP** (PMID 8491012; *Circulation* 1993): 2,304 PVD patients randomized to picotamide 300 mg t.i.d. vs placebo for 18 months showed borderline ITT event reduction (18.9%, p = 0.056) and 23% reduction on-treatment (p = 0.029).
  - **DAVID** (PMID 15474700; *Eur Heart J* 2004): 1,209 adults (40–75 y) with T2D and PAD randomized to picotamide 600 mg b.i.d. vs aspirin 320 mg o.d. for 24 months showed lower 2-year overall mortality (3.0% vs 5.5%; RR 0.55, 95% CI 0.31–0.98); combined mortality/morbidity was non-significant (43 [7.1%] vs 53 [8.7%] events).
  - **PAD network meta-analysis** (PMID 26274912; *PLoS One* 2015): Across 49 RCTs (34,518 patients, 88,358 person-years), picotamide did not significantly reduce MACE vs placebo and was not linked to significantly elevated severe bleeding (unlike ticlopidine, vorapaxar, or clopidogrel plus aspirin).
  - Picotamide preserves endothelial PGI2 synthesis and reduces microalbuminuria and carotid plaque growth in diabetes (PMID 17583179).
- **Vitamin D3 and platelet reactivity:**
  - In a T2D randomized trial (PMID 37721213; *Can J Physiol Pharmacol* 2023), 3 months of oral vitamin D3 (4,000 IU/d or 50,000 IU/wk) or single parenteral 300,000 IU lowered NF-κB, platelet aggregation, and platelet calcium (oral > single parenteral); no bleeding events were mentioned in the abstract.
  - In 440 diabetic patients enrolled on DAPT post-ACS/PCI (PMID 31176855; *Vascul Pharmacol* 2019; 31 excluded on chronic vitamin D), severe deficiency (<9.4 ng/mL) associated with higher ADP-antagonist HRPR (40.2% vs 25.5%; adj OR 1.76, 95% CI 1.04–2.98, p = 0.036; new ADP antagonists adj OR 3.12, p = 0.009), **not** aspirin/TXA2-pathway HRPR (3.4% vs 2.1%, p = 0.44; adj OR 1.16, 95% CI 0.60–2.26).
  - In 427 ACS-PCI patients (PMID 40315949; *Eur J Pharmacol* 2025), lowest 25(OH)D quartile (<16.45 ng/mL) independently associated with HRPR (adj OR 4.21, 95% CI 1.74–10.15, p = 0.001), with rat data implicating VDR/Akt signaling.
- **PD conclusion:** Neither antiplatelet synergy (note lack of aspirin/TXA2 association in PMID 31176855) nor clinically meaningful additive bleeding risk is established.

### 4. Clinical Guidance (Physician/Pharmacist Discussion Only)
Because picotamide is a prescription (Rx) antiplatelet agent, confirm any initiation, adjustment, or cessation of vitamin D3 with the prescribing physician or pharmacist. No empirical dose spacing or adjustment is warranted by current evidence. Disclose high-dose vitamin D3, concurrent calcium supplements, or thiazide diuretics (hypercalcemia risk in older or renally impaired adults), and report any unusual bruising or bleeding.

```json
{
  "id": "vitamin_d3_plus_picotamide",
  "pair_a": "Vitamin D3",
  "pair_b": "Picotamide",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Picotamide",
  "name_en": "Vitamin D3 + Picotamide",
  "subtitle_fr": "Aucune interaction clinique directe documentée ; données pharmacocinétiques humaines limitées pour le picotamide — avis médical recommandé.",
  "subtitle_en": "No documented direct clinical interaction; limited modern human PK data for picotamide — physician or pharmacist review advised.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement pertinente n'est documentée entre la vitamine D3 (cholécalciférol) et le picotamide. Aucune étude clinique humaine ni aucun rapport de cas n'évalue directement cette association. Aucune synergie antiagrégante prouvée ni aucun surrisque hémorragique additif ne sont établis aux apports nutritionnels usuels. Compte tenu du statut Rx du picotamide et du peu de données modernes sur son métabolisme CYP/transporteurs, la validation par le médecin prescripteur ou le pharmacien reste la règle avant tout ajout ou forte dose de vitamine D3.",
  "verdict_en": "No clinically relevant pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and picotamide. No human clinical trials, pharmacokinetic studies, or case reports directly evaluate this pair. There is no proven antiplatelet synergy and no established additive bleeding risk at usual nutritional intakes. Because picotamide is a prescription (Rx) antiplatelet drug with sparse modern CYP/transporter interaction data, review with the prescribing physician or pharmacist remains mandatory before initiating or escalating vitamin D3 supplementation.",
  "mechanism_fr": "Le picotamide exerce une double action anti-thromboxane (inhibition de la thromboxane A2 synthase et antagonisme du récepteur TP), tout en préservant la prostacycline endothéliale (PGI2). La vitamine D3 est hydroxylée par des cytochromes hépatiques et rénaux puis catabolisée notamment via CYP3A4 ; sa forme active module aussi CYP3A4 via le récepteur VDR. Aucune donnée humaine ne montre que le picotamide inhibe ou induit significativement le métabolisme de la vitamine D3, ni que celle-ci modifie l'exposition plasmatique du picotamide. Sur le plan pharmacodynamique, la carence sévère en vitamine D est associée à une hyperréactivité plaquettaire (voie VDR/Akt) et sa correction réduit modestement l'agrégation plaquettaire dans le diabète de type 2, mais sans lien démontré avec la voie aspirine/thromboxane dans la cohorte DAPT.",
  "mechanism_en": "Picotamide exerts dual anti-thromboxane activity (thromboxane A2 synthase inhibition plus TP receptor antagonism) while sparing endothelial prostacyclin (PGI2) synthesis. Vitamin D3 undergoes hepatic and renal hydroxylation and is partly catabolized via CYP3A4; its active metabolite can also modulate CYP3A4 expression via the nuclear vitamin D receptor (VDR). No human evidence shows that picotamide meaningfully inhibits or induces vitamin D3 metabolic enzymes, nor that vitamin D3 alters picotamide systemic exposure or absorption. Pharmacodynamically, severe vitamin D deficiency correlates with heightened platelet reactivity (VDR/Akt signaling) and repletion modestly lowers platelet aggregation in type 2 diabetes, yet vitamin D status showed no link with aspirin/thromboxane-pathway residual platelet reactivity in diabetic DAPT patients.",
  "clinical_evidence_fr": "PubMed ne retrouve aucune étude humaine évaluant vitamine D3 + picotamide (0 résultat direct). Les données proviennent de chaque agent séparément. Pour le picotamide, ADEP (n=2 304, AOMI, 300 mg 3×/j) montre une baisse limite en intention de traiter (-18,9 %, p=0,056) ; DAVID (n=1 209, DT2 + AOMI, 600 mg 2×/j vs aspirine 320 mg/j) réduit la mortalité à 2 ans (3,0 % vs 5,5 %, RR 0,55). Une méta-analyse en réseau (49 essais, 34 518 patients) ne retrouve ni baisse des MACE ni excès d'hémorragies sévères avec le picotamide. Côté vitamine D3, un essai dans le DT2 (4 000 UI/j, 50 000 UI/sem ou 300 000 UI IM) réduit l'agrégation et le calcium intraplaquettaires (aucun saignement mentionné). Les cohortes PCI/DAPT relient un 25(OH)D bas à la réactivité résiduelle ADP (ORa 1,76–4,21), mais pas à la voie aspirine (p=0,44). Robien et al. (109 études) soulignent la faible qualité globale des données d'interactions.",
  "clinical_evidence_en": "PubMed identifies zero human studies of vitamin D3 plus picotamide, so evidence is extrapolated per agent. For picotamide, ADEP (n=2,304 PAD, 300 mg t.i.d.) showed borderline ITT event reduction (18.9%, p=0.056); DAVID (n=1,209 T2D + PAD, 600 mg b.i.d. vs aspirin 320 mg/d) lowered 2-year mortality (3.0% vs 5.5%, RR 0.55). A 49-RCT network meta-analysis (34,518 PAD patients) found no significant MACE reduction or excess severe bleeding with picotamide. For vitamin D3, a T2D trial (4,000 IU/d, 50,000 IU/wk, or 300,000 IU parenteral) reduced NF-κB, platelet aggregation, and platelet calcium (no bleeding reported in abstract). PCI/DAPT cohorts link low 25(OH)D to ADP-pathway HRPR (adj OR 1.76–4.21), not aspirin HRPR (p=0.44). Robien et al. (109 reports) note overall low-grade drug–vitamin D interaction evidence.",
  "guidance_fr": "Approche réservée au dialogue médical (traitement Rx) : avant de débuter, modifier ou arrêter une supplémentation en vitamine D3 pendant un traitement par picotamide, demandez l'avis du médecin prescripteur ou du pharmacien. Ne modifiez jamais la prise du picotamide sans prescription. Aucun espacement horaire ni ajustement posologique spécifique n'est établi par les données actuelles. Signalez toute supplémentation à forte dose, tout apport associé de calcium ou de diurétique thiazidique (risque d'hypercalcémie chez le sujet âgé ou insuffisant rénal), ainsi que tout saignement inhabituel (hématomes, épistaxis, selles noires). En cas de déficit documenté en 25(OH)D, un suivi biologique adapté relève du clinicien.",
  "guidance_en": "Physician/pharmacist discussion only (Rx therapy): consult the prescribing physician or pharmacist before starting, changing, or stopping vitamin D3 while taking picotamide. Never alter or discontinue prescribed picotamide independently. Current evidence does not support specific dose spacing or empirical dose adjustments. Disclose any high-dose vitamin D3 regimens, concurrent calcium supplements, or thiazide diuretics (hypercalcemia risk in older adults or those with renal impairment), and report any unusual bruising or bleeding (epistaxis, melena, prolonged oozing). If 25(OH)D deficiency is confirmed, appropriate laboratory follow-up should be directed by the treating clinician.",
  "pmids": [
    "15474700",
    "8491012",
    "17583179",
    "26274912",
    "37721213",
    "31176855",
    "40315949",
    "23307906"
  ],
  "refs": [
    {
      "label": "PubMed — DAVID Trial: Picotamide vs Aspirin in T2D/PAD (PMID 15474700)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15474700/"
    },
    {
      "label": "PubMed — Picotamide Pharmacology Review (PMID 17583179)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17583179/"
    },
    {
      "label": "PubMed — Antiplatelet Network Meta-Analysis in PAD (PMID 26274912)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26274912/"
    },
    {
      "label": "PubMed — Vitamin D3 & Platelet Aggregation RCT in T2D (PMID 37721213)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37721213/"
    },
    {
      "label": "PubMed — Drug-Vitamin D Interactions Systematic Review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "PubChem — Picotamide Compound Summary",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Picotamide"
    }
  ]
}
```