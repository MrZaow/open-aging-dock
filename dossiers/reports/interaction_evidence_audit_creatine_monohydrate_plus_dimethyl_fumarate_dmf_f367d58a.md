<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_dimethyl_fumarate_dmf | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Creatine Monohydrate + Dimethyl Fumarate (DMF)

**Classification:** `CAUTION` — Severity **2/4** (Monitoring & Tolerability Precaution)  
**Scope:** OTC×Rx (Prescription medication: discuss exclusively with prescribing physician/pharmacist)  
**Direct Human Combination Evidence:** None identified in NCBI PubMed (0 randomized trials or clinical interaction studies evaluating co-administration).

### 1. Pharmacokinetic Assessment (CYP, Transporters, Clearance)
- **Dimethyl fumarate (DMF / Tecfidera, Skilarence):** Per the FDA DailyMed prescribing information, DMF undergoes rapid presystemic hydrolysis by ubiquitous esterases to its active metabolite **monomethyl fumarate (MMF)**; parent DMF is unquantifiable in plasma. Subsequent metabolism proceeds via the tricarboxylic acid (TCA) cycle without CYP450 involvement, with elimination primarily through CO2 exhalation (~60%), and minor renal (16%) and fecal (1%) routes. *In vitro* CYP inhibition/induction and P-glycoprotein studies show no interaction potential for DMF or MMF, and clinical studies with interferon beta-1a, glatiramer acetate, and aspirin (PMID 24139424) confirmed unchanged MMF pharmacokinetics.
- **Creatine monohydrate:** Not metabolized by CYP450 enzymes; undergoes slow, spontaneous non-enzymatic cyclization to creatinine and is cleared renally.
- **PK conclusion:** A clinically meaningful direct CYP, P-gp, esterase, or absorption/chelation interaction is **unlikely**.

### 2. Indirect Pharmacodynamic & Monitoring Overlaps
1. **Renal Biomarker Confounding (Serum Creatinine / eGFR):**
   - A 2026 systematic review and meta-analysis of 19 RCTs and 1 crossover study (Tsiaras et al., PMID 42035842) reported that creatine supplementation increased serum creatinine (MD = +0.13 mg/dL; 95% CI: 0.07 to 0.18) without statistically significant changes in serum urea (MD = -0.60 mg/dL; 95% CI: -2.15 to 0.96) or eGFR (MD = -5.20 mL/min/1.73 m²; 95% CI: -15.00 to 4.60). Kashani & Rosner (PMID 31708357) emphasize these non-GFR determinants of serum creatinine and the role of alternative biomarkers.
   - Across fumaric acid ester (FAE) therapy, renal vigilance is clinically relevant: in a retrospective cohort of 127 psoriasis patients receiving FAEs (Menzies et al., PMID 27790753), 82 exhibited proteinuria at some point (18 persistent) and 6 developed reversible proximal tubular dysfunction (risk linked to lower body weight, higher dose/weight, and longer duration). European Medicines Agency (EMA) product information for fumaric acid esters / DMF likewise highlights Fanconi syndrome monitoring (proteinuria, normoglycemic glucosuria, phosphaturia).
   - **Clinical implication:** Undisclosed creatine intake can either trigger false concern for DMF-associated renal injury (risking unwarranted workup or discontinuation) or obscure early true renal decline if elevated serum creatinine is dismissed as a benign supplement artifact.
2. **Additive Gastrointestinal Adverse Events:**
   - In a meta-analysis of 28 studies covering 12,380 MS patients treated with DMF (Liang et al., PMID 33296968; mean follow-up 19.8 months), DMF significantly increased GI events (NNTH = 5.7; 95% CI: 3.5–15.7), nausea (NNTH = 23.4), diarrhea (NNTH = 21.2), and abdominal pain (NNTH = 19.2), leading to discontinuation in 8.9% (498/5,619). Pivotal RRMS reviews (Blair, PMID 31784875) corroborate GI upset and flushing as the dominant tolerability issues.
   - Because creatine supplementation can also produce dose-related osmotic GI discomfort, concurrent use—especially during DMF initiation—may worsen GI symptoms or obscure causality.

### 3. Unproven Synergy Hypothesis
- Ostojic (PMID 32912105) reviewed impaired brain creatine homeostasis in multiple sclerosis and hypothesized exogenous creatine as a potential adjunct, while Kreider et al. (PMID 28615996) summarize creatine's broader safety and efficacy evidence in sports and clinical research. However, **no human trial** demonstrates synergistic efficacy or added neuroprotection from combining creatine with DMF, so it is **not** classified as `SYNERGY`.

### 4. Medical Safety Framing (Physician / Pharmacist Discussion Only)
- Because DMF is a prescription immunomodulatory drug, patients should **discuss creatine use with their prescribing neurologist, dermatologist, or pharmacist** prior to initiating or continuing supplementation.
- Disclose creatine intake before renal lab panels so clinicians can interpret serum creatinine in context, consider creatinine-independent markers (e.g., cystatin C), and maintain appropriate urinalysis/tubular surveillance.
- Reassess tolerability with the prescribing clinician if persistent GI symptoms occur, and never adjust DMF therapy or self-direct supplementation regimens without medical oversight.

```json
{
  "id": "creatine_monohydrate_plus_dimethyl_fumarate_dmf",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Dimethyl Fumarate (DMF)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Diméthylfumarate (DMF)",
  "name_en": "Creatine Monohydrate + Dimethyl Fumarate (DMF)",
  "subtitle_fr": "Aucune interaction pharmacocinétique CYP/P-gp attendue, mais interférence possible sur le suivi rénal (créatininémie) et tolérance digestive.",
  "subtitle_en": "No CYP/P-gp pharmacokinetic interaction expected, but potential renal biomarker confounding (serum creatinine) and additive GI effects.",
  "verdict_fr": "Prudence modérée (niveau 2/4 — suivi médical). Aucune étude clinique humaine directe n'a évalué l'association créatine monohydrate + diméthylfumarate (DMF). D'après les données pharmacocinétiques officielles, une interaction directe via le cytochrome P450 (CYP), la glycoprotéine P (P-gp) ou l'absorption est peu probable. Toutefois, deux chevauchements cliniques indirects justifient une vigilance encadrée : la créatine élève légèrement la créatininémie de manière bénigne, ce qui peut fausser ou compliquer l'interprétation du suivi rénal requis sous esters de l'acide fumarique (protéinurie, rare dysfonction tubulaire proximale / syndrome de Fanconi), et les deux produits exposent à des troubles gastro-intestinaux pouvant s'additionner. Parlez-en systématiquement à votre médecin prescripteur ou pharmacien avant d'associer les deux.",
  "verdict_en": "Moderate caution (severity 2/4 — monitoring level). No direct human clinical trial has evaluated creatine monohydrate combined with dimethyl fumarate (DMF). Based on regulatory pharmacokinetic data, a direct interaction via cytochrome P450 (CYP), P-glycoprotein (P-gp), or absorption is unlikely. However, two indirect clinical overlaps warrant medical awareness: creatine supplementation modestly raises serum creatinine, which can confound interpretation of renal surveillance during fumaric acid ester therapy (proteinuria and rare reversible proximal tubular dysfunction / Fanconi syndrome), and both agents can cause gastrointestinal adverse events that may overlap clinically. Always discuss this combination with the prescribing physician or pharmacist before starting or continuing creatine.",
  "mechanism_fr": "Le DMF est rapidement hydrolysé avant la circulation systémique par des estérases ubiquitaires en monométhylfumarate (MMF), son métabolite actif, puis intégré au cycle de Krebs et éliminé surtout par exhalation de CO2 (~60 %), l'excrétion rénale étant minoritaire (16 %, fécale 1 %). Les études in vitro n'ont montré aucune interaction CYP ni P-gp pour le DMF ou le MMF. La créatine monohydrate n'est pas métabolisée par les CYP : elle est convertie spontanément de façon non enzymatique en créatinine, éliminée par le rein. Le risque n'est donc pas pharmacocinétique mais diagnostique et pharmacodynamique : (1) hausse artefactuelle de la créatininémie sans lésion glomérulaire prouvée, brouillant la surveillance de la néphrotoxicité tubulaire rare des fumarates ; (2) cumul possible des effets digestifs (nausées, diarrhées, douleurs abdominales).",
  "mechanism_en": "DMF undergoes rapid presystemic hydrolysis by ubiquitous esterases to its active metabolite monomethyl fumarate (MMF), followed by tricarboxylic acid cycle metabolism without CYP450 involvement. Primary elimination is via CO2 exhalation (~60%), with minor renal (16%) and fecal (1%) excretion; in vitro studies show no CYP inhibition/induction or P-gp interaction potential for DMF or MMF. Creatine monohydrate is likewise non-CYP metabolized and undergoes spontaneous non-enzymatic conversion to creatinine, cleared renally. The key interaction is therefore diagnostic and pharmacodynamic rather than pharmacokinetic: (1) benign elevation of serum creatinine can confound surveillance for rare fumarate-associated proximal tubular dysfunction; and (2) overlapping gastrointestinal irritation (nausea, diarrhea, abdominal discomfort) may complicate tolerability.",
  "clinical_evidence_fr": "Aucune étude clinique directe chez l'humain n'a testé créatine + DMF. Les preuves indirectes sont solides : une méta-analyse de 2026 (Tsiaras et al., 19 ECR + 1 essai croisé) montre que la créatine augmente la créatininémie (DM = +0,13 mg/dL ; IC 95 % : 0,07–0,18) sans modifier significativement l'urée ni le DFGe, tandis que Kashani et Rosner (2020) soulignent les limites de la créatinine comme marqueur rénal. Côté DMF, la méta-analyse de Liang et al. (2020, 12 380 patients SEP) retrouve un surrisque net de troubles digestifs (NNTH = 5,7 ; diarrhée NNTH = 21,2 ; 8,9 % d'arrêts pour cause digestive). En dermatologie, Menzies et al. (2017, n = 127 sous esters fumariques) décrivent une protéinurie chez 82 patients (persistante chez 18) et 6 cas réversibles de dysfonction tubulaire proximale. Ostojic (2022) évoque la créatine comme piste d'appoint dans la SEP, sans preuve clinique avec le DMF.",
  "clinical_evidence_en": "No direct human trial has evaluated creatine plus DMF. Indirect clinical evidence defines the monitoring profile: a 2026 meta-analysis of 19 RCTs and 1 crossover trial (Tsiaras et al.) found creatine raised serum creatinine (MD +0.13 mg/dL; 95% CI 0.07–0.18) without significantly altering urea or eGFR, while Kashani & Rosner (2020) outline creatinine's physiological limitations as a renal biomarker. For DMF, Liang et al. (2020; 12,380 MS patients) quantified elevated risks of GI events (NNTH 5.7), diarrhea (NNTH 21.2), nausea (NNTH 23.4), and abdominal pain (NNTH 19.2), with 8.9% discontinuing DMF for GI symptoms. In a psoriasis cohort on fumaric acid esters (Menzies et al., 2017; n = 127), 82 had transient/any proteinuria (18 persistent) and 6 developed reversible proximal tubular dysfunction. Although Ostojic (2022) discusses brain creatine deficits in MS, clinical synergy with DMF remains unproven.",
  "guidance_fr": "Discussion préalable indispensable avec le neurologue, dermatologue ou pharmacien (le DMF est un médicament de prescription). Signalez toute prise de créatine avant les bilans sanguins et urinaires afin d'éviter soit un arrêt injustifié du DMF face à une créatininémie légèrement élevée, soit la banalisation d'une réelle atteinte rénale. Le médecin pourra décider d'utiliser des marqueurs complémentaires non influencés par la créatine (ex. cystatine C) et un suivi urinaire adapté (protéinurie, glucosurie normoglycémique, phosphaturie selon les recommandations des fumarates). En cas de nausées, diarrhées ou douleurs abdominales persistantes — surtout à l'instauration du DMF — discutez d'une réévaluation de la supplémentation. Ne modifiez jamais votre traitement de prescription ni ne suivez de protocole posologique personnel sans avis médical.",
  "guidance_en": "Discuss creatine use with the prescribing neurologist, dermatologist, or pharmacist before starting or continuing supplementation, as DMF is a prescription therapy. Disclose creatine intake prior to blood and urine monitoring so clinicians can avoid either misattributing a benign creatinine rise to DMF nephrotoxicity or overlooking true renal injury. Depending on the clinical context, the physician may consider creatinine-independent markers (e.g., cystatin C) alongside routine urine checks (proteinuria and, where indicated under fumaric acid ester warnings, markers of proximal tubular dysfunction such as normoglycemic glucosuria or phosphaturia). If nausea, diarrhea, or abdominal pain emerges or worsens—particularly during DMF initiation—ask your clinician to reassess tolerability. Never alter prescribed DMF therapy or self-direct supplementation regimens without medical supervision.",
  "pmids": [
    "42035842",
    "31708357",
    "28615996",
    "33296968",
    "27790753",
    "24139424",
    "31784875",
    "32912105"
  ],
  "refs": [
    {
      "label": "FDA DailyMed — Tecfidera (Dimethyl Fumarate) Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=665d7e74-036c-5f68-5b67-ab84b9b49151"
    },
    {
      "label": "EMA — Tecfidera (Dimethyl Fumarate) EPAR",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/tecfidera"
    },
    {
      "label": "EMA — Skilarence (Dimethyl Fumarate) EPAR",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/skilarence"
    },
    {
      "label": "Tsiaras et al. (2026) — Creatine & Kidney Function RCT Meta-Analysis (J Ren Nutr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "Liang et al. (2020) — Safety of Dimethyl Fumarate in MS (Mult Scler Relat Disord)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33296968/"
    },
    {
      "label": "Menzies et al. (2017) — Renal Dysfunction with Fumaric Acid Esters (JEADV)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27790753/"
    }
  ]
}
```