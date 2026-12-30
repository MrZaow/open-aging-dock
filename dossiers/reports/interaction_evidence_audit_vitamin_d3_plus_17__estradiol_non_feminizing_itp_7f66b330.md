<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_17α_estradiol_non_feminizing_itp | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + 17α-Estradiol (Non-Feminizing · ITP)

### Verdict: CAUTION (Severity 2 / 4)
There are **no human clinical trials or pharmacokinetic drug-drug interaction (DDI) studies** evaluating co-administration of vitamin D3 (cholecalciferol) and 17α-estradiol (17α-E2; INN: alfatradiol). The **CAUTION (Severity 2)** classification reflects two distinct clinical contexts rather than confirmed acute toxicity:
- **Approved topical alfatradiol (e.g., 0.025% solution for androgenetic alopecia in Germany; PMID 17451383):** percutaneous systemic exposure is low and approved trials show favorable tolerability, making clinically meaningful systemic overlap with standard vitamin D3 unlikely.
- **Oral/systemic 17α-E2 (investigational longevity use extrapolated from NIA ITP mouse studies):** oral 17α-E2 is **not approved** for lifespan extension or anti-aging in humans. Chronic safety, endocrine, hepatic, and DDI profiles remain uncharacterized in human longevity populations.

### Preclinical & Human Evidence Summary
- **Only direct pair-level study (preclinical, in vitro):** In bone marrow-derived macrophages (BMDMs), 17β-estradiol amplified 1,25(OH)2D3-stimulated H2O2 production and MAC-2 expression, whereas **17α-E2 failed to elicit these effects** (Abu-Amer & Bar-Shavit, *Calcif Tissue Int* 1994; PMID 7922786). No human synergy or antagonism trial exists.
- **NIA ITP lifespan data (rodents only):** Dietary 17α-E2 extended median lifespan in male UM-HET3 mice by 12% initially without altering female lifespan (Harrison et al., *Aging Cell* 2014; PMID 24245565), and by 19% (started at 16 months, p < 0.0001) or 11% (started at 20 months, p = 0.007) in late-life male cohorts, with 7% 90th-percentile extension (p = 0.004) in the 16-month male cohort (*Aging Cell* 2021; PMID 33788371).
- **Human clinical status of 17α-E2:** A phase I study reported positive safety and pharmacokinetic data for oral 17α-E2 (sodium sulfate conjugate) developed for neuroprotection (Dykens et al., *Ann N Y Acad Sci* 2005; PMID 16024755), noting ≥200-fold weaker classical estrogen-receptor (ER) transactivation than 17β-E2. In dermatology, a randomized trial in women showed topical 0.025% alfatradiol was well tolerated over 6 months, though hair thickness and density remained nearly unchanged compared with 2% minoxidil (Blume-Peytavi et al., *J Dtsch Dermatol Ges* 2007; PMID 17451383).
- **Nuance on the "non-feminizing" label:** In ovariectomized female mice, dietary 17α-E2 prevented cancellous bone loss and adiposity while rescuing uterine weight and luminal lining thickness without hypertrophy (Mann et al., *Exp Gerontol* 2020; PMID 33065227). Thus, systemic 17α-E2 is not strictly inert in estrogen-sensitive or skeletal tissues—reinforcing why unmonitored systemic stacking with vitamin D3 cannot be assumed neutral.

### Pharmacokinetic & Pharmacodynamic Mechanisms
- **VDR–CYP3A4 crosstalk:** Active 1,25(OH)2D3-activated vitamin D receptor (VDR) can transactivate xenobiotic-response elements in phase 0–III drug-metabolizing genes, including `CYP3A4/A5` (Prakash et al., *Nucl Receptor Res* 2015; PMID 27478824). Conversely, hepatic CYP3A4 catalyzes 4β-hydroxylation (inactivation/clearance) of 25(OH)D3, demonstrated in human hepatocytes under potent CYP3A4 inducers (*J Bone Miner Res* 2013; PMID 23212742). Whether systemic 17α-E2 meaningfully modulates hepatic CYP3A4, sulfotransferases, UGTs, or P-gp in humans is untested.
- **Absorption, electrolytes, bleeding, renal/hepatic risks:** No oral chelation or direct GI absorption interference is expected. No serotonin or bleeding-synergy signal is documented. Independently of 17α-E2, chronic excessive vitamin D3 intake above the EFSA and NIH adult Tolerable Upper Intake Level (**100 µg / 4,000 IU per day** from all sources) increases hypercalcemia and hypercalciuria risk, especially if combined with unmonitored systemic hormones or supplements.

### Clinical Guidance & Safety Framing
Because 17α-E2 is a prescription/regulated agent (topical alfatradiol in select EU jurisdictions) and **unapproved for systemic longevity use**, any combination with vitamin D3 should be **reviewed strictly with a physician or pharmacist**. Do not self-prescribe oral or compounded 17α-E2 based on rodent ITP findings. For patients prescribed topical alfatradiol who take vitamin D3 for deficiency or bone health, clinicians can consider total daily vitamin D3 intake relative to upper limits and routine 25(OH)D or calcium monitoring when clinically indicated.

```json
{
  "id": "vitamin_d3_plus_17_estradiol_non_feminizing_itp",
  "pair_a": "Vitamin D3",
  "pair_b": "17α-Estradiol (Non-Feminizing · ITP)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + 17α-œstradiol",
  "name_en": "Vitamin D3 + 17α-Estradiol",
  "subtitle_fr": "Aucune étude clinique d'interaction ; risque faible en topique, mais l'usage oral longévité (ITP) impose la prudence",
  "subtitle_en": "No human interaction trials; low overlap with topical use, but oral longevity use (ITP) warrants caution",
  "verdict_fr": "Prudence modérée (niveau 2/4), principalement liée au manque de données cliniques humaines. Aucun essai d'interaction pharmacocinétique ou pharmacodynamique n'a évalué l'association vitamine D3 et 17α-œstradiol. Avec l'alfatradiol topique autorisé dans l'alopécie (ex. solution 0,025 %), l'exposition systémique est faible et un conflit pertinent paraît peu probable. En revanche, le 17α-œstradiol oral ou systémique utilisé hors indication pour la longévité (extrapolé du programme murin NIA ITP) n'est pas approuvé chez l'humain et présente des effets tissulaires et hépatiques insuffisamment caractérisés à long terme.",
  "verdict_en": "Moderate caution (severity 2/4), driven mainly by the absence of human clinical evidence. No pharmacokinetic or pharmacodynamic interaction trial has evaluated vitamin D3 co-administered with 17α-estradiol. With approved topical alfatradiol for alopecia (e.g., 0.025% solution), systemic exposure is low and clinically meaningful overlap appears unlikely. By contrast, oral or systemic 17α-estradiol pursued off-label for longevity (extrapolated from NIA ITP mouse data) is unapproved in humans and lacks chronic endocrine, hepatic, and drug-interaction safety data.",
  "mechanism_fr": "Le 17α-œstradiol est un stéréoisomère du 17β-œstradiol dont l'activité transcriptionnelle sur les récepteurs œstrogéniques classiques est au moins 200 fois plus faible (PMID 16024755). Sur le plan métabolique, le récepteur de la vitamine D (VDR) activé par le 1,25(OH)2D3 peut moduler la transcription de gènes de phase 0 à III, dont CYP3A4/A5 (PMID 27478824), tandis que le CYP3A4 hépatique contribue aussi à la clairance oxydative (4β-hydroxylation) de la 25(OH)D3 (PMID 23212742). Chez l'humain, aucune modulation directe des voies CYP3A4, UGT, SULT ou P-gp par le 17α-œstradiol systémique n'a été caractérisée avec la vitamine D3. Sur les macrophages dérivés de moelle osseuse, contrairement au 17β-œstradiol, le 17α-œstradiol n'a pas amplifié la réponse au 1,25(OH)2D3 (PMID 7922786).",
  "mechanism_en": "17α-estradiol is a stereoisomer of 17β-estradiol with at least 200-fold weaker classical estrogen-receptor transactivation (PMID 16024755). At the metabolic level, 1,25(OH)2D3-activated VDR can transactivate xenobiotic-response elements across phase 0–III drug-metabolizing genes, including CYP3A4/A5 (PMID 27478824), while hepatic CYP3A4 also participates in oxidative clearance (4β-hydroxylation) of 25(OH)D3 (PMID 23212742). No human study has tested whether systemic 17α-estradiol alters CYP3A4, UGT, SULT, or P-gp handling alongside vitamin D3. In bone marrow-derived macrophages, unlike 17β-estradiol, 17α-estradiol failed to amplify 1,25(OH)2D3 signaling (PMID 7922786).",
  "clinical_evidence_fr": "Les données directes sur la paire se limitent à une étude in vitro sur macrophages (BMDM) montrant que le 17α-œstradiol ne reproduit pas la potentialisation par le 17β-œstradiol de la production d'H2O2 ni de MAC-2 induite par le 1,25(OH)2D3 (PMID 7922786). Dans le NIA ITP, le 17α-œstradiol alimentaire a prolongé la survie médiane des souris mâles de 12 % sans modifier celle des femelles (PMID 24245565), puis de 19 % et 11 % en initiation tardive mâle à 16 et 20 mois (PMID 33788371). Chez l'humain, seule une phase I orale sous forme sulfate (PMID 16024755) et un essai dermatologique topique à 0,025 % bien toléré mais peu actif vs minoxidil (PMID 17451383) existent. Chez la souris ovariectomisée, il a toutefois préservé l'os trabéculaire et le tissu utérin (PMID 33065227), nuançant son caractère purement non féminisant.",
  "clinical_evidence_en": "Direct pair-level evidence is limited to one in vitro BMDM study showing 17α-estradiol did not replicate 17β-estradiol's enhancement of 1,25(OH)2D3-induced H2O2 production or MAC-2 expression (PMID 7922786). In NIA ITP cohorts, dietary 17α-estradiol extended median male mouse lifespan by 12% initially without altering female lifespan (PMID 24245565) and by 19% and 11% in late-life male cohorts started at 16 and 20 months (PMID 33788371). Human data remain restricted to a phase I oral sodium sulfate conjugate study (PMID 16024755) and a topical 0.025% alopecia trial showing good tolerability but minimal hair gain versus minoxidil (PMID 17451383). Notably, dietary 17α-estradiol prevented bone loss and rescued uterine tissue in ovariectomized mice (PMID 33065227), tempering claims of complete endocrine inertness.",
  "guidance_fr": "Discutez systématiquement de cette association avec votre médecin ou pharmacien avant toute co-utilisation, sans ajuster seul votre traitement ni votre supplémentation. Le 17α-œstradiol oral ou systémique n'est pas approuvé pour la longévité humaine et ne doit pas être auto-prescrit à partir de résultats murins. Pour l'alfatradiol topique prescrit, le risque d'interaction systémique avec une vitamine D3 standard paraît faible, mais le professionnel de santé veillera à rester dans les repères de sécurité établis (limite supérieure tolérable adulte EFSA/NIH : 100 µg ou 4 000 UI/jour toutes sources confondues pour éviter hypercalcémie et hypercalciurie) et à évaluer tout bilan phosphocalcique ou hépatique selon le contexte clinique.",
  "guidance_en": "Always discuss this combination with a physician or pharmacist before co-use; do not self-adjust prescriptions or supplements. Oral or systemic 17α-estradiol is unapproved for human longevity and should not be self-administered based on mouse lifespan findings. For patients prescribed topical alfatradiol, systemic interaction risk with routine vitamin D3 appears low, but clinicians should review total daily vitamin D3 intake against established safety ceilings (EFSA/NIH adult Tolerable Upper Intake Level: 100 mcg or 4,000 IU/day from all sources to avoid hypercalcemia and hypercalciuria) and monitor calcium, 25(OH)D, or liver status when clinically indicated.",
  "pmids": [
    "7922786",
    "16024755",
    "17451383",
    "24245565",
    "33788371",
    "33065227",
    "27478824",
    "23212742"
  ],
  "refs": [
    {
      "label": "Abu-Amer & Bar-Shavit (1994) – Calcif Tissue Int (17α-E2 vs 17β-E2 + 1,25(OH)2D3)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7922786/"
    },
    {
      "label": "Dykens et al. (2005) – Ann N Y Acad Sci (Oral 17α-E2 phase I clinical study)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16024755/"
    },
    {
      "label": "Blume-Peytavi et al. (2007) – J Dtsch Dermatol Ges (Topical alfatradiol RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17451383/"
    },
    {
      "label": "Harrison et al. (2014) – Aging Cell (NIA ITP male lifespan extension)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24245565/"
    },
    {
      "label": "Aging Cell (2021) – NIA ITP late-life 17α-E2 male lifespan extension",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33788371/"
    },
    {
      "label": "Prakash et al. (2015) – Nucl Receptor Res (VDR/PXR regulation of CYP3A4)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27478824/"
    }
  ]
}
```