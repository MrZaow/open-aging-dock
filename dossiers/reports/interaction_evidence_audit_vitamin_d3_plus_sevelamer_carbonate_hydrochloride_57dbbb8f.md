<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_sevelamer_carbonate_hydrochloride | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Audit: Vitamin D3 + Sevelamer (Carbonate / Hydrochloride)

**Verdict:** `CAUTION` (Severity `2/4` — moderate, manageable pharmacokinetic/absorption interaction). Sevelamer and vitamin D therapies are **not contraindicated** and are routinely co-prescribed in chronic kidney disease–mineral and bone disorder (CKD-MBD). However, regulatory labeling and human clinical data indicate a risk of modestly reduced fat-soluble vitamin D absorption via luminal mechanisms.

*(Note: Pre-fetched PubMed hit PMID 38169875 describes ophthalmic mimics of calciphylaxis and was excluded as unrelated to the D3–sevelamer interaction.)*

#### 1. Pharmacokinetic & Mechanistic Profile
- **No systemic metabolic/transporter interaction:** Sevelamer carbonate and hydrochloride share the same non-absorbed polymeric anion-exchange active moiety. With negligible systemic absorption, sevelamer does **not** inhibit or induce hepatic/renal CYP enzymes (CYP2R1, CYP27B1, CYP24A1, CYP3A4), UGT, or P-gp.
- **Bile-acid sequestration (primary mechanism):** Sevelamer binds bile acids cooperatively with high capacity; oleic acid further slows bile-acid release (PMID 12110025). Per FDA/DailyMed Renvela Section 12.2, reduced bile-acid availability impairs mixed-micelle solubilization needed for intestinal uptake of lipophilic vitamins (A, D, K) and lowers total/LDL cholesterol by 15%–31%.
- **Possible direct luminal adsorption:** At pH 6.8 in vitro, sevelamer HCl nearly completely adsorbed vitamin C, vitamin K, and folic acid (PMID 20040349). Native cholecalciferol (D3) was not tested in that assay, and fat-soluble vitamin binding remains framed as a hypothesis in nephrology literature (PMID 22243944) and narrative GI reviews (PMID 30846238).

#### 2. Human Clinical & Regulatory Evidence
- **Regulatory 1-year trial data (FDA/DailyMed Renvela, Sec. 5.2):** Short-term trials showed no serum vitamin drop, yet a 1-year sevelamer HCl trial reported a significant fall in 25(OH)D from **39 ± 22 to 34 ± 22 ng/mL (p<0.01)**, even though ~75% of trial patients took vitamin supplements. Rat/dog studies at 6–10× human doses reduced vitamins D, E, K, and folic acid.
- **Vitamin D metabolite shifts (RCT secondary analysis, PMID 32160298):** In a 9-month secondary analysis of the Phosphate Normalization Trial in moderate-to-advanced CKD, sevelamer carbonate lowered 24,25(OH)2D3 by **0.5 ng/mL** (95% CI −0.9 to −0.1) and the vitamin D metabolite ratio (VMR) by **11.8 pg/ng** (95% CI −20 to −3.5) vs placebo, with no change in 1,25(OH)2D3.
- **Oral vs IV VDRA divergence (Phase 3 post-hoc, PMID 27434393):** Among 1,059 randomized dialysis patients over 52 weeks, stable **oral** VDRA users (n=187) had rising iPTH with sevelamer carbonate (+89.8 pg/mL) vs falling iPTH with sucroferric oxyhydroxide (−25.3 pg/mL; p=0.02), whereas **IV** paricalcitol users (n=68) had similar decreases (−11.4 vs −29.6 pg/mL; p=0.87). Although VDRAs differ from native D3, this supports a GI-level interference.
- **Co-therapy context & evidence gap:** In a 12-week double-blind RCT (n=78 CKD 3b/4 patients), all received 100,000 IU cholecalciferol with sevelamer carbonate 4.8 g/day or placebo without adverse FGF23/klotho shifts, though D3 PK was not reported (PMID 29074818). In pediatric peritoneal dialysis (n=29, 8 months), sevelamer plus oral active vitamin D sterols controlled bone lesions like calcium carbonate with lower calcium (8.9 vs 9.6 mg/dL, p<0.001) and fewer hypercalcemic episodes (p<0.01; PMID 15944337). **Gap:** No human crossover AUC/Cmax trial isolates native D3 with concurrent vs separated sevelamer.

#### 3. Clinical & Safety Framing (Physician/Pharmacist Discussion Only)
- Because sevelamer is prescription-only (FDA Sec. 7 notes no empirical interaction data for most oral drugs; mandatory separation is listed specifically for ciprofloxacin and mycophenolate mofetil), any timing separation of oral vitamin D3 from sevelamer-containing meals must be confirmed with the **prescribing physician or pharmacist**.
- Periodic monitoring of **25(OH)D, calcium, phosphate, and PTH** (plus other fat-soluble vitamins or folate as clinically warranted) supports safe co-therapy. In pregnancy (FDA Sec. 8.1), physician-guided supplementation is flagged because reduced vitamin D absorption likely drove irregular fetal bone ossification in rats at ~3–4× max human doses.

```json
{
  "id": "vitamin_d3_plus_sevelamer_carbonate_hydrochloride",
  "pair_a": "Vitamin D3",
  "pair_b": "Sevelamer (carbonate / hydrochloride)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Sévélamer (carbonate / chlorhydrate)",
  "name_en": "Vitamin D3 + Sevelamer (carbonate / hydrochloride)",
  "subtitle_fr": "Risque modéré de baisse d’absorption intestinale par séquestration des acides biliaires",
  "subtitle_en": "Moderate risk of reduced intestinal absorption via bile-acid sequestration",
  "verdict_fr": "Prudence modérée (niveau 2/4). Aucune contre-indication ni interaction CYP/P-gp : le sévélamer et la vitamine D sont fréquemment associés dans la maladie rénale chronique. Cependant, la résine lie les acides biliaires intestinaux et peut réduire l’absorption de la vitamine D3 liposoluble. En pratique, l’association reste envisageable sous suivi du médecin ou du pharmacien (bilan 25(OH)D, calcémie, phosphorémie, PTH et espacement éventuel des prises).",
  "verdict_en": "Moderate caution (severity 2/4). No contraindication or CYP/P-gp interaction exists, and sevelamer and vitamin D are routinely co-prescribed in chronic kidney disease. However, the resin binds intestinal bile acids and may reduce absorption of fat-soluble vitamin D3. Co-use remains clinically feasible under physician or pharmacist supervision with periodic 25(OH)D, calcium, phosphate, and PTH monitoring and individualized timing separation.",
  "mechanism_fr": "Le sévélamer (carbonate ou chlorhydrate) est un polymère échangeur d’anions non absorbé : il n’interagit pas avec les cytochromes CYP (CYP2R1, CYP27B1, CYP24A1, CYP3A4), l’UGT ni la P-gp. Son interaction potentielle est exclusivement intraluminale. Premièrement, il lie fortement les acides biliaires (PMID 12110025), perturbant la formation des micelles mixtes indispensables à l’absorption du cholécalciférol liposoluble (vitamine D3). Deuxièmement, une adsorption directe non spécifique sur la résine est plausible (observée in vitro pour les vitamines C, K et l’acide folique, PMID 20040349), sans essai pharmacocinétique humain dédié confirmant une liaison directe de la D3.",
  "mechanism_en": "Sevelamer (carbonate or hydrochloride) is a non-absorbed anion-exchange polymer, so it does not modulate CYP enzymes (CYP2R1, CYP27B1, CYP24A1, CYP3A4), UGT, or P-gp. Any interaction occurs solely within the gastrointestinal lumen. First, sevelamer binds bile acids cooperatively with high capacity (PMID 12110025), impairing mixed-micelle formation required for lipophilic cholecalciferol (vitamin D3) absorption. Second, non-specific resin adsorption is biologically plausible (demonstrated in vitro for vitamins C, K, and folic acid; PMID 20040349), although direct human PK studies quantifying D3 binding are lacking.",
  "clinical_evidence_fr": "Selon la notice officielle FDA/DailyMed (section 5.2), aucun recul vitaminique n’a été observé dans les essais courts, mais un essai clinique d’un an sous sévélamer HCl a montré une baisse significative de la 25(OH)D (39 ± 22 à 34 ± 22 ng/mL, p<0,01) alors qu’environ 75 % des patients recevaient une supplémentation vitaminique. Dans l’analyse secondaire de l’essai randomisé Phosphate Normalization Trial (9 mois, MRC modérée à sévère ; PMID 32160298), le sévélamer carbonate a réduit le 24,25(OH)2D3 (-0,5 ng/mL ; IC95 % -0,9 à -0,1) et le ratio VMR (-11,8 pg/ng ; IC95 % -20 à -3,5) sans variation significative du 1,25(OH)2D3. En phase 3 (PMID 27434393), l’efficacité des agonistes oraux du VDR sur la iPTH a été atténuée (+89,8 vs -25,3 pg/mL, p=0,02), mais pas celle du paricalcitol IV, confortant un mécanisme digestif. Aucun essai croisé AUC/Cmax dédié D3 native + sévélamer n’est disponible.",
  "clinical_evidence_en": "Per the FDA/DailyMed Renvela label (Section 5.2), short-term trials showed no vitamin decline, but a 1-year sevelamer HCl trial reported a statistically significant fall in 25(OH)D (39 ± 22 to 34 ± 22 ng/mL, p<0.01) even though roughly 75% of patients took vitamin supplements. In a secondary analysis of the 9-month randomized Phosphate Normalization Trial in moderate-to-severe CKD (PMID 32160298), sevelamer carbonate lowered 24,25(OH)2D3 (-0.5 ng/mL; 95% CI -0.9 to -0.1) and VMR (-11.8 pg/ng; 95% CI -20 to -3.5) without changing 1,25(OH)2D3. A Phase 3 post-hoc analysis (PMID 27434393) found blunted iPTH suppression with oral VDRAs (+89.8 vs -25.3 pg/mL, p=0.02) but not IV paricalcitol, supporting a luminal interaction. Dedicated human AUC/Cmax crossover PK trials with native D3 remain absent.",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien indispensable : le sévélamer est un médicament sur ordonnance et aucune posologie personnelle de vitamine D3 ne doit être ajustée sans avis médical (surtout en cas d’insuffisance rénale chronique ou de grossesse). Aborder avec l’équipe soignante l’opportunité d’espacer la prise orale de vitamine D3 par rapport aux repas contenant le sévélamer, ainsi qu’un suivi biologique périodique (25(OH)D, calcium, phosphore, PTH, voire vitamines liposolubles A/E/K et folates selon le contexte). Signaler immédiatement toute hypercalcémie ou symptôme digestif sévère.",
  "guidance_en": "Discuss exclusively with your prescribing physician or pharmacist: sevelamer is a prescription therapy, and vitamin D3 supplementation or timing must never be self-adjusted, especially in chronic kidney disease or pregnancy. Ask whether oral vitamin D3 should be spaced away from meals containing sevelamer and confirm an appropriate monitoring schedule (serum 25(OH)D, calcium, phosphate, PTH, and other fat-soluble vitamins or folate as clinically indicated). Report any symptoms of hypercalcemia or severe gastrointestinal distress promptly.",
  "pmids": [
    "12110025",
    "20040349",
    "22243944",
    "27434393",
    "32160298",
    "30846238",
    "29074818",
    "15944337"
  ],
  "refs": [
    {
      "label": "FDA/DailyMed — Renvela (sevelamer carbonate) Prescribing Info (Sec. 5.2, 7, 8.1, 12.2)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e6328460-a57b-450b-a48c-6dcd4b476360"
    },
    {
      "label": "EMA EPAR — Renvela (sevelamer carbonate)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/renvela"
    },
    {
      "label": "EMA EPAR — Renagel (sevelamer hydrochloride)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/renagel"
    },
    {
      "label": "Nephrol Dial Transplant (2020) — Phosphate binders & vitamin D metabolism (PMID 32160298)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32160298/"
    },
    {
      "label": "Am J Nephrol (2016) — Sevelamer & oral vs IV VDRA bioactivity (PMID 27434393)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27434393/"
    },
    {
      "label": "Kidney Int (2002) — Bile acid binding to sevelamer HCl (PMID 12110025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12110025/"
    }
  ]
}
```