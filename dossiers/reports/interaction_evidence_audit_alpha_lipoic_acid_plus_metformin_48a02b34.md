<!-- task_key=interaction_evidence_audit:alpha_lipoic_acid_plus_metformin | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Clinical Pharmacology Verdict
**Classification: `CAUTION` (Severity 2 / 4)** — Alpha-lipoic acid (ALA) and metformin have **no documented pharmacokinetic contraindication** and share plausible complementary metabolic mechanisms. However, classifying this OTC×Rx pair as confirmed human `SYNERGY` would overstate the evidence: direct human combination data are limited to a single small PCOS pilot trial, the strongest synergy claim is preclinical (rats), monotherapy meta-analyses show inconsistent glycemic effects, and regulatory pharmacovigilance flags a rare but serious immune-mediated hypoglycemia risk (EFSA 2021).

### 1. Pharmacokinetic (PK) Assessment
- **CYP450 enzymes:** Metformin is not metabolized by hepatic CYP enzymes and does not induce or inhibit major CYP isoforms. ALA is cleared mainly via beta-oxidation and conjugation pathways rather than major CYP oxidation. Clinically relevant CYP-mediated interaction is therefore not expected.
- **Membrane transporters (OCT1, OCT2, MATE1/MATE2-K):** Metformin disposition depends critically on hepatic OCT1 uptake and renal OCT2/MATE-mediated secretion. No human pharmacokinetic interaction study confirming clinically meaningful ALA inhibition of OCT1, OCT2, or MATE transporters was identified in PubMed during this audit.
- **Absorption / chelation:** Direct human bioavailability or metformin Cmax/AUC alteration studies with oral ALA are lacking.

### 2. Pharmacodynamic (PD) Mechanisms
- **Complementary metabolic signaling:** Both agents converge on AMPK activation and peripheral insulin sensitivity, while ALA contributes direct redox buffering and Nrf2 pathway stimulation. In a streptozotocin-nicotinamide type 2 diabetic rat model (PMID `40723442`), co-administration produced statistically synergistic Nrf2 nuclear translocation (3.9-fold), AMPK phosphorylation (3.2-fold), and mitochondrial ATP recovery (CI < 1.0, p < 0.01). Because this is strictly **preclinical**, human clinical translation remains unproven.
- **Insulin Autoimmune Syndrome (Hirata Disease):** ALA contains a sulfhydryl moiety capable of inducing endogenous insulin autoantibodies in genetically susceptible individuals carrying **HLA-DRB1*04:03** or **HLA-DRB1*04:06** (PMID `24111525`, 6 Caucasian cases presenting 30–120 days after 600 mg/day ALA with spontaneous fasting/postabsorptive hypoglycemia).

### 3. Human Clinical Evidence Summary
- **Direct combination data (low certainty, narrow indication):** One randomized pilot study in 40 women with PCOS undergoing ICSI (6 weeks; metformin 1,500 mg/day ± ALA 1,800 mg/day) reported lower fasting blood glucose, insulin, LH, LH/FSH, and MDA, higher total antioxidant capacity, and improved oocyte maturation/fertilization, with **no significant difference in pregnancy outcomes** (PMID `35501295`). No large randomized combination trial establishing additive safety and hard clinical endpoints in type 2 diabetes was identified.
- **Mixed ALA monotherapy meta-analyses:**
  - *Rahimlou et al., 2019* (41 RCTs; PMID `31221283`): modest reductions in fasting glucose (WMD −6.57 mg/dL, p = 0.016), HbA1c (WMD −0.35%, p = 0.004), TNF-α, IL-6, and CRP; no significant change in insulin or HOMA-IR (16/41 trials rated poor quality).
  - *Mahmoudi-Nezhad et al., 2021* (28 RCTs, n = 1,016; PMID `33199187`): reduced insulin (WMD −0.64, p = 0.04) and HOMA-IR (WMD −0.48, p = 0.002), **but no statistically significant change in glucose or HbA1c**.
- **Regulatory & clinical safety context:**
  - **EFSA NDA Panel (2021, PMID `34122657`, e06577):** concluded that ALA added to foods/supplements is likely to increase IAS risk in genetically predisposed individuals; risk cannot be quantified and **no safe dose threshold** could be established.
  - **Pharmacist interaction perspective (PMID `28826695`):** advises vigilance for additive hypoglycemia whenever glucose-lowering natural health products are combined with conventional antidiabetic therapy.
  - **Diagnostic confounder in neuropathy (PMID `32647958`):** long-term metformin can cause **iatrogenic vitamin B12 deficiency**, which must not be overlooked if a patient self-initiates ALA for tingling or neuropathic pain (ALA's efficacy in diabetic neuropathy itself remains debated).

### 4. Medical Safety Guidance (Physician / Pharmacist Discussion Only)
Because metformin is a prescription medication, **any decision to add alpha-lipoic acid should be reviewed directly with the prescribing physician or pharmacist** (no personal dosing recommendation is provided here). Clinicians typically weigh glycemic monitoring (especially if insulin or sulfonylureas are co-prescribed), vitamin B12 assessment in chronic metformin users with neuropathic symptoms, and awareness of unexplained hypoglycemia that could indicate rare ALA-induced Hirata disease.

```json
{
  "id": "alpha_lipoic_acid_plus_metformin",
  "pair_a": "Alpha-Lipoic Acid",
  "pair_b": "Metformin",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Acide alpha-lipoïque + Metformine",
  "name_en": "Alpha-Lipoic Acid + Metformin",
  "subtitle_fr": "Précaution modérée : signal d'hypoglycémie auto-immune (EFSA), suivi glycémique et preuves humaines encore limitées",
  "subtitle_en": "Moderate caution: rare autoimmune hypoglycemia signal (EFSA), glycemic monitoring, and limited human combo trials",
  "verdict_fr": "Association à surveiller (précaution 2/4), sans contre-indication pharmacocinétique démontrée. Des effets métaboliques complémentaires sont biologiquement plausibles et suggérés dans un petit essai pilote (SOPK) et chez l'animal, mais la synergie clinique dans le diabète de type 2 reste insuffisamment établie. La prudence s'impose en raison d'un signal de sécurité rare mais sérieux lié à l'acide alpha-lipoïque — le syndrome auto-immun d'insuline (maladie de Hirata) identifié par l'EFSA —, d'un risque potentiel d'hypoglycémie additive en cas d'autres antidiabétiques associés, et du risque de masquer une carence en vitamine B12 induite par la metformine.",
  "verdict_en": "Monitorable caution (2/4), with no established pharmacokinetic contraindication. Complementary metabolic and antioxidant effects are biologically plausible and suggested in a small PCOS pilot trial and preclinical rodent work, yet clinical synergy in type 2 diabetes remains insufficiently proven. Caution is warranted because of a rare but serious alpha-lipoic acid safety signal—insulin autoimmune syndrome (Hirata disease) flagged by EFSA—potential additive hypoglycemia when combined with additional antidiabetic drugs, and the risk of masking metformin-associated vitamin B12 deficiency when self-treating neuropathic symptoms.",
  "mechanism_fr": "Aucune interaction pharmacocinétique majeure médiée par les cytochromes P450 n'est attendue : la metformine n'est pas métabolisée par les CYP et est éliminée sous forme inchangée par voie rénale via les transporteurs OCT1 (foie), OCT2 et MATE1/MATE2-K (rein). L'acide alpha-lipoïque (ALA) est principalement dégradé par bêta-oxydation et conjugaison, et aucune étude humaine n'a documenté d'inhibition cliniquement pertinente d'OCT/MATE. Sur le plan pharmacodynamique, les deux composés convergent vers l'AMPK et la sensibilité à l'insuline, tandis que l'ALA active aussi la voie antioxydante Nrf2. Toutefois, son groupement sulfhydryle peut induire des auto-anticorps anti-insuline endogène chez des sujets génétiquement prédisposés (HLA-DRB1*04:03 ou *04:06), déclenchant des hypoglycémies sévères.",
  "mechanism_en": "No major CYP450-mediated pharmacokinetic interaction is expected: metformin bypasses CYP metabolism and is cleared unchanged renally via hepatic OCT1 uptake and renal OCT2/MATE1/MATE2-K transporters. Alpha-lipoic acid (ALA) undergoes primarily beta-oxidation and conjugation, and no human study has demonstrated clinically meaningful OCT/MATE inhibition modifying metformin exposure. Pharmacodynamically, both agents converge on AMPK activation and insulin sensitivity, while ALA also stimulates Nrf2 antioxidant defenses. However, ALA's sulfhydryl group can trigger autoantibodies against endogenous insulin in genetically susceptible carriers (HLA-DRB1*04:03 or *04:06), causing spontaneous hyperinsulinemic hypoglycemia (Hirata disease).",
  "clinical_evidence_fr": "Les essais cliniques humains testant directement l'association restent rares. Dans un essai pilote randomisé (n = 40 femmes SOPK en ICSI sur 6 semaines), l'ajout d'ALA (1 800 mg/j) à la metformine (1 500 mg/j) a réduit la glycémie à jeun, l'insuline et le stress oxydatif et amélioré certains paramètres ovocytaires, sans gain significatif sur la grossesse (PMID 35501295). La synergie Nrf2-AMPK très médiatisée provient d'un modèle préclinique de rat diabétique, non transposable directement à l'humain (PMID 40723442). En monothérapie, les méta-analyses divergent : baisse modeste de la glycémie (-6,57 mg/dL) et de l'HbA1c (-0,35 %) dans 41 ECR (PMID 31221283), contre absence d'effet sur la glycémie et l'HbA1c dans 28 ECR (PMID 33199187). L'EFSA (2021) a conclu que l'ALA ajouté augmente probablement le risque de syndrome auto-immun d'insuline sans seuil sûr définissable (PMID 34122657).",
  "clinical_evidence_en": "Direct human trials of the combination remain scarce. In a small randomized pilot (n=40 women with PCOS undergoing ICSI for 6 weeks), adding ALA (1,800 mg/day) to metformin (1,500 mg/day) reduced fasting glucose, insulin, and oxidative stress and improved selected oocyte indices without changing pregnancy rates (PMID 35501295). Widely cited Nrf2-AMPK synergy data derive from a preclinical diabetic rat study, not human outcomes (PMID 40723442). Monotherapy meta-analyses conflict: modest fasting glucose (-6.57 mg/dL) and HbA1c (-0.35%) reductions across 41 RCTs (PMID 31221283) versus no glucose or HbA1c effect in 28 RCTs (PMID 33199187). EFSA (2021) concluded supplemental ALA likely increases insulin autoimmune syndrome risk with no definable safe threshold (PMID 34122657).",
  "guidance_fr": "Tout ajout d'acide alpha-lipoïque à un traitement par metformine doit être discuté au préalable avec le médecin prescripteur ou le pharmacien ; aucun schéma posologique personnel ne peut être recommandé. En pratique médicale, le suivi porte sur la glycémie capillaire et l'HbA1c (notamment si d'autres hypoglycémiants comme l'insuline ou un sulfamide sont associés), la recherche de symptômes d'hypoglycémie inhabituelle pouvant évoquer une maladie de Hirata (conduisant à réévaluer rapidement l'arrêt du complément), ainsi que le bilan de la vitamine B12 devant des symptômes neuropathiques sous metformine au long cours.",
  "guidance_en": "Discuss adding alpha-lipoic acid to metformin with the prescribing physician or pharmacist beforehand; no personal dosing regimen can be recommended here. Clinical oversight focuses on monitoring blood glucose and HbA1c—particularly if insulin, sulfonylureas, or other glucose-lowering drugs are co-prescribed—watching for unexplained fasting or postprandial hypoglycemia suggestive of rare Hirata disease (prompting urgent medical review and potential supplement cessation), and checking vitamin B12 status before attributing neuropathic symptoms solely to diabetic neuropathy during long-term metformin therapy.",
  "pmids": [
    "35501295",
    "40723442",
    "34122657",
    "24111525",
    "31221283",
    "33199187",
    "28826695",
    "32647958"
  ],
  "refs": [
    {
      "label": "PubMed 35501295 - ALA + Metformin in PCOS/ICSI pilot trial (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35501295/"
    },
    {
      "label": "PubMed 40723442 - Preclinical Nrf2-AMPK synergy study (2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40723442/"
    },
    {
      "label": "EFSA Journal 2021 - ALA & insulin autoimmune syndrome (e06577)",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/6577"
    },
    {
      "label": "PubMed 24111525 - ALA-associated Hirata disease case series (2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24111525/"
    },
    {
      "label": "PubMed 31221283 - ALA glycemic/inflammatory meta-analysis (2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31221283/"
    },
    {
      "label": "PubMed 33199187 - ALA dose-response glycemic meta-analysis (2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33199187/"
    }
  ]
}
```