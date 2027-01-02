<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_tranilast | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Interaction Evidence Audit: Creatine Monohydrate + Tranilast (OTC × Rx)

**Verdict:** `CAUTION` | **Severity:** `2 / 4` (mild-to-moderate monitoring precaution)

### 1. Direct Human Evidence Gap
No human clinical trials, pharmacokinetic (PK) interaction studies, or case reports directly evaluate **creatine monohydrate co-administered with tranilast**. A PubMed search for `"creatine supplementation" AND tranilast` returned **0** records. Broader co-occurrence hits reflect *creatine kinase* measured as a biomarker, cell-line experiments, or unrelated retracted work—not exogenous creatine paired with tranilast. Assessment therefore relies on separate, live-verified agent pharmacology and safety evidence.

### 2. Pharmacokinetic Interaction Assessment
- **Hepatic metabolism (low DDI likelihood):** Tranilast is primarily glucuronidated by **UGT1A1** in human liver and intestine (PMID:17220234), and its glucuronidation is strongly inhibited in vitro by bilirubin and its phase I metabolite 4-demethyltranilast (N-3). In a phase III pharmacogenetic study (PMID:14647407), hyperbilirubinemia occurred in **12%** of tranilast patients, with Gilbert `UGT1A1 (TA)7/(TA)7` homozygosity in **39%** of 127 cases versus **7%** of 909 controls (*P* = 2 × 10⁻²²). Creatine monohydrate undergoes no hepatic CYP or UGT1A1 clearance, so metabolic competition is unlikely.
- **Renal transporters (theoretical gap, low expected overlap):** Tranilast inhibits human urate and organic anion transporters—**URAT1, GLUT9, OAT4, OAT10, NPT1, OAT1, and OAT3**—without affecting ABCG2 (PMID:28357121). Preclinical kidney-slice, HEK293T-OAT3, and in vivo animal data show tranilast inhibits OAT3 uptake, raising methotrexate AUC by **46.46%** and Cmax by **113.51%** (PMID:35019195). Creatine is zwitterionic rather than an anionic OAT3/URAT1 drug substrate and cyclizes non-enzymatically to creatinine for glomerular filtration. Direct effects of tranilast on tubular handling of creatine or creatinine remain unstudied in humans.

### 3. Pharmacodynamic Overlap & Biomarker Confounding
- **Renal monitoring artifact (primary basis for `CAUTION`):** A meta-analysis of **26 RCTs** (n = 1,036; PMID:42507286) showed creatine raised serum creatinine (**MD +0.14 mg/dL**; 95% CI 0.05–0.22; *P* = 0.002; *I*² = 93.9%) and lowered creatinine-derived GFR (**MD −10.75 mL/min**; 95% CI −17.48 to −4.02; *P* = 0.002), without changing Cr-EDTA measured GFR (MD +5.89 mL/min; *P* = 0.06), urea, albuminuria, or proteinuria. Because systemic tranilast warrants vigilance for rare urinary/renal events such as **eosinophilic cystitis** (PMID:1373780) and hepatic/bilirubin elevations (PMID:14647407), undisclosed creatine intake can confound routine creatinine/eGFR surveillance.
- **Shared investigational context (muscular dystrophy):** Independent trials explain potential real-world co-interest without establishing synergy. A Cochrane review (PMID:23740606; 6 trials, n = 192) found short-/medium-term creatine increased muscle strength (**+8.47%**; 95% CI 3.55–13.38) and patient-reported improvement (RR 4.51; 95% CI 2.33–8.74) with good tolerability (high-dose harm noted in McArdle disease). Separately, an open-label single-arm multicenter study of oral tranilast (100 mg TID; n = 18 short-term, 15 extending to 144 weeks; PMID:39789553) in muscular dystrophy with advanced heart failure (BNP > 100 pg/mL) reported sustained TRPV2 reduction, cardiac stabilization, 80.7% survival with no cardiac deaths, and one serious event (recurrent diarrhea). **No combined trial exists**, so `SYNERGY` cannot be claimed.

### 4. Clinical Guidance (Physician/Pharmacist Discussion Only)
- **Discuss prior to co-use:** Review creatine monohydrate with the prescribing physician or pharmacist before combining it with systemic tranilast (Rx). No personal dosing guidance is provided.
- **Lab interpretation:** Disclose creatine use before bloodwork; if serum creatinine rises or creatinine-based eGFR falls, clinicians may check creatinine-independent markers (**cystatin C**) plus hepatic/bilirubin and urinary panels.
- **Red flags & precautions:** Promptly evaluate jaundice, dark urine, dysuria, or urinary frequency (rare eosinophilic cystitis). Use heightened caution in chronic kidney disease, hepatic impairment, Gilbert syndrome (`UGT1A1`), or advanced heart failure.

```json
{
  "id": "creatine_monohydrate_plus_tranilast",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Tranilast",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Tranilast",
  "name_en": "Creatine Monohydrate + Tranilast",
  "subtitle_fr": "Aucune étude clinique directe ; risque de biais d’interprétation de la créatinine sérique sous suivi rénal du tranilast (Rx).",
  "subtitle_en": "No direct clinical trials; creatine can confound serum creatinine and eGFR monitoring during prescription tranilast therapy.",
  "verdict_fr": "Prudence modérée recommandée (aucune donnée clinique directe). Aucune interaction pharmacocinétique majeure n’est attendue entre la créatine monohydrate (sans métabolisme hépatique CYP/UGT) et le tranilast (médicament sur ordonnance métabolisé surtout par UGT1A1 et inhibiteur d’OAT3/URAT1). En revanche, la créatine élève de manière bénigne la créatinine sérique (+0,14 mg/dL en méta-analyse), ce qui peut brouiller la surveillance rénale et urinaire requise sous tranilast. Discutez systématiquement de cette association avec votre médecin ou pharmacien avant tout usage.",
  "verdict_en": "Moderate caution is advised despite no direct clinical interaction data. Major pharmacokinetic interference is not expected between creatine monohydrate (not hepatically cleared via CYP/UGT) and prescription tranilast (primarily UGT1A1-glucuronidated and an OAT3/URAT1 inhibitor). However, creatine produces a benign rise in serum creatinine (+0.14 mg/dL in meta-analysis), lowering creatinine-based eGFR estimates and potentially confounding renal monitoring during tranilast therapy. Discuss this combination with a physician or pharmacist before co-use.",
  "mechanism_fr": "Le tranilast est surtout glucuronoconjugué par l’UGT1A1 (foie et intestin), une voie fortement inhibée in vitro par la bilirubine et son métabolite de phase I (N-3), ce qui concorde avec le risque d’hyperbilirubinémie lié au variant UGT1A1 de type Gilbert. Au niveau rénal, le tranilast inhibe plusieurs transporteurs d’urates et d’anions organiques (URAT1, GLUT9, OAT4, OAT10, NPT1, OAT1 et OAT3) et accroît in vivo (modèle animal) l’exposition au méthotrexate via OAT3. La créatine monohydrate n’est ni substrat ni inhibiteur connu d’UGT1A1 ou d’OAT3 : elle se cyclise spontanément en créatinine, éliminée par filtration glomérulaire. Le principal chevauchement est analytique (hausse de créatinine sérique simulant une baisse du DFG), et non métabolique ; une compétition tubulaire éventuelle reste non étudiée.",
  "mechanism_en": "Tranilast is primarily glucuronidated by hepatic and intestinal UGT1A1; in vitro, this pathway is strongly inhibited by bilirubin (a prototypical UGT1A1 substrate) and its phase I metabolite 4-demethyltranilast (N-3), aligning with clinical hyperbilirubinemia in Gilbert-type UGT1A1 variant carriers. In the kidney, tranilast inhibits urate and organic anion transporters (URAT1, GLUT9, OAT4, OAT10, NPT1, OAT1, and OAT3) and raises plasma exposure of the OAT3 substrate methotrexate in preclinical in vivo testing. Creatine monohydrate is not a known UGT1A1 or OAT3 substrate; it undergoes spontaneous non-enzymatic conversion to creatinine and glomerular filtration. Thus, the primary practical overlap is biomarker confounding—creatine elevates serum creatinine and lowers creatinine-estimated GFR without reducing directly measured filtration—while direct transporter competition remains unstudied.",
  "clinical_evidence_fr": "Aucune étude clinique, série de cas ou essai pharmacocinétique humain n’a évalué la co-administration créatine monohydrate + tranilast ; les données sont exclusivement indirectes. Une méta-analyse de 26 essais randomisés (1 036 participants) montre que la créatine élève la créatinine sérique (+0,14 mg/dL ; P = 0,002) et abaisse le DFG estimé par la créatinine (-10,75 mL/min ; P = 0,002), sans effet significatif sur le DFG mesuré par Cr-EDTA (+5,89 mL/min ; P = 0,06), l’urée ou l’albuminurie. Pour le tranilast, la littérature rapporte une hyperbilirubinémie chez 12 % des patients en phase III (génotype UGT1A1 (TA)7/(TA)7 : 39 % vs 7 %, P = 2×10⁻²²), une interaction OAT3 préclinique (+46,46 % d’ASC du méthotrexate) et de rares cystites à éosinophiles. Les deux agents sont étudiés séparément dans les dystrophies musculaires, mais leur association n’a pas été testée.",
  "clinical_evidence_en": "No human clinical trials, pharmacokinetic DDI studies, or case reports have directly assessed creatine monohydrate combined with tranilast; all evidence is indirect. A meta-analysis of 26 RCTs (1,036 participants) found creatine raised serum creatinine (+0.14 mg/dL; P = 0.002) and lowered creatinine-derived GFR (-10.75 mL/min; P = 0.002) without significant change in Cr-EDTA measured GFR (+5.89 mL/min; P = 0.06), urea, albuminuria, or proteinuria. Separately, tranilast studies documented hyperbilirubinemia in 12% of phase III patients (UGT1A1 (TA)7/(TA)7: 39% vs 7%, P = 2×10⁻²²), preclinical OAT3-mediated methotrexate interaction (+46.46% AUC; +113.51% Cmax), and rare eosinophilic cystitis cases. Although studied independently in muscular dystrophy (Cochrane review for creatine; open-label cardiac study for tranilast), co-administration efficacy and safety remain untested.",
  "guidance_fr": "Le tranilast étant un médicament sur ordonnance (indiqué notamment contre les allergies/chéloïdes ou étudié dans les cardiomyopathies de dystrophies musculaires), toute introduction de créatine monohydrate doit être validée au préalable par le médecin prescripteur ou le pharmacien. Signalez systématiquement toute supplémentation avant un bilan sanguin : une hausse de la créatinine sous créatine ne traduit pas nécessairement une atteinte rénale, et le clinicien pourra utiliser un marqueur indépendant (cystatine C) ou un bilan hépatique/urinaire ciblé. Consultez rapidement un médecin en cas d’ictère, d’urines foncées, de troubles mictionnels ou de douleurs pelviennes évocatrices de cystite. Prudence accrue en cas de maladie rénale, hépatique ou cardiaque. Aucun conseil posologique individuel n’est fourni ici.",
  "guidance_en": "Because tranilast is a prescription medication (approved in some regions for allergic/keloid conditions and investigated off-label in muscular dystrophy cardiomyopathy), discuss any creatine monohydrate use with the prescribing physician or pharmacist beforehand. Disclose supplementation before routine laboratory panels: if serum creatinine rises or creatinine-based eGFR drops, clinicians may prefer creatinine-independent filtration markers (such as cystatin C) alongside hepatic and urinary monitoring rather than misattributing the change to drug toxicity. Seek medical evaluation promptly for jaundice, dark urine, dysuria, or urinary frequency (rare eosinophilic cystitis), and exercise heightened caution in chronic kidney, hepatic, or heart disease. This summary is informational only and does not provide personal dosing instructions.",
  "pmids": [
    "42507286",
    "23740606",
    "39789553",
    "14647407",
    "17220234",
    "28357121",
    "35019195",
    "1373780"
  ],
  "refs": [
    {
      "label": "de Souza Almeida et al. (2026) — Creatine & kidney health meta-analysis (Int Urol Nephrol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42507286/"
    },
    {
      "label": "Danoff et al. (2004) — UGT1A1 variant & tranilast hyperbilirubinemia (Pharmacogenomics J)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14647407/"
    },
    {
      "label": "Katoh et al. (2007) — Human UGT1A1 glucuronidation of tranilast (Drug Metab Dispos)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17220234/"
    },
    {
      "label": "Mandal et al. (2017) — Uricosuric & OAT1/OAT3 targets of tranilast (Pharmacol Res Perspect)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28357121/"
    },
    {
      "label": "Wang et al. (2022) — Tranilast OAT3 drug-drug interaction (J Biochem Mol Toxicol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35019195/"
    },
    {
      "label": "Matsumura et al. (2025) — Tranilast in muscular dystrophy heart failure (Orphanet J Rare Dis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39789553/"
    }
  ]
}
```