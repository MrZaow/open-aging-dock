<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_calcium_dobesilate | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Calcium Dobesilate (OTC × Rx)

**Overall Verdict:** `NEUTRAL` — **Severity:** `1 / 4` (no established direct drug–drug interaction; indirect calcium accounting and diagnostic-assay caveats apply).

### 1. Direct Evidence & Literature Coverage
- Targeted Europe PMC screening returned **0 title/abstract records** combining `calcium dobesilate` with `vitamin D` or `cholecalciferol` (the pre-fetched NCBI PubMed search returned HTTP 429).
- All cited PMIDs were verified live via NCBI PubMed `esummary.fcgi`, alongside PubChem chemical records (`CID 29963` / `CID 45358052`).
- Neither ATC classification (`C05BX01`, vasoprotective) nor peer-reviewed literature demonstrates direct synergy, antagonism, or contraindication between these agents.

### 2. Pharmacokinetic & Metabolic Assessment
- **Vitamin D3 (cholecalciferol):** Fat-soluble prohormone hydroxylated by hepatic `CYP2R1` to `25(OH)D`, activated by renal `CYP27B1` to `1,25(OH)2D`, and catabolized by `CYP24A1` (PMID:24529992; PMID:23564710).
- **Calcium dobesilate:** Hydrophilic calcium salt of 2,5-dihydroxybenzenesulfonate (`C12H10CaO10S2` anhydrous, MW 418.4; monohydrate `C12H12CaO11S2`, MW 436.4). It reduces capillary permeability, platelet aggregation, and blood viscosity while promoting nitric oxide synthesis (PMID:9703201; PMID:25528255).
- **CYP / P-gp / Absorption:** No published data indicate calcium dobesilate modulates `CYP2R1`, `CYP27B1`, or `CYP24A1`, nor causes gastrointestinal chelation or malabsorption of cholecalciferol.

### 3. Indirect Factor: Elemental Calcium Load
- Stoichiometry from PubChem molecular weights shows **~9.2%–9.6% elemental calcium**:
  - **Monohydrate (MW 436.4):** ~46 mg Ca per 500 mg (~138 mg/day at 1,500 mg/day).
  - **Anhydrous (MW 418.4):** ~48 mg Ca per 500 mg (~144 mg/day at 1,500 mg/day).
- Relative to IOM 2011 adult RDAs (**700–1,300 mg/day** calcium; **600–800 IU/day** vitamin D, PMID:21118827), this salt load is modest. Still, vitamin D enhances intestinal calcium absorption: in a 1-year RCT of older women at **~1,200 mg/day** total calcium plus `400–4,800 IU/day` vitamin D3, hypercalcemia (`>10.2 mg/dL`) occurred in **8.8%** and hypercalciuria (`>300 mg/day`) in **30.6%**, independent of vitamin D dose including placebo (PMID:24937025). Total calcium load merits routine review in CKD, nephrolithiasis, hyperparathyroidism, or patients using separate calcium supplements.

### 4. Clinical Context & Laboratory Monitoring Trap
- **Diagnostic assay interference:** Calcium dobesilate causes concentration-dependent **negative interference** in sarcosine oxidase enzymatic serum creatinine assays (**−36.29% to −71.11%** across five platforms, PMID:34329518), Trinder uric acid/triglyceride/cholesterol assays (PMID:29432460; PMID:41912417), and benzethonium chloride urinary total protein assays (PMID:41634981). Falsely low serum creatinine can mask reduced kidney function during vitamin D/calcium monitoring.
- **Standalone Rx evidence & safety:** In the 5-year CALDIRET RCT (`n = 635`, 1,500 mg/day), calcium dobesilate did not reduce clinically significant diabetic macular edema (`HR 1.32`, 95% CI `0.96–1.81`, `p = 0.0844`, PMID:19376452). A 2015 meta-analysis reported reductions in retinal microaneurysms (`RR 0.62`), hemorrhages (`RR 0.39`), and exudates (`RR 0.31`) (PMID:25528255), and Cochrane (2020) reviewed phlebotonics in chronic venous insufficiency (PMID:33141449). Postmarketing data noted rare type B events, including agranulocytosis estimated at `0.32 cases/million` in Swiss Compendium data (PMID:15230646; higher observational estimate in PMID:11214789).

### 5. Guidance (Physician/Pharmacist Discussion Only)
Because calcium dobesilate is a **prescription drug**, review co-use with OTC vitamin D3 with the prescribing physician or pharmacist (no self-dosing). Key topics: total daily calcium intake, renal/calcium monitoring if clinically indicated, notifying the laboratory to avoid falsely low enzymatic creatinine results, and prompt medical evaluation for unexplained fever or sore throat.

```json
{
  "id": "vitamin_d3_plus_calcium_dobesilate",
  "pair_a": "Vitamin D3",
  "pair_b": "Calcium Dobesilate",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Dobésilate de calcium",
  "name_en": "Vitamin D3 + Calcium Dobesilate",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; modeste apport calcique du sel et piège analytique sur la créatinine",
  "subtitle_en": "No established direct clinical interaction; modest calcium salt load and enzymatic creatinine assay interference",
  "verdict_fr": "Aucune interaction pharmacocinétique ou clinique directe n'est documentée entre la vitamine D3 (cholécalciférol, OTC) et le dobésilate de calcium (médicament sur ordonnance, ATC C05BX01). L'association est classée neutre (sévérité 1/4), mais mérite une validation médicale ou pharmaceutique de routine en raison de la nature sur ordonnance du dobésilate, du léger apport en calcium élémentaire (~138 à 144 mg/j à 1 500 mg/j) et des biais analytiques possibles sur la créatinine enzymatique.",
  "verdict_en": "No direct pharmacokinetic or clinical interaction is documented between vitamin D3 (cholecalciferol, OTC) and calcium dobesilate (prescription vasoprotective, ATC C05BX01). The pair is classified as neutral (severity 1/4), though routine physician or pharmacist review remains appropriate given the prescription drug's status, its modest elemental calcium contribution (~138–144 mg/day at 1,500 mg/day), and clinically relevant interference in enzymatic serum creatinine assays.",
  "mechanism_fr": "La vitamine D3 est activée par hydroxylation hépatique (CYP2R1) puis rénale (CYP27B1) et catabolisée par CYP24A1. Le dobésilate de calcium (sel de calcium du 2,5-dihydroxybenzènesulfonate) est un agent vasoprotecteur hydrophile qui diminue la perméabilité capillaire et la viscosité sanguine ; aucune inhibition ni induction des CYP de la vitamine D ni aucune chélation digestive n'est établie. Seul un effet indirect mineur existe : le sel apporte ~9,2–9,6 % de calcium élémentaire (~46–48 mg par 500 mg, calculé sur les masses molaires PubChem), dont l'absorption intestinale est favorisée par la vitamine D.",
  "mechanism_en": "Vitamin D3 undergoes hepatic 25-hydroxylation (CYP2R1) and renal 1α-hydroxylation (CYP27B1), with inactivation by CYP24A1. Calcium dobesilate (calcium 2,5-dihydroxybenzenesulfonate) is a hydrophilic vasoprotective salt acting on capillary permeability and blood viscosity; no inhibition or induction of vitamin D CYP enzymes nor gastrointestinal chelation is documented. Only a minor indirect factor exists: the salt supplies ~9.2–9.6% elemental calcium (~46–48 mg per 500 mg from PubChem molecular weights), whose intestinal absorption is physiologically enhanced by vitamin D.",
  "clinical_evidence_fr": "Une recherche ciblée sur Europe PMC n'identifie aucun article combinant « calcium dobesilate » et « vitamin D » ou « cholecalciferol » dans le titre ou le résumé (0 résultat). Les données disponibles concernent chaque agent séparément : la vitamine D et le calcium exposent à une hypercalcémie (8,8 %) et une hypercalciurie (30,6 %) dans un essai randomisé à ~1 200 mg/j de calcium (Gallagher 2014). Pour le dobésilate, l'essai CALDIRET (1 500 mg/j, n=635) n'a pas réduit l'œdème maculaire diabétique (HR 1,32 ; p=0,084), contrairement à une méta-analyse de 2015 favorable sur des critères rétiniens. De plus, il fausse à la baisse la créatinine enzymatique (biais de −36 % à −71 %).",
  "clinical_evidence_en": "Targeted Europe PMC screening found zero title/abstract publications combining \"calcium dobesilate\" with \"vitamin D\" or \"cholecalciferol\". Evidence therefore relies on individual drug profiles: in a 1-year RCT at ~1,200 mg/day total calcium plus 400–4,800 IU/day vitamin D3, hypercalcemia occurred in 8.8% and hypercalciuria in 30.6% (independent of vitamin D dose; Gallagher 2014). For calcium dobesilate, CALDIRET (1,500 mg/day, n=635) showed no reduction in diabetic macular edema (HR 1.32, p=0.0844), whereas a 2015 meta-analysis reported retinal lesion improvements. Clinically important negative bias (−36% to −71%) also occurs in enzymatic serum creatinine assays.",
  "guidance_fr": "Le dobésilate de calcium étant un médicament sur ordonnance, toute association avec de la vitamine D3 en vente libre doit être discutée avec le médecin prescripteur ou le pharmacien (aucun conseil posologique individuel). Aborder l'apport calcique total (alimentation, suppléments et sel de dobésilate, par rapport aux repères IOM de 700–1 300 mg/j), surtout en cas d'insuffisance rénale, de lithiase ou d'hyperparathyroïdie. Signaler la prise de dobésilate au laboratoire afin d'éviter une créatinine enzymatique faussement basse masquant une atteinte rénale, et consulter sans délai en cas de fièvre ou d'angine inexpliquée (agranulocytose rare).",
  "guidance_en": "Because calcium dobesilate is a prescription drug, any co-use with OTC vitamin D3 should be discussed strictly with the prescribing physician or pharmacist (not self-dosed). Review total daily calcium intake (diet, supplements, and calcium salt relative to IOM 700–1,300 mg/day reference intakes), particularly with CKD, nephrolithiasis, or hyperparathyroidism. Inform the clinical laboratory about calcium dobesilate use so negative bias in enzymatic creatinine assays does not mask impaired kidney function during monitoring, and seek urgent evaluation for unexplained fever or sore throat (rare agranulocytosis risk).",
  "pmids": [
    "15230646",
    "19376452",
    "25528255",
    "24529992",
    "23564710",
    "24937025",
    "21118827",
    "34329518"
  ],
  "refs": [
    {
      "label": "PubMed 15230646 — Allain et al. (2004), Drug Saf: Calcium dobesilate safety",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15230646/"
    },
    {
      "label": "PubMed 19376452 — Haritoglou et al. (2009), Lancet: CALDIRET trial",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19376452/"
    },
    {
      "label": "PubMed 24529992 — Bikle (2014), Chem Biol: Vitamin D CYP metabolism",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24529992/"
    },
    {
      "label": "PubMed 24937025 — Gallagher et al. (2014), Menopause: Ca + Vit D safety",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24937025/"
    },
    {
      "label": "PubMed 34329518 — J Clin Lab Anal (2021): CaD creatinine assay bias",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34329518/"
    },
    {
      "label": "PubChem CID 29963 — Calcium Dobesilate chemical & ATC data",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/29963"
    }
  ]
}
```