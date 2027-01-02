<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_colestimide_colestilan | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**CAUTION — Severity 2/4** (moderate, manageable class-level pharmacokinetic interaction). **Colestimide (JAN) / Colestilan (INN)** (formerly marketed in the EU as *BindRen*, withdrawn in March 2015 for commercial reasons; marketed in Japan as *Cholebine*) is a non-absorbed anion-exchange resin that binds both bile acids and dietary phosphate in the gastrointestinal lumen. Although no dedicated human pharmacokinetic trial has directly quantified cholecalciferol (Vitamin D3) exposure reduction with colestimide/colestilan, class-level pharmacology and clinical evidence for bile-acid sequestrants support a biologically plausible risk of reduced fat-soluble vitamin absorption—especially with simultaneous ingestion, long-term therapy, or underlying malabsorption, cholestasis, or chronic kidney disease.

### Pharmacokinetic & Pharmacodynamic Mechanisms
- **No systemic CYP450, UGT, or P-gp interaction:** In a human mass-balance study using 14C-colestilan (9 g/day; PMID 20000888), whole-blood radioactivity remained below the lower limit of quantification (0.025 µg eq/mL) and mean cumulative fecal excretion reached **99.66%** by 216 h. Interactions are therefore strictly intraluminal.
- **Bile-acid micelle disruption:** Cholecalciferol requires bile-salt mixed micelles for efficient intestinal solubilization and uptake. Classic mechanistic work with cholestyramine (PMID 4318526) showed reduced absorption of radiolabeled vitamin D3 via bile-salt binding and micelle disruption, while calcium chloride absorption remained unchanged. Enterohepatic recycling of 25-hydroxyvitamin D may also be attenuated (PMID 66519).
- **Direct luminal resin adsorption:** *In vitro* testing of colestilan (4 mg/mL, pH 6.8, 37 °C; PMID 20040349) demonstrated almost complete adsorption of vitamin C, fat-soluble vitamin K, and folic acid (with weak B6 adsorption and none for B12 or tested metal ions). **Important caveat:** vitamin D3 itself was *not* directly assayed in PMID 20040349, so extrapolation relies on shared physicochemical behavior and regulatory safety notes.
- **Mineral homeostasis overlap:** In CKD stage 5 dialysis patients, colestilan lowers serum phosphate (PMID 26670307; a related placebo-controlled withdrawal trial, PMID 26184491, also showed Ca×P reduction without affecting serum calcium). Concomitant vitamin D3 supplementation affects intestinal calcium and phosphate absorption and parathyroid hormone (PTH) regulation, warranting integrated clinical oversight.

### Human Clinical Evidence
- **Direct colestilan/colestimide data:** No direct human DDI trial pairing vitamin D3 with colestimide/colestilan was identified on PubMed. A 52-week open-label study of colestilan (6–15 g/day) in 116 CKD 5D patients (Blood Purif, 2016; PMID 26670307) reported sustained phosphate reduction (-1.18 mg/dL, p < 0.001), PINP as the only significantly changed bone marker, and mainly mild-to-moderate GI adverse events (nausea 22.4%, vomiting 21.6%, diarrhea 19.8%), without reporting overt clinical vitamin D deficiency in its abstract. European regulatory evaluation (EMA *BindRen* EPAR) similarly noted no clinically relevant reductions in fat-soluble vitamins over 1-year trials overall, while flagging caution for malabsorption syndromes and coumarin-anticoagulated patients.
- **Bile-acid sequestrant class evidence:** A safety review (Am J Cardiol, 2007; PMID 17368279) highlights decreased absorption of concomitant drugs and certain vitamins as a characteristic adverse effect of older resins, with lower interaction burden reported for newer bile-acid–selective polymers (colesevelam). In a 1-year pediatric double-blind RCT of cholestyramine 8 g/day (PMID 8757561), mean serum 25(OH)D decreased. In adolescents taking colestipol 10 g/day for ~1 year (PMID 8660081), participants with >=80% adherence had a greater 25(OH)D decline than less adherent peers. Conversely, effects vary across regimens—a 24-month colestipol study (PMID 7354970) found no effect on serum 25-hydroxycholecalciferol. In adults with primary biliary cirrhosis (PMID 66519), all four osteomalacia cases occurred in patients on long-term cholestyramine, which further blunted oral 25(OH)D3 absorption.

### Clinical Management (Physician / Pharmacist Discussion Only)
Because colestimide/colestilan is a prescription agent, all adjustments should be discussed with the prescribing physician or pharmacist rather than self-managed. Topics for clinician review include: (1) spacing oral vitamin D3 supplementation apart from anion-exchange resin doses in accordance with standard bile-acid sequestrant class precautions; (2) periodic serum 25(OH)D monitoring during prolonged therapy or in high-risk contexts (malabsorption, cholestatic liver disease, CKD/dialysis); and (3) monitoring calcium, phosphate, and PTH when vitamin D repletion accompanies phosphate-binding therapy.

```json
{
  "id": "vitamin_d3_plus_colestimide_colestilan",
  "pair_a": "Vitamin D3",
  "pair_b": "Colestimide (Colestilan)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Colestimide (Colestilan)",
  "name_en": "Vitamin D3 + Colestimide (Colestilan)",
  "subtitle_fr": "Risque potentiel de baisse d’absorption intestinale par résine échangeuse d’anions ; espacement des prises à discuter avec le médecin ou le pharmacien.",
  "subtitle_en": "Potential reduction in intestinal vitamin D3 absorption via anion-exchange resin; dose separation to discuss with a physician or pharmacist.",
  "verdict_fr": "Prudence (sévérité 2/4 — interaction pharmacocinétique de classe, modérée et gérable). Aucun essai clinique humain dédié n’a quantifié précisément l’effet du colestimide (colestilan) sur la biodisponibilité du cholécalciférol. Toutefois, cette résine non absorbée lie les acides biliaires et peut adsorber divers nutriments dans la lumière digestive, exposant à une absorption réduite de la vitamine D3 lors d’une prise simultanée ou prolongée. Les données d’évaluation européenne (EMA/BindRen) n’ont pas montré de carence cliniquement patente à un an dans l’ensemble des patients étudiés, mais recommandent la vigilance chez les sujets vulnérables. L’association n’est pas contre-indiquée et se gère sous avis médical ou pharmaceutique.",
  "verdict_en": "Caution (severity 2/4 — moderate, manageable class-level pharmacokinetic interaction). No dedicated human clinical trial has precisely quantified the impact of colestimide (colestilan) on cholecalciferol bioavailability. However, this non-absorbed resin sequesters bile acids and can adsorb nutrients within the intestinal lumen, creating a plausible risk of reduced vitamin D3 absorption with simultaneous or prolonged use. European regulatory assessment (EMA/BindRen) did not detect clinically relevant vitamin D depletion over one year across general trial populations, while still advising caution in susceptible patients. Co-use is not contraindicated and is managed in consultation with a physician or pharmacist.",
  "mechanism_fr": "Interaction strictement intraluminale, sans implication CYP450, UGT ni P-gp : l’étude humaine au 14C-colestilan (PMID 20000888) a confirmé une absorption systémique négligeable (< 0,025 µg éq./mL dans le sang total) et 99,66 % d’excrétion fécale. Deux mécanismes locaux peuvent freiner l’absorption de la vitamine D3 : (1) la séquestration des acides biliaires perturbe les micelles mixtes nécessaires au cholécalciférol (démontré avec la cholestyramine, PMID 4318526) et peut réduire le cycle entérohépatique du 25(OH)D (PMID 66519) ; (2) une adsorption non spécifique sur la résine est observée in vitro avec le colestilan pour d’autres vitamines, dont la vitamine K et l’acide folique (PMID 20040349 ; vitamine D3 non testée directement dans cet essai). La vitamine D3 intervient aussi dans l’équilibre phospho-calcique.",
  "mechanism_en": "Strictly intraluminal interaction without hepatic CYP450, UGT, or P-gp involvement: a human 14C-colestilan study (PMID 20000888) confirmed negligible systemic absorption (< 0.025 µg eq/mL in whole blood) and 99.66% fecal excretion. Two local mechanisms can impair vitamin D3 uptake: (1) bile-acid sequestration disrupts mixed-micelle formation required to solubilize cholecalciferol (demonstrated with cholestyramine, PMID 4318526) and may interrupt enterohepatic recycling of 25(OH)D (PMID 66519); (2) non-specific luminal adsorption to colestilan occurs in vitro with other vitamins—including fat-soluble vitamin K and folic acid (PMID 20040349, though vitamin D3 itself was not assayed in that study). Pharmacodynamically, vitamin D3 also modulates calcium-phosphate homeostasis alongside phosphate-lowering therapy.",
  "clinical_evidence_fr": "Preuves directes limitées : aucune étude pharmacocinétique humaine vitamine D3 + colestimide/colestilan n’est indexée sur PubMed. À 52 semaines chez 116 patients dialysés sous colestilan (Blood Purif, 2016 ; PMID 26670307), le phosphate baisse (-1,18 mg/dL, p < 0,001) avec tolérance digestive globale acceptable et sans signal d’hypovitaminose D dans le résumé. L’adsorption in vitro du colestilan touche les vitamines C, K et l’acide folique, mais la vitamine D3 n’y a pas été dosée (PMID 20040349). Les preuves humaines s’appuient surtout sur la classe des chélateurs d’acides biliaires (PMID 17368279) : baisse du 25(OH)D sous cholestyramine (ECR pédiatrique à 1 an, PMID 8757561) et chez les adolescents très observants au colestipol (PMID 8660081), et aggravation de la malabsorption du 25(OH)D3 avec ostéomalacie en cholestase chronique (PMID 66519).",
  "clinical_evidence_en": "Direct evidence is limited: no human pharmacokinetic DDI trial evaluating vitamin D3 plus colestimide/colestilan is indexed on PubMed. A 52-week open-label study of colestilan in 116 dialysis patients (Blood Purif, 2016; PMID 26670307) showed sustained phosphate reduction (-1.18 mg/dL, p < 0.001) and acceptable overall tolerability without highlighting vitamin D deficiency in its abstract. Colestilan adsorbed vitamins C, K, and folic acid in vitro, though vitamin D3 was not directly tested (PMID 20040349). Human evidence therefore relies primarily on the bile-acid sequestrant class (Am J Cardiol, 2007; PMID 17368279): lower mean 25(OH)D with cholestyramine in a 1-year pediatric RCT (PMID 8757561), greater 25(OH)D decline with high adherence to colestipol in adolescents (PMID 8660081), and worsened 25(OH)D3 malabsorption with osteomalacia in cholestatic liver disease (PMID 66519).",
  "guidance_fr": "Ne modifiez jamais votre traitement prescrit ni vos prises sans l’avis de votre médecin ou de votre pharmacien. À aborder lors de la consultation : (1) l’intérêt d’espacer la prise orale de vitamine D3 par rapport à la résine chélatrice d’acides biliaires selon les recommandations usuelles de la classe pharmacologique ; (2) la pertinence d’un suivi biologique périodique du statut en vitamine D (25(OH)D), en particulier en cas de traitement au long cours, de syndrome de malabsorption, d’atteinte hépatique cholestatique ou d’insuffisance rénale chronique ; (3) l’impact éventuel d’une supplémentation en vitamine D sur la calcémie, la phosphorémie et la PTH chez les patients sous chélateur de phosphate. À noter : le colestilan (BindRen) a été retiré du marché de l’UE en 2015 pour motifs commerciaux, mais le colestimide (Cholebine) reste commercialisé dans d’autres pays (ex. Japon).",
  "guidance_en": "Do not adjust your prescription regimen or supplement timing without consulting your physician or pharmacist. Key points to discuss with your clinician: (1) whether to separate oral vitamin D3 administration from the anion-exchange resin in line with standard class precautions; (2) whether periodic monitoring of serum 25(OH)D is warranted, particularly during long-term therapy or in patients with malabsorption syndromes, cholestatic liver disease, or chronic kidney disease; (3) how vitamin D supplementation fits alongside calcium, phosphate, and PTH monitoring when colestilan/colestimide is used for phosphate control. Regulatory note: BindRen (colestilan) was withdrawn from the EU market in 2015 for commercial reasons, though colestimide (Cholebine) remains marketed in other regions such as Japan.",
  "pmids": [
    "20040349",
    "20000888",
    "26670307",
    "4318526",
    "66519",
    "8660081",
    "8757561",
    "17368279"
  ],
  "refs": [
    {
      "label": "Takagi K et al., Clin Nephrol (2010) — Colestilan vitamin adsorption in vitro (PMID 20040349)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20040349/"
    },
    {
      "label": "Takei K et al., Clin Pharmacokinet (2010) — Absorption and excretion of colestilan (PMID 20000888)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20000888/"
    },
    {
      "label": "Blood Purif (2016) — Long-term colestilan safety in CKD 5D (PMID 26670307)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26670307/"
    },
    {
      "label": "Tonstad S et al., J Pediatr (1996) — Cholestyramine RCT & 25(OH)D (PMID 8757561)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8757561/"
    },
    {
      "label": "Compston JE & Thompson RP, Lancet (1977) — 25(OH)D absorption & cholestyramine (PMID 66519)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/66519/"
    },
    {
      "label": "EMA — BindRen (colestilan) EPAR (withdrawn 2015 for commercial reasons)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/bindren"
    }
  ]
}
```