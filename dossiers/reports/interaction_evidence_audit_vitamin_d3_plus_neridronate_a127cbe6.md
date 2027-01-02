<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_neridronate | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Neridronate (OTC x Rx)

**Classification:** `SYNERGY` | **Severity:** `1` (low/benign direct interaction risk; supportive co-therapy under medical oversight)

### 1. Pharmacokinetic Profile
Neridronate is a parenteral (IV/IM) nitrogen-containing bisphosphonate (amino-BP) used in osteogenesis imperfecta (OI), Paget's disease, complex regional pain syndrome type I (CRPS-1), and selected osteoporosis settings. Unlike oral bisphosphonates—where co-ingested calcium chelates the drug and reduces absorption—parenteral neridronate bypasses the GI tract. Lipophilic cholecalciferol (vitamin D3) does not chelate bisphosphonates and undergoes hepatic 25-hydroxylation and renal 1-alpha-hydroxylation. Neridronate undergoes no CYP450 hepatic metabolism, binds rapidly to hydroxyapatite, and is excreted unchanged renally. **No clinically relevant CYP450, P-gp, UGT, or absorption interaction** is expected.

### 2. Pharmacodynamic Synergy & Safety Balance
- **Hypocalcemia protection:** Rapid osteoclast inhibition abruptly lowers skeletal calcium efflux. Adequate 25(OH)D maintains intestinal calcium absorption and PTH homeostasis, buffering post-infusion hypocalcemia and secondary hyperparathyroidism.
- **Acute-phase reaction (APR) attenuation:** Amino-BPs activate gamma-delta T cells and inflammatory cytokines (fever, myalgia, arthralgia); vitamin D status inversely correlates with APR risk and severity.
- **Excess intake caveat:** Chronic vitamin D3 above the NIH ODS adult tolerable upper intake level (100 mcg / 4,000 IU/day without monitoring) risks hypercalcemia and hypercalciuria, relevant given unchanged renal clearance of neridronate.

### 3. Clinical Evidence (Live-Verified PubMed PMIDs)
- **PMID 32341811** (Maines et al., *J Pediatr Genet* 2020): Prospective study, 37 pediatric OI patients, single IV neridronate (1–2 mg/kg). Mild asymptomatic hypocalcemia occurred in 11% (T24) and 50% (T48), correlating linearly with baseline 25(OH)D at baseline, T24, and T48. Authors advise correcting low vitamin D before infusion.
- **PMID 41928901** (Costi et al., *Ther Adv Musculoskelet Dis* 2026, NAPOLEON): Retrospective pediatric cohort (n=37, IV neridronate, median 20-month follow-up). APR occurred in 62% (23/37). Chronic oral cholecalciferol was taken by 6/14 (43%) APR-negative vs 0/23 (0%) APR-positive patients (p = 0.001), though pre-infusion levels did not differ significantly (24.23 +/- 12.96 vs 27.56 +/- 11.81 ng/mL, p = 0.496). Hypocalcemia was rare and asymptomatic. Small retrospective design limits causal inference.
- **PMID 16091841** (Corrado et al., *Clin Rheumatol* 2005): In vitro human osteoblasts. Neridronate 10^-6 M plus vitamin D3 additively increased osteocalcin in normal and osteoporotic cells (not osteoarthritic); 10^-4 M reduced osteocalcin and inhibited vitamin D3 stimulation in osteoporotic cells. Preclinical only.
- **PMID 34154321** (Giannini et al., *Panminerva Med* 2021) & **PMID 18946626** (Adami et al., *Calcif Tissue Int* 2008): IM neridronate RCTs co-administered daily calcium + vitamin D (e.g., 500 mg Ca + 400 IU vitamin D in transplant osteopenia) across all arms, supporting safety of routine co-supplementation without isolating vitamin D alone.
- **Class data (IV zoledronic acid):** **PMID 20200999** (Bertoldo et al., *JBMR* 2010; n=90; adjusted OR 2.38, 95% CI 1.85–2.81 for APR with depleted 25(OH)D; fever r = -0.64, CRP r = -0.79); **PMID 29498910** (Crotti et al., *Endocr Pract* 2018; n=153; 25(OH)D <30 ng/mL, OR 4.2, 95% CI 2.1–8.2 for APR); **PMID 36299453** (Lu et al., *Front Endocrinol* 2022; n=2,095; +10 ng/mL 25(OH)D associated with adjusted OR 0.86, 95% CI 0.76–0.98 for fever >37.3 C).

### 4. Evidence Gaps & Clinical Framing
No adult factorial RCT directly compares neridronate + vitamin D3 versus neridronate alone. Direct data stem from small pediatric cohorts, background trial co-therapy, and IV zoledronate class extrapolation. Baseline 25(OH)D, calcium, phosphate, and renal assessment—plus any pre-infusion or maintenance supplementation—must be discussed exclusively with the prescribing physician or pharmacist.

```json
{
  "id": "vitamin_d3_plus_neridronate",
  "pair_a": "Vitamin D3",
  "pair_b": "Neridronate",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 + Néridronate",
  "name_en": "Vitamin D3 + Neridronate",
  "subtitle_fr": "Co-thérapie protectrice : prévient l'hypocalcémie et modère la réaction de phase aiguë sous supervision médicale",
  "subtitle_en": "Supportive co-therapy: mitigates hypocalcemia risk and acute-phase reactions under medical supervision",
  "verdict_fr": "Synergie clinique de soutien (risque d'interaction directe faible). Aucune interaction pharmacocinétique CYP450 ou d'absorption n'est attendue avec le néridronate administré par voie parentérale. À l'inverse, une carence en vitamine D3 expose à une hypocalcémie post-perfusion et semble accroître le risque de réaction de phase aiguë (RPA). Les données directes proviennent surtout d'études pédiatriques observationnelles, de travaux in vitro et d'essais utilisant une co-supplémentation systématique, complétés par des preuves de classe solides sur les amino-bisphosphonates intraveineux. L'absence d'essai factoriel comparant néridronate seul versus associé à la vitamine D3 limite la quantification exacte du bénéfice additionnel. Tout statut vitaminique et toute supplémentation doivent être discutés avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Supportive clinical synergy (low direct interaction risk). No CYP450 or oral absorption interaction is expected with parenterally administered neridronate. Conversely, vitamin D3 deficiency increases vulnerability to post-infusion hypocalcemia and appears linked to higher rates of acute-phase reactions (APRs). Direct neridronate evidence comes primarily from pediatric observational cohorts, in vitro osteoblast data, and randomized trials using background calcium plus vitamin D supplementation, reinforced by strong class evidence for intravenous nitrogen-containing bisphosphonates. No head-to-head factorial RCT has directly compared neridronate alone versus neridronate plus vitamin D3. Baseline vitamin D status and any supplementation should be discussed exclusively with the prescribing physician or pharmacist.",
  "mechanism_fr": "Pharmacocinétique : le néridronate (amino-bisphosphonate IV/IM) échappe au métabolisme hépatique CYP450, contourne la chélation gastro-intestinale (contrairement aux bisphosphonates oraux face au calcium), se fixe rapidement à l'hydroxyapatite osseuse et s'élimine sous forme inchangée par voie rénale. Le cholécalciférol (lipophile) est hydroxylé au foie puis au rein sans compétition métabolique connue. Pharmacodynamie : en bloquant la résorption ostéoclastique, le néridronate réduit brusquement l'afflux de calcium osseux vers le sang ; une réserve adéquate en 25(OH)D maintient l'absorption intestinale du calcium et limite l'hypocalcémie et l'hyperparathyroïdie secondaire. Par ailleurs, la vitamine D module les cytokines et lymphocytes T gamma-delta impliqués dans la réaction de phase aiguë. Un excès chronique de vitamine D3 favoriserait à l'inverse une hypercalcémie, à éviter avant un agent éliminé par le rein.",
  "mechanism_en": "Pharmacokinetics: neridronate (IV/IM nitrogen-containing bisphosphonate) bypasses hepatic CYP450 metabolism and gastrointestinal chelation (unlike oral bisphosphonates exposed to calcium), binds rapidly to bone hydroxyapatite, and is excreted unchanged renally. Lipophilic cholecalciferol undergoes hepatic and renal hydroxylation without known metabolic competition. Pharmacodynamics: potent osteoclast inhibition acutely reduces calcium efflux from bone into circulation; adequate 25(OH)D preserves intestinal calcium absorption, buffering hypocalcemia and secondary hyperparathyroidism. Vitamin D also modulates gamma-delta T-cell proliferation and pro-inflammatory cytokine release implicated in bisphosphonate-triggered acute-phase reactions. Conversely, excessive chronic vitamin D3 intake can induce hypercalcemia and hypercalciuria, relevant to renal safety alongside renally cleared agents.",
  "clinical_evidence_fr": "Preuves directes : chez 37 enfants avec ostéogenèse imparfaite (néridronate IV 1–2 mg/kg), une hypocalcémie légère/asymptomatique est apparue chez 11 % à 24 h et 50 % à 48 h, corrélée à la 25(OH)D initiale (PMID 32341811). Cohorte pédiatrique NAPOLEON (n=37, néridronate IV) : 0/23 cas avec RPA contre 6/14 (43 %) sans RPA prenaient du cholécalciférol oral chronique (p=0,001), sans écart de vitaminémie pré-perfusion (p=0,496 ; PMID 41928901). In vitro (ostéoblastes humains), néridronate 10^-6 M + vitamine D3 augmente l'ostéocalcine de façon additive, effet inversé à 10^-4 M dans l'ostéoporose (PMID 16091841). Des ECR (néridronate IM) associaient calcium + vitamine D chez tous les patients (PMID 34154321, 18946626). Preuves de classe (zolédronate IV) : 25(OH)D basse liée au risque accru de RPA et de fièvre (PMID 20200999, 29498910, 36299453).",
  "clinical_evidence_en": "Direct evidence: in 37 children with osteogenesis imperfecta given single IV neridronate (1–2 mg/kg), mild asymptomatic hypocalcemia occurred in 11% at 24 h and 50% at 48 h, correlating linearly with baseline 25(OH)D (PMID 32341811). In the retrospective pediatric NAPOLEON cohort (n=37, IV neridronate), 0/23 APR+ versus 6/14 (43%) APR- patients received chronic oral cholecalciferol (p=0.001), although pre-infusion vitamin D levels did not differ significantly (p=0.496; PMID 41928901). In vitro in human osteoblasts, neridronate 10^-6 M plus vitamin D3 additively increased osteocalcin in normal and osteoporotic cells, whereas 10^-4 M blunted vitamin D3 stimulation in osteoporotic cells (PMID 16091841). IM neridronate RCTs routinely co-administered calcium plus vitamin D (PMID 34154321, 18946626). IV zoledronate class data confirm lower 25(OH)D strongly raises APR and fever odds (PMID 20200999, 29498910, 36299453).",
  "guidance_fr": "Le néridronate étant un médicament de prescription spécialisée, toute décision concernant la vitamine D3 relève exclusivement d'un échange avec le médecin prescripteur ou le pharmacien. En pratique clinique, il est recommandé de vérifier avant l'instauration du traitement la calcémie, la phosphorémie, la fonction rénale et le statut en 25(OH)D, afin de corriger toute carence en amont et de réduire le risque d'hypocalcémie ou de réaction de phase aiguë. Ne jamais initier ni modifier seul une supplémentation à forte dose (la limite supérieure de sécurité adulte NIH ODS est de 100 µg / 4 000 UI/jour hors suivi médical, en raison du risque d'hypercalcémie). Consulter rapidement en cas de signes d'hypocalcémie (paresthésies, crampes, spasmes musculaires) ou de symptômes fébriles persistants après une perfusion. Ce contenu est informatif et ne remplace pas un avis médical.",
  "guidance_en": "Because neridronate is a specialist prescription therapy, any decision about vitamin D3 supplementation must be discussed exclusively with the prescribing physician or pharmacist. Clinicians typically evaluate baseline serum calcium, phosphate, renal function, and 25(OH)D before treatment so any deficiency is corrected ahead of infusion to reduce hypocalcemia and acute-phase reaction risk. Do not self-initiate or escalate high-dose vitamin D3 supplements independently (the NIH ODS adult tolerable upper intake level is 100 mcg / 4,000 IU/day without medical monitoring due to hypercalcemia risk). Patients should promptly report potential hypocalcemia symptoms (paresthesias, muscle cramps, tetany) or persistent post-infusion fever. This summary is educational only and does not constitute personal dosing advice.",
  "pmids": [
    "32341811",
    "41928901",
    "16091841",
    "34154321",
    "18946626",
    "20200999",
    "29498910",
    "36299453"
  ],
  "refs": [
    {
      "label": "Maines et al. (2020) - Hypocalcemia post-neridronate & 25(OH)D in pediatric OI",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32341811/"
    },
    {
      "label": "Costi et al. (2026) - NAPOLEON pediatric IV neridronate safety & cholecalciferol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41928901/"
    },
    {
      "label": "Corrado et al. (2005) - Neridronate + vitamin D3 in human osteoblasts (in vitro)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16091841/"
    },
    {
      "label": "Giannini et al. (2021) - IM neridronate RCT with background Ca/vitamin D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34154321/"
    },
    {
      "label": "Bertoldo et al. (2010) - 25(OH)D & N-BP acute-phase response (class data)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20200999/"
    },
    {
      "label": "Crotti et al. (2018) - Zoledronic acid APR & protective 25(OH)D levels",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29498910/"
    }
  ]
}
```