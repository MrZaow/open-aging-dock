<!-- task_key=interaction_evidence_audit:nac_plus_vitamin_c | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Classification: **CAUTION** (Severity 2/4 — Moderate, Context-Dependent)

**N-acetylcysteine (NAC) + Vitamin C (ascorbic acid)** is widely marketed as a synergistic antioxidant stack, yet live-verified human clinical trials do **not** confirm superior clinical synergy—and two controlled human studies observed paradoxical physiological worsening under acute stress. There is no contraindication and no known CYP450, P-gp, or UGT pharmacokinetic incompatibility, making this a **moderate, context-dependent caution** rather than an avoidance directive.

### 1. Pharmacokinetic & Redox Mechanisms
- **No direct PK interaction:** Neither compound shows clinically significant inhibition or induction of CYP450, P-gp, or UGT enzymes, nor direct chemical chelation in the GI tract.
- **Biochemical thiol–ascorbate recycling:** NAC provides rate-limiting L-cysteine for intracellular glutathione (GSH) synthesis, supporting enzymatic and non-enzymatic reduction of oxidized dehydroascorbate (DHA) back to active ascorbate. In an open-label cystic fibrosis RCT (*n* = 21; PMID 25458464), oral NAC (2,400 mg/day for 4 weeks) significantly raised plasma ascorbic acid (*p* = 0.037) and decreased DHA (*p* = 0.004).
- **Acute pro-oxidant potential:** Under acute tissue injury releasing catalytic transition metals (e.g., bleomycin-detectable free iron), ascorbate and thiol reducing agents can transiently drive Fenton-type radical formation rather than quenching oxidative stress.
- **Divergent renal/oxalate metabolism:** Excess ascorbic acid is metabolized endogenously to oxalate and excreted renally, whereas NAC does not enter the oxalate pathway (and showed protective—not lithogenic—effects against calcium oxalate monohydrate injury in preclinical kidney cell/rat work, PMID 23796398; human stone trials are absent).

### 2. Human Clinical Evidence Synthesis
- **Paradoxical injury exacerbation (muscle trauma):** In a placebo-controlled human study after eccentric arm muscle injury (PMID 11557312), vitamin C (12.5 mg/kg) plus NAC (10 mg/kg) for 7 days increased serum bleomycin-detectable free iron, CK, LDH, lipid hydroperoxides, and 8-iso-PGF2α vs placebo.
- **Paradoxical vascular reactivity (air pollution):** In a genotype-stratified, double-blind, four-way crossover RCT (*n* = 21; PMID 26599707), pretreatment with NAC plus ascorbate *augmented* acute brachial artery vasoconstriction caused by diesel exhaust inhalation (mean −0.18 mm, 95% CI −0.28 to −0.07, *p* = 0.001) compared with diesel exhaust alone (−0.09 mm, *p* = 0.03).
- **No clinical synergy in contrast-induced nephropathy (CIN):**
  - Open-label ICU RCT (*n* = 124, NCT01017796; PMID 29089038): IV NAC (1,200 mg) plus IV ascorbic acid (2 g) three times peri-contrast did not reduce CIN (18.33% vs 15.6% control, *p* = 0.81), despite lowering serum 8-isoprostane and median percent cystatin-C change.
  - NAPCIN RCT (*n* = 105; PMID 26787567): low-dose oral NAC plus high-dose oral ascorbic acid offered no benefit over saline (16.66% vs 17.77%, *p* = 0.37) and was inferior to high-dose NAC alone (6.66%, *p* = 0.001).
  - Meta-analysis (6 RCTs, *n* = 919; PMID 28452187): no significant CIN prevention difference between NAC alone vs NAC + vitamin C or vitamin C alone; post-procedure serum creatinine was significantly lower with NAC alone than with NAC + vitamin C (WMD −0.72, *p* = 0.02).
- **Non-combined or confounded trials:** A 2026 multicenter double-blind RCT after Lugol chromoendoscopy (*n* = 748 randomized; PMID 42715145) tested **separate** topical 2% vitamin C and 10% NAC arms (both reduced symptoms vs saline via mucosal decolorization; not a combined oral trial). Similarly, a crossover hypertension study (PMID 16109326) tested intra-arterial NAC and vitamin C separately, showing acute endothelial benefit only with vitamin C. An enteral ICU ventilation trial (PMID 26330437) co-administered vitamin E, preventing isolation of a NAC + vitamin C effect.

### 3. Safety Thresholds & Risk Modifiers
- **Vitamin C upper intake & nephrolithiasis:** The adult NIH/IOM tolerable upper intake level (UL) is **2,000 mg/day** from all sources (based on GI osmotic diarrhea); EFSA has not derived a formal numeric UL. In the NHS I/II and HPFS prospective cohorts (PMID 26463139), supplemental vitamin C ≥1,000 mg/day was associated with incident kidney stones in men (HR 1.19, 95% CI 1.01–1.40; *p* trend = 0.001), but not women, and dietary vitamin C showed no association.
- **Additive GI tolerability:** Both oral NAC and high-dose vitamin C can provoke nausea, cramping, or diarrhea.
- **Prescription & clinical framing:** Any use alongside prescription therapies (including oncology/chemotherapy regimens, radiocontrast protocols, chronic kidney disease, history of kidney stones, or prescribed NAC) must be evaluated strictly with a **physician or pharmacist**—never self-prescribed as a substitute for standard care.

```json
{
  "id": "nac_plus_vitamin_c",
  "pair_a": "NAC",
  "pair_b": "Vitamin C",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "NAC + Vitamine C",
  "name_en": "NAC + Vitamin C",
  "subtitle_fr": "Recyclage redox sans synergie clinique confirmée ; prudence à forte dose et post-lésion aiguë",
  "subtitle_en": "Redox recycling without proven clinical synergy; context-dependent caution at high doses",
  "verdict_fr": "Prudence modérée selon le contexte (2/4), sans contre-indication ni interaction pharmacocinétique CYP/P-gp documentée. Si la N-acétylcystéine (NAC) et la vitamine C coopèrent sur le plan biochimique (régénération de l'ascorbate réduit), les essais randomisés humains n'ont pas confirmé de synergie clinique supérieure en prévention rénale et deux études contrôlées ont montré des effets paradoxaux en stress aigu (marqueurs oxydatifs/lésionnels majorés après lésion musculaire excentrique ; vasoconstriction accrue sous particules diesel). Les fortes doses ajoutent des risques digestifs et, pour la vitamine C supplémentée, de lithiase oxalocalcique chez l'homme.",
  "verdict_en": "Moderate, context-dependent caution (2/4), with no contraindication or documented CYP/P-gp pharmacokinetic interaction. Although N-acetylcysteine (NAC) and vitamin C cooperate biochemically (regenerating reduced ascorbate), human randomized trials have failed to confirm superior clinical synergy for renal protection, and two controlled human studies reported paradoxical worsening under acute stress (higher oxidative/muscle-injury markers after eccentric trauma and amplified arterial vasoconstriction during diesel exhaust exposure). High doses also add gastrointestinal upset and, for supplemental vitamin C, increased oxalate kidney stone risk in men.",
  "mechanism_fr": "Aucune inhibition ni induction significative des enzymes CYP450, de la P-gp ou des UGT, ni chélation directe n'est établie entre la NAC et l'acide ascorbique. Sur le plan pharmacodynamique, la NAC fournit la L-cystéine limitante pour la synthèse du glutathion (GSH), et les thiols réduits régénèrent le déhydroascorbate (DHA) en ascorbate actif — effet confirmé chez l'homme atteint de mucoviscidose (hausse de la vitamine C plasmatique et baisse du DHA). Toutefois, en présence de métaux de transition libres (fer catalytique libéré par un traumatisme musculaire ou une inflammation aiguë), l'association d'ascorbate et de thiols peut exercer une activité pro-oxydante transitoire (réduction du fer et génération de radicaux de type Fenton). Enfin, l'excès de vitamine C est métabolisé en oxalate urinaire, voie que ne partage pas la NAC.",
  "mechanism_en": "No clinically relevant CYP450, P-gp, or UGT inhibition/induction or direct chelation is established between NAC and ascorbic acid. Pharmacodynamically, NAC donates rate-limiting L-cysteine for glutathione (GSH) synthesis, and reduced thiols recycle oxidized dehydroascorbate (DHA) back into active ascorbate—an effect demonstrated clinically in cystic fibrosis patients (higher plasma ascorbate, lower DHA). However, in the presence of free transition metals (such as catalytic iron released during acute muscle trauma or inflammation), combined ascorbate and thiols can act transiently as pro-oxidants via metal reduction and Fenton-type radical chemistry. Excess ascorbic acid is also metabolized to urinary oxalate, a pathway NAC does not share.",
  "clinical_evidence_fr": "L'effet biochimique est observé chez l'homme : essai ouvert (mucoviscidose, n=21), NAC orale (2 400 mg/j × 4 sem.) augmente l'ascorbate plasmatique (p=0,037) et réduit le DHA (p=0,004). En néphropathie aux produits de contraste, l'association échoue : ECR en réanimation (n=124, NAC IV + vit. C IV : 18,33 % vs 15,6 %, p=0,81), essai NAPCIN (n=105, NAC faible dose + vit. C orale inférieur à NAC forte dose seule, p=0,001) et méta-analyse de 6 ECR (n=919, pas de gain vs NAC seule ; créatinine plus basse sous NAC seule vs association, p=0,02). Deux études contrôlées signalent une aggravation paradoxale : hausse du fer libre, CK, LDH et 8-iso-PGF2α après exercice excentrique (placebo), et vasoconstriction brachiale doublée sous diesel (−0,18 vs −0,09 mm, ECR croisé). L'ECR 2026 après Lugol (n=748) testait les agents séparément en topique.",
  "clinical_evidence_en": "Biochemical recycling occurs in humans: in an open-label cystic fibrosis RCT (n=21), oral NAC (2,400 mg/day × 4 weeks) raised plasma ascorbic acid (p=0.037) and lowered DHA (p=0.004). In contrast-induced nephropathy (CIN), combined regimens failed: an ICU RCT (n=124, IV NAC + IV vitamin C: 18.33% vs 15.6%, p=0.81), the NAPCIN trial (n=105, low-dose NAC + high-dose vitamin C inferior to high-dose NAC alone, p=0.001), and a 6-RCT meta-analysis (n=919, no CIN reduction vs NAC alone; lower serum creatinine with NAC alone vs combination, p=0.02). Two controlled studies showed paradoxical worsening: elevated free iron, CK, LDH, and 8-iso-PGF2α after acute eccentric exercise (placebo-controlled), and doubled brachial vasoconstriction under diesel exhaust (−0.18 vs −0.09 mm, crossover RCT). A 2026 multicenter Lugol RCT (n=748) tested topical agents separately.",
  "guidance_fr": "Ne pas considérer l'association comme une synergie clinique démontrée ni comme un réflexe systématique à forte dose. En contexte OTC chez l'adulte en bonne santé, éviter de cumuler des mégadoses immédiatement après une lésion musculaire aiguë ou un stress inflammatoire intense, et surveiller la tolérance digestive cumulative (nausées, diarrhée osmotique). Respecter les repères de sécurité pour la vitamine C (limite supérieure NIH/IOM adulte : 2 000 mg/j toutes sources confondues ; pas de UL numérique EFSA), en sachant qu'une supplémentation ≥1 000 mg/j accroît le risque de calcul rénal chez l'homme (pas d'association observée avec la vitamine C alimentaire). Pour tout contexte Rx — chimiothérapie/oncologie, prophylaxie aux produits de contraste, insuffisance rénale, antécédent de lithiase ou traitement chronique — solliciter l'avis d'un médecin ou d'un pharmacien.",
  "guidance_en": "Do not assume this pairing yields proven clinical synergy or justifies routine megadosing. For OTC use in healthy adults, avoid high-dose co-administration immediately after acute muscle injury or intense inflammatory stress, and monitor for additive gastrointestinal upset (nausea, osmotic diarrhea). Observe established safety thresholds for vitamin C (adult NIH/IOM tolerable upper intake level: 2,000 mg/day from all sources; no formal numeric EFSA UL), noting that supplemental vitamin C ≥1,000 mg/day is linked to higher incident kidney stone risk in men (not seen with dietary vitamin C). In any prescription context—including chemotherapy/oncology, radiocontrast prophylaxis, chronic kidney disease, history of nephrolithiasis, or chronic Rx medications—discuss use strictly with a physician or pharmacist.",
  "pmids": [
    "11557312",
    "26599707",
    "29089038",
    "28452187",
    "26787567",
    "25458464",
    "42715145",
    "26463139"
  ],
  "refs": [
    {
      "label": "Childs et al. 2001 — Free Radic Biol Med (PMID 11557312)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11557312/"
    },
    {
      "label": "Sack et al. 2016 — Am J Respir Crit Care Med (PMID 26599707)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26599707/"
    },
    {
      "label": "Palli et al. 2017 — Crit Care (PMID 29089038)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29089038/"
    },
    {
      "label": "Feng et al. 2018 — Nephrology meta-analysis (PMID 28452187)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28452187/"
    },
    {
      "label": "Skov et al. 2015 — J Cyst Fibros (PMID 25458464)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25458464/"
    },
    {
      "label": "NIH ODS — Vitamin C Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminC-HealthProfessional/"
    }
  ]
}
```