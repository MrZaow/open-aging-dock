<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_famotidine_h2_antagonist | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Assessment
- **Classification**: `NEUTRAL` | **Severity**: `1` (mild/benign; no established clinically meaningful interaction)
- **Scope**: OTC×Rx audit for **Vitamin D3 (cholecalciferol)** + **Famotidine (H2-receptor antagonist)**
- **Medical safety framing**: Prescription acid suppression and complex regimens should always be reviewed with a physician or pharmacist; no personal dosing instructions are given.

### Pharmacokinetic Evaluation
1. **Absorption & Gastric pH**: Famotidine suppresses gastric acid secretion and raises intragastric pH, impairing drugs requiring acid for dissolution (e.g., azole antifungals, certain HIV antivirals). Vitamin D3 (cholecalciferol), however, is a fat-soluble secosteroid absorbed in the small intestine via bile-salt micelles rather than gastric acid; its uptake is not known to be hindered by H2-receptor blockade. A practical exception involves **calcium carbonate** (partially acid-dependent), which is sometimes co-supplemented alongside vitamin D3 or combined directly into OTC famotidine antacid chewables.
2. **Hepatic CYP450 & Vitamin D Activation (Key Class Distinction)**: Vitamin D3 undergoes hepatic 25-hydroxylation (CYP2R1/CYP27A1), renal/extra-renal 1α-hydroxylation (CYP27B1), and catabolism (CYP24A1/CYP3A4). Older H2-receptor antagonist **cimetidine** (imidazole ring) inhibits hepatic CYP450 mixed-function oxidases, suppressed rat hepatic vitamin D 25-hydroxylase (`PMID 6481217`), and blunted seasonal serum 25(OH)D increases in a small human study of 9 adults without altering 24,25(OH)2D, 1,25(OH)2D, calcium, or phosphorus (`PMID 2253823`). By contrast, **famotidine** (guanylthiazole ring) exhibits negligible CYP450 interference in vitro, in animal studies, and in human probe-drug studies (`PMID 2889260`).
3. **Elimination & Protein Binding**: Famotidine displays low plasma protein binding (15–22%) and is approximately 70% eliminated unchanged in urine after IV dosing via glomerular filtration and active renal tubular secretion, with a normal elimination half-life of 2–4 hours (`PMID 1764869`). No clinically significant CYP, UGT, or P-gp clash with vitamin D3 is expected.

### Pharmacodynamic & Clinical Human Evidence
- **Direct human pair data**: No randomized controlled trial or dedicated human PK interaction study tests vitamin D3 plus famotidine directly. The pre-fetched outpatient COVID-19 study from Iran (`PMID 38012696`, 8,250 prescriptions) merely notes prescribing frequency for famotidine (n=936) and vitamin D3 50,000 IU (n=526) and evaluates neither drug interaction nor combination efficacy.
- **Systematic review**: A review of 109 human reports (`PMID 23307906`, *Nutr Clin Pract* 2013) rated evidence as **insufficient** to determine whether H2-receptor antagonists alter serum 25(OH)D concentrations.
- **Bone & Fracture Contrast vs. PPIs**: Among kidney transplant recipients (`PMID 32058466`, 155 major-fracture cases vs. 685 controls adjusted for corticosteroids, bisphosphonates, vitamin D, and calcium), PPIs were associated with incident major fractures (adjusted OR 1.9, 95% CI 1.2–3.1), whereas H2RAs were **not** (adjusted OR 1.0, 95% CI 0.5–1.8). Consistently, in vitro studies found that PPIs inhibited PHOSPHO1 and bone matrix mineralization, whereas H2RAs—including famotidine—did not (`PMID 34213594`).
- **Rare / Indirect Signals**: One case report (`PMID 32038877`, 2020) documented severe hypomagnesemia and hypocalcemia after 2 years of famotidine 20 mg BID, resolving after cessation, with **normal** serum 25(OH)D and 1,25(OH)2D—underscoring that rare electrolyte disturbances are distinct from vitamin D depletion. Major interaction references and NIH ODS Vitamin D guidance identify no direct vitamin D3–famotidine interaction.

### Evidence Gaps & Clinical Discussion Points
- Direct PK/PD studies of cholecalciferol co-administered with chronic famotidine are absent; confidence rests on mechanistic orthogonality, human CYP450 probe data, and observational H2RA comparators.
- **Physician/pharmacist discussion topics**:
  - Verify whether OTC famotidine products also contain calcium carbonate or magnesium hydroxide.
  - Consider renal function: severe impairment prolongs famotidine elimination (`PMID 1764869`) and independently alters active vitamin D synthesis.
  - Review high-risk concomitant agents affecting calcium homeostasis (e.g., thiazides, denosumab, prolonged systemic corticosteroids).

```json
{
  "id": "vitamin_d3_plus_famotidine_h2_antagonist",
  "pair_a": "Vitamin D3",
  "pair_b": "Famotidine (H2 antagonist)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Famotidine (antagoniste H2)",
  "name_en": "Vitamin D3 + Famotidine (H2 antagonist)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou clinique établie ; profil CYP450 distinct de la cimétidine",
  "subtitle_en": "No established pharmacokinetic or clinical interaction; CYP450 profile distinct from cimetidine",
  "verdict_fr": "Neutre (gravité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'est documentée entre la vitamine D3 (cholécalciférol) et la famotidine. Contrairement à la cimétidine, la famotidine n'inhibe pas de façon notable les enzymes hépatiques du cytochrome P450, et l'absorption de la vitamine D3 liposoluble ne dépend pas de l'acidité gastrique. Les preuves humaines directes spécifiques au duo restent toutefois limitées et ne permettent ni d'affirmer une synergie ni d'exclure des variations individuelles rares. Tout ajustement ou contexte complexe (insuffisance rénale, hypocalcémie, co-traitements) doit être discuté avec un médecin ou un pharmacien.",
  "verdict_en": "Neutral (severity 1/4): no clinically significant pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and famotidine. Unlike cimetidine, famotidine shows negligible inhibition of hepatic cytochrome P450 enzymes, and absorption of fat-soluble vitamin D3 does not depend on gastric acidity. Direct human evidence specifically testing this pairing remains limited, supporting neither a synergistic benefit nor a known adverse clash, while rare individual variation cannot be fully excluded. Any question regarding co-use—especially with renal impairment, calcium disorders, or concomitant prescriptions—should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Absorption : la vitamine D3 est liposoluble et absorbée dans l'intestin grêle via les micelles biliaires, indépendamment du pH gastrique élevé par la famotidine (contrairement au carbonate de calcium, partiellement pH-dépendant). Métabolisme CYP450 : la vitamine D3 est activée par les hydroxylases CYP2R1/CYP27A1 et CYP27B1 puis catabolisée via CYP24A1/CYP3A4. La cimétidine (noyau imidazole) inhibe le CYP450 et la 25-hydroxylation hépatique de la vitamine D chez l'animal et potentiellement chez l'humain. La famotidine (noyau guanylthiazole) présente une interaction négligeable avec le CYP450, une liaison protéique faible (15–22 %) et une élimination rénale majoritaire sous forme inchangée (~70 % après voie IV, demi-vie 2–4 h). Aucun chevauchement pharmacodynamique direct n'est établi.",
  "mechanism_en": "Absorption: vitamin D3 is fat-soluble and absorbed in the small intestine via bile-salt micelles, independent of the elevated gastric pH caused by famotidine (unlike calcium carbonate, which is partially pH-dependent). CYP450 metabolism: vitamin D3 requires CYP2R1/CYP27A1 and CYP27B1 hydroxylation and CYP24A1/CYP3A4 catabolism. Cimetidine (imidazole ring) inhibits CYP450 and hepatic vitamin D 25-hydroxylation in animal models and potentially humans. By contrast, famotidine (guanylthiazole ring) exhibits negligible CYP450 interference, low plasma protein binding (15–22%), and predominantly unchanged renal excretion (~70% after IV dosing, half-life 2–4 h). No direct pharmacodynamic overlap with vitamin D3 signaling is established.",
  "clinical_evidence_fr": "Aucun essai contrôlé randomisé ni étude pharmacocinétique humaine n'a évalué directement l'association vitamine D3 + famotidine. Une revue systématique de 109 rapports humains (Nutr Clin Pract, 2013) a jugé les preuves insuffisantes pour déterminer si les antagonistes H2 modifient la 25(OH)D sérique. Le signal historique concerne la cimétidine (hausse saisonnière de 25(OH)D émoussée chez 9 adultes, sans effet sur la 1,25(OH)2D ni le calcium ; Digestion, 1990), non extrapolable à la famotidine. Chez les greffés rénaux (Transplantation, 2020), les IPP augmentaient les fractures majeures (OR ajusté 1,9), contrairement aux anti-H2 (OR 1,0 ; IC 95 % 0,5–1,8). Un cas isolé d'hypomagnésémie/hypocalcémie sous famotidine a montré une 25(OH)D normale (2020). L'étude COVID-19 (2023) ne documente que la co-prescription.",
  "clinical_evidence_en": "No randomized controlled trial or dedicated human pharmacokinetic study has directly evaluated vitamin D3 plus famotidine. A systematic review of 109 human reports (Nutr Clin Pract, 2013) concluded evidence was insufficient to determine whether H2-receptor antagonists alter serum 25(OH)D. The historical class signal involves cimetidine (blunted seasonal 25(OH)D rise in 9 adults, with unchanged 1,25(OH)2D and calcium; Digestion, 1990), which does not extrapolate to famotidine. In kidney transplant recipients (Transplantation, 2020), PPIs—but not H2RAs (adjusted OR 1.0, 95% CI 0.5–1.8)—associated with major fractures. In vitro, H2RAs did not inhibit PHOSPHO1 mineralization unlike PPIs (Calcif Tissue Int, 2021). One famotidine hypomagnesemia/hypocalcemia case had normal 25(OH)D (2020). The 2023 COVID-19 prescription audit reflects co-prescribing frequency only.",
  "guidance_fr": "Évaluation à discuter avec un médecin ou un pharmacien, en particulier si la famotidine est prescrite sur le long cours ou associée à d'autres traitements. Aucune précaution spécifique d'espacement n'est rapportée pour la vitamine D3 seule avec la famotidine. En revanche, vérifier la composition des formules combinées antiacides en vente libre (famotidine + carbonate de calcium ou hydroxyde de magnésium), les apports minéraux et l'ensemble des traitements (ex. dénosumab, thiazidiques). Chez les patients insuffisants rénaux ou à risque d'hypocalcémie ou d'hypomagnésémie chronique, un suivi biologique adapté relève de la décision du professionnel de santé. Ne pas modifier ni interrompre un traitement prescrit sans avis médical.",
  "guidance_en": "Review co-use with a physician or pharmacist, especially during long-term or prescription famotidine therapy or polypharmacy. No specific dose-spacing rule is established for plain vitamin D3 taken with famotidine. However, check OTC combination antacid labels (famotidine with calcium carbonate or magnesium hydroxide), concurrent mineral supplements, and medications sensitive to calcium or gastric pH shifts (e.g., denosumab, thiazides). In patients with impaired kidney function—which independently reduces famotidine clearance and alters vitamin D metabolism—or prolonged acid suppression, appropriate laboratory monitoring belongs to the treating clinician. Do not start, adjust, or discontinue prescription therapy without professional medical advice.",
  "pmids": [
    "23307906",
    "2889260",
    "1764869",
    "2253823",
    "32058466",
    "34213594",
    "32038877",
    "38012696"
  ],
  "refs": [
    {
      "label": "Nutr Clin Pract 2013: Drug-vitamin D interactions systematic review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Scand J Gastroenterol Suppl 1987: Famotidine lack of drug interactions (PMID 2889260)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2889260/"
    },
    {
      "label": "Clin Pharmacokinet 1991: Clinical pharmacokinetics of famotidine (PMID 1764869)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1764869/"
    },
    {
      "label": "Digestion 1990: Cimetidine and hepatic vitamin D metabolism (PMID 2253823)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2253823/"
    },
    {
      "label": "Transplantation 2020: PPIs vs H2RAs and fractures in KTRs (PMID 32058466)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32058466/"
    },
    {
      "label": "NIH ODS: Vitamin D Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```