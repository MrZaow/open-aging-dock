<!-- task_key=supplement_evidence_audit:fursultiamine_lipophilic_thiamine | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Fursultiamine (Lipophilic Thiamine / TTFD)

**Verdict: TIER 3 (Preliminary / Mechanistically Supported)**

## 1. Identity & Mechanism
Fursultiamine (thiamine tetrahydrofurfuryl disulfide, TTFD; PubChem CID 3002119, C17H26N4O3S2, MW 398.5, XLogP 0.6) is a synthetic allithiamine-type disulfide prodrug of vitamin B1 developed in Japan. Unlike water-soluble thiamine salts constrained by saturable intestinal transporters, TTFD crosses membranes passively and is reduced via glutathione and thioredoxin/TrxR systems to free thiamine, then phosphorylated to thiamine diphosphate (TDP/TPP)—a key cofactor for pyruvate dehydrogenase, alpha-ketoglutarate dehydrogenase, and transketolase. In vitro Caco-2 data (PMID 39302148) suggest thiol-redox activation of Nrf2, NQO1, and TrxR. It differs pharmacologically from benfotiamine, an S-acyl derivative that raised blood/liver—but not brain—thiamine in mice (PMID 18549472).

## 2. Human Bioavailability, First-Pass & Tissue Kinetics
- **Linear oral absorption (PMID 8120670):** In healthy adults (10–180 mg oral TTFD), 100 mg raised peak blood thiamine nearly 10× baseline (two-compartment kinetics), with complete absorption up to 180 mg. Older human work (PMID 978282) showed oral allithiamines raised whole-blood, RBC, and CSF thiamine and restored transketolase comparably to parenteral thiamine.
- **Randomized head-to-head human PK (PMID 27707509):** Two single-dose 2-way crossover studies in healthy Korean men (n=24/group, multivitamin preparations; KCT0001419, KCT0001628) found plasma thiamine AUClast rose **>300%** versus thiamine nitrate. Versus benfotiamine, geometric mean AUClast ratios were **116.6%** (plasma) and **137.5%** (hemolysate, with greater erythrocyte TDP distribution); summed total exposure 90% CIs met conventional bioequivalence bounds.
- **First-in-human PET (PMID 33812058):** Dynamic IV [11C]TTFD PET (n=3 healthy males; 5.5 µSv/MBq) showed plateauing tissue uptake near 10 min with rising brain and bladder activity; highest % injected dose occurred in liver, kidney, bladder, heart, spine, and brain. Rat PET (PMID 29560588) showed higher myocardial TPP formation vs [11C]thiamine. Because human PET used an IV microdose, oral brain enrichment in older adults remains unquantified.
- **Metabolism:** Thiol-disulfide cleavage releases free thiamine (no problematic CYP450 bioactivation established), with excess water-soluble vitamin excreted rapidly renally (PMID 35276844).

## 3. Human Clinical Efficacy
No large double-blind Phase 3 RCTs or meta-analyses evaluate TTFD for longevity, mortality, sarcopenia, or healthy cognitive aging:
- **Cycling RCT — negative (PMID 9202948):** Double-blind crossover (n=14, 1 g/d × 4 d vs placebo, 10-d washout) found no change in VO2peak (4.06 vs 4.12 L/min, P=0.83), lactate threshold (P=0.86), blood lactate, heart rate, or 2,000-m time trial (204.5 vs 200.9 s, P=0.61).
- **Fatigue crossover — small positive (PMID 25566430):** 3-way crossover (n=9 female students, 10 mg/kg/d × 4 wk) reported lower exercise lactate, ammonia, and RPE at 70% VO2max; underpowered and high-dose.
- **Alzheimer's — uncontrolled open-label (PMID 8815393):** 100 mg/d × 12 wk noted mild symptom gains only in mildly impaired patients with normal baseline thiamine; absence of placebo prevents causal inference.
- **Other data:** Uncontrolled rectal autism pilot (n=10, PMID 12195231) is non-generalizable; 6-wk mouse studies (50–500 mg/kg/d, PMID 29966293) remain preclinical.

## 4. Safety, EFSA/NIH Limits, LiverTox & Interactions
- **DRVs & UL:** EFSA (2016, PMID 42006014) sets adult thiamin AR at 0.072 mg/MJ (0.3 mg/1,000 kcal) and PRI at 0.1 mg/MJ (0.4 mg/1,000 kcal). Neither EFSA/SCF nor US authorities establish a UL for oral thiamine (nor a separate UL for TTFD) due to rapid renal clearance.
- **LiverTox (NBK548710, PMID 31644020):** Apart from high-dose niacin, B vitamins including B1 show **no evidence of liver injury or jaundice**, even at supraphysiologic doses.
- **Cautions & interactions:** Well tolerated orally at 100 mg/d × 12 wk (PMID 8815393); mild GI upset or sulfurous odor may occur. A 2026 case report flagged refeeding syndrome from glucose calories in **IV fursultiamine** (PMID 42476772). Loop diuretics (furosemide) deplete thiamine in heart failure (PMID 1867241, 7733128). Never substitute oral OTC TTFD for emergency IV thiamine in acute Wernicke encephalopathy.

## 5. Verdict Rationale
**TIER 3** reflects a genuinely bioavailable, low-toxicity vitamin B1 prodrug with solid human PK but insufficient, small, and mixed human RCT evidence for aging or performance claims.

```json
{
  "id": "fursultiamine_lipophilic_thiamine",
  "tier": 3,
  "category": "brain",
  "name_fr": "Fursultiamine (thiamine lipophile / TTFD)",
  "name_en": "Fursultiamine (Lipophilic Thiamine / TTFD)",
  "subtitle_fr": "Dérivé disulfure lipophile de vitamine B1 : forte biodisponibilité orale, mais preuves cliniques humaines limitées sur le vieillissement.",
  "subtitle_en": "Lipophilic disulfide vitamin B1 derivative: superior oral bioavailability, yet limited human RCT evidence for aging outcomes.",
  "verdict_fr": "Niveau 3 — Préliminaire. La fursultiamine (TTFD) est une prodrogue lipophile sûre et nettement mieux absorbée que les sels hydrosolubles de vitamine B1 (>300 % d'ASC plasmatique vs nitrate de thiamine). Cependant, l'intérêt anti-âge ou nootropique reste non démontré : aucun grand essai randomisé en double aveugle ni méta-analyse n'existe sur la cognition des seniors ou la longévité. L'essai randomisé contrôlé sur l'endurance est négatif (n=14), et les signaux positifs proviennent d'études très limitées (n=9 ou essai ouvert dans Alzheimer). Pertinente surtout pour corriger un déficit en B1 ou en usage exploratoire encadré, sans prétention anti-âge prouvée.",
  "verdict_en": "Tier 3 — Preliminary. Fursultiamine (TTFD) is a safe lipophilic vitamin B1 prodrug with markedly higher oral absorption than water-soluble salts (>300% plasma AUC vs thiamine nitrate). However, anti-aging or nootropic efficacy remains unproven: no large double-blind RCTs or meta-analyses evaluate longevity or cognitive aging in older adults. The sole double-blind crossover RCT on high-intensity cycling was negative (n=14), while positive fatigue and Alzheimer's signals come from very small (n=9) or uncontrolled open-label studies. Best viewed as a bioavailable B1 repletion option rather than a validated longevity intervention.",
  "profile_fr": "La fursultiamine (disulfure de thiamine tétrahydrofurfuryle, TTFD ; C17H26N4O3S2, 398,5 g/mol) est l'analogue synthétique de l'allithiamine de l'ail développé au Japon. Contrairement aux sels hydrosolubles limités par le transport intestinal, sa structure disulfure lipophile diffuse passivement dans les cellules avant d'être réduite par le glutathion et le système thiorédoxine/TrxR en thiamine libre puis phosphorylée en diphosphate de thiamine (TDP), cofacteur clé du métabolisme glucidique (pyruvate déshydrogénase, alpha-cétoglutarate déshydrogénase, transcétolase). Des données in vitro sur cellules Caco-2 (PMID 39302148) suggèrent aussi une activation modérée de Nrf2/NQO1/TrxR. Elle se distingue nettement de la benfotiamine (dérivé S-acyle périphérique).",
  "profile_en": "Fursultiamine (thiamine tetrahydrofurfuryl disulfide, TTFD; C17H26N4O3S2, MW 398.5) is a synthetic analog of garlic allithiamine developed in Japan. Unlike water-soluble thiamine salts constrained by saturable intestinal transporters, this lipophilic disulfide diffuses passively across membranes and undergoes reduction via glutathione and thioredoxin/TrxR systems to free thiamine, then phosphorylation to thiamine diphosphate (TDP)—an essential cofactor for pyruvate dehydrogenase, alpha-ketoglutarate dehydrogenase, and transketolase. In vitro Caco-2 data (PMID 39302148) also indicate thiol-redox Nrf2/NQO1/TrxR signaling. Pharmacologically, it differs from benfotiamine, an S-acyl derivative acting mainly peripherally.",
  "dose_form_fr": "La fursultiamine orale (souvent sous forme de chlorhydrate de fursultiamine en gélules ou comprimés) est couramment commercialisée entre 50 mg et 100 mg/jour en usage OTC, avec des doses d'étude allant de 10 mg à 180 mg (pharmacocinétique, PMID 8120670), 100 mg/jour pendant 12 semaines (Alzheimer en ouvert, PMID 8815393) et jusqu'à 1 g/jour sur 4 jours ou 10 mg/kg/jour sur 4 semaines en contexte sportif (PMID 9202948, 25566430). Aucune dose anti-âge optimale n'est établie. L'EFSA fixe des références nutritionnelles pour la thiamine selon l'énergie (besoin moyen 0,072 mg/MJ ; apport de référence 0,1 mg/MJ, PMID 42006014), sans limite supérieure dédiée à la fursultiamine.",
  "dose_form_en": "Oral fursultiamine (commonly fursultiamine hydrochloride capsules or tablets) is typically sold at 50–100 mg/day OTC. Published human doses span 10–180 mg (PK, PMID 8120670), 100 mg/day for 12 weeks (open-label Alzheimer's trial, PMID 8815393), and up to 10 mg/kg/day for 4 weeks or 1 g/day for 4 days in exercise studies (PMID 25566430, 9202948). No optimal anti-aging dose is validated. EFSA derives general thiamin DRVs by energy intake—AR 0.072 mg/MJ (0.3 mg/1,000 kcal) and PRI 0.1 mg/MJ (0.4 mg/1,000 kcal) (PMID 42006014)—with no separate DRV or UL established specifically for synthetic fursultiamine.",
  "safety_fr": "Tolérance orale favorable : aucun effet indésirable rapporté à 100 mg/jour pendant 12 semaines (PMID 8815393). Ni l'EFSA/SCF ni les autorités US n'ont fixé de limite supérieure tolérable (UL) pour la vitamine B1 orale en raison de l'excrétion rénale rapide de l'excès hydrosoluble. La monographie LiverTox (NIDDK, NBK548710, PMID 31644020) conclut qu'hors niacine à haute dose, les vitamines B dont la B1 ne causent pas de lésion hépatique ni d'ictère, même à fortes doses. Précautions : possible inconfort digestif mineur ou odeur soufrée (mercaptan) ; un cas de syndrome de renutrition a été signalé après perfusion IV de fursultiamine contenant du glucose (PMID 42476772). Interactions : les diurétiques de l'anse (furosémide) déplètent la B1 (PMID 1867241, 7733128) ; ne jamais remplacer la B1 IV dans l'encéphalopathie de Wernicke aiguë.",
  "safety_en": "Oral tolerability is favorable: no adverse reactions occurred at 100 mg/day for 12 weeks (PMID 8815393). Neither EFSA nor US authorities establish a Tolerable Upper Intake Level (UL) for oral vitamin B1 owing to rapid renal clearance of excess water-soluble thiamine. NIDDK LiverTox (NBK548710, PMID 31644020) concludes that, aside from high-dose niacin, B vitamins including B1 show no evidence of causing liver injury or jaundice even at supraphysiologic doses. Cautions: minor GI upset or mild sulfurous odor may occur; a 2026 case report noted refeeding syndrome linked to glucose calories in high-dose IV fursultiamine (PMID 42476772). Loop diuretics such as furosemide deplete thiamine (PMID 1867241, 7733128); oral TTFD must not replace emergency IV thiamine for acute Wernicke encephalopathy.",
  "human_evidence_fr": "Preuves cliniques limitées et hétérogènes, sans grand essai randomisé en double aveugle (RCT) ni méta-analyse sur le vieillissement ou la longévité. Sport/fatigue : le seul RCT en double aveugle croisé (n=14, 1 g/j × 4 j vs placebo, PMID 9202948) ne montre aucun effet sur la VO2max (4,06 vs 4,12 L/min, P=0,83), le seuil lactique ou le contre-la-montre 2000 m (204,5 vs 200,9 s, P=0,61). Un petit essai croisé (n=9 étudiantes, 10 mg/kg/j × 4 sem, PMID 25566430) rapporte moins de lactate, d'ammoniac et de RPE à l'effort. Cognition : une étude ouverte non contrôlée dans la maladie d'Alzheimer (100 mg/j × 12 sem, PMID 8815393) décrit un effet léger chez les patients peu atteints. Un pilote rectal dans l'autisme (n=10, PMID 12195231) n'est pas transposable au vieillissement.",
  "human_evidence_en": "Clinical efficacy evidence is limited and mixed, with no large double-blind RCTs or meta-analyses targeting aging, mortality, or sarcopenia. Exercise/fatigue: a randomized double-blind crossover trial (n=14, 1 g/day × 4 days vs placebo, PMID 9202948) found no significant change in VO2peak (4.06 vs 4.12 L/min, P=0.83), lactate threshold (P=0.86), or 2,000-m time trial (204.5 vs 200.9 s, P=0.61). A smaller 3-way crossover study (n=9 female students, 10 mg/kg/day × 4 weeks, PMID 25566430) reported lower exercise lactate, ammonia, and RPE. Cognition: an uncontrolled 12-week open trial in Alzheimer's disease (100 mg/day, PMID 8815393) noted mild symptom gains only in mildly impaired patients. An uncontrolled rectal pilot in autism (n=10, PMID 12195231) is non-generalizable to aging.",
  "pk_liver_fr": "Absorption orale élevée et linéaire entre 10 mg et 180 mg : à 100 mg, le pic sanguin de thiamine approche 10× la valeur basale selon un modèle bicompartimental (PMID 8120670). Deux essais PK randomisés croisés chez l'homme sain (n=24/groupe, préparations multivitaminées, PMID 27707509) montrent une ASC plasmatique de thiamine augmentée de >300 % vs nitrate de thiamine ; face à la benfotiamine, les ratios géométriques d'ASC sont de 116,6 % (plasma) et 137,5 % (hémolysat, plus de TDP intracellulaire), avec IC 90 % de l'exposition totale dans les bornes de bioéquivalence. La TEP [11C]TTFD chez l'homme (n=3, IV, PMID 33812058) montre une captation dans le foie, rein, vessie, cœur et cerveau. Réduction thiolique cellulaire sans toxicité hépatique démontrée ; élimination rénale rapide.",
  "pk_liver_en": "Oral absorption is high and dose-independent across 10–180 mg: 100 mg TTFD raises peak blood thiamine nearly 10-fold above baseline in a two-compartment profile (PMID 8120670). In two randomized single-dose crossover human PK studies (n=24/group, multivitamin preparations, PMID 27707509), fursultiamine increased plasma thiamine AUClast by >300% versus thiamine nitrate; versus benfotiamine, geometric mean AUClast ratios were 116.6% (plasma) and 137.5% (hemolysate, shifting more TDP into erythrocytes), though summed total exposure 90% CIs met bioequivalence bounds. First-in-human IV [11C]TTFD PET (n=3, PMID 33812058) showed uptake in liver, kidney, bladder, heart, and brain. It undergoes thiol reduction rather than toxic hepatic metabolism, with rapid renal elimination.",
  "pmids": [
    "27707509",
    "33812058",
    "9202948",
    "25566430",
    "8815393",
    "8120670",
    "31644020",
    "42006014"
  ],
  "refs": [
    {
      "label": "PubMed — Fursultiamine vs Benfotiamine & Thiamine PK RCTs (PMID 27707509)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27707509/"
    },
    {
      "label": "PubMed — First-in-Human [11C]TTFD PET Imaging (PMID 33812058)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33812058/"
    },
    {
      "label": "PubMed — Double-Blind TTFD Cycling RCT (PMID 9202948)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9202948/"
    },
    {
      "label": "PubMed — Fursultiamine Open Trial in Alzheimer's (PMID 8815393)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8815393/"
    },
    {
      "label": "NCBI LiverTox — Vitamin B (NBK548710)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548710/"
    },
    {
      "label": "PubMed — EFSA Dietary Reference Values for Thiamin (PMID 42006014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42006014/"
    }
  ]
}
```