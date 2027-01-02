<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_irbesartan | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Irbesartan

**Verdict:** `NEUTRAL` (Severity: `1` / 4) — *OTC × Rx combination; physician/pharmacist discussion framing only.*

### 1. Executive Assessment
No direct, clinically significant pharmacokinetic (PK) or pharmacodynamic (PD) interaction is established between **cholecalciferol (vitamin D3)** at physiological intakes and **plain irbesartan** (an AT1-receptor blocker, ARB). Large randomized trials also fail to confirm additive antihypertensive synergy from native vitamin D3. The practical hazard most often conflated with this pair involves **fixed-dose irbesartan/hydrochlorothiazide combinations**, where the **thiazide diuretic**—not irbesartan—impairs renal calcium excretion and can trigger hypercalcemia alongside calcium and/or high-dose vitamin D.

### 2. Pharmacokinetic Evaluation
- **Irbesartan disposition:** Modest hepatic biotransformation primarily via **CYP2C9**, with negligible **CYP3A4** involvement (DailyMed Avapro prescribing information; Yang et al., *Curr Drug Metab* 2016, PMID 27216792). No vitamin D3 interaction is listed.
- **Vitamin D3 disposition:** Activated hepatically by **CYP2R1** and renally by **CYP27B1**, then catabolized primarily by **CYP24A1** (*Chem Biol* 2014, PMID 24529992), with minor CYP3A4 contribution. A systematic review of 109 reports (Robien et al., *Nutr Clin Pract* 2013, PMID 23307906) found no established clinical interaction with ARBs or CYP2C9 inhibition, and no intestinal chelation or absorption interference is reported.

### 3. Pharmacodynamic & Human Clinical Evidence
- **Preclinical RAAS mechanism:** Active 1,25(OH)2D3 suppresses renin transcription via the vitamin D receptor (VDR) in VDR-null and wild-type mouse models (Li et al., *J Clin Invest* 2002, PMID 12122115).
- **Blood pressure (native vitamin D RCTs):** An individual patient data (IPD) meta-analysis of 46 RCTs (n = 4,541; IPD: 27 RCTs, n = 3,092) showed **no BP lowering**—trial-level SBP 0.0 mm Hg (95% CI −0.8 to 0.8), DBP −0.1 mm Hg (−0.6 to 0.5); IPD SBP −0.5 mm Hg (−1.3 to 0.4), DBP 0.2 mm Hg (−0.3 to 0.7) (Beveridge et al., *JAMA Intern Med* 2015, PMID 25775274).
- **Albuminuria under maximal RAS blockade:** A 1-month randomized pilot in 31 CKD patients compared cholecalciferol 100,000 IU every 10 days vs ergocalciferol 400 IU/day (Krummel et al., *Int Urol Nephrol* 2022, PMID 34286472). Within the high-dose arm, geometric mean UACR decreased −15% (99.8 to 84.7 mg/mmol, p = 0.046), with **no change in BP, 24 h urinary aldosterone, or captopril-stimulated active renin**.
- **Active Rx VDRAs vs OTC D3:** In the VITAL RCT (de Zeeuw et al., *Lancet* 2010, PMID 21055801; n = 281, type 2 diabetes on ACEi/ARB), **paricalcitol** (prescription VDR activator, **not** OTC cholecalciferol) at 2 µg/day yielded a −18% UACR difference vs placebo (95% CI −32 to 0, p = 0.053; sustained −18% to −28%, p = 0.014; combined groups −15%, p = 0.071). This cannot be extrapolated to OTC vitamin D3 as proven clinical synergy.

### 4. Confounding & Renal Safety Context
- **Calcium-Alkali-Thiazide Syndrome (CATS) case (PMID 33178509):** The sole direct PubMed hit (Rehan et al., *Cureus* 2020) reports severe hypercalcemia (23 mg/dL), metabolic alkalosis (pH 7.59, HCO3 33), and acute kidney injury (creatinine 1.9 vs 0.8 mg/dL baseline) in a post-parathyroidectomy patient taking **calcium carbonate 1 g TID, calcitriol 0.5 mcg BID, cholecalciferol 10,000 IU/day, chlorthalidone 25 mg/day, and irbesartan 300 mg/day**. The drivers were thiazide calcium retention, alkali/calcium load, and dual vitamin D therapy—not irbesartan itself. Indirectly, severe hypercalcemia with dehydration can still worsen pre-renal AKI under ARB-induced efferent arteriolar dilation.
- **Upper intake limits:** Both **EFSA (2023)** (critical endpoint: persistent hypercalciuria) and **NIH ODS** set the adult tolerable upper intake level (UL) at **100 µg/day (4,000 IU/day)** total vitamin D.

### 5. Medical Framing & Discussion Points
- Review all OTC supplements with the prescribing **physician or pharmacist**, verifying whether the prescription is **plain irbesartan** or an **irbesartan/hydrochlorothiazide** fixed-dose product.
- Never stop or adjust prescribed irbesartan, and do not substitute vitamin D3 for antihypertensive therapy.
- In CKD, older age, parathyroid disorders, or concomitant calcium/thiazide use, only the treating physician should decide on **calcium, creatinine, and potassium monitoring** (per Avapro labeling).

```json
{
  "id": "vitamin_d3_plus_irbesartan",
  "pair_a": "Vitamin D3",
  "pair_b": "Irbesartan",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Irbésartan",
  "name_en": "Vitamin D3 + Irbesartan",
  "subtitle_fr": "Aucune interaction directe établie avec l'irbésartan seul ; vérifier l'absence de diurétique thiazidique associé",
  "subtitle_en": "No direct interaction established with plain irbesartan; verify absence of a combined thiazide diuretic",
  "verdict_fr": "Neutre pour l'irbésartan seul aux apports usuels de vitamine D3 (cholécalciférol) : aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement établie ne contre-indique l'association. Les grands essais randomisés ne confirment pas non plus de synergie tensionnelle de la vitamine D3 en complément d'un blocage du SRAA. Deux nuances pratiques méritent toutefois un échange avec le médecin ou le pharmacien : distinguer l'irbésartan seul des associations fixes contenant un diurétique thiazidique (hydrochlorothiazide), qui majorent le risque d'hypercalcémie sous vitamine D/calcium, et éviter tout excès au-delà de la limite supérieure de sécurité.",
  "verdict_en": "Neutral for plain irbesartan at usual vitamin D3 (cholecalciferol) intakes: no clinically established direct pharmacokinetic or pharmacodynamic interaction contraindicates co-use. Large randomized trials also fail to confirm additive blood-pressure synergy from vitamin D3 alongside RAAS blockade. Two practical nuances still warrant discussion with a physician or pharmacist: distinguish plain irbesartan from fixed-dose combinations containing a thiazide diuretic (hydrochlorothiazide), which increase hypercalcemia risk with vitamin D/calcium, and avoid intakes exceeding established upper safety limits.",
  "mechanism_fr": "Les voies métaboliques sont largement distinctes. L'irbésartan (ARA II) subit un métabolisme hépatique modeste principalement via le CYP2C9, avec un rôle négligeable du CYP3A4 (Yang et al., 2016 ; notice FDA Avapro). La vitamine D3 (cholécalciférol) est activée par le CYP2R1 (25-hydroxylation hépatique) puis le CYP27B1 (1α-hydroxylation rénale), et catabolisée par le CYP24A1 (avec une contribution mineure du CYP3A4), sans inhibition clinique démontrée du CYP2C9 ni interférence d'absorption. Sur le plan pharmacodynamique, la forme active 1,25(OH)2D3 réprime la transcription de la rénine via le VDR chez la souris (Li et al., 2002), mais la D3 native ne reproduit pas un effet clinique robuste sur le SRAA chez l'humain. Les alertes d'hypercalcémie impliquent surtout les thiazidiques associés ou des doses supraphysiologiques.",
  "mechanism_en": "Metabolic pathways are largely distinct. Irbesartan (an ARB) undergoes modest hepatic metabolism primarily via CYP2C9, with negligible CYP3A4 involvement (Yang et al., 2016; FDA Avapro label). Vitamin D3 (cholecalciferol) is activated by CYP2R1 (hepatic 25-hydroxylation) and CYP27B1 (renal 1α-hydroxylation), then catabolized by CYP24A1 (with minor CYP3A4 clearance), without demonstrated clinical CYP2C9 inhibition or absorption interference. Pharmacodynamically, active 1,25(OH)2D3 suppresses renin transcription via VDR in mice (Li et al., 2002), yet native D3 does not replicate robust systemic RAAS suppression in humans. Hypercalcemia signals mainly involve concomitant thiazide diuretics or supraphysiologic dosing.",
  "clinical_evidence_fr": "Aucune étude clinique directe ne démontre d'interaction avec l'irbésartan seul. Dans une méta-analyse sur 46 ECR (n = 4 541 ; données individuelles : 27 ECR, n = 3 092), la vitamine D n'abaisse pas la pression artérielle (PAS 0,0 mm Hg, IC 95 % −0,8 à 0,8 ; PAD −0,1 mm Hg, −0,6 à 0,5 ; Beveridge et al., 2015). Un pilote randomisé chez 31 patients MRC sous blocage maximal du SRAA a observé −15 % d'albuminurie intra-groupe sous cholécalciférol forte dose (p = 0,046) sans effet tensionnel ni sur la rénine ou l'aldostérone (Krummel et al., 2022). L'essai VITAL (n = 281, diabète de type 2) portait sur le paricalcitol (Rx actif), non la D3 OTC : UACR −18 % à 2 µg/j vs placebo (p = 0,053 ; effet soutenu p = 0,014). Le cas CATS (Rehan et al., 2020 ; calcémie 23 mg/dL, IRA) impliquait chlorthalidone, calcium 3 g/j, calcitriol et D3 10 000 UI/j, l'irbésartan 300 mg étant co-prescrit.",
  "clinical_evidence_en": "No direct human trial establishes an interaction with plain irbesartan. In a meta-analysis of 46 RCTs (n = 4,541; individual patient data: 27 RCTs, n = 3,092), vitamin D did not lower blood pressure (SBP 0.0 mm Hg, 95% CI −0.8 to 0.8; DBP −0.1 mm Hg, −0.6 to 0.5; Beveridge et al., 2015). A randomized pilot in 31 CKD patients on maximal RAS blockade saw a −15% within-group UACR drop with high-dose cholecalciferol (p = 0.046), with no effect on blood pressure, active renin, or aldosterone (Krummel et al., 2022). The VITAL trial (n = 281, type 2 diabetes) tested paricalcitol (prescription VDRA), not OTC D3: 2 µg/day yielded −18% UACR vs placebo (p = 0.053; sustained p = 0.014). The CATS case report (Rehan et al., 2020; calcium 23 mg/dL, AKI) involved chlorthalidone, calcium 3 g/day, calcitriol, and D3 10,000 IU/day, with irbesartan 300 mg as a co-medication.",
  "guidance_fr": "Avant de débuter, poursuivre ou augmenter une supplémentation en vitamine D3 sous irbésartan, en discuter avec le médecin prescripteur ou le pharmacien — en particulier pour vérifier qu'il s'agit bien d'irbésartan seul et non d'une association fixe avec l'hydrochlorothiazide. Ne jamais arrêter ni modifier la prescription d'irbésartan sans avis médical, et ne pas utiliser la vitamine D3 comme substitut antihypertenseur. À titre de repère réglementaire (EFSA 2023 et NIH ODS), la limite supérieure de sécurité adulte est de 100 µg/j (4 000 UI/j) toutes sources confondues. En cas d'insuffisance rénale chronique, d'âge avancé, d'hyperparathyroïdie ou de prise associée de calcium ou de thiazidique, seul le médecin évalue l'opportunité d'un suivi biologique (calcémie, créatinine, kaliémie selon la notice Avapro).",
  "guidance_en": "Before starting, continuing, or increasing vitamin D3 while prescribed irbesartan, discuss it with the prescribing physician or pharmacist—especially to verify the product is plain irbesartan rather than a fixed-dose hydrochlorothiazide combination. Never stop or adjust prescribed irbesartan without medical guidance, and do not rely on vitamin D3 to replace blood-pressure therapy. As regulatory context (EFSA 2023 and NIH ODS), the adult tolerable upper intake level is 100 µg/day (4,000 IU/day) from all sources combined. In chronic kidney disease, older age, parathyroid disorders, or concomitant calcium or thiazide use, only a physician should decide on laboratory monitoring (serum calcium, creatinine, and potassium per the Avapro label).",
  "pmids": [
    "25775274",
    "34286472",
    "21055801",
    "12122115",
    "27216792",
    "24529992",
    "23307906",
    "33178509"
  ],
  "refs": [
    {
      "label": "DailyMed — Avapro (irbesartan) Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7885b2a8-be4e-48ab-8113-4e6ab791eb98"
    },
    {
      "label": "NIH ODS — Vitamin D Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "EFSA NDA Panel (2023) — Vitamin D Tolerable Upper Intake Level",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/8145"
    },
    {
      "label": "PubMed 25775274 — Beveridge et al., JAMA Intern Med (2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "PubMed 34286472 — Krummel et al., Int Urol Nephrol (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34286472/"
    },
    {
      "label": "PubMed 33178509 — Rehan et al., Cureus (2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33178509/"
    }
  ]
}
```