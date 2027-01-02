<!-- task_key=supplement_evidence_audit:fursultiamine_lipophilic_thiamine_derivative | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Fursultiamine (TTFD)

**Verdict: TIER_3** — Superior oral B1 bioavailability is proven in human crossover PK RCTs, but clinical performance data are mixed/null, chronic longevity RCTs are absent, and EU-style long-term safety characterization remains unresolved.

### 1. Profile & Mechanism
Fursultiamine (thiamine tetrahydrofurfuryl disulfide, TTFD) is the synthetic counterpart of garlic-derived allithiamine (PMID 15328496). Unlike water-soluble thiamine salts constrained by saturable intestinal transport, TTFD diffuses passively across membranes, reduces intracellularly to thiamine, and phosphorylates to thiamine diphosphate (TDP)—cofactor for PDH, α-KGDH, and transketolase (PMID 18549472, 29966293). In Caco-2 cells, GSH and Trx/TrxR systems reduce TTFD and activate Nrf2/NQO1/TrxR redox pathways (PMID 39302148).

### 2. Human Clinical Evidence
- **PK Crossover RCTs (PMID 27707509, *Clin Ther* 2016; KCT0001419, KCT0001628):** Two randomized, single-dose, 2-way crossovers in healthy Korean males (n=24/group, multivitamins). Plasma thiamine AUClast rose >300% vs thiamine nitrate. Versus benfotiamine, point estimates favored TTFD (plasma GMR 116.6%; hemolysate 137.5%) with higher erythrocyte TDP partitioning, while summed thiamine+TDP exposure stayed within bioequivalence 90% CIs.
- **Exercise RCT (PMID 9202948, *Eur J Appl Physiol* 1997):** Double-blind crossover (n=14, 1 g/day × 4 d, 10-d washout). **Null** on VO2submax, VO2peak (4.06 vs 4.12 L/min, p=0.83), lactate, threshold (p=0.86), HR, and 2000-m time trial (204.5 vs 200.9 s, p=0.61).
- **Fatigue Crossover (PMID 25566430, *J Exerc Nutr Biochem* 2013):** Three-way crossover (n=9 women, 10 mg/kg/day TTFD × 4 wk). Reduced lactate (15–60 min), ammonia, and RPE at 70% VO2max vs placebo; limited by tiny n, high dose (~500–600 mg/day), and unreported blinding.
- **Alzheimer's Open Trial (PMID 8815393, *Metab Brain Dis* 1996):** 100 mg/day oral × 12 wk (normal baseline B1); mild benefit only in mildly impaired subgroup, zero adverse events, no placebo.
- **Other Pilots:** Rectal TTFD (50 mg BID × 2 mo, n=10 ASD, open-label; PMID 12195231) improved ATEC in 8/10 (non-oral, uncontrolled). Single oral dose (n=5; PMID 21963510) did not alter plasma GI peptides vs placebo.
- **Preclinical Contrast (PMID 20385653, *Brain* 2010):** In APP/PS1 mice (8 wk), both benfotiamine and TTFD raised free brain thiamine, yet only benfotiamine (via GSK-3α/β inhibition) cut amyloid plaques, p-tau, and memory deficits. Zero human longevity RCTs or meta-analyses exist.

### 3. Oral Bioavailability & First-Pass Metabolism
TTFD bypasses saturable B1 transport (PMID 18549472) and shifts TDP into erythrocytes (PMID 27707509). First-in-human IV [11C]TTFD PET (n=3 healthy males; PMID 33812058) showed uptake plateauing at ~10 min, then rising gradually in brain and urinary bladder; highest %ID occurred in liver, kidney, bladder, heart, spine, brain, spleen, pancreas, stomach, and salivary glands (plus high %ID/g in pituitary; 5.5 µSv/MBq). Human oral hepatic first-pass extraction fraction remains unquantified.

### 4. Upper Limits, LiverTox & Interactions
- **EFSA / UL:** EFSA NDA (2016; PMID 42006014) endorsed SCF 1993 thiamin DRVs (AR 0.072 mg/MJ; PRI 0.1 mg/MJ). No standalone UL exists for TTFD. Notably, EFSA (2026; PMID 42856988) could not establish the safety of related lipophilic **benfotiamine** (300 mg/day) as a Novel Food due to characterization, nanoparticle, metabolic fate, bioaccumulation, and toxicity gaps.
- **Safety / LiverTox:** Short-term oral trials noted zero adverse effects (PMID 8815393, 9202948); 6-wk mouse dosing (50–500 mg/kg/day) showed acceptable hepatic histology (PMID 29966293). No oral TTFD DILI cases appeared in PubMed (*live LiverTox page blocked by anti-bot challenge; no LiverTox score cited*).
- **Parenteral & DDIs:** Glucose-containing IV TTFD triggered refeeding syndrome in Wernicke encephalopathy (PMID 42476772). In vitro, TTFD blocks hepcidin–ferroportin binding (C326 thiol; PMID 23292796), but *in vivo* iron effects were irreproducible. TrxR/GSH reduction (PMID 39302148) poses theoretical unstudied thiol-drug interactions; no human CYP450 DDI trials exist.

### 5. Tier Rationale
**TIER_3** balances verified human PK superiority (PMID 27707509) against null double-blind exercise outcomes (PMID 9202948), small/uncontrolled clinical trials, negative AD mouse comparison vs benfotiamine (PMID 20385653), and absence of chronic aging RCTs.

```json
{
  "id": "fursultiamine_lipophilic_thiamine_derivative",
  "tier": 3,
  "category": "cells",
  "name_fr": "Fursultiamine (TTFD, dérivé lipophile B1)",
  "name_en": "Fursultiamine (TTFD, Lipophilic B1 Derivative)",
  "subtitle_fr": "Prodrogue disulfure de vitamine B1 à biodisponibilité supérieure (ASC >300 % vs nitrate), mais sans ECR de longévité ni bénéfice démontré sur la performance.",
  "subtitle_en": "Lipophilic thiamine disulfide prodrug with superior human PK (>300% AUC vs nitrate), yet no longevity RCTs and mixed/null clinical performance evidence.",
  "verdict_fr": "Tier 3 — Preuve clinique préliminaire : pharmacocinétique humaine supérieure démontrée, mais absence d'ECR chroniques sur le vieillissement ou de bénéfice clinique répliqué hors carence en B1.",
  "verdict_en": "Tier 3 — Preliminary clinical evidence: superior human thiamine bioavailability is proven, but chronic aging RCTs and replicated clinical benefits beyond B1 repletion are lacking.",
  "profile_fr": "La fursultiamine (disulfure de thiamine tétrahydrofurfuryle, TTFD) est l'analogue synthétique de l'allithiamine, naturellement présente dans l'ail (PMID 15328496). Contrairement aux sels hydrosolubles de vitamine B1 limités par un transport intestinal saturable, ce dérivé disulfure lipophile traverse passivement les membranes cellulaires avant réduction intracellulaire en thiamine libre puis phosphorylation en diphosphate de thiamine (TDP), cofacteur clé de la pyruvate déshydrogénase, de l'α-cétoglutarate déshydrogénase et de la transcétolase (PMID 18549472, 29966293). Des données in vitro (cellules Caco-2) montrent aussi une réduction via les systèmes glutathion et thiorédoxine/TrxR avec activation de Nrf2/NQO1 (PMID 39302148).",
  "profile_en": "Fursultiamine (thiamine tetrahydrofurfuryl disulfide, TTFD) is the synthetic counterpart of garlic-derived allithiamine (PMID 15328496). Unlike water-soluble vitamin B1 salts constrained by rate-limiting intestinal transport, this truly lipophilic disulfide crosses cell membranes passively and is reduced intracellularly to free thiamine, then phosphorylated into thiamine diphosphate (TDP)—an essential cofactor for pyruvate dehydrogenase, α-ketoglutarate dehydrogenase, and transketolase (PMID 18549472, 29966293). In Caco-2 cells, reduction by glutathione and thioredoxin/TrxR systems also engages Nrf2/NQO1 redox pathways (PMID 39302148).",
  "dose_form_fr": "Aucune dose anti-âge n'est validée. Les études humaines ont évalué 100 mg/j par voie orale sur 12 semaines dans la maladie d'Alzheimer (essai ouvert, PMID 8815393), 10 mg/kg/j (~500-600 mg/j) sur 4 semaines en endurance sous-maximale (n=9, PMID 25566430) et 1 g/j sur 4 jours sans bénéfice ergogénique (PMID 9202948). En pharmacocinétique, la forme orale TTFD (souvent en comprimé/gélule dans des multivitamines ou seule) optimise l'exposition au TDP érythrocytaire par rapport au nitrate de thiamine (PMID 27707509). Faute d'ECR chroniques de sécurité, éviter les mégadoses prolongées.",
  "dose_form_en": "No anti-aging dose is validated. Human studies tested 100 mg/day orally for 12 weeks in Alzheimer's disease (open-label, PMID 8815393), 10 mg/kg/day (~500-600 mg/day) for 4 weeks in submaximal cycling (n=9, PMID 25566430), and 1 g/day for 4 days with null ergogenic results (PMID 9202948). Oral TTFD formulations (tablets/capsules, standalone or multivitamin) raise erythrocyte TDP exposure more efficiently than thiamine nitrate (PMID 27707509). Without long-term safety RCTs, prolonged megadosing is unwarranted.",
  "safety_fr": "Aucun effet indésirable signalé à 100 mg/j sur 12 semaines (PMID 8815393) ni à 1 g/j sur 4 jours (PMID 9202948). L'EFSA (2016) fixe les repères pour la thiamine (BM 0,072 mg/MJ ; RNP 0,1 mg/MJ, PMID 42006014) mais aucune limite supérieure (UL) spécifique n'est établie pour la fursultiamine ; pour un autre dérivé lipophile (benfotiamine, 300 mg/j), l'EFSA (2026) n'a pas pu établir l'innocuité en Novel Food (PMID 42856988). Aucune hépatotoxicité orale n'a été identifiée sur PubMed (page web LiverTox non accessible directement lors de cet audit). Prudence théorique : antagonisme hepcidine/ferroportine in vitro (non reproduit in vivo, PMID 23292796), métabolisme dépendant de TrxR/GSH (PMID 39302148), et syndrome de renutrition décrit après perfusion IV contenant du glucose (PMID 42476772). Aucune étude humaine CYP450 disponible.",
  "safety_en": "No adverse reactions were reported at 100 mg/day for 12 weeks (PMID 8815393) or 1 g/day for 4 days (PMID 9202948). EFSA (2016) sets thiamin DRVs (AR 0.072 mg/MJ; PRI 0.1 mg/MJ, PMID 42006014), with no standalone UL established for fursultiamine; notably, EFSA (2026) could not establish the safety of another lipophilic derivative (benfotiamine, 300 mg/day) as a Novel Food (PMID 42856988). No oral fursultiamine hepatotoxicity was identified in PubMed (live LiverTox page was blocked by anti-bot challenge). Theoretical cautions: in vitro hepcidin-ferroportin antagonism not reproduced in vivo (PMID 23292796), TrxR/GSH-dependent reduction (PMID 39302148), and IV refeeding syndrome linked to glucose excipient (PMID 42476772). No human CYP450 DDI studies exist.",
  "human_evidence_fr": "Preuve humaine centrée sur la biodisponibilité et hétérogène sur la clinique. Deux ECR croisés dose unique (multivitamines, n=24 hommes/groupe, PMID 27707509) démontrent une ASC plasmatique de thiamine >300 % vs nitrate de thiamine et une bioéquivalence globale (thiamine+TDP) face à la benfotiamine (GMR plasma 116,6 %, hémolysat 137,5 %). En clinique : un ECR double aveugle croisé (n=14, 1 g/j × 4 j, PMID 9202948) est négatif sur VO2peak, lactate, seuil et contre-la-montre 2000 m (p=0,61). Un petit essai croisé (n=9 femmes, 10 mg/kg/j × 4 sem, PMID 25566430) réduit lactate, ammoniac et RPE à 70 % VO2max mais sans aveugle documenté. L'essai Alzheimer (100 mg/j × 12 sem, PMID 8815393) et le pilote autisme rectal (n=10, PMID 12195231) sont ouverts et non contrôlés. Aucun ECR de longévité ni méta-analyse.",
  "human_evidence_en": "Human data are strongest for PK and weak/mixed for outcomes. Two single-dose randomized 2-way crossover PK trials (multivitamins, n=24 males/group, PMID 27707509) showed >300% higher plasma thiamine AUClast vs thiamine nitrate, and bioequivalent total exposure (thiamine+TDP) vs benfotiamine (plasma GMR 116.6%, hemolysate 137.5%). Clinically, a double-blind crossover RCT (n=14, 1 g/day × 4 days, PMID 9202948) found NO effect on VO2peak, lactate, threshold, or 2000-m time trial (p=0.61). A small 3-way crossover (n=9 women, 10 mg/kg/day × 4 wk, PMID 25566430) lowered lactate, ammonia, and RPE at 70% VO2max, but lacks reported blinding. Open-label Alzheimer's (100 mg/day × 12 wk, PMID 8815393) and rectal autism pilot (n=10, PMID 12195231) studies lack placebo controls. Zero longevity RCTs or meta-analyses.",
  "pk_liver_fr": "Absorption orale supérieure par diffusion passive sans saturation du transporteur intestinal. Chez l'homme (PMID 27707509), la fursultiamine distribue davantage de TDP dans les érythrocytes (hémolysat) que la benfotiamine tout en dépassant nettement le nitrate de thiamine. La première TEP humaine au [11C]TTFD IV (n=3 volontaires sains, PMID 33812058) montre un plateau tissulaire dès ~10 min avec captation élevée dans le foie, les reins, la vessie (excrétion urinaire croissante), le cœur, le rachis et le cerveau (dose efficace 5,5 µSv/MBq). Contrairement à la benfotiamine, le TTFD augmente la thiamine cérébrale libre chez la souris, mais sans reproduire ses effets anti-amyloïdes/tau via GSK-3 (PMID 20385653). La fraction exacte d'extraction hépatique orale de premier passage n'est pas quantifiée chez l'homme.",
  "pk_liver_en": "Oral absorption occurs via passive diffusion, bypassing saturable intestinal thiamine transporters. In humans (PMID 27707509), fursultiamine shifts more TDP into erythrocytes (hemolysate) than benfotiamine and far exceeds thiamine nitrate in plasma AUC. First-in-human IV [11C]TTFD PET (n=3 healthy males, PMID 33812058) showed tissue uptake plateauing near 10 min, with highest %ID in liver, kidney, urinary bladder (rising urinary excretion), heart, spine, and brain (5.5 µSv/MBq). Unlike benfotiamine, TTFD raises free brain thiamine in mice, yet failed to mimic benfotiamine's GSK-3-linked amyloid/tau reductions in APP/PS1 mice (PMID 20385653). Exact human oral hepatic first-pass extraction fraction remains unquantified.",
  "pmids": [
    "27707509",
    "9202948",
    "25566430",
    "8815393",
    "33812058",
    "18549472",
    "20385653",
    "39302148"
  ],
  "refs": [
    {
      "label": "Park et al., Clin Ther 2016 (PK Crossover RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27707509/"
    },
    {
      "label": "Webster et al., Eur J Appl Physiol 1997 (Exercise RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9202948/"
    },
    {
      "label": "Choi et al., J Exerc Nutr Biochem 2013 (Fatigue Trial)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25566430/"
    },
    {
      "label": "Watanabe et al., BBRC 2021 (First-in-Human PET)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33812058/"
    },
    {
      "label": "EFSA NDA Panel, EFSA J 2016 (Thiamin DRVs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42006014/"
    },
    {
      "label": "EFSA NDA Panel, EFSA J 2026 (Benfotiamine NF Opinion)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42856988/"
    }
  ]
}
```