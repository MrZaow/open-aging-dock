<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_proglumide | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Proglumide (OTC×Rx)

**Overall Classification:** `NEUTRAL` (Severity `1/4` — no demonstrated clinical interaction; theoretical biliary/FXR considerations only)

### 1. Direct Human Evidence
A targeted NCBI PubMed search for co-administration or interactions between vitamin D3/cholecalciferol (including calcitriol/calcifediol) and proglumide returned **0 records**. No randomized trials, observational cohorts, or case reports evaluate whether proglumide alters serum 25(OH)D levels or whether vitamin D3 alters proglumide exposure or efficacy.

### 2. Pharmacology & Regulatory Context
- **Vitamin D3 (cholecalciferol):** Fat-soluble secosteroid absorbed via mixed-micelle solubilization requiring intestinal bile acids (PMID `25073467`). Hepatic/renal hydroxylations activate it to 1,25(OH)2D, signaling through the vitamin D receptor (VDR) to govern calcium and bone homeostasis; systematic reviews identify CYP3A4-mediated drug-vitamin D interplay as an active research area for certain prescription drugs (PMID `23307906`).
- **Proglumide:** Weak, non-selective competitive cholecystokinin (CCK-A/CCK-B) and gastrin receptor antagonist, historically used for peptic ulcer disease and currently evaluated in Phase 1 clinical trials for NASH (800–1600 mg/day, 12 weeks; PMID `36087237`) and chronic pancreatitis (1200 mg/day, 12 weeks; PMID `38794273`). In a single-dose oral PK study across healthy adults and Child-Pugh A/B cirrhosis, proglumide showed rapid absorption (`Tmax` ~1 h), a short serum elimination half-life (~3 h), substantial urinary excretion, and comparable PK across hepatic impairment groups with no adverse events (PMID `35336003`).

### 3. Pharmacokinetic & Mechanistic Evaluation
- **CYP450 / UGT / P-gp:** PubMed indexing shows **0 studies** linking proglumide to CYP3A4, CYP2C, CYP2D6, CYP1A2, UGT glucuronidation, P-gp (`ABCB1`), or OATP transporters. Enzymatic induction or inhibition affecting vitamin D3 activation or catabolism is therefore unsubstantiated.
- **Intestinal Absorption, Bile Acids & FXR (Theoretical):** Unlike potent fat-absorption blockers such as orlistat or olestra (which likely diminish vitamin D absorption; PMID `24915331`), proglumide is not known to impair cholecalciferol bioavailability in humans. However, CCK signaling regulates biliary and pancreatic secretion. In anesthetized rats, intravenous proglumide stimulated bile acid-independent bile flow while significantly *reducing* biliary bile acid excretion (PMID `8082506`). In a murine NASH model, proglumide bound the farnesoid X receptor (FXR) as a partial agonist (mean affinity ~215 nM) and restored hepatic FXR expression (PMID `35163821`). Because FXR and VDR belong to the bile-acid-responsive nuclear receptor network governing lipid-soluble vitamin handling (PMID `25073467`), indirect modulation of luminal bile acids is biologically conceivable—yet unverified in humans and tempered by proglumide's weak CCK antagonism and the modest impact of meal fat content on vitamin D3 absorption in healthy subjects (PMID `24915331`).
- **Gastric Acid:** Systematic review data found insufficient evidence even for H2-receptor antagonists altering 25(OH)D levels (PMID `23307906`), making proglumide's milder gastrin-mediated acid suppression an unlikely driver of deficiency.

### 4. Pharmacodynamic & Safety Profile
No additive or synergistic risks—such as hypercalcemia, nephrotoxicity, hepatotoxicity, bleeding, or serotonergic effects—have been reported. Twelve-week Phase 1 trials reported good tolerability without blood chemistry abnormalities, though 2 of 8 chronic pancreatitis participants experienced nausea and diarrhea (PMID `38794273`). Crucially, patients receiving proglumide in modern trials (chronic pancreatitis, NASH, cirrhosis) frequently carry baseline disease-related risks for fat-soluble vitamin insufficiency independent of drug–nutrient interaction.

### 5. Clinical Discussion Points (Physician / Pharmacist)
- Confirm with the prescribing physician or pharmacist before starting or changing any vitamin D3 supplement alongside prescription or investigational proglumide.
- In underlying chronic pancreatitis, cholestasis, or liver disease, discuss whether periodic 25(OH)D and calcium monitoring is appropriate.
- Report persistent gastrointestinal symptoms (e.g., nausea or diarrhea) that could affect nutrient intake or absorption.

```json
{
  "id": "vitamin_d3_plus_proglumide",
  "pair_a": "Vitamin D3",
  "pair_b": "Proglumide",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Proglumide",
  "name_en": "Vitamin D3 + Proglumide",
  "subtitle_fr": "Aucune interaction clinique documentée ; pistes biliaires et FXR purement théoriques",
  "subtitle_en": "No documented clinical interaction; biliary and FXR pathways remain theoretical",
  "verdict_fr": "Aucune interaction clinique directe ni contre-indication n'est documentée entre la vitamine D3 (cholécalciférol) et le proglumide. Aucune interférence CYP450, UGT ou P-gp n'est établie. Seules des hypothèses précliniques indirectes (flux biliaire, récepteur FXR) existent, sans preuve chez l'humain. Comme le proglumide est un médicament sur ordonnance ou expérimental, toute supplémentation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "No direct clinical interaction or contraindication is documented between vitamin D3 (cholecalciferol) and proglumide. No CYP450, UGT, or P-gp interference is established. Only indirect preclinical hypotheses involving bile flow and FXR signaling exist, without human evidence. Because proglumide is a prescription or investigational medication, any supplementation should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Aucune étude ne décrit d'inhibition ou d'induction enzymatique (CYP2R1, CYP27B1, CYP24A1, CYP3A4, UGT) ni d'effet sur la P-gp par le proglumide, dont l'élimination plasmatique est rapide (demi-vie ~3 h) avec forte excrétion urinaire. Sur le plan théorique, la vitamine D3 dépend des acides biliaires pour son absorption micellaire. Chez le rat, le proglumide IV réduit la sécrétion biliaire d'acides biliaires tout en augmentant le débit biliaire ; chez la souris NASH, il agit comme agoniste partiel du FXR (affinité ~215 nM), un récepteur nucléaire lié au métabolisme biliaire comme le VDR. Ces signaux précliniques restent non démontrés chez l'humain.",
  "mechanism_en": "No studies describe CYP2R1, CYP27B1, CYP24A1, CYP3A4, UGT, or P-gp modulation by proglumide, which exhibits rapid elimination (half-life ~3 h) and substantial urinary excretion. Theoretically, vitamin D3 requires bile acids for intestinal micellar absorption. In anesthetized rats, IV proglumide increased bile flow while decreasing biliary bile acid excretion; in murine NASH, it acted as a partial FXR agonist (~215 nM affinity), a nuclear receptor sharing bile-acid signaling pathways with VDR. These preclinical findings remain unconfirmed in humans, and no additive pharmacodynamic toxicity (e.g., hypercalcemia) is known.",
  "clinical_evidence_fr": "La recherche PubMed directe « vitamine D3 + proglumide » ne recense aucune étude clinique, cohorte ni cas rapporté. Les données humaines modernes sur le proglumide proviennent d'essais de phase 1 (NASH à 800–1600 mg/j et pancréatite chronique à 1200 mg/j sur 12 semaines), montrant une bonne tolérance globale sans anomalie biologique notable, malgré des nausées/diarrhées chez 2 patients sur 8 dans la pancréatite chronique. Une étude pharmacocinétique orale (sujets sains et cirrhose Child-Pugh A/B) confirme un Tmax ~1 h et une demi-vie ~3 h. Les revues sur la vitamine D notent qu'orlistat ou olestra réduisent probablement son absorption, mais qu'aucun signal n'implique le proglumide ou clairement les anti-H2.",
  "clinical_evidence_en": "Direct PubMed searches for vitamin D3 plus proglumide return zero clinical trials, cohorts, or case reports. Modern human proglumide data come from 12-week Phase 1 studies (NASH at 800–1600 mg/day; chronic pancreatitis at 1200 mg/day) showing good tolerability without blood chemistry abnormalities, though 2 of 8 chronic pancreatitis subjects had nausea and diarrhea. A single-dose oral PK study across healthy adults and Child-Pugh A/B cirrhosis reported Tmax ~1 h and elimination half-life ~3 h. Vitamin D reviews note impaired absorption with orlistat or olestra, but no evidence implicates proglumide or clearly links H2 blockers to low 25(OH)D.",
  "guidance_fr": "Discutez systématiquement avec le médecin prescripteur ou le pharmacien avant d'associer la vitamine D3 au proglumide, en particulier dans le cadre d'un essai clinique ou d'une prescription spécialisée. Aucun ajustement de dose ni espacement n'est imposé par les données actuelles. Toutefois, les pathologies ciblées par le proglumide (pancréatite chronique, NASH, cirrhose) exposent déjà à un risque accru de déficit en vitamines liposolubles : demandez si un suivi biologique de la 25(OH)D et de la calcémie est pertinent, et signalez toute diarrhée ou nausée persistante.",
  "guidance_en": "Always discuss starting or changing vitamin D3 supplementation with the prescribing physician or pharmacist when taking proglumide, especially in a specialist or clinical-trial setting. Current evidence establishes no mandatory dose adjustment or separation interval. However, underlying conditions studied with proglumide (chronic pancreatitis, NASH, cirrhosis) independently carry risks for fat-soluble vitamin insufficiency; ask whether monitoring serum 25(OH)D and calcium is appropriate, and report any persistent nausea or diarrhea that could affect nutrient absorption.",
  "pmids": [
    "35336003",
    "36087237",
    "38794273",
    "35163821",
    "8082506",
    "25073467",
    "23307906",
    "24915331"
  ],
  "refs": [
    {
      "label": "Hsu et al. (2022) — Oral Proglumide Safety & PK in Hepatic Impairment (Pharmaceutics)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35336003/"
    },
    {
      "label": "Rabiee et al. (2022) — Proglumide Phase 1 Safety & Dosing Study in NASH (Clin Pharmacol Ther)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36087237/"
    },
    {
      "label": "Ciofoaia et al. (2024) — Proglumide Phase 1 Trial in Chronic Pancreatitis (Pharmaceutics)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38794273/"
    },
    {
      "label": "Gay et al. (2022) — Proglumide FXR Interaction & Microbiome in Murine NASH (Int J Mol Sci)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35163821/"
    },
    {
      "label": "Robien et al. (2013) — Drug–Vitamin D Interactions Systematic Review (Nutr Clin Pract)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Borel et al. (2015) — Vitamin D Bioavailability: State of the Art (Crit Rev Food Sci Nutr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24915331/"
    }
  ]
}
```