<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_sildenafil_pde5_inhibitor | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Classification: `NEUTRAL` (Severity 1/4)

No clinically significant pharmacokinetic (PK) or pharmacodynamic safety interaction is established between **cholecalciferol (vitamin D3)** and **sildenafil**. Available clinical pharmacology data show no additive hypotension, bleeding, electrolyte disturbance, renal/hepatic toxicity, or contraindication. A **minor theoretical CYP3A4 induction caveat** and a **conditional PDE5 inhibitor (PDE5i) class signal in vitamin D deficiency** provide context without justifying an alarm or an unqualified synergy label.

### 1. Pharmacokinetic Assessment (CYP3A4 / CYP2C9 Axis)

- **Sildenafil clearance (`PMID 10725306`, Warrington et al., 2000; `PMID 11298070`, Hyland et al., 2001):** Sildenafil is primarily cleared via N-demethylation to UK-103,320, with estimated intrinsic clearance contributions of **79% CYP3A4** and **20% CYP2C9** (<2% CYP2C19/CYP2D6). Peak therapeutic plasma concentrations (~200 ng/mL, ~0.4 µM) remain far below CYP inhibition thresholds (strongest: CYP2C9 Ki = 80 µM), so sildenafil is unlikely to alter vitamin D3 metabolism.
- **Theoretical VDR-CYP3A4 induction:** Active 1α,25-(OH)₂D₃ activates the vitamin D receptor (VDR), which regulates intestinal CYP3A4 transcription. In 16 patients on atorvastatin (`PMID 18754003`, Schwartz, 2009), vitamin D 800 IU/day for 6 weeks significantly lowered atorvastatin and active metabolite concentrations (p < 0.001), while paradoxically lowering LDL and total cholesterol (p < 0.005). VDR polymorphisms (`BsmI`, `Cdx2`, `GATA`) also associate with intestinal CYP3A4 mRNA/activity and oral midazolam AUC, with higher duodenal CYP3A4 mRNA in April–September than October–March (`PMID 22484315`, Thirumaran et al., 2012).
- **Bottom line:** No human PK study has measured cholecalciferol's effect on sildenafil AUC or Cmax. At standard intakes, this remains a theoretical kinetic nuance without documented clinical loss of efficacy.

### 2. Direct & Preclinical Evidence (Sildenafil + Vitamin D3)

- **Pre-fetched direct PubMed hits (`PMID 34909684`, `PMID 31596904`):** Both PubMed records naming sildenafil and vitamin D3 together are **preclinical *in vitro* triple-combination studies** adding ultralow bupivacaine (equine osteoarthritic chondrocytes and rat reactive brain astrocytes) to attenuate inflammatory Ca²⁺ signaling and TLR4 expression. These cell models **cannot be extrapolated** to human oral sildenafil + vitamin D3 safety or erectile function.
- **Ex vivo/animal PDE5i mechanism (`PMID 40222751`, Olivencia et al., 2025):** Isolated corpora cavernosa from human donors with low plasma vitamin D, vitamin D-deficient rats (5 months), and VDR-knockout mice showed impaired nitric oxide (NO)-dependent erectile function, penile fibrosis, elevated superoxide, downregulated SLPI, and **reduced sildenafil response**.

### 3. Human Clinical Evidence (PDE5i Class & Null Replete RCT)

No PubMed-indexed randomized controlled trial directly tests vitamin D3 added to sildenafil. Class-level clinical evidence involves **daily tadalafil 5 mg**:

- **Retrospective comparison (`PMID 33789318`, Demirci et al., 2021, n = 111):** In ED patients with vitamin D deficiency, adding vitamin D3 (4,000 IU) to daily tadalafil 5 mg produced greater gains in IIEF-15 erectile function (p = 0.01) and sexual desire (p < 0.001) than tadalafil alone.
- **Single-arm rescue pilot (`PMID 35593536`, Ermec et al., 2022, n = 84):** In LUTS/ED non-responders to daily tadalafil 5 mg with low vitamin D (<20 ng/mL), oral vitamin D3 (100,000 IU/week for 1 month in the study) plus tadalafil increased IIEF-EF from 10.73 ± 6.12 to 24.18 ± 4.87 (p = 0.001) and reduced IPSS from 9.12 ± 7.16 to 3.11 ± 1.08 (p = 0.003).
- **Prospective cohort (`PMID 41699327`, Yang et al., 2026, n = 172):** Baseline vitamin D ≥ 20 ng/mL predicted faster response to daily tadalafil 5 mg (adjusted HR 1.60 per 1 ng/mL, 95% CI 1.31–1.95; nonlinear inflection ≤ 19.6 ng/mL).
- **Null RCT (`PMID 38479897`, Duarte Romero et al., 2024, D-Health, n = 8,920):** Monthly 60,000 IU vitamin D for 3 years raised mean 25(OH)D from 76 to 106 nmol/L vs. placebo with no effect on ED prevalence (58.8% vs. 59.0%; PR 1.00, 95% CI 0.97–1.03).

### 4. Clinical Framing (Physician/Pharmacist Discussion Only)

Because sildenafil is a prescription medication, any regimen adjustment or high-dose vitamin D3 protocol requires discussion with a physician or pharmacist. Standard maintenance vitamin D3 does not need scheduled spacing from sildenafil. If response is suboptimal, clinicians can assess serum 25(OH)D, vascular drivers, and true contraindications (nitrates, guanylate cyclase stimulators such as riociguat, strong CYP3A4 inhibitors). Avoid unsupervised megadose vitamin D3 (hypercalcemia risk).

```json
{
  "id": "vitamin_d3_plus_sildenafil_pde5_inhibitor",
  "pair_a": "Vitamin D3",
  "pair_b": "Sildenafil (PDE5 inhibitor)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Sildénafil (inhibiteur PDE5)",
  "name_en": "Vitamin D3 + Sildenafil (PDE5 inhibitor)",
  "subtitle_fr": "Aucune interaction cliniquement établie ; signal CYP3A4 théorique et intérêt conditionnel si carence confirmée",
  "subtitle_en": "No established clinical drug interaction; theoretical CYP3A4 nuance and conditional PDE5i signal in deficiency",
  "verdict_fr": "Aucune interaction pharmacocinétique ou de sécurité cliniquement significative n'est démontrée entre la vitamine D3 (cholécalciférol) et le sildénafil. L'association ne présente pas de risque connu d'hypotension additive, de saignement ni de toxicité spécifique. Un effet théorique mineur via l'induction intestinale du CYP3A4 par le récepteur de la vitamine D (VDR) n'a pas été étudié avec le sildénafil. À l'inverse, corriger une carence avérée en vitamine D (< 20 ng/mL) pourrait soutenir la réponse aux inhibiteurs de PDE5 (données de classe sur tadalafil et ex vivo), sans bénéfice prouvé chez les hommes non carencés.",
  "verdict_en": "No clinically significant pharmacokinetic or safety interaction has been established between vitamin D3 (cholecalciferol) and sildenafil. Co-administration shows no documented risk of additive hypotension, bleeding, or organ toxicity. A minor theoretical effect via vitamin D receptor (VDR)-mediated intestinal CYP3A4 induction has not been tested with sildenafil in humans. Conversely, correcting confirmed vitamin D deficiency (< 20 ng/mL) may support PDE5 inhibitor responsiveness (class evidence with tadalafil and ex vivo tissues), with no proven benefit in vitamin D-replete men.",
  "mechanism_fr": "Le sildénafil est principalement métabolisé par N-déméthylation en UK-103,320 via le CYP3A4 (79 %) et le CYP2C9 (20 %), tandis que ses concentrations plasmatiques thérapeutiques (~0,4 µM) restent trop faibles pour inhiber significativement les CYP hépatiques (Ki CYP2C9 = 80 µM). La vitamine D active (calcitriol) lie le récepteur nucléaire VDR et peut induire l'expression intestinale du CYP3A4, comme l'illustrent une baisse des concentrations d'atorvastatine sous vitamine D et la variation saisonnière du CYP3A4 duodénal/midazolam. Aucune étude n'a toutefois mesuré cet effet sur l'ASC du sildénafil. Sur le plan pharmacodynamique, la carence en vitamine D augmente le stress oxydatif (superoxyde), diminue SLPI et altère la relaxation NO-dépendante des corps caverneux, réduisant la sensibilité au sildénafil ex vivo.",
  "mechanism_en": "Sildenafil undergoes primary N-demethylation to UK-103,320 via CYP3A4 (79%) and CYP2C9 (20%), whereas therapeutic peak plasma levels (~0.4 µM) are far below concentrations that inhibit major CYP enzymes (CYP2C9 Ki = 80 µM). Active vitamin D (calcitriol) activates the nuclear vitamin D receptor (VDR), which can transcriptionally induce intestinal CYP3A4, as illustrated by reduced atorvastatin exposure during vitamin D supplementation and seasonal duodenal CYP3A4/midazolam shifts. However, no human study has tested whether cholecalciferol alters sildenafil AUC. Pharmacodynamically, vitamin D deficiency elevates cavernous superoxide, downregulates SLPI, and impairs nitric oxide-dependent relaxation, diminishing sildenafil responsiveness in ex vivo human and rodent models.",
  "clinical_evidence_fr": "Aucun essai clinique randomisé indexé sur PubMed n'évalue directement la vitamine D3 ajoutée au sildénafil dans la dysfonction érectile (DE) ou la pharmacocinétique croisée. Les données directes (sildénafil + vitamine D3 + bupivacaïne) sont limitées à des modèles cellulaires précliniques. Au niveau de la classe des inhibiteurs de PDE5, trois études humaines sur le tadalafil quotidien (5 mg) lient la carence en vitamine D à une moindre réponse : une étude rétrospective (n = 111), un pilote chez des non-répondeurs (n = 84 ; IIEF-EF de 10,73 à 24,18 après correction de la carence) et une cohorte prospective (n = 172 ; seuil 19,6 ng/mL, HR ajusté 1,60 par ng/mL). En revanche, l'essai randomisé D-Health (n = 8 920 hommes âgés) montre un effet nul de la vitamine D seule sur la prévalence de la DE (PR 1,00 ; IC95 % 0,97–1,03).",
  "clinical_evidence_en": "No PubMed-indexed randomized clinical trial directly evaluates vitamin D3 combined with sildenafil for erectile dysfunction (ED) or measures reciprocal pharmacokinetics. Direct PubMed hits for sildenafil plus vitamin D3 are restricted to preclinical triple-combination cell models with bupivacaine. At the PDE5 inhibitor class level, three human studies with daily tadalafil 5 mg link low vitamin D to poorer response: a retrospective cohort (n = 111), a single-arm rescue pilot in deficient non-responders (n = 84; IIEF-EF improved from 10.73 to 24.18), and a prospective cohort (n = 172; inflection <= 19.6 ng/mL, adjusted HR 1.60 per ng/mL). Conversely, the large D-Health randomized trial (n = 8,920 older men) found no effect of vitamin D alone on ED prevalence (PR 1.00, 95% CI 0.97–1.03).",
  "guidance_fr": "Le sildénafil étant un médicament sur ordonnance, toute modification de traitement ou ajout de vitamine D à forte dose doit être discuté avec le médecin prescripteur ou le pharmacien. En pratique clinique, il n'existe pas de motif établi d'espacement ni de contre-indication entre une supplémentation usuelle en vitamine D3 et le sildénafil. Si la réponse au traitement paraît insuffisante, le médecin peut évaluer le statut 25(OH)D sérique, les facteurs cardiovasculaires et les véritables interactions majeures (nitrés, stimulateurs de guanylate cyclase, inhibiteurs puissants du CYP3A4). Éviter toute automédication par mégadoses de vitamine D (risque d'hypercalcémie) sans bilan biologique et avis médical.",
  "guidance_en": "Because sildenafil is a prescription medication, any regimen adjustment or addition of high-dose vitamin D should be discussed with the prescribing physician or pharmacist. Based on available evidence, standard vitamin D3 supplementation does not require scheduled separation from sildenafil and poses no established interaction hazard. If sildenafil response feels suboptimal, a clinician can evaluate serum 25(OH)D status, cardiovascular/metabolic drivers, and true major contraindications or strong CYP3A4 inhibitors. Avoid self-prescribed megadose vitamin D regimens (risk of hypercalcemia) without laboratory testing and medical supervision.",
  "pmids": [
    "33789318",
    "35593536",
    "41699327",
    "38479897",
    "40222751",
    "18754003",
    "22484315",
    "10725306"
  ],
  "refs": [
    {
      "label": "Demirci et al. (2021) Urol Int — Vitamin D3 + tadalafil 5 mg in VDD-ED (n=111)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33789318/"
    },
    {
      "label": "Ermec et al. (2022) Andrologia — Vitamin D3 rescue in tadalafil non-responders (n=84)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35593536/"
    },
    {
      "label": "Yang et al. (2026) Int J Impot Res — Baseline vitamin D & tadalafil response (n=172)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41699327/"
    },
    {
      "label": "Duarte Romero et al. (2024) Clin Nutr ESPEN — D-Health RCT on ED (n=8,920)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38479897/"
    },
    {
      "label": "Olivencia et al. (2025) Br J Pharmacol — VDD, NO & sildenafil response",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40222751/"
    },
    {
      "label": "Schwartz (2009) Clin Pharmacol Ther — Vitamin D & atorvastatin (CYP3A4)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    }
  ]
}
```