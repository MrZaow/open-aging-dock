<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_teprenone_geranylgeranylacetone_gga | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Summary
No human clinical trials, pharmacokinetic (PK) drug-drug interaction (DDI) studies, or pharmacovigilance reports evaluate the combination of **Vitamin D3 (cholecalciferol)** and **Teprenone (geranylgeranylacetone, GGA)**. Overall classification is **NEUTRAL (severity 1/4)**: no established clinical harm, competing metabolic toxicity, or proven human synergy exists, with physician/pharmacist review framed strictly because teprenone is an Rx/regulated mucosal protectant outside parts of Asia.

### Physicochemical & Pharmacokinetic Assessment
- **Absorption / lipophilicity:** Both agents are highly lipophilic small molecules — **teprenone** (PubChem CID 5282199; C23H38O, MW 330.5, **XLogP 7.4**, TPSA 17.1 Å², 3:2 5E/5Z isomer mixture) and **cholecalciferol** (PubChem CID 5280795; C27H44O, MW 384.6, **XLogP 7.9**, TPSA 20.2 Å²). In 20 healthy volunteers given a single 50 mg teprenone capsule, **Cmax** was 246.9 ± 85.4 ng/mL, **Tmax** 5.35 ± 1.39 h, and **t1/2** 3.38 ± 1.20 h (`PMID 17482416`), reflecting slow lipophilic absorption. No human data indicate clinically meaningful competition between microgram vitamin D3 supplements and milligram teprenone doses for micellar or chylomicron transport.
- **Metabolism & transporters (CYP / P-gp / UGT):** Vitamin D3 undergoes hepatic 25-hydroxylation mainly via **CYP2R1**, activation to 1,25(OH)2D via **CYP27B1**, and catabolism via **CYP24A1**, acting through the nuclear **VDR** (`PMID 24529992`). Published human literature reports no established inhibition or induction of CYP2R1, CYP27B1, CYP24A1, P-gp, or UGT by teprenone, though dedicated human DDI profiling with vitamin D3 is lacking.

### Pharmacodynamic & Translational Evidence
- **Direct pair literature gap:** PubMed and Europe PMC searches yielded **zero** human trials testing vitamin D3 + teprenone together. The single direct overlap identified (`PMID 26228633`, Mazzei et al., 2015) is a narrative review of experimental obstructive nephropathy listing both **geranylgeranylacetone** and **vitamin D** among drugs whose preclinical cytoprotection correlates with **Hsp70** induction — not combined human efficacy.
- **Bone metabolism context:** Preclinically, GGA-driven HSP70 induction promotes HIF-1α degradation in bone marrow B cells, limiting RANKL expression and ovariectomy-induced bone loss in mice (`PMID 35177582`). Clinically, a Korean nationwide case-control study (14,704 fracture cases; 58,816 matched controls) noted higher osteoporotic fracture risk across anti-peptic classes including muco-protective agents (MPA HR 1.33, p < 0.001; confounding by indication probable), whereas adding MPA to PPI or H2RA did **not** further increase risk versus PPI alone (`PMID 38321358`).
- **Teprenone human safety & renal perfusion signal:**
  - *H. pylori*-negative low-dose aspirin users (`PMID 31591940`, n=130, 150 mg/day × 12 weeks): lower gastric mucosal injury (13.38% vs 40.0%, p = 0.039), no treatment-related adverse events.
  - 7-RCT meta-analysis in NSAID users (`PMID 33898483`): lower GI ulcer risk at 12 weeks (RR 0.37, I² = 0%, p = 0.01; **GRADE low certainty**).
  - **GLADIATOR-HFpEF** phase 2 crossover trial (`PMID 40719441`, n=43 randomized / 39 per-protocol, 3 months per arm, 6-week washout): no effect on E/e' or RHI and **no significant safety difference vs placebo**, but lower BSA-adjusted effective renal plasma flow (**ERPF −29.62**, p = 0.038) and renal blood flow (**RBF −50.20**, 95% CI −95.80 to −4.61, p = 0.032).

### Clinical Framing & Limitations
- **Classification rationale:** **NEUTRAL (severity 1/4)** — no confirmed PK or PD interaction, no additive toxicity signal, insufficient evidence for clinical synergy (`SYNERGY` would overstate preclinical Hsp70 convergence), and no direct harm signal justifying `CAUTION`.
- **Medical safety framing:** Because teprenone is an Rx/regulated agent outside parts of Asia, co-use with vitamin D3 should be discussed strictly with a **physician or pharmacist** (no personal dosing advice). Discussion is most relevant in chronic kidney disease, HFpEF, or higher-dose vitamin D regimens given the phase 2 renal-perfusion signal (`PMID 40719441`) and renal CYP27B1 activation.
- **Verification note:** All 8 cited PMIDs (`26228633`, `40719441`, `17482416`, `31591940`, `33898483`, `35177582`, `24529992`, `38321358`) were live-verified via NCBI PubMed `esummary.fcgi`. Published abstract CI anomalies in `33898483` and the ERPF CI in `40719441` were intentionally omitted.

```json
{
  "id": "vitamin_d3_plus_teprenone_geranylgeranylacetone_gga",
  "pair_a": "Vitamin D3",
  "pair_b": "Teprenone (geranylgeranylacetone, GGA)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Téprénone (GGA)",
  "name_en": "Vitamin D3 + Teprenone (GGA)",
  "subtitle_fr": "Aucune interaction clinique démontrée ; recul humain nul sur l'association, simple prudence de bon sens avec un traitement Rx.",
  "subtitle_en": "No documented clinical interaction; no direct human co-administration trials, routine physician/pharmacist review advised.",
  "verdict_fr": "Aucune interaction cliniquement établie ni synergie humaine prouvée n'existe entre la vitamine D3 (cholécalciférol) et la téprénone (géranylgéranylacétone, GGA). La littérature ne rapporte aucun essai d'interaction pharmacocinétique ou pharmacodynamique combinant les deux molécules, ni signal de toxicité additive, de saignement ou de trouble électrolytique. Le chevauchement observé reste strictement préclinique (activation de Hsp70). La classification est donc NEUTRE (sévérité 1/4), assortie d'une mention d'incertitude liée à l'absence d'études dédiées chez l'humain et au signal hémodynamique rénal observé avec la téprénone en phase 2.",
  "verdict_en": "No clinically established interaction or proven human synergy exists between vitamin D3 (cholecalciferol) and teprenone (geranylgeranylacetone, GGA). Literature searches identify zero human pharmacokinetic or pharmacodynamic interaction trials testing both agents together, and no documented additive toxicity, bleeding, or electrolyte risk. Existing biological overlap is confined to preclinical models involving Hsp70 signaling. The pairing is therefore classified as NEUTRAL (severity 1/4), noting the human evidence gap and a phase 2 renal blood flow reduction signal observed with teprenone.",
  "mechanism_fr": "La téprénone (C23H38O, PM 330,5, XLogP 7,4) et le cholécalciférol (C27H44O, PM 384,6, XLogP 7,9) sont deux composés hautement lipophiles partageant une absorption micellaire dépendante des lipides alimentaires. En pratique, la vitamine D3 est apportée en microgrammes alors que la téprénone est administrée en milligrammes (ex. 50 mg), sans preuve clinique d'une compétition d'absorption significative. Sur le plan métabolique, la vitamine D3 est activée par CYP2R1 puis CYP27B1 et catabolisée par CYP24A1 avant d'agir via le récepteur nucléaire VDR ; aucune donnée humaine publiée ne montre d'inhibition ou d'induction de ces enzymes (ni de P-gp/UGT) par la téprénone. En préclinique, la téprénone et la vitamine D convergent séparément vers des voies cytoprotectrices médiées par Hsp70 (modèles rénaux) et Hsp70/HIF-1α/RANKL (modèle osseux murin), sans démonstration d'effet synergique chez l'humain.",
  "mechanism_en": "Teprenone (C23H38O, MW 330.5, XLogP 7.4) and cholecalciferol (C27H44O, MW 384.6, XLogP 7.9) are both highly lipophilic compounds reliant on dietary-fat micellar absorption. Standard vitamin D3 doses are in micrograms versus milligram doses of teprenone (e.g., 50 mg), with no clinical evidence of competitive malabsorption. Vitamin D3 undergoes hepatic 25-hydroxylation mainly via CYP2R1, renal/extrarenal 1α-hydroxylation via CYP27B1, and catabolism via CYP24A1 prior to nuclear VDR signaling; no published human data demonstrate clinically relevant CYP2R1, CYP27B1, CYP24A1, P-gp, or UGT modulation by teprenone. Preclinically, teprenone and vitamin D separately engage Hsp70-linked cytoprotection (obstructive nephropathy models) and GGA modulates an Hsp70/HIF-1α/RANKL axis in ovariectomized mice, but human synergy remains unproven.",
  "clinical_evidence_fr": "Aucun essai humain ni étude d'interaction pharmacocinétique n'évalue l'association vitamine D3 + téprénone. Une revue préclinique (PMID 26228633) cite séparément la GGA et la vitamine D comme inducteurs de Hsp70 dans la néphropathie obstructive expérimentale, et une étude murine (PMID 35177582) montre que la GGA seule freine la perte osseuse post-ovariectomie. Chez l'humain, 50 mg de téprénone (n=20) donnent une Cmax de 246,9 ± 85,4 ng/mL, un Tmax de 5,35 ± 1,39 h et une t1/2 de 3,38 ± 1,20 h (PMID 17482416). Les essais cliniques (PMID 31591940, n=130 ; méta-analyse de 7 ECR, PMID 33898483, GRADE faible) indiquent une bonne tolérance digestive. En 2025, GLADIATOR-HFpEF (phase 2, n=39 per-protocole, PMID 40719441) ne relève pas d'écart de sécurité versus placebo mais note une baisse des débits plasmatique et sanguin rénaux ajustés (p=0,038 et p=0,032).",
  "clinical_evidence_en": "No human clinical trial or pharmacokinetic interaction study has evaluated vitamin D3 co-administered with teprenone. A preclinical review (PMID 26228633) separately cites GGA and vitamin D as agents linked to Hsp70 cytoprotection in experimental obstructive nephropathy, while a mouse study (PMID 35177582) shows GGA alone attenuates ovariectomy-induced bone loss. Human single-dose pharmacokinetics of 50 mg teprenone in 20 healthy volunteers show Cmax 246.9 ± 85.4 ng/mL, Tmax 5.35 ± 1.39 h, and t1/2 3.38 ± 1.20 h (PMID 17482416). Clinical trials of teprenone (PMID 31591940, n=130; 7-RCT meta-analysis, PMID 33898483, low GRADE certainty) report favorable GI tolerability. In 2025, the GLADIATOR-HFpEF phase 2 crossover trial (PMID 40719441, n=39 per-protocol) showed no safety difference versus placebo but noted lower BSA-adjusted effective renal plasma flow (p=0.038) and renal blood flow (p=0.032).",
  "guidance_fr": "Aucun ajustement systématique n'est suggéré par la littérature, mais comme la téprénone relève d'une prescription médicale ou d'un statut réglementé hors d'Asie, toute prise conjointe avec de la vitamine D3 doit être discutée avec un médecin ou un pharmacien — sans initiative d'auto-posologie. Cette discussion est particulièrement pertinente chez les patients présentant une insuffisance rénale, une insuffisance cardiaque à fraction d'éjection préservée ou exposés à une supplémentation élevée en vitamine D, au vu du signal de baisse de perfusion rénale observé avec la GGA dans GLADIATOR-HFpEF (PMID 40719441). Chez les usagers d'agents anti-ulcéreux/mucoprotecteurs au long cours, un suivi médical du risque osseux reste cohérent (PMID 38321358, biais d'indication probable). Un espacement éventuel des prises peut être évoqué avec le pharmacien par simple précaution lipophile.",
  "guidance_en": "Literature does not indicate a routine dose adjustment, but because teprenone is a prescription or regionally restricted gastroprotectant outside Asia, combining it with vitamin D3 should be reviewed strictly with a physician or pharmacist rather than self-managed. This discussion is especially relevant for patients with chronic kidney disease, heart failure with preserved ejection fraction, or higher-dose vitamin D regimens, given the reduced renal blood flow signal observed with GGA in GLADIATOR-HFpEF (PMID 40719441). In long-term anti-peptic/mucoprotective therapy users, periodic physician review of skeletal health is reasonable (PMID 38321358, acknowledging likely confounding by indication). If desired, patients may ask their pharmacist whether taking the products at separate meals is practical given both are highly lipophilic.",
  "pmids": [
    "26228633",
    "40719441",
    "17482416",
    "31591940",
    "33898483",
    "35177582",
    "24529992",
    "38321358"
  ],
  "refs": [
    {
      "label": "Mazzei et al. (2015) — Hsp70 cytoprotection review citing GGA and vitamin D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26228633/"
    },
    {
      "label": "Nassiri et al. (2025) — GLADIATOR-HFpEF phase 2 GGA RCT (ERPF/RBF and safety)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40719441/"
    },
    {
      "label": "Ding et al. (2007) — Human pharmacokinetics of teprenone 50 mg capsule",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17482416/"
    },
    {
      "label": "Chitapanarux et al. (2019) — Teprenone 150 mg/d RCT in low-dose aspirin users",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31591940/"
    },
    {
      "label": "Meng et al. (2022) — Preclinical GGA/HSP70/HIF-1alpha bone-loss study",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35177582/"
    },
    {
      "label": "PubChem CID 5282199 — Teprenone physicochemical profile (XLogP 7.4)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/5282199"
    }
  ]
}
```