<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pirfenidone | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict: NEUTRAL (Severity 1/4)

No direct pharmacokinetic (PK) or adverse pharmacodynamic (PD) drug-drug interaction between **vitamin D3 (cholecalciferol)** and **pirfenidone** has been documented in humans. Major regulatory prescribing information (FDA/EMA) lists no contraindication or dose adjustment for vitamin D3 during pirfenidone therapy. In clinical practice, the meaningful relationship is **indirect supportive care**: strict UV avoidance required to manage pirfenidone-induced photosensitivity can predispose patients to vitamin D deficiency, prompting clinicians to consider 25(OH)D monitoring. Preclinical combination studies showing mitigated organ fibrosis in mice do not meet the threshold for human clinical `SYNERGY`.

### Pharmacokinetic Assessment (CYP / P-gp / Absorption)

- **Pirfenidone disposition:** Cleared primarily by hepatic **CYP1A2 (70–80%)**, with minor contributions from CYP2C9, CYP2C19, CYP2D6, and CYP2E1. Clinically significant DDIs arise from strong/moderate CYP1A2 inhibitors (e.g., fluvoxamine, ciprofloxacin), CYP1A2 inducers (tobacco smoking), and hepatic impairment (Tsyplakova et al., 2025, PMID 39764686). CYP3A4 and P-glycoprotein (P-gp) play negligible roles in pirfenidone clearance.
- **Vitamin D3 disposition:** Converted hepatically to 25(OH)D mainly by **CYP2R1** (with minor CYP3A4 contribution), activated renally by **CYP27B1**, and catabolized by **CYP24A1**. Although active 1α,25-(OH)2D3 induces **CYP3A4** and **MDR1/P-gp** via the vitamin D receptor (VDR) in human intestinal Caco-2 cells (PMID 9145912), and cholecalciferol repletion modestly increased oral midazolam (CYP3A4) clearance in 5 healthy controls (median +10.5 L/h) without changing pharmacokinetics in 14 CKD patients (Tuey et al., 2022, PMID 35678297), vitamin D3 has **no clinically demonstrated induction or inhibition of CYP1A2**.
- **Absorption & organ safety:** Both agents are routinely administered with food (pirfenidone during/after meals to reduce GI adverse events; Costabel et al., 2014, PMID 24639005). No chelation, pH conflict, or additive hepatotoxicity is described at nutritional vitamin D3 intakes. Pirfenidone itself carries a recognized risk of mild transaminase elevations and rare idiosyncratic drug-induced liver injury (NCBI LiverTox NBK548769), warranting routine liver function monitoring regardless of supplement use.

### Human Clinical Evidence vs Preclinical Data

- **Photoprotection & deficiency management (Human consensus):** Expert panel guidance on pirfenidone adverse event management recommends sun avoidance, protective clothing, and broad-spectrum UVA/UVB sunscreen, and explicitly advises considering plasma vitamin D testing and oral supplementation when deficiency is possible despite strict photoprotection (Costabel et al., 2014, PMID 24639005).
- **IPF prognosis & causality (Observational + Genetic):** In a prospective cohort of 93 IPF/ILD patients, serum vitamin D deficiency was prevalent (IPF mean 18.76 ± 8.36 ng/mL) and correlated with FVC%predicted (r = 0.47, p < 0.0001), DLCO%predicted (r = 0.6, p < 0.0001), GAP score (r = -0.4, p < 0.0001), and all-cause mortality (HR 3.7, p = 0.001; Tzilas et al., 2019, PMID 30659895). However, a European two-sample Mendelian randomization analysis (158 SNPs; n = 401,460 for 25(OH)D; n = 1,028 IPF cases) found no causal effect of genetically predicted 25(OH)D on IPF risk (IVW OR 0.891, 95% CI 0.523–1.518, p = 0.670; Lin et al., 2023, PMID 37612740).
- **Direct combination studies (Preclinical only):** Two mouse studies using Ehrlich solid tumor/ascites models exposed to doxorubicin reported reduced cardiac fibrosis (Saleh et al., 2020, PMID 33126642) and renal fibrosis (Hazem et al., 2022, PMID 34861286) when pirfenidone (500 mg/kg p.o.) was combined with vitamin D (0.5 µg/kg i.p.) via MCP-1, NF-κB, TGF-β1/Smad3, and JNK1 modulation. No human RCTs have evaluated this combination for pulmonary, cardiac, or renal fibrosis.

### Clinical Framing & Physician Discussion Points

Because pirfenidone is a prescription antifibrotic medication, all decisions regarding vitamin D3 testing, supplementation, or dose selection must be made in consultation with the **prescribing pulmonologist, physician, or pharmacist** (never self-directed dosing). Key topics to review clinically include baseline and follow-up plasma 25(OH)D status during prolonged photoprotection, renal function and serum calcium if comorbidities exist, standard liver function surveillance for pirfenidone, and taking pirfenidone with meals to optimize GI tolerability.

### Classification Rationale

Classified as **NEUTRAL (severity 1/4)** because direct human PK/PD interaction signals are absent, while claimed antifibrotic synergy remains strictly preclinical and observational vitamin D associations do not prove causal therapeutic benefit in IPF.

```json
{
  "id": "vitamin_d3_plus_pirfenidone",
  "pair_a": "Vitamin D3",
  "pair_b": "Pirfenidone",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pirfénidone",
  "name_en": "Vitamin D3 + Pirfenidone",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe connue ; supplémentation parfois discutée face à la photoprotection stricte.",
  "subtitle_en": "No known direct pharmacokinetic interaction; supplementation is often discussed alongside strict photoprotection.",
  "verdict_fr": "Profil d'interaction globalement neutre (gravité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique délétère directe n'est documentée chez l'humain entre le cholécalciférol (vitamine D3) et la pirfénidone. Les deux molécules empruntent des voies métaboliques distinctes. En pratique clinique dans la fibrose pulmonaire idiopathique (FPI), l'enjeu n'est pas un risque d'association, mais plutôt la carence en vitamine D liée à l'éviction solaire stricte imposée par la photosensibilité de la pirfénidone. Les effets antifibrotiques combinés observés chez la souris restent précliniques et ne justifient aucune allégation de synergie clinique chez l'humain.",
  "verdict_en": "Overall neutral interaction profile (severity 1/4): no direct adverse pharmacokinetic or pharmacodynamic drug-drug interaction between cholecalciferol (vitamin D3) and pirfenidone is documented in humans. Both compounds rely on largely distinct metabolic pathways. In clinical practice for idiopathic pulmonary fibrosis (IPF), the practical link is not drug toxicity but potential vitamin D deficiency resulting from strict sun avoidance required to prevent pirfenidone-induced photosensitivity. Combined antifibrotic effects reported in mice remain strictly preclinical and do not establish clinical synergy in humans.",
  "mechanism_fr": "La pirfénidone est métabolisée à 70–80 % par le CYP1A2 (avec contributions mineures des CYP2C9, 2C19, 2D6 et 2E1), sans rôle clinique majeur du CYP3A4 ni de la P-gp. Ses interactions notables concernent surtout les inhibiteurs puissants/modérés du CYP1A2 (ex. fluvoxamine, ciprofloxacine) et les inducteurs comme le tabagisme. La vitamine D3 est activée par CYP2R1 puis CYP27B1 et catabolisée par CYP24A1. Bien que le métabolite actif 1,25(OH)2D3 induise le CYP3A4 et la P-gp in vitro via le récepteur VDR (et qu'une réplétion ait légèrement augmenté la clairance du midazolam chez des témoins sains), la vitamine D3 n'inhibe ni n'induit de manière cliniquement pertinente le CYP1A2. Aucune chélation digestive ni toxicité hépatique ou rénale additive n'est décrite aux doses nutritionnelles.",
  "mechanism_en": "Pirfenidone is metabolized 70–80% by CYP1A2 (with minor contributions from CYP2C9, CYP2C19, CYP2D6, and CYP2E1), without a major clinical role for CYP3A4 or P-glycoprotein (P-gp). Clinically relevant drug interactions primarily involve CYP1A2 inhibitors (e.g., fluvoxamine, ciprofloxacin) or inducers such as smoking. Vitamin D3 undergoes 25-hydroxylation mainly via CYP2R1, 1α-hydroxylation via CYP27B1, and catabolism via CYP24A1. Although active 1,25(OH)2D3 upregulates CYP3A4 and P-gp via VDR in vitro (and repletion modestly increased oral midazolam clearance in healthy controls), vitamin D3 does not clinically inhibit or induce CYP1A2. No absorption chelation or additive hepatic/renal toxicity is reported at nutritional doses.",
  "clinical_evidence_fr": "Aucun essai clinique randomisé (ECR) humain n'a testé directement vitamine D3 + pirfénidone. Les données humaines couvrent trois axes : (1) un consensus d'experts sur la pirfénidone recommande une photoprotection stricte et un dosage plasmatique de vitamine D avec supplémentation orale si une carence est suspectée (PMID 24639005) ; (2) dans 93 patients FPI/PID, la carence en vitamine D (FPI : 18,76 ± 8,36 ng/mL) corrélait avec la CVF, la DLCO et la mortalité (HR 3,7 ; p=0,001 ; PMID 30659895), mais une randomisation mendélienne (n=401 460 ; 1 028 cas FPI) écarte un lien causal (OR 0,891 ; IC 95 % 0,523–1,518 ; p=0,670 ; PMID 37612740) ; (3) chez la souris, l'association atténue la fibrose cardiaque et rénale induite par la doxorubicine (PMID 33126642, 34861286), sans validation humaine.",
  "clinical_evidence_en": "No human randomized controlled trial (RCT) has directly tested vitamin D3 plus pirfenidone. Human evidence spans three areas: (1) an expert panel on pirfenidone adverse events recommends strict photoprotection and advises considering plasma vitamin D testing and oral replacement when deficiency is possible (PMID 24639005); (2) in 93 IPF/ILD patients, vitamin D deficiency (IPF mean 18.76 ± 8.36 ng/mL) correlated with FVC, DLCO, and mortality (HR 3.7; p=0.001; PMID 30659895), though a two-sample Mendelian randomization study (n=401,460; 1,028 IPF cases) found no causal link to IPF risk (OR 0.891; 95% CI 0.523–1.518; p=0.670; PMID 37612740); and (3) mouse models of doxorubicin-induced cardiac and renal fibrosis showed mitigated injury with combined pirfenidone plus vitamin D (PMID 33126642, 34861286), without human RCT confirmation.",
  "guidance_fr": "La pirfénidone est un médicament de prescription nécessitant un suivi médical spécialisé (notamment hépatique, la toxicité hépatique idiosyncrasique restant rare mais documentée). Toute prise, adaptation ou ajout de vitamine D3 doit être discuté avec le pneumologue, le médecin traitant ou le pharmacien — jamais sur auto-prescription non encadrée. En pratique, le praticien peut évaluer le statut en 25(OH)D plasmatique, surtout en cas d'éviction solaire prolongée et d'écran solaire à large spectre, et surveiller la tolérance rénale/calcique en cas de comorbidités. Prendre la pirfénidone pendant ou après un repas reste la mesure clé pour sa tolérance digestive. Signaler toute éruption cutanée, photosensibilité ou anomalie biologique sans modifier seul son traitement antifibrotique.",
  "guidance_en": "Pirfenidone is a prescription antifibrotic requiring specialist medical supervision, including routine liver function monitoring (rare idiosyncratic liver injury is documented). Starting, adjusting, or combining oral vitamin D3 with pirfenidone should strictly be discussed with the prescribing pulmonologist, physician, or pharmacist rather than self-directed dosing. Clinicians may consider checking plasma 25(OH)D—especially during strict sun avoidance and broad-spectrum sunscreen use—and monitoring calcium/renal status when comorbidities apply. Taking pirfenidone with or after meals remains the established measure to improve gastrointestinal tolerability. Patients should report rash, photosensitivity, or abnormal labs promptly without altering their prescription therapy independently.",
  "pmids": [
    "24639005",
    "39764686",
    "35678297",
    "9145912",
    "30659895",
    "37612740",
    "33126642",
    "34861286"
  ],
  "refs": [
    {
      "label": "Costabel et al. (2014) Adv Ther - Pirfenidone AE & photoprotection consensus",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24639005/"
    },
    {
      "label": "Tsyplakova et al. (2025) Xenobiotica - Pirfenidone PK & CYP1A2 dosing",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39764686/"
    },
    {
      "label": "Tuey et al. (2022) J Clin Pharmacol - Vitamin D3 repletion & CYP3A4 (MDZ)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Tzilas et al. (2019) Pulm Pharmacol Ther - Vitamin D levels in IPF",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30659895/"
    },
    {
      "label": "NCBI LiverTox - Pirfenidone hepatotoxicity monograph (NBK548769)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548769/"
    },
    {
      "label": "NIH ODS - Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```