<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_sodium_phenylbutyrate | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Synthesis: Vitamin D3 + Sodium Phenylbutyrate

**Classification:** `SYNERGY` | **Severity:** `2 / 4` (context-dependent synergy; reassuring trial safety, Rx-context vigilance required)

#### 1. Regulatory & Pharmacokinetic Context
Sodium phenylbutyrate (4-PBA) is a prescription nitrogen-scavenging prodrug for urea cycle disorders (UCDs) dosed at **450–600 mg/kg/day** (<20 kg) or **9.9–13.0 g/m²/day** (≥20 kg). It converts to phenylacetate, which conjugates with glutamine into renally excreted phenylacetylglutamine. Official FDA labeling (PHEBURANE, DailyMed `d15f2cbf-4d22-40b5-8ef9-16b9d323a7f9`) lists **no drug interaction or contraindication with vitamin D3 (cholecalciferol)**. Labeled interactions instead involve corticosteroids, valproic acid, and haloperidol (hyperammonemia risk) and probenecid (reduced renal clearance of phenylacetate/phenylacetylglutamine causing neurotoxicity).

No major clinical CYP450 interaction between cholecalciferol and sodium phenylbutyrate is documented. Although human macrophage data (PMID `26133770`) show 4-PBA + 25(OH)D3 co-regulate vitamin D-response genes including `CYP24A1` (the catabolic 24-hydroxylase), **human RCTs demonstrated robust plasma 25(OH)D3 repletion** without blunting (Ethiopia TB: mean 34.7 → 127.4 nmol/L, *p* < 0.0001; Ethiopia HIV: median 37.5 → 115.5 nmol/L, *p* < 0.0001).

**Food-effect timing note:** Per PHEBURANE labeling, a high-fat meal lowers phenylbutyrate AUC by **40–45%** and *C*max by **55%** (normal-fat, low-protein meal: AUC **−56–63%**, *C*max **−43–45%** vs fasted). Because vitamin D3 is fat-soluble and often taken with fatty meals, patients using prescription sodium phenylbutyrate should confirm exact meal-timing instructions for their specific formulation with their pharmacist or physician.

#### 2. Mechanistic Pharmacodynamic Synergy
Human cell models confirm innate-immunity synergy between 4-PBA and vitamin D metabolites:
- **Cathelicidin (`CAMP`/LL-37):** 4-PBA (0.4–4 mM) + 25(OH)D3 synergistically induce `CAMP`, `CYP24A1`, `CXCL10`, and `IL-37` via MAPK signaling in human macrophages; 4-PBA is also directly bacteriostatic against *M. tuberculosis* (MIC99 1 mM, 0.25 mM at lower pH; PMID `26133770`).
- **Autophagy:** 4-PBA + 1,25(OH)2D3 overcome *M. tuberculosis*-induced LL-37 suppression and trigger LL-37-dependent autophagy via P2RX7, cytosolic Ca²⁺, AMPK, and PtdIns3K (PMID `26218841`).

#### 3. Human Clinical Trial Evidence
PubMed-indexed trials tested oral vitamin D3 (**5,000 IU/day**) with phenylbutyrate (typically **2 × 500 mg/day**, ~10–20× below adult UCD doses):
- **Bangladesh TB RCT (`NCT01580007`, *n* = 288, PMID `26394045`):** Week-4 sputum culture negativity was **71% (46/65)** for PBA+vitD3 (OR 3.42, *p* = 0.001) and **61.3% (38/62)** for vitD3 alone (OR 2.2, *p* = 0.032) vs **42.2% (27/64)** for placebo. A secondary analysis (PMID `29973153`) reported lower PBMC cytokines/chemokines, reduced ER-stress `XBP1spl` mRNA (*p* < 0.03), and increased LC3 autophagy markers (*p* < 0.037).
- **Ethiopia TB RCT (mITT *n* = 348, 16 weeks, PMID `29696707`):** Primary clinical TB score improved at week 8 (**−0.52**, 95% CI −0.93 to −0.10, *p* = 0.015), modified score improved at weeks 8 (−0.58, *p* = 0.01) and 16 (−0.34, *p* = 0.03), and clinical adverse events were **lower than placebo (12.6% vs 24.3%)**, but sputum-smear conversion did not differ (*p* = 0.98).
- **Ethiopia HIV-1 RCT (`NCT01702974`, mITT *n* = 197, 16 weeks, PMID `30634590`) & gut substudy (*n* = 167, PMID `31330899`):** Well tolerated with strong 25(OH)D3 elevation, **but null** for viral load, CD4⁺/CD8⁺ counts, BMI/MUAC, sCD14, kynurenine/tryptophan ratio, TMAO, choline, and microbiota diversity (OTUs *p* = 0.71, Shannon *p* = 0.82).

#### 4. Safety & Physician/Pharmacist Guidance
- **No self-directed use:** Benefit is limited to adjunctive host-directed TB research; evidence does not support self-initiating this pairing for general health, longevity, or HIV.
- **UCD Rx context:** Prescribing labels warn of **sodium load (124 mg Na/g)**, **hypokalemia**, **edema/renal/hepatic caution**, and **phenylacetate neurotoxicity**, with **renal tubular acidosis** reported on generic tablet labels. Any vitamin D3 supplementation (e.g., for restricted metabolic diets) should be guided by the clinician, with monitoring of serum 25(OH)D, calcium, potassium, renal/hepatic function, and formulation-specific meal timing.

```json
{
  "id": "vitamin_d3_plus_sodium_phenylbutyrate",
  "pair_a": "Vitamin D3",
  "pair_b": "Sodium Phenylbutyrate",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Vitamine D3 + Phénylbutyrate de sodium",
  "name_en": "Vitamin D3 + Sodium Phenylbutyrate",
  "subtitle_fr": "Synergie immunitaire innée (LL-37) documentée en essai TB à faible dose ; effets nuls dans le VIH et vigilance Rx dans les troubles du cycle de l'urée",
  "subtitle_en": "Innate immune (LL-37) synergy documented in low-dose TB trials; null in HIV and Rx monitoring required in urea cycle disorders",
  "verdict_fr": "Synergie pharmacodynamique ciblée mais dépendante du contexte (gravité 2/4 : tolérance rassurante aux doses étudiées, vigilance liée au statut Rx). Aucune interaction nocive ni contre-indication ne figure dans l'étiquetage FDA du phénylbutyrate de sodium. À faibles doses d'appoint (1 g/j + 5 000 UI/j de vitamine D3), l'association augmente la cathélicidine LL-37 et améliore certains critères cliniques ou microbiologiques dans la tuberculose pulmonaire, mais reste sans effet dans le VIH-1 non traité. En usage prescrit pour les troubles du cycle de l'urée (doses 10 à 20 fois supérieures), toute supplémentation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Targeted, context-dependent pharmacodynamic synergy (severity 2/4: reassuring tolerability at trial doses, Rx-context vigilance required). No harmful interaction or contraindication is listed in FDA sodium phenylbutyrate labeling. At low adjunctive doses (1 g/day plus 5,000 IU/day vitamin D3), the pair boosts cathelicidin LL-37 and improves selected clinical or microbiological endpoints in pulmonary tuberculosis, yet shows null efficacy in treatment-naïve HIV-1. In approved urea cycle disorder (UCD) use—at doses roughly 10 to 20 times higher—any vitamin D3 supplementation requires physician or pharmacist discussion.",
  "mechanism_fr": "Synergie pharmacodynamique immunitaire et nucléaire : le phénylbutyrate de sodium (4-PBA, prodrogue convertie en phénylacétate puis conjuguée à la glutamine en phénylacétylglutamine éliminée par voie rénale) coopère avec les métabolites de la vitamine D3 (25(OH)D3 et 1,25(OH)2D3) pour induire de façon synergique le gène CAMP (peptide LL-37) via MAPK et activer une autophagie dépendante de LL-37 (P2RX7/Ca2+/AMPK/PtdIns3K). In vitro, le 4-PBA co-induit aussi CYP24A1 (catabolisme de la vitamine D), sans toutefois freiner l'élévation plasmatique de la 25(OH)D3 dans les essais humains. Aucune interaction CYP clinique majeure n'est établie. Détail pratique (Pheburane) : un repas gras réduit l'AUC du 4-PBA de 40 à 45 % et sa Cmax de 55 %, alors que la vitamine D3 est liposoluble.",
  "mechanism_en": "Primarily nuclear and innate-immune pharmacodynamic synergy: sodium phenylbutyrate (4-PBA, a prodrug converted to phenylacetate and conjugated with glutamine to renally excreted phenylacetylglutamine) cooperates with vitamin D3 metabolites (25(OH)D3 and 1,25(OH)2D3) to synergistically induce CAMP (cathelicidin LL-37) via MAPK signaling and trigger LL-37-dependent autophagy (P2RX7/Ca2+/AMPK/PtdIns3K). In vitro, 4-PBA also co-induces CYP24A1 (vitamin D catabolic enzyme), yet human RCTs show robust plasma 25(OH)D3 repletion with no blunting. No major clinical CYP interaction is established. Practical PK note (Pheburane label): a high-fat meal lowers phenylbutyrate AUC by 40-45% and Cmax by 55%, whereas vitamin D3 is fat-soluble.",
  "clinical_evidence_fr": "Quatre publications cliniques majeures évaluent l'association vitamine D3 (5 000 UI/j) + phénylbutyrate (souvent 2 × 500 mg/j). Au Bangladesh (TB, n = 288, NCT01580007), la culture négative à S4 atteint 71 % (46/65, OR 3,42, p = 0,001) avec l'association et 61,3 % (38/62, OR 2,2, p = 0,032) sous vitamine D3 seule, contre 42,2 % (27/64) sous placebo. En Éthiopie (TB, mITT n = 348, 16 sem.), le score clinique TB baisse à S8 (-0,52, p = 0,015) avec moins d'événements indésirables (12,6 % vs 24,3 %), mais sans effet sur les frottis (p = 0,98). Dans le VIH-1 non traité (n = 197 ; sous-étude n = 167), la tolérance est bonne et la 25(OH)D3 monte nettement, sans gain sur la charge virale, les CD4, le microbiote ni l'inflammation intestinale. Aucun essai PK n'évalue les fortes doses Rx (cycle de l'urée).",
  "clinical_evidence_en": "Multiple randomized human trials evaluate oral vitamin D3 (5,000 IU/day) plus phenylbutyrate (typically 2 × 500 mg/day). In Bangladesh (TB, n = 288, NCT01580007), week-4 culture negativity reached 71% (46/65, OR 3.42, p = 0.001) with combination therapy and 61.3% (38/62, OR 2.2, p = 0.032) with vitamin D3 alone vs 42.2% (27/64) with placebo; a secondary analysis showed lower PBMC cytokines, reduced XBP1spl, and higher LC3 autophagy markers. In Ethiopia (TB, mITT n = 348, 16 wk), clinical TB score improved at wk 8 (-0.52, p = 0.015) with fewer adverse events (12.6% vs 24.3%), but smear conversion was unchanged (p = 0.98). In untreated HIV-1 (n = 197; substudy n = 167), tolerability was good and 25(OH)D3 rose markedly, with null viral load, CD4, microbiota, and gut-inflammation outcomes. No PK trial tests high UCD Rx doses.",
  "guidance_fr": "Le phénylbutyrate de sodium est un médicament sur prescription spécialisée : ne jamais l'initier en automédication (infections, longévité) ni modifier la dose ou la prise alimentaire sans avis médical. Discuter toute supplémentation en vitamine D3 avec le médecin ou le pharmacien, surtout dans les troubles du cycle de l'urée où les doses prescrites (9,9–13,0 g/m²/j ou 450–600 mg/kg/j) apportent une forte charge sodique (124 mg Na/g) avec risques d'hypokaliémie, d'œdème et de neurotoxicité (phénylacétate). Vérifier la formulation exacte (effet alimentaire de Pheburane vs vitamine D3 liposoluble), les fonctions rénale et hépatique, la kaliémie, la calcémie et la 25(OH)D3. Les interactions FDA majeures concernent les corticoïdes, l'acide valproïque, l'halopéridol et le probénécide.",
  "guidance_en": "Sodium phenylbutyrate is a specialist prescription drug: never self-initiate this pairing for infections or longevity, and never alter Rx dosing or meal timing independently. Always discuss any vitamin D3 supplementation with the prescribing physician or pharmacist. This matters especially in urea cycle disorders, where approved doses (9.9-13.0 g/m²/day or 450-600 mg/kg/day) carry substantial sodium load (124 mg Na/g) and labeled risks of hypokalemia, edema, and phenylacetate neurotoxicity, requiring caution in renal or hepatic impairment. Confirm formulation-specific meal timing (e.g., Pheburane food effect vs fat-soluble vitamin D3) and discuss monitoring of serum 25(OH)D, calcium, potassium, and renal/hepatic labs. Labeled drug interactions primarily involve corticosteroids, valproic acid, haloperidol, and probenecid.",
  "pmids": [
    "26394045",
    "29696707",
    "30634590",
    "31330899",
    "29973153",
    "26133770",
    "26218841"
  ],
  "refs": [
    {
      "label": "PubMed 26394045 — Bangladesh Pulmonary TB RCT (PLoS One, 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26394045/"
    },
    {
      "label": "PubMed 29696707 — Ethiopia Pulmonary TB RCT (J Intern Med, 2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29696707/"
    },
    {
      "label": "PubMed 30634590 — Ethiopia HIV-1 RCT (Nutrients, 2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30634590/"
    },
    {
      "label": "PubMed 26133770 — Macrophage Synergy & CYP24A1 Study (PLoS Pathog, 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26133770/"
    },
    {
      "label": "DailyMed FDA Label — PHEBURANE (sodium phenylbutyrate)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d15f2cbf-4d22-40b5-8ef9-16b9d323a7f9"
    }
  ]
}
```