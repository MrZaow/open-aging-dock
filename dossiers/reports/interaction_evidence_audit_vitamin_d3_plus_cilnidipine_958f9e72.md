<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_cilnidipine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Cilnidipine (OTC × Rx)

**Classification:** `CAUTION` | **Severity:** `2 / 4` (mild-to-moderate precautionary monitoring)  
**Direct Human Pair Data:** 0 PubMed records found for co-administration of vitamin D3 (cholecalciferol/calcitriol/ergocalciferol) and cilnidipine.

### 1. Pharmacokinetic Assessment (CYP3A4 Axis)
- **Cilnidipine clearance:** Cilnidipine is a dual L-/N-type 1,4-dihydropyridine calcium channel blocker whose elimination depends mainly on CYP3A-catalyzed dehydrogenation of the dihydropyridine ring. In human liver microsomes, ketoconazole competitively inhibited this pathway and lowered cilnidipine metabolic rate, whereas selective inhibitors of other major CYP isoforms had minimal or no effect (PMID:12617777).
- **Vitamin D3 / VDR induction of CYP3A4:** In human intestinal epithelial cell lines, the ligand-activated vitamin D receptor heterodimer (VDR/RXRα) binds DR3(XREM), prER6, and CLEM4-ER6 motifs to transactivate *CYP3A4* independently of hepatic PXR (PMID:19712670). Clinically, a small open-label study of 16 atorvastatin-treated adults (mean age 63 ± 11 years) found that vitamin D 800 IU/day for 6 weeks raised 25(OH)D (P < 0.0001) without elevating 1,25(OH)2D, yet reduced atorvastatin and active metabolite concentrations (P < 0.001) while lowering LDL and total cholesterol (P < 0.005) (PMID:18754003). Although atorvastatin is a sensitive CYP3A4 substrate, whether oral vitamin D3 meaningfully reduces cilnidipine systemic exposure remains untested—and the Schwartz study lacked randomization, placebo control, and seasonal adjustment.
- **Reverse direction (cilnidipine effect on vitamin D):** Cilnidipine inhibited CYP3A4 in human liver microsomes with Ki = 11.44 μmol/L (lower than nifedipine 29.06 μmol/L and felodipine 32.64 μmol/L; PMID:22161476). Because therapeutic dihydropyridine plasma exposures are far below micromolar concentrations, cilnidipine is unlikely to meaningfully impair CYP3A4-mediated vitamin D metabolite inactivation. Broad CYP3A4–vitamin D pharmacogenetic interplay is reviewed by Kasarla et al. (PMID:35654576).

### 2. Pharmacodynamic Assessment (Blood Pressure & Calcium Homeostasis)
- **No proven synergistic antihypertensive effect:** A systematic review and individual patient data (IPD) meta-analysis of 46 placebo-controlled RCTs (n = 4,541; IPD from 27 trials, n = 3,092) found no effect of vitamin D supplementation on office blood pressure: trial-level SBP 0.0 mm Hg (95% CI, -0.8 to 0.8; P = .97) and DBP -0.1 mm Hg (95% CI, -0.6 to 0.5; P = .84); IPD SBP -0.5 mm Hg (95% CI, -1.3 to 0.4; P = .27) and DBP 0.2 mm Hg (95% CI, -0.3 to 0.7; P = .38) (PMID:25775274). In adults aged >60 years, Farapti et al. similarly observed no overall BP reduction, though subgroup analyses noted modest decreases in hypertensive (SBP -4.01 mm Hg, DBP -2.22 mm Hg) and vitamin D-deficient (SBP -1.91 mm Hg) participants (PMID:32968483).
- **Hypercalcemia risk with excessive vitamin D3:** Unmonitored or high-dose vitamin D3 intake can trigger exogenous hypervitaminosis D and hypercalcemia. In a geriatric case report, a 64-year-old woman taking non-prescribed vitamin D presented with hypercalcemic crisis and hypertension (160/80 mm Hg) requiring vigorous hydration, furosemide, bisphosphonates, amlodipine, and atenolol (PMID:32580697). Because elevated serum calcium increases vascular smooth muscle tone and peripheral resistance, excess vitamin D3 can theoretically blunt antihypertensive therapy—especially alongside calcium supplements, thiazide diuretics, or chronic kidney disease.

### 3. Clinical Synthesis & Monitoring Framing
Standard nutritional vitamin D3 maintenance is not contraindicated alongside cilnidipine, and no direct human interaction trial demonstrates loss of efficacy or toxicity. Nevertheless, grading this OTC × Rx pair as **CAUTION (severity 2/4)** transparently communicates the evidence gap, the theoretical VDR–CYP3A4 first-pass effect, and the avoidable risk of hypercalcemia-induced blood pressure worsening from unmonitored high-dose supplementation. All decisions regarding supplementation, blood pressure monitoring, 25(OH)D assessment, and serum calcium checks should be made exclusively in discussion with the patient's prescribing physician or pharmacist.

### 4. Key Limitations
- Zero cilnidipine-specific vitamin D3 pharmacokinetic or clinical outcome trials.
- Extrapolation of CYP3A4 substrate reduction from a single small, non-randomized atorvastatin study (n = 16).
- In vitro microsomal Ki data do not directly predict clinical drug-drug interactions.
- Hypercalcemia-mediated antagonism primarily pertains to supraphysiologic/toxic vitamin D3 exposure or impaired renal calcium clearance.

```json
{
  "id": "vitamin_d3_plus_cilnidipine",
  "pair_a": "Vitamin D3",
  "pair_b": "Cilnidipine",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Cilnidipine",
  "name_en": "Vitamin D3 + Cilnidipine",
  "subtitle_fr": "Aucune étude clinique directe ; vigilance légère sur le CYP3A4 et la calcémie à fortes doses",
  "subtitle_en": "No direct clinical trial; mild caution for CYP3A4 interplay and high-dose hypercalcemia",
  "verdict_fr": "Prudence modérée (niveau 2/4) : aucune étude clinique directe n'évalue l'association vitamine D3 (cholécalciférol) et cilnidipine, et aucune contre-indication n'est établie aux doses nutritionnelles usuelles. Toutefois, l'absence de données pharmacocinétiques propres à ce couple impose un suivi prudent lors d'une supplémentation élevée ou non encadrée. Deux mécanismes indirects expliquent ce classement : une possible induction intestinale du CYP3A4 via le récepteur VDR susceptible d'abaisser l'exposition à un substrat du CYP3A4, et le risque d'hypercalcémie en cas d'excès de vitamine D3, pouvant majorer la tension artérielle. Par ailleurs, la vitamine D n'a pas démontré d'effet antihypertenseur synergique global dans les essais randomisés.",
  "verdict_en": "Mild caution (severity 2/4): no direct human clinical trial has evaluated vitamin D3 (cholecalciferol) co-administered with cilnidipine, and routine nutritional doses are not contraindicated. However, the lack of pair-specific pharmacokinetic data supports cautious oversight, particularly with high-dose or unmonitored supplementation. Two indirect mechanisms underpin this rating: potential VDR-mediated induction of intestinal CYP3A4 that could theoretically lower exposure to a CYP3A4 substrate, and hypercalcemia from excess vitamin D3, which can elevate blood pressure and work against antihypertensive control. Notably, pooled randomized trials do not show a broad synergistic blood-pressure-lowering effect of vitamin D supplementation.",
  "mechanism_fr": "Sur le plan pharmacocinétique, la cilnidipine (inhibiteur calcique dihydropyridine L/N) est principalement éliminée par le CYP3A hépatique et intestinal (déshydrogénation du cycle dihydropyridine inhibée par le kétoconazole, PMID:12617777). Le récepteur de la vitamine D (VDR/RXRα) transactive le gène CYP3A4 dans les entérocytes humains via les motifs DR3(XREM), prER6 et CLEM4-ER6 (PMID:19712670), ouvrant une possibilité théorique d'exposition réduite aux substrats oraux du CYP3A4. En sens inverse, la cilnidipine n'inhibe le CYP3A4 qu'à des concentrations micromolaires in vitro (Ki = 11,44 μmol/L, PMID:22161476), limitant le risque qu'elle perturbe le métabolisme de la vitamine D. Sur le plan pharmacodynamique, un excès de vitamine D3 accroît l'absorption intestinale du calcium et peut provoquer une hypercalcémie, favorisant la vasoconstriction et compliquant le contrôle tensionnel.",
  "mechanism_en": "Pharmacokinetically, cilnidipine (an L-/N-type dihydropyridine calcium channel blocker) is primarily cleared via CYP3A-mediated dehydrogenation of its dihydropyridine ring, competitively inhibited by ketoconazole in human liver microsomes (PMID:12617777). In human intestinal epithelial cells, the VDR/RXRα heterodimer transcriptionally activates CYP3A4 through DR3(XREM), prER6, and CLEM4-ER6 elements (PMID:19712670), creating a theoretical pathway for modestly reduced exposure to oral CYP3A4 substrates. Conversely, cilnidipine exhibits only micromolar CYP3A4 inhibition in vitro (Ki = 11.44 μmol/L, PMID:22161476), making clinically relevant disruption of vitamin D catabolism unlikely. Pharmacodynamically, excessive vitamin D3 promotes intestinal calcium absorption and hypercalcemia, increasing vascular tone and potentially opposing blood pressure lowering.",
  "clinical_evidence_fr": "Aucun essai clinique humain ni rapport pharmacocinétique publié n'évalue directement vitamine D3 + cilnidipine (0 résultat direct PubMed). Les preuves reposent sur des études de classe et de mécanisme : chez 16 patients traités par atorvastatine (substrat CYP3A4), 800 UI/j de vitamine D pendant 6 semaines ont réduit les concentrations d'atorvastatine et de ses métabolites actifs (P < 0,001), dans un essai non randomisé à faible effectif (PMID:18754003). Une méta-analyse IPD (46 ECR, n = 4 541) ne retrouve aucun effet hypotenseur global de la vitamine D (PAS 0,0 mm Hg, IC 95 % -0,8 à 0,8 ; PAD -0,1 mm Hg, PMID:25775274). Chez les plus de 60 ans, seuls les sous-groupes hypertendus (PAS -4,01 mm Hg) ou carencés (-1,91 mm Hg) montrent un signal modeste (PMID:32968483). Un cas d'intoxication non prescrite à la vitamine D illustre le risque de crise hypercalcémique hypertensive (160/80 mm Hg, PMID:32580697).",
  "clinical_evidence_en": "No published human clinical trial or pharmacokinetic study directly examines vitamin D3 plus cilnidipine (0 direct PubMed hits). Evidence relies on class-level and mechanistic studies: in 16 atorvastatin-treated patients (a CYP3A4 substrate), vitamin D 800 IU/day for 6 weeks significantly lowered atorvastatin and active metabolite concentrations (P < 0.001), though this small open-label study lacked randomization (PMID:18754003). A large systematic review and IPD meta-analysis (46 RCTs, n = 4,541; IPD 27 RCTs, n = 3,092) showed no overall BP reduction (SBP 0.0 mm Hg, 95% CI -0.8 to 0.8; DBP -0.1 mm Hg, PMID:25775274). In adults over 60, no overall BP effect occurred, with modest subgroup drops in hypertensive (SBP -4.01 mm Hg) and deficient (-1.91 mm Hg) participants (PMID:32968483). Case data confirm unmonitored vitamin D excess can cause hypercalcemic crisis with hypertension (160/80 mm Hg, PMID:32580697).",
  "guidance_fr": "La cilnidipine étant un médicament de prescription, toute introduction, modification ou prise prolongée de vitamine D3 (en particulier à doses élevées ou en association avec du calcium) doit être discutée au préalable avec le médecin prescripteur ou le pharmacien. Ne jamais ajuster soi-même le traitement antihypertenseur et ne pas remplacer la cilnidipine par de la vitamine D3. En pratique, le professionnel de santé pourra évaluer l'opportunité d'un suivi de la pression artérielle, de la 25(OH)D et, en cas de posologie forte, d'insuffisance rénale ou de symptômes évocateurs (nausées, vomissements, soif intense, fatigue marquée, hausse tensionnelle), d'un contrôle biologique de la calcémie. Consulter rapidement un médecin devant tout signe évocateur d'hypercalcémie ou de déséquilibre tensionnel.",
  "guidance_en": "Because cilnidipine is a prescription medication, starting, changing, or continuing vitamin D3—especially at high doses or alongside calcium supplements—should be discussed with your prescribing physician or pharmacist. Never adjust antihypertensive therapy on your own and do not use vitamin D3 as a substitute for prescribed blood pressure treatment. Your clinician can determine whether blood pressure monitoring, 25(OH)D testing, or periodic serum calcium checks are appropriate, particularly with higher supplemental intakes, renal impairment, concomitant thiazides or calcium, or polymorphisms affecting CYP3A4 (PMID:35654576). Seek prompt medical evaluation for any persistent BP elevation or symptoms suggesting hypercalcemia (such as nausea, vomiting, excessive thirst, or marked fatigue).",
  "pmids": [
    "12617777",
    "22161476",
    "18754003",
    "19712670",
    "25775274",
    "32968483",
    "32580697",
    "35654576"
  ],
  "refs": [
    {
      "label": "Liu et al. (2003) — Cilnidipine CYP3A metabolism in human liver microsomes",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12617777/"
    },
    {
      "label": "Schwartz (2009) — Vitamin D & atorvastatin (CYP3A4 substrate) interaction",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Pavek et al. (2010) — Intestinal VDR-mediated CYP3A4 regulation",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19712670/"
    },
    {
      "label": "Xia et al. (2012) — DHP calcium channel blockers CYP3A4 Ki values",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22161476/"
    },
    {
      "label": "Beveridge et al. (2015) — Vitamin D & blood pressure IPD meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "de Paula et al. (2020) — Non-prescribed vitamin D intoxication case report",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32580697/"
    }
  ]
}
```