<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_meclofenoxate_centrophenoxine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Meclofenoxate (centrophenoxine)

**Classification:** `CAUTION` | **Severity:** `2 / 4` (precautionary; no confirmed direct clash)  
**Scope:** OTC × Rx / unapproved nootropic stimulant (physician/pharmacist discussion only; no personal dosing advice).

### 1. Executive Summary
A live NCBI PubMed search identified **zero human clinical trials, pharmacokinetic (PK) drug-interaction studies, or case reports** evaluating the concurrent use of cholecalciferol (vitamin D3) and meclofenoxate (centrophenoxine). The single PubMed record matching both cholecalciferol and the metabolite dimethylaminoethanol (DMAE) is a 1992 synthetic lipid-chemistry study with no pharmacological relevance to human co-administration. Although mechanistic overlap appears low, a precautionary **`CAUTION` (2/4)** rating is warranted—rather than `NEUTRAL`—because meclofenoxate is a prescription-only or unapproved drug with very limited modern clinical data, frequent supplement mislabeling, and World Anti-Doping Agency (WADA) in-competition prohibition.

### 2. Pharmacokinetic Evaluation (CYP, Esterases, Transporters)
- **Vitamin D3 pathway:** Cholecalciferol is hydroxylated hepatically (predominantly CYP2R1/CYP27A1) to 25(OH)D, activated renally (CYP27B1) to 1,25(OH)₂D₃ (calcitriol), and catabolized mainly via CYP24A1 and CYP3A4. Active 1,25(OH)₂D₃ also acts through the vitamin D receptor (VDR) to transcriptionally upregulate CYP3A4 (`PMID:31867158`).
- **Meclofenoxate pathway:** Meclofenoxate hydrochloride is an ester prodrug that undergoes rapid **spontaneous and plasma esterase-mediated hydrolysis** in human plasma, with no protein-binding inhibition of hydrolysis reported (`PMID:2883287`). Following a single 200 mg oral dose in 24 healthy male volunteers, parent meclofenoxate was undetectable in plasma and exposure was tracked via its principal metabolite, 4-chlorophenoxyacetic acid (4-CPA) (`PMID:18840370`). The alcohol moiety, 2-dimethylaminoethanol (deanol/DMAE), undergoes further urinary elimination.
- **Interaction likelihood:** Because meclofenoxate is not known to depend on CYP3A4, CYP2R1, CYP27B1, or CYP24A1, and no PubMed evidence indicates inhibition/induction of these enzymes or P-glycoprotein by meclofenoxate, 4-CPA, or DMAE, a **direct CYP-mediated or absorption/chelation interaction is biologically unlikely**—though formally untested in humans.

### 3. Pharmacodynamic, Efficacy, and Safety Profile
- **No proven synergy:** While vitamin D3 supplementation produced a small pooled improvement in global cognition across 24 RCTs (n = 7,557; Hedges' g = 0.128, p = 0.008), subgroup analyses showed the effect concentrates in participants with **baseline vitamin D deficiency** (g = 0.480; `PMID:37418225`). No trial tests whether adding meclofenoxate augments this effect.
- **Limited clinical basis for meclofenoxate:** Older cholinergic/nootropic drug evaluations show very low clinical certainty in Cochrane synthesis for tardive dyskinesia (`PMID:29553158`), and contemporary randomized safety data for chronic meclofenoxate use are lacking. No shared bleeding, serotonergic, or thiazide-like hypercalcemia mechanism with vitamin D3 is documented (`PMID:23307906`).
- **Real-world risks driving `CAUTION (2/4)`:**
  - *Regulatory & quality control:* Meclofenoxate is unapproved by the US FDA yet sold online inside "dietary supplements." In an analytical audit of 7 US-marketed products, label-recommended daily maxima spanned 237–752 mg/day and only **1 of 7 (14%)** matched label amounts within ±10% (`PMID:35959800`).
  - *CNS/stimulant tolerability:* Single-dose PK studies actively monitor psychostimulant adverse effects including excitement, insomnia, lassitude, and headache (`PMID:18840370`).
  - *Anti-doping:* Meclofenoxate is a stimulant **prohibited in-competition by WADA**, detected primarily via markedly elevated urinary 4-CPA (Cmax 36,287–39,769 ng/mL at 3–10 h post-supplement; `PMID:39708528`).

### 4. Clinical Framing (Physician/Pharmacist Discussion Only)
No direct interaction management or dose adjustment for vitamin D3 is established solely on the basis of meclofenoxate. Individuals considering or taking prescription or gray-market centrophenoxine alongside vitamin D3 should consult a physician or pharmacist to assess indication, CNS adverse effects, concomitant CYP3A4 or calcium-raising drugs, anti-doping eligibility, and whether serum 25(OH)D testing is appropriate. Avoid unverified online centrophenoxine products due to inaccurate dosing and unapproved drug status.

```json
{
  "id": "vitamin_d3_plus_meclofenoxate_centrophenoxine",
  "pair_a": "Vitamin D3",
  "pair_b": "Meclofenoxate (centrophenoxine)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Méclofénoxate (centrophénoxine)",
  "name_en": "Vitamin D3 + Meclofenoxate (centrophenoxine)",
  "subtitle_fr": "Aucune interaction directe documentée, mais données cliniques absentes et précautions réglementaires/dopage liées au méclofénoxate.",
  "subtitle_en": "No direct interaction documented, but human co-administration data are absent with regulatory and anti-doping caveats for meclofenoxate.",
  "verdict_fr": "Prudence (niveau 2/4), sans contre-indication ni antagonisme pharmacologique direct établi. Aucun essai clinique ni cas rapporté chez l'humain n'évalue l'association vitamine D3 et méclofénoxate (centrophénoxine), et aucun chevauchement enzymatique majeur n'est attendu. Toutefois, le méclofénoxate est un nootrope psychostimulant sur ordonnance ou non approuvé selon les pays, fréquemment sous- ou surdosé dans les compléments vendus en ligne et interdit en compétition par l'AMA. L'association relève donc d'un avis médical ou pharmaceutique préalable.",
  "verdict_en": "Caution (severity 2/4), with no established direct pharmacological antagonism or contraindication. No human clinical trials or case reports evaluate vitamin D3 co-administered with meclofenoxate (centrophenoxine), and no major shared metabolic pathway is expected. However, meclofenoxate is a prescription-only or unapproved nootropic stimulant depending on jurisdiction, frequently mislabeled in online supplements, and prohibited in-competition by WADA. Any concurrent use therefore warrants physician or pharmacist review rather than self-medication.",
  "mechanism_fr": "Le risque d'interaction pharmacocinétique directe apparaît faible au vu des voies métaboliques distinctes. La vitamine D3 (cholécalciférol) est activée par CYP2R1/CYP27A1 puis CYP27B1 et catabolisée par CYP24A1 et CYP3A4 ; le calcitriol peut aussi activer la transcription de CYP3A4 via le récepteur VDR (PMID 31867158). À l'inverse, le méclofénoxate est un promédicament ester rapidement hydrolysé dans le plasma humain, de façon spontanée et par les estérases plasmatiques, en acide 4-chlorophénoxyacétique (4-CPA) et diméthylaminoéthanol (DMAE), la molécule mère restant indétectable (PMID 2883287, 18840370). Aucune étude ne documente d'effet du méclofénoxate sur les CYP, la P-gp ou l'équilibre phosphocalcique, ni de synergie cholinergique clinique prouvée avec la vitamine D3.",
  "mechanism_en": "Direct pharmacokinetic interaction risk appears low given distinct elimination pathways. Vitamin D3 (cholecalciferol) undergoes activation via CYP2R1/CYP27A1 and CYP27B1 and catabolism via CYP24A1 and CYP3A4; active calcitriol can also transcriptionally induce CYP3A4 through the vitamin D receptor (PMID 31867158). Conversely, meclofenoxate is an ester prodrug rapidly degraded in human plasma—both spontaneously and via plasma esterases—into 4-chlorophenoxyacetic acid (4-CPA) and dimethylaminoethanol (DMAE), leaving parent drug undetectable (PMID 2883287, 18840370). No published evidence links meclofenoxate to CYP, P-gp, or calcium–phosphate modulation, and no clinical cholinergic synergy with vitamin D3 is established.",
  "clinical_evidence_fr": "Preuves directes humaines : absentes. La seule occurrence PubMed croisant cholécalciférol et DMAE est une étude de chimie synthétique sans pertinence clinique. Côté vitamine D3, une revue systématique des interactions médicamenteuses (109 rapports) signale surtout des substrats de CYP3A4 ou l'hypercalcémie sous thiazidiques plus calcium, sans mention du méclofénoxate (PMID 23307906) ; une méta-analyse de 24 essais randomisés (n = 7 557) montre un faible gain cognitif global surtout en cas de carence initiale (Hedges' g = 0,480 ; PMID 37418225). Côté méclofénoxate, la certitude clinique reste très faible (revue Cochrane sur les cholinergiques, PMID 29553158). L'analyse de 7 compléments américains non approuvés montre 237 à 752 mg/jour max et seulement 1/7 conforme à ±10 % (PMID 35959800).",
  "clinical_evidence_en": "Direct human evidence is absent: the sole PubMed hit linking cholecalciferol and DMAE is an unrelated synthetic chemistry paper. A systematic review of 109 human drug–vitamin D reports identified concerns mainly with CYP3A4 substrates (e.g., atorvastatin) and thiazide diuretics plus calcium (hypercalcemia), with no reports involving meclofenoxate (PMID 23307906). A meta-analysis of 24 RCTs (n = 7,557) found a small cognitive benefit from vitamin D3 overall (g = 0.128), stronger with baseline deficiency (g = 0.480; PMID 37418225). For meclofenoxate, clinical certainty remains very low (Cochrane cholinergic review, PMID 29553158). Analytical testing of 7 online US supplements found unapproved centrophenoxine (max 237–752 mg/day), with only 1/7 within ±10% of the label (PMID 35959800).",
  "guidance_fr": "Ne pas associer de son propre chef : le méclofénoxate étant un médicament soumis à prescription dans certains pays et non autorisé comme complément alimentaire aux États-Unis, discutez impérativement de sa pertinence, de ses risques propres (excitation, insomnie, céphalées surveillées en pharmacologie humaine ; PMID 18840370) et de vos autres traitements avec un médecin ou un pharmacien. Aucune recommandation posologique personnelle ne peut être fournie. En cas d'usage sportif soumis à contrôle, le méclofénoxate est interdit en compétition par l'AMA (détection urinaire via le 4-CPA ; PMID 39708528). Évitez les produits en ligne non contrôlés vu la variabilité de teneur. Concernant la vitamine D3, un médecin peut évaluer le statut en 25(OH)D avant toute complémentation.",
  "guidance_en": "Do not self-combine this pair: because meclofenoxate is a prescription drug in certain countries and unapproved as a dietary supplement in the United States, discuss its appropriateness, stimulant/CNS side-effect profile (e.g., excitement, insomnia, headache monitored in human PK trials; PMID 18840370), and concurrent medications strictly with a physician or pharmacist. No personal dosing advice applies here. Tested athletes should note that meclofenoxate is prohibited in-competition by WADA, detected primarily via urinary 4-CPA (PMID 39708528). Avoid unverified online centrophenoxine supplements given severe label inaccuracy. For vitamin D3, discuss 25(OH)D status testing with a clinician before supplementing.",
  "pmids": [
    "35959800",
    "39708528",
    "18840370",
    "2883287",
    "29553158",
    "23307906",
    "31867158",
    "37418225"
  ],
  "refs": [
    {
      "label": "Cohen et al. 2022 - Unapproved centrophenoxine in supplements (Clin Toxicol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35959800/"
    },
    {
      "label": "Lu et al. 2025 - Meclofenoxate urinary 4-CPA & WADA analysis (J Chromatogr B)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39708528/"
    },
    {
      "label": "Zou et al. 2008 - Meclofenoxate human PK & tolerability (Clin Ther)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18840370/"
    },
    {
      "label": "Robien et al. 2013 - Drug-vitamin D interactions systematic review (Nutr Clin Pract)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Chen et al. 2024 - Vitamin D RCT cognitive meta-analysis (Neuropsychol Rev)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37418225/"
    },
    {
      "label": "PubChem - Meclofenoxate compound summary (NCBI)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Meclofenoxate"
    }
  ]
}
```