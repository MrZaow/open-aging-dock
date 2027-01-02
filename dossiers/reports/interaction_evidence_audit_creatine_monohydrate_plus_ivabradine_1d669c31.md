<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_ivabradine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Summary: Creatine Monohydrate + Ivabradine

**Overall classification:** `CAUTION` (Severity `2/4` — indirect clinical monitoring caution, *not* a direct contraindication or established metabolic interaction).

#### 1. Pharmacokinetic Profile (CYP3A4, Transporters & Renal Clearance)
- **Ivabradine (Rx):** Selectively inhibits the sinoatrial nodal *I_f* pacemaker current. Per FDA prescribing information (Corlanor, NDA 206143), oral ivabradine undergoes extensive hepatic and intestinal **CYP3A4** metabolism to the equipotent active N-desmethylated metabolite (S 18982), with only ~4% excreted unchanged in urine and minimal PK impact from mild-to-moderate renal impairment (CrCl >= 15 mL/min). Its vulnerability to CYP3A4 modulation is clinically substantial (e.g., carbamazepine lowered ivabradine bioavailability by ~80% in healthy volunteers; PMID 21366652).
- **Creatine Monohydrate (OTC):** Absorbed intact and transported into tissues via the sodium-/chloride-dependent creatine transporter (SLC6A8). It is not metabolized by CYP3A4, undergoes spontaneous non-enzymatic conversion to creatinine, and is not recognized as a clinical inhibitor or inducer of CYP3A4 or P-gp.
- **Direct PK risk:** **None identified.** No verified human drug-drug interaction studies directly evaluate oral creatine co-administered with ivabradine.

#### 2. Pharmacodynamic Profile & Cardiac Bioenergetics
- **No overlapping mechanism:** Ivabradine slows resting sinus heart rate without negatively affecting contractility or blood pressure (in SHIFT, n = 6,558, primary composite HR 0.82, 95% CI 0.75-0.90; symptomatic bradycardia 5% vs 1%; phosphenes 3% vs 1%; PMID 20801500).
- **Heart failure creatine rationale vs. clinical reality:** Although myocardial creatine and phosphocreatine reserves decline in heart failure (PMID 34618287), oral creatine supplementation has **not** improved left ventricular ejection fraction (EF), peak VO2, 6-minute walk distance, or quality of life in double-blind CHF RCTs:
  - Gordon et al. (1995; n = 17, EF < 40%, 20 g/day for 10 days; PMID 7585833): increased skeletal muscle total creatine (+17%), phosphocreatine (+12%), and exercise strength/endurance, with **no change in EF**.
  - Kuethe et al. (2006; n = 20 randomized, 13 completers, 20 g/day for 6 weeks crossover; PMID 16599263): increased muscle strength and **body weight** (p < 0.05), with **no change** in peak VO2, anaerobic threshold, 6-minute walk distance, quality of life, or EF.
- **Broad safety context:** A 2025 analysis of 685 human clinical trials (12,839 creatine vs. 13,452 placebo participants; mean dose ~0.166 g/kg/day) found no significant increase in overall side-effect prevalence (13.7% vs. 13.2% of studies, p = 0.776) or participant frequency (4.60% vs. 4.21%, p = 0.828), including renal markers (PMID 40198156).

#### 3. Why `CAUTION` (Severity 2) Rather Than `NEUTRAL`?
In patients prescribed ivabradine (typically chronic HFrEF or stable angina), three indirect clinical factors justify physician/pharmacist review before adding creatine:
1. **Serum creatinine confounding:** A 2026 systematic review and meta-analysis of 19 RCTs and 1 crossover study (PMID 42035842) found creatine increased serum creatinine (MD +0.13 mg/dL, 95% CI 0.07 to 0.18) without significantly altering urea (MD -0.60 mg/dL) or eGFR (MD -5.20 mL/min/1.73 m2). Because creatinine generation biases eGFR estimates (PMID 31708357), this can mimic worsening renal function and complicate titration of concomitant heart failure drugs (e.g., ACEi/ARB/ARNI, MRA, diuretics) unless non-creatinine biomarkers such as cystatin C are considered.
2. **Body-weight / osmotic fluid shifts:** High-dose creatine significantly increased body weight in CHF patients (PMID 16599263), which can obscure daily weight monitoring used to detect fluid congestion or decompensation.
3. **Lack of direct co-administration data & supplement purity:** No RCT directly assesses creatine with ivabradine, and multi-ingredient athletic blends may contain undisclosed stimulants or CYP3A4-modulating botanicals.

#### 4. Clinical Guidance (Discussion Only)
All decisions regarding creatine supplementation alongside prescription ivabradine must be made with the prescribing **cardiologist, physician, or pharmacist**. Disclose supplement use prior to renal laboratory panels (so clinicians can interpret serum creatinine shifts appropriately) and before evaluating unexplained weight gain or new cardiac symptoms.

```json
{
  "id": "creatine_monohydrate_plus_ivabradine",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Ivabradine",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Ivabradine",
  "name_en": "Creatine Monohydrate + Ivabradine",
  "subtitle_fr": "Aucune interaction métabolique directe établie, mais prudence indirecte (créatinine sérique, poids et suivi cardiologique).",
  "subtitle_en": "No direct metabolic interaction established, but indirect caution for serum creatinine, weight shifts, and cardiac monitoring.",
  "verdict_fr": "Prudence indirecte (niveau 2/4) : aucune interaction pharmacocinétique (CYP3A4/P-gp) ni pharmacodynamique directe n'est établie entre la créatine monohydrate et l'ivabradine. Le classement PRUDENCE reflète l'absence d'essai clinique de co-administration et surtout des risques de biais de suivi chez les patients insuffisants cardiaques (élévation de la créatinine sérique mimant une atteinte rénale, prise de poids hydrique lors de charges élevées).",
  "verdict_en": "Indirect caution (severity 2/4): no direct pharmacokinetic (CYP3A4/P-gp) or pharmacodynamic interaction is established between creatine monohydrate and ivabradine. The CAUTION rating reflects the lack of direct co-administration trials and clinically relevant monitoring confounders in heart failure populations, notably modest serum creatinine elevation that can mimic renal decline and osmotic body-weight increases.",
  "mechanism_fr": "L'ivabradine bloque sélectivement le courant pacemaker If du nœud sinusal et dépend fortement du métabolisme hépatique et intestinal via CYP3A4 (métabolite actif S 18982 ; ~4 % excrété sous forme inchangée dans les urines ; faible sensibilité à l'insuffisance rénale légère à modérée). La créatine monohydrate pénètre dans les tissus via le transporteur SLC6A8, se dégrade spontanément en créatinine et n'est ni un substrat ni un inhibiteur/inducteur clinique connu de CYP3A4 ou de la P-gp. En revanche, l'apport exogène augmente le pool corporel et la créatinine circulante (biais de l'eGFR) et peut induire une rétention hydrique intracellulaire.",
  "mechanism_en": "Ivabradine selectively inhibits the sinoatrial nodal If pacemaker current and relies heavily on hepatic and intestinal CYP3A4 metabolism (active metabolite S 18982), with only ~4% excreted unchanged in urine and minimal PK change in mild-to-moderate renal impairment. Creatine monohydrate enters tissues via SLC6A8, spontaneously degrades non-enzymatically to creatinine, and is not a known clinical CYP3A4 or P-gp substrate, inhibitor, or inducer. However, exogenous creatine raises circulating creatinine (confounding creatinine-based eGFR) and may induce intracellular water retention.",
  "clinical_evidence_fr": "Aucun essai humain n'a testé directement l'association créatine + ivabradine. Dans l'essai SHIFT (n = 6 558 ; PMID 20801500), l'ivabradine a réduit le critère cardiovasculaire principal (HR 0,82) avec davantage de bradycardies symptomatiques (5 % vs 1 %) et de phosphènes (3 % vs 1 %). En insuffisance cardiaque chronique, deux essais randomisés à 20 g/j (Gordon 1995, n = 17 ; Kuethe 2006, n = 20, 13 ayant terminé l'étude) ont amélioré la force musculaire sans modifier la fraction d'éjection ni la VO2 max, avec une prise de poids significative sous créatine dans Kuethe 2006. Une méta-analyse 2026 (19 ECR ; PMID 42035842) confirme une hausse de la créatinine sérique (+0,13 mg/dL, IC 95 % 0,07–0,18) sans variation significative de l'urée ni de l'eGFR. Sur 685 essais (PMID 40198156), la créatine n'a pas augmenté la fréquence globale d'effets indésirables.",
  "clinical_evidence_en": "No human trial directly evaluates creatine with ivabradine. In SHIFT (n = 6,558; PMID 20801500), ivabradine lowered the primary cardiovascular composite (HR 0.82) with more symptomatic bradycardia (5% vs 1%) and phosphenes (3% vs 1%). In chronic heart failure RCTs at 20 g/day (Gordon 1995, n = 17; Kuethe 2006, n = 20, 13 completers), creatine improved skeletal muscle strength without changing ejection fraction or peak VO2, while Kuethe 2006 reported significant weight gain. A 2026 meta-analysis (19 RCTs; PMID 42035842) found creatine increased serum creatinine (+0.13 mg/dL, 95% CI 0.07–0.18) without significantly altering urea or eGFR. Across 685 human trials (PMID 40198156), creatine did not increase overall adverse-event frequency.",
  "guidance_fr": "En raison de la prescription spécialisée de l'ivabradine, toute prise ou modification de créatine monohydrate doit être discutée au préalable avec le cardiologue, le médecin traitant ou le pharmacien (aucun conseil posologique individuel). Signaler systématiquement le complément avant tout bilan rénal afin d'éviter une interprétation erronée d'une hausse de créatinine sérique (un marqueur alternatif comme la cystatine C peut être discuté avec le médecin), et signaler toute prise de poids rapide, dyspnée, œdème ou étourdissement. Éviter les mélanges sportifs multi-ingrédients pouvant contenir des stimulants ou des modulateurs du CYP3A4.",
  "guidance_en": "Because ivabradine is a specialist-prescribed cardiovascular medication, discuss starting or changing creatine monohydrate strictly with the prescribing cardiologist, physician, or pharmacist (no personal dosing advice). Always disclose creatine before kidney laboratory panels so clinicians can interpret mild serum creatinine elevations appropriately (alternative markers such as cystatin C can be discussed), and promptly report unexplained weight gain, edema, breathlessness, or dizziness. Avoid multi-ingredient athletic blends that may contain undisclosed stimulants or CYP3A4-modulating compounds.",
  "pmids": [
    "40198156",
    "42035842",
    "20801500",
    "21366652",
    "34618287",
    "16599263",
    "7585833",
    "31708357"
  ],
  "refs": [
    {
      "label": "FDA Label — Corlanor (ivabradine) NDA 206143 (2017)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/206143s002lbl.pdf"
    },
    {
      "label": "PubMed 42035842 — Creatine & Kidney Function SR/MA (J Ren Nutr, 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "PubMed 40198156 — Safety of Creatine Supplementation, 685 Trials (JISSN, 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40198156/"
    },
    {
      "label": "PubMed 20801500 — Ivabradine in Chronic Heart Failure SHIFT Trial (Lancet, 2010)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20801500/"
    },
    {
      "label": "PubMed 16599263 — Creatine Crossover Trial in CHF (Pharmazie, 2006)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16599263/"
    },
    {
      "label": "PubMed 21366652 — Ivabradine CYP3A4 Interaction PK Study (J Clin Pharm Ther, 2011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21366652/"
    }
  ]
}
```