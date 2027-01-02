<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_nipradilol | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Nipradilol

### 1. Verdict & Classification
- **Classification:** NEUTRAL (Severity 1/4 — no established direct interaction)
- **Evidence Scope:** Zero direct human trials, case reports, or pharmacokinetic studies evaluate co-administration of vitamin D3 (cholecalciferol) with nipradilol (`pubmed_pair_direct = 0`). Assessment relies on component pharmacology, nipradilol pharmacokinetic/clinical trials, and vitamin D3 randomized controlled trials (RCTs) addressing overlapping endpoints (blood pressure, intraocular pressure, and hypercalcemia).

### 2. Agent Profiles & Route Considerations
- **Vitamin D3 (Cholecalciferol, OTC):** Fat-soluble secosteroid converted via hepatic 25-hydroxylation and renal 1-alpha-hydroxylation into active calcitriol, regulating calcium-phosphate homeostasis. Excessive chronic intake can cause vitamin D toxicity marked by serum 25(OH)D > 150 ng/mL (375 nmol/L) and hypercalcemia (PMID 30294301).
- **Nipradilol (Rx):** Non-selective beta-adrenergic antagonist possessing alpha-1-blocking and nitric oxide (NO)-donating vasodilatory properties. Primarily marketed in Japan as a 0.25% twice-daily ophthalmic solution for glaucoma and normal-tension glaucoma (3-year RCT vs timolol, n=146; PMID 18773262), and also studied orally (6 mg single dose; PMID 18370546). Notably, topical ocular instillation produces measurable systemic exposure, significantly lowering mean blood pressure 3 hours post-instillation in healthy volunteers (n=7; PMID 11840351).

### 3. Pharmacokinetic Evaluation
- **Hepatic Metabolism & Clearance:** Single-dose oral nipradilol undergoes substantial first-pass hepatic metabolism including denitration to denitrated nipradilol; bioavailability and AUC rise significantly with aging and liver cirrhosis (PMID 18370546). No published human study establishes clinically meaningful competitive inhibition, induction, P-gp/UGT transport conflict, or intestinal absorption interference between cholecalciferol and nipradilol.
- **Route Margin:** Under standard ophthalmic dosing, absolute systemic exposure is far lower than oral cardiovascular regimens, further reducing theoretical metabolic interaction plausibility.

### 4. Pharmacodynamic Evaluation
- **Blood Pressure & RAAS:** Although calcium-regulatory hormones and vitamin D interact conceptually with the renin-angiotensin-aldosterone system (RAAS; PMID 25631218), the landmark systematic review and meta-analysis by Beveridge et al. (2015, JAMA Intern Med; PMID 25775274) demonstrated no blood pressure-lowering effect across 46 RCTs (n=4,541; SBP 0.0 mm Hg [95% CI -0.8 to 0.8]; DBP -0.1 mm Hg [95% CI -0.6 to 0.5]) or 27 individual-patient-data trials (n=3,092; SBP -0.5 mm Hg [95% CI -1.3 to 0.4]; DBP 0.2 mm Hg [95% CI -0.3 to 0.7]). No additive hypotensive risk or antihypertensive synergy is supported.
- **Intraocular Pressure (IOP) & Glaucoma:** Systematic review evidence notes mixed, non-definitive findings for vitamin D and glaucoma (PMID 35457041). In a nested case-control and 6-month RCT among adults with low 25(OH)D (vitamin D3 20,000 IU twice weekly vs placebo, n=39 per arm; PMID 23575211), baseline IOP did not differ by vitamin D status (15.9 vs 15.6 mmHg, p=0.56), and post-intervention IOP changes were identical (-0.8 vs -0.8 mmHg, p=0.92). Thus, no additive ocular hypotensive synergy with ophthalmic nipradilol is established.
- **Electrolyte/Calcium Safety:** Hypercalcemia from vitamin D toxicity (PMID 30294301) poses general cardiovascular and renal hazards independent of nipradilol, particularly if patients also use thiazide diuretics or calcium supplements; this is a class-unrelated vitamin D safety consideration rather than a specific interaction with nipradilol.

### 5. Clinical Framing (Physician/Pharmacist Discussion Only)
Because nipradilol is a prescription medication, any decision to start, stop, or adjust vitamin D3 supplementation—or to investigate potential cardiovascular/ocular symptoms—should be discussed with the prescribing physician, ophthalmologist, or pharmacist. Punctal occlusion advice for ophthalmic beta-blockers, review of hepatic function (relevant to oral nipradilol exposure), and verification of concurrent calcium/thiazide therapy should remain under clinician guidance. No personal dosing recommendation is provided here.

```json
{
  "id": "vitamin_d3_plus_nipradilol",
  "pair_a": "Vitamin D3",
  "pair_b": "Nipradilol",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Nipradilol",
  "name_en": "Vitamin D3 + Nipradilol",
  "subtitle_fr": "Aucune interaction clinique directe documentée ; ni synergie tensionnelle/oculaire ni conflit pharmacocinétique établi.",
  "subtitle_en": "No documented direct clinical interaction; neither blood-pressure/IOP synergy nor pharmacokinetic conflict established.",
  "verdict_fr": "NEUTRE (sévérité 1/4) : aucune étude clinique directe chez l'humain ne rapporte d'interaction entre la vitamine D3 (cholécalciférol) et le nipradilol (voie ophtalmique ou orale). Les essais randomisés montrent un effet nul de la vitamine D sur la pression artérielle comme sur la pression intraoculaire, écartant à la fois une synergie prouvée et une hypotension additive attendue aux apports usuels.",
  "verdict_en": "NEUTRAL (severity 1/4): no direct human clinical study documents an interaction between vitamin D3 (cholecalciferol) and nipradilol (ophthalmic or oral). Randomized trials show null effects of vitamin D on both blood pressure and intraocular pressure, arguing against either proven synergy or expected additive hypotension at routine intakes.",
  "mechanism_fr": "Le nipradilol est un bêtabloquant non sélectif doté d'une activité alpha-1-bloquante et donneuse de monoxyde d'azote (NO), surtout utilisé en collyre à 0,25 % dans le glaucome (mais capable d'une absorption systémique mesurable) et étudié par voie orale. Il subit une métabolisation hépatique incluant une dénitration (clairance réduite chez le sujet âgé ou cirrhotique). La vitamine D3 suit une 25-hydroxylation hépatique puis une 1α-hydroxylation rénale. Aucun conflit cliniquement démontré sur les enzymes hépatiques, transporteurs (P-gp, UGT) ou l'absorption digestive n'est établi. Sur le plan pharmacodynamique, malgré un lien conceptuel entre vitamine D et système rénine-angiotensine, aucun effet synergique tensionnel ou oculaire n'est confirmé ; seule une hypercalcémie liée à un surdosage en vitamine D représente un risque général indirect.",
  "mechanism_en": "Nipradilol is a non-selective beta-blocker with alpha-1-blocking and nitric oxide (NO)-donating activity, used mainly as 0.25% eye drops for glaucoma (with measurable systemic absorption) and studied orally. It undergoes hepatic metabolism including denitration, with reduced clearance in older adults and liver cirrhosis. Vitamin D3 undergoes hepatic 25-hydroxylation and renal 1-alpha-hydroxylation. No clinically established conflict involving hepatic enzymes, transporters (P-gp, UGT), or gastrointestinal absorption is documented. Pharmacodynamically, despite conceptual vitamin D interplay with the renin-angiotensin-aldosterone system, neither antihypertensive nor ocular hypotensive synergy is confirmed; only hypercalcemia from vitamin D toxicity poses a general indirect cardiovascular risk.",
  "clinical_evidence_fr": "Aucune publication PubMed directe ne porte sur l'association vitamine D3 + nipradilol. Pour le nipradilol, un essai randomisé sur 3 ans (n=146 ; PMID 18773262) confirme une efficacité ophtalmique comparable au timolol, une étude chez 7 volontaires sains note une baisse de la pression artérielle moyenne 3 h après instillation (PMID 11840351), et une étude orale (6 mg ; PMID 18370546) documente une biodisponibilité accrue avec l'âge et la cirrhose. Pour la vitamine D, la méta-analyse de Beveridge et al. (2015, JAMA Intern Med ; PMID 25775274) exclut tout effet tensionnel (46 essais, n=4 541 : PAS 0,0 mm Hg ; PAD -0,1 mm Hg ; données individuelles n=3 092 non significatives). L'essai randomisé de Krefting et al. (2014 ; PMID 23575211 ; 20 000 UI 2×/sem. vs placebo, 6 mois) ne montre aucun effet sur la pression intraoculaire (-0,8 vs -0,8 mmHg, p=0,92).",
  "clinical_evidence_en": "No direct PubMed publication evaluates vitamin D3 combined with nipradilol. For nipradilol, a 3-year RCT (n=146; PMID 18773262) shows ophthalmic efficacy similar to timolol, a healthy-volunteer trial records lower mean arterial pressure 3 hours post-instillation (PMID 11840351), and an oral 6 mg pharmacokinetic study (PMID 18370546) shows elevated bioavailability with aging and cirrhosis. For vitamin D, Beveridge et al. (2015, JAMA Intern Med; PMID 25775274) found no blood pressure reduction (46 RCTs, n=4,541: SBP 0.0 mm Hg; DBP -0.1 mm Hg; IPD n=3,092 null). In Krefting et al. (2014; PMID 23575211), 6 months of vitamin D3 (20,000 IU twice weekly vs placebo) showed no intraocular pressure difference (-0.8 vs -0.8 mmHg, p=0.92). Systematic review evidence on glaucoma remains inconclusive (PMID 35457041).",
  "guidance_fr": "Le nipradilol étant un médicament sur ordonnance, toute association avec un complément de vitamine D3 doit être abordée avec le médecin prescripteur, l'ophtalmologiste ou le pharmacien (aucun conseil posologique individuel n'est formulé ici). En pratique, il convient de discuter du bilan complet des traitements associés — en particulier diurétiques thiazidiques ou suppléments de calcium — et d'éviter les apports chroniques excessifs en vitamine D pouvant exposer à une toxicité et à une hypercalcémie (25(OH)D > 150 ng/mL, PMID 30294301). Signaler au praticien tout symptôme systémique inhabituel (étourdissements, bradycardie, nausées, fatigue) et vérifier avec lui les mesures de bon usage du collyre si applicable.",
  "guidance_en": "Because nipradilol is a prescription medication, any concurrent use of vitamin D3 supplements should be discussed with the prescribing physician, ophthalmologist, or pharmacist (no personal dosing advice is provided here). Clinicians can review the full medication list—especially concomitant thiazide diuretics or calcium supplements—and confirm avoidance of excessive chronic vitamin D intake associated with hypercalcemia and toxicity (25(OH)D > 150 ng/mL; PMID 30294301). Report any unusual systemic symptoms (dizziness, slow pulse, nausea, or fatigue) and confirm proper ophthalmic instillation technique with the healthcare team when eye drops are prescribed.",
  "pmids": [
    "18370546",
    "18773262",
    "11840351",
    "25775274",
    "23575211",
    "35457041",
    "25631218",
    "30294301"
  ],
  "refs": [
    {
      "label": "PubMed 25775274 — Beveridge et al. (2015), Vitamin D & BP Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "PubMed 23575211 — Krefting et al. (2014), Vitamin D3 & IOP RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23575211/"
    },
    {
      "label": "PubMed 18370546 — Aramaki et al. (1998), Oral Nipradilol Pharmacokinetics",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18370546/"
    },
    {
      "label": "PubMed 18773262 — Araie et al. (2008), Topical Nipradilol Glaucoma RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18773262/"
    },
    {
      "label": "PubMed 30294301 — Marcinowska-Suchowierska et al. (2018), Vitamin D Toxicity",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30294301/"
    },
    {
      "label": "NIH ODS — Vitamin D Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```