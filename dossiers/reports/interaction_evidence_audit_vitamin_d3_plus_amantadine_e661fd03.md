<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_amantadine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Verdict: NEUTRAL (Severity 1 — No Documented Direct Human Interaction)

No clinically significant pharmacokinetic (PK) or pharmacodynamic (PD) interaction—and no validated human clinical synergy—is documented between **vitamin D3 (cholecalciferol)** and **amantadine** at standard dietary or replacement intakes.

### Pharmacokinetic & Transporter Assessment

- **Amantadine:** Undergoes minimal hepatic metabolism and is predominantly eliminated unchanged in urine via glomerular filtration and active renal tubular secretion. In a dedicated renal-impairment PK study of once-daily extended-release amantadine (129 mg; PMID 31342404), renal clearance fell from **10,965 mL/h** (normal renal function, CrCl >89 mL/min/1.73 m²) to **2,618 mL/h** (severe impairment, eGFR <30 mL/min/1.73 m²), requiring dosing interval extension up to 168 h.
- **Vitamin D3 (cholecalciferol):** Hydroxylated via hepatic CYP2R1/CYP27A1 and renal CYP27B1, and catabolized via CYP24A1 and CYP3A4. As reviewed by Noh et al. (PMID 35650371), calcitriol-activated VDR regulates CYP3A4, SULT2A1, CYP7A1, MDR1/P-gp, MRPs, TRPV6, and renal OAT3. None of these CYP enzymes or transporters govern primary amantadine elimination.
- **Indirect Renal Pathway (Extreme Doses Only):** Chronic supratherapeutic vitamin D3 can cause severe hypercalcemia and acute kidney injury (AKI)—for example, 100,000 IU/day for over 6 months led to severe hypercalcemia and AKIN2 acute kidney failure in a reported adult case (PMID 33289915). Because amantadine depends overwhelmingly on renal clearance, any AKI triggers drug accumulation and central nervous system (CNS) toxicity (PMID 37419676; PMID 42308969).

### Human Clinical Evidence & Direct Literature Hits

No human clinical DDI trial or direct adverse-event case report evaluates co-administered vitamin D3 and amantadine. All direct PubMed co-mentions are indirect or preclinical:
- **Systematic review (human, indirect):** Artusi et al. (PMID 33749619; 16 studies, 11,325 Parkinson’s disease patients, 1,061 PD-COVID+) separately note amantadine and vitamin D among proposed potential protective factors, without analyzing co-administration or clinical interaction.
- **Preclinical animal comparator (not co-administered):** Bayo-Olugbami et al. (PMID 38243560) tested cholecalciferol (30 mg/kg) and amantadine (40 mg/kg) in *separate* groups of 6-OHDA parkinsonian mice (VD3 alone attenuated L-DOPA-induced abnormal involuntary movements by up to 32.7% on days 11–14).
- **In vitro study:** Manzotti et al. (PMID 26102293) observed enhanced monocyte-macrophage differentiation in acute myeloid leukemia cell lines (HL60, U937, Kasumi-1) combining amantadine with suboptimal vitamin D3 via VDR upregulation—mechanistically interesting but non-clinical.
- **Renal toxicity threshold data (amantadine alone):** In a cross-sectional PD cohort (n = 92; 46 with CNS toxicity, 46 controls; PMID 42308969), CNS toxicity rose sharply at **age ≥77 years** or **CrCl <40 mL/min**, with an exploratory plasma toxicity threshold of **1,776 ng/mL** (AUC 0.996).

### Regulatory Context & Clinical Safety Framing

- **Prescription-drug framing:** Guidance strictly centers on **discussion with the prescribing physician (e.g., neurologist) or pharmacist**, never personal dosing instructions.
- **Vitamin D3 upper intake context:** Both **EFSA (August 2023)** and **NIH ODS** establish an adult Tolerable Upper Intake Level (UL) of **100 µg/day (4,000 IU/day)** from all sources (EFSA critical endpoint: persistent hypercalciuria). Avoid unsupervised megadoses exceeding this threshold.
- **Practical monitoring considerations for clinicians:** Particularly in older adults, patients with chronic kidney disease, or those requiring higher-dose supervised vitamin D3 or calcium, clinicians may review baseline/periodic eGFR or creatinine, serum calcium, and 25(OH)D. Patients should promptly report visual hallucinations, confusion, delirium, ataxia, nausea, or marked thirst/polyuria.

```json
{
  "id": "vitamin_d3_plus_amantadine",
  "pair_a": "Vitamin D3",
  "pair_b": "Amantadine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Amantadine",
  "name_en": "Vitamin D3 + Amantadine",
  "subtitle_fr": "Aucune interaction directe documentée chez l’humain ; vigilance rénale indirecte uniquement en cas de mégadoses de vitamine D3.",
  "subtitle_en": "No documented direct human interaction; indirect renal precaution applies only with excessive vitamin D3 intake.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n’est documentée chez l’humain entre la vitamine D3 (cholécalciférol) et l’amantadine aux apports nutritionnels ou de supplémentation usuels. Les preuves disponibles ne démontrent ni synergie clinique validée ni risque direct de toxicité croisée. Seul un scénario indirect doit être gardé à l’esprit : un surdosage chronique en vitamine D3 provoquant hypercalcémie et insuffisance rénale aiguë réduirait l’élimination rénale de l’amantadine et favoriserait sa neurotoxicité. Toute association ou supplémentation doit être validée avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "No clinically significant direct pharmacokinetic or pharmacodynamic interaction is documented in humans between vitamin D3 (cholecalciferol) and amantadine at standard dietary or replacement intakes. Available evidence demonstrates neither a validated clinical synergy nor a direct risk of additive toxicity. Only an indirect hazard merits awareness: chronic supratherapeutic vitamin D3 causing hypercalcemia and acute kidney injury would impair amantadine’s renal clearance and precipitate central nervous system toxicity. Always discuss any supplementation plan with the prescribing physician or pharmacist.",
  "mechanism_fr": "Les voies d’élimination ne se chevauchent pas directement. L’amantadine est très faiblement métabolisée et majoritairement éliminée inchangée par le rein (filtration glomérulaire et sécrétion tubulaire active via des transporteurs de cations organiques rénaux, indépendamment des CYP classiques). La vitamine D3 est hydroxylée par les CYP2R1/CYP27A1 et CYP27B1 puis catabolisée par CYP24A1 et CYP3A4 ; le récepteur VDR module surtout CYP3A4, SULT2A1, MDR1/P-gp, MRPs et OAT3 rénal, des voies mineures pour l’amantadine. En revanche, une intoxication par la vitamine D3 induit une hypercalcémie pouvant entraîner une insuffisance rénale aiguë, ce qui prolonge fortement la demi-vie de l’amantadine et accroît sa concentration plasmatique neurotoxique.",
  "mechanism_en": "Major disposition pathways do not directly overlap. Amantadine undergoes minimal hepatic metabolism and is predominantly excreted unchanged in urine via glomerular filtration and active tubular secretion (involving organic cation transport distinct from classical CYP pathways). Cholecalciferol undergoes hydroxylation via CYP2R1/CYP27A1 and CYP27B1 and catabolism via CYP24A1 and CYP3A4; ligand-activated VDR regulates CYP3A4, SULT2A1, MDR1/P-gp, MRPs, and renal OAT3—none of which drive primary amantadine clearance. Indirectly, however, vitamin D intoxication causes hypercalcemia and acute kidney injury, sharply reducing amantadine clearance and elevating neurotoxic plasma levels.",
  "clinical_evidence_fr": "Aucun essai clinique d’interaction ni série de cas chez l’humain n’évalue la co-administration directe vitamine D3 + amantadine. Les rares publications PubMed associant les deux termes sont indirectes : une revue systématique sur la COVID-19 dans la maladie de Parkinson (16 études, 11 325 patients) mentionne séparément l’amantadine et la vitamine D comme facteurs protecteurs potentiels ; un modèle murin 6-OHDA les compare en groupes séparés sans co-administration ; et une étude in vitro sur lignées de leucémie aiguë myéloïde observe une différenciation accrue via le VDR. En revanche, des données humaines confirment la vulnérabilité rénale de l’amantadine (clairance réduite de 10 965 à 2 618 mL/h en insuffisance rénale sévère ; risque accru de toxicité SNC si âge ≥ 77 ans ou clairance < 40 mL/min).",
  "clinical_evidence_en": "No human clinical interaction trial or case report evaluates direct co-administration of vitamin D3 and amantadine. The few PubMed citations containing both terms are indirect: a systematic review of COVID-19 in Parkinson’s disease (16 studies, 11,325 patients) mentions amantadine and vitamin D separately as proposed protective factors; a 6-OHDA mouse study evaluated them in separate comparator arms rather than together; and an in vitro AML cell-line study reported enhanced differentiation via VDR upregulation. Conversely, human studies confirm amantadine’s renal vulnerability (clearance fell from 10,965 to 2,618 mL/h in severe impairment; CNS toxicity rose sharply at age ≥77 years or CrCl <40 mL/min).",
  "guidance_fr": "L’amantadine étant un médicament de prescription, tout ajout ou ajustement de vitamine D3 doit être discuté avec le médecin prescripteur (neurologue ou médecin traitant) ou le pharmacien — jamais sous forme d’automédication à forte dose. Respecter la limite supérieure de sécurité établie pour les adultes par l’EFSA (2023) et le NIH ODS (100 µg/j, soit 4 000 UI/j toutes sources confondues) sauf suivi médical dédié. Chez les patients âgés, atteints d’insuffisance rénale chronique, ou recevant de fortes doses de vitamine D3/calcium, le médecin peut juger utile de surveiller la créatinine/DFG, la calcémie et la 25(OH)D, et de consulter rapidement en cas de confusion, hallucinations visuelles, ataxie ou soif intense.",
  "guidance_en": "Because amantadine is a prescription drug, discuss any vitamin D3 supplementation or dose change with the prescribing physician (such as a neurologist) or pharmacist, and avoid unsupervised high-dose regimens. In healthy adults, regulatory tolerable upper intake levels from both EFSA (2023) and NIH ODS are 100 µg/day (4,000 IU/day) from all sources unless medically supervised. For older adults, individuals with chronic kidney disease, or patients receiving higher-dose vitamin D3 or calcium, clinicians may monitor renal function (eGFR/creatinine), serum calcium, and 25(OH)D. Seek prompt medical review for confusion, visual hallucinations, ataxia, or symptoms of hypercalcemia.",
  "pmids": [
    "33749619",
    "38243560",
    "26102293",
    "31342404",
    "42308969",
    "37419676",
    "35650371",
    "33289915"
  ],
  "refs": [
    {
      "label": "deVries et al., CNS Drugs 2019 — Amantadine ER PK in renal impairment (PMID 31342404)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31342404/"
    },
    {
      "label": "Nagai et al., J Clin Neurosci 2026 — Amantadine CNS toxicity & CrCl threshold (PMID 42308969)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42308969/"
    },
    {
      "label": "Barbara et al., Pract Neurol 2023 — AKI-triggered amantadine hallucinations (PMID 37419676)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37419676/"
    },
    {
      "label": "Noh et al., AAPS J 2022 — VDR nuclear crosstalk & transporter regulation (PMID 35650371)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35650371/"
    },
    {
      "label": "Artusi et al., J Parkinsons Dis 2021 — COVID-19 and Parkinson's disease review (PMID 33749619)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33749619/"
    },
    {
      "label": "Frischknecht et al., MMW Fortschr Med 2020 — Vitamin D intoxication & AKI case (PMID 33289915)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33289915/"
    }
  ]
}
```