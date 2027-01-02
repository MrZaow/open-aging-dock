<!-- task_key=supplement_evidence_audit:sudachitin_citrus_sudachi_peel | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Sudachitin (*Citrus sudachi* Peel) — Verdict: TIER_3

## 1. Executive Classification
Sudachitin (5,7,4'-trihydroxy-6,8,3'-trimethoxyflavone), a polymethoxyflavone (PMF) from *Citrus sudachi* peel, is graded **TIER_3** (preliminary / insufficient human evidence). Preclinical metabolic mechanisms are plausible, but human evidence rests on one small industry-supplied DB-RCT (`PMID 34401059`) with a borderline visceral-fat ratio signal, null secondary metabolic endpoints, and reporting limitations. No human longevity, healthspan, or mortality data exist.

## 2. Human Clinical Evidence
- **Primary RCT (`PMID 34401059` / `PMC8358332`, *Food Sci Nutr* 2021):** 12-week double-blind, placebo-controlled trial in 41 Japanese adults aged 30–65 y (BMI 23–30 kg/m²; 38 completers: 20 active, 18 placebo) receiving 1,050 mg/d purified *Citrus sudachi* peel extract powder with gamma-cyclodextrin (3 capsules/d after meals), standardized to 1.4% sudachitin (4.9 mg/d), plus hesperidin (12.5 mg/d), narirutin (0.7%), and naringin (0.5%).
  - **CT fat & anthropometry:** VFA/SFA ratio fell -0.027 vs +0.01 placebo (p = 0.049, borderline; text p = 0.0485). Absolute VFA (-2.45 vs +4.44 cm², p = 0.064), waist circumference (-0.95 vs +0.67 cm, p = 0.061), TFA (p = 0.176), and SFA (p = 0.534) were **non-significant**.
  - **Glycemic, lipid & BP endpoints:** All between-group tests were **null**: HbA1c (p = 0.066), fasting glucose (p = 0.305), insulin (p = 0.618), HOMA-IR (p = 0.897), TG (p = 0.598), TC (p = 0.812), LDL (p = 0.389), HDL (p = 0.811), SBP (p = 0.372), DBP (p = 0.109).
  - **Risk of bias:** Supplements were supplied by Ikeda Yakusou Co., Ltd. (with a co-author employed there); partial industry-promotion funding from Tokushima Prefecture. The paper claims UMIN registration without printing the ID. Authors note possible incomplete blinding (2 early placebo dropouts). The high-VFA subgroup included only men and used within-group Wilcoxon tests without interaction testing. Internal table discrepancies occur (Table 1 vs Table 3 baseline placebo TFA 241.2 vs 281.2 cm²; Table 2 placebo insulin/HOMA identical baseline and 12-wk means despite nonzero change column; `p < -0.05` typo in Table 4).
- **Prior pilot (non-PubMed):** Akaike et al. 2014 (*Funct Foods Health Dis*, DOI `10.31989/ffhd.v4i7.5`), cited in `PMID 34401059` to set the ~5 mg/d dose.
- **Meta-analyses / Replication:** None. PubMed lists 32 total `sudachitin` records, predominantly cell/rodent work (reviewed narratively in `PMID 39392135`, 2024).

## 3. Preclinical Mechanisms
- **Mitochondrial biogenesis:** In HFD and *db/db* mice (5 mg/kg/d oral x 12 wk) and primary myocytes, sudachitin upregulated skeletal muscle Sirt1/PGC-1alpha, enhancing fatty acid beta-oxidation, energy expenditure, and glucose/lipid profiles (`PMID 25114710`).
- **Circadian & hepatic physiology:** Modulated *Bmal1* circadian rhythms and improved diurnal metabolic homeostasis and liver physiology in HFD mice (`PMID 36829302`).
- **PDE / glucose signaling:** Inhibited PDEs, raising intracellular cAMP to enhance insulin secretion and sensitivity in mice (`PMID 39224336`). Peel chemistry covers sudachitin and demethoxysudachitin (`PMID 16933871`).

## 4. Pharmacokinetics & First-Pass Metabolism
`PMC8358332` cites a **short half-life (~2 h)** for sudachitin and notes complete clearance from human serum after an 8–10 h fast, preventing compliance biomonitoring. Mouse mass spectrometry confirms systemic exposure after oral intake (`PMID 36829302`). Formal human PK parameters (absolute bioavailability `F`, `Cmax`, `Tmax`, `AUC`, clearance, and UGT/SULT/CYP first-pass enzymes) remain unpublished.

## 5. Safety, LiverTox, Regulatory ULs & Interactions
- **Hepatotoxicity / labs:** Absent from NIH **LiverTox** (`NBK547852`: 0 entries). In `PMID 34401059`, 12-wk AST (p = 0.466), ALT (p = 0.499), BUN (p = 0.183), and creatinine (p = 0.388) showed no adverse shifts vs placebo, with zero reported adverse events or withdrawals.
- **Regulatory ULs:** No **EFSA** UL, ADI, or EU Novel Food authorization covers isolated sudachitin or *Citrus sudachi* peel extract; no **NIH** DRI/UL exists.
- **Interactions:** No human CYP450/P-gp DDI trials exist. Ex vivo rat atria (`PMID 39647904`) and aorta (`PMID 37914361`) show cAMP/cGMP-linked positive chronotropic/inotropic and vasorelaxant effects additive with PDE inhibitors (IBMX, milrinone, cilostamide, sildenafil), warranting caution with PDE inhibitors or vasoactive drugs. Citrus matrix polyphenols/furanocoumarins also justify theoretical CYP3A4/P-gp caution.

## 6. Bottom Line
Insufficient human evidence to recommend sudachitin as a longevity supplement. Upgrade beyond **TIER_3** requires independent, preregistered, dose-ranging RCTs with purified sudachitin, human PK data, and verified blinding.

```json
{
  "id": "sudachitin_citrus_sudachi_peel",
  "tier": 3,
  "category": "cells",
  "name_fr": "Sudachitine (écorce de Citrus sudachi)",
  "name_en": "Sudachitin (Citrus sudachi Peel)",
  "subtitle_fr": "Polyméthoxyflavone d'agrume japonais : signal préliminaire sur la graisse viscérale dans 1 petit ECR, sans preuve de longévité ni pharmacocinétique humaine publiée.",
  "subtitle_en": "Japanese citrus polymethoxyflavone with a borderline visceral-fat signal in 1 small RCT, but no longevity data, formal human PK, or regulatory upper limits.",
  "verdict_fr": "Preuves humaines préliminaires et insuffisantes (Tier 3) : un seul petit ECR randomisé indexé sur PubMed (n=41, 38 analysés, 12 semaines) rapporte une baisse limite du ratio graisse viscérale/sous-cutanée (VFA/SFA : p=0,049), mais sans effet significatif sur la graisse viscérale absolue, le tour de taille, l'HbA1c ou les lipides. Aucune méta-analyse ni étude indépendante de longévité n'existe.",
  "verdict_en": "Preliminary, insufficient human evidence (Tier 3): only one small PubMed-indexed RCT (n=41 enrolled, 38 completers, 12 weeks) reported a borderline reduction in visceral-to-subcutaneous fat ratio (VFA/SFA: p=0.049), while absolute VFA, waist circumference, HbA1c, and lipids were non-significant. No meta-analyses, independent replications, or human longevity trials exist.",
  "profile_fr": "La sudachitine (5,7,4'-trihydroxy-6,8,3'-triméthoxyflavone) est une polyméthoxyflavone (PMF) présente surtout dans l'écorce du Citrus sudachi, un agrume de la préfecture de Tokushima au Japon. Chez la souris et in vitro, elle active l'axe Sirt1/PGC-1alpha dans le muscle squelettique (biogenèse mitochondriale et bêta-oxydation), module le gène circadien Bmal1 avec amélioration hépatique sous régime gras, et inhibe les phosphodiestérases (PDE) en augmentant l'AMPc et la sensibilité à l'insuline.",
  "profile_en": "Sudachitin (5,7,4'-trihydroxy-6,8,3'-trimethoxyflavone) is a polymethoxyflavone (PMF) enriched in the peel of Citrus sudachi from Tokushima Prefecture, Japan. In mouse and cell models, it activates skeletal muscle Sirt1/PGC-1alpha (mitochondrial biogenesis and beta-oxidation), modulates the circadian clock gene Bmal1 with improved liver physiology on high-fat diets, and inhibits phosphodiesterases (PDEs) to elevate cAMP and improve glucose handling.",
  "dose_form_fr": "L'ECR de 2021 (PMID 34401059) utilisait 1 050 mg/j d'extrait purifié d'écorce de sudachi stabilisé par gamma-cyclodextrine (3 gélules/j prises 30 min après les repas), standardisé à 1,4 % de sudachitine (soit 4,9 mg/j), co-contenant hespéridine (12,5 mg/j), narirutine (0,7 %) et naringine (0,5 %). Aucune courbe dose-réponse humaine ni dose optimale pour la sudachitine isolée n'a été établie. Aucune limite supérieure (UL) EFSA ou NIH n'existe.",
  "dose_form_en": "The 2021 RCT (PMID 34401059) tested 1,050 mg/day purified sudachi peel extract with gamma-cyclodextrin carrier (3 capsules/day, 30 min after meals), standardized to 1.4% sudachitin (4.9 mg/day), alongside hesperidin (12.5 mg/day), narirutin (0.7%), and naringin (0.5%). No human dose-response curve or optimal isolated sudachitin dose has been established, and no EFSA or NIH Tolerable Upper Intake Level (UL) or ADI exists.",
  "safety_fr": "Aucune entrée dans LiverTox (NIH) pour la sudachitine ou Citrus sudachi. Sur 12 semaines à 4,9 mg/j (PMID 34401059), aucun événement indésirable ni arrêt n'a été signalé et les bilans hépatiques et rénaux (AST p=0,466, ALT p=0,499, urée p=0,183, créatinine p=0,388) sont restés inchangés. Absence d'autorisation Novel Food/UL EFSA spécifique. Prudence théorique en association avec les inhibiteurs de PDE (effets additifs AMPc/GMPc ex vivo chez le rat : milrinone, cilostamide, sildénafil) ou les médicaments dépendants du CYP3A4/P-gp (absence d'étude DDI humaine).",
  "safety_en": "Absent from NIH LiverTox (0 entries for sudachitin or Citrus sudachi). Over 12 weeks at 4.9 mg/day (PMID 34401059), no adverse events or AE-related dropouts occurred, and hepatic/renal labs were unchanged vs placebo (AST p=0.466, ALT p=0.499, BUN p=0.183, creatinine p=0.388). No EFSA Novel Food authorization or UL exists. Theoretical caution applies with PDE inhibitors (ex vivo rat additive cAMP/cGMP effects with milrinone, cilostamide, sildenafil) and CYP3A4/P-gp substrates due to missing human DDI data.",
  "human_evidence_fr": "Un seul ECR en double aveugle publié sur PubMed (PMID 34401059, 12 semaines, n=41 adultes japonais 30-65 ans, IMC 23-30, 38 ayant terminé) a montré une baisse limite du ratio VFA/SFA (-0,027 vs +0,01 placebo, p=0,049). La VFA absolue (-2,45 vs +4,44 cm2, p=0,064), le tour de taille (-0,95 vs +0,67 cm, p=0,061), l'HbA1c (p=0,066), la glycémie, l'insuline, l'HOMA-IR et les lipides étaient non significatifs. Limites majeures : fourniture des gélules par le fabricant (Ikeda Yakusou), n° UMIN non imprimé, sous-groupe VFA élevée exclusivement masculin sans test d'interaction, et incohérences mineures de tableaux. Une étude pilote antérieure non indexée PubMed existe (Akaike et al. 2014).",
  "human_evidence_en": "Only one PubMed-indexed DB-RCT exists (PMID 34401059, 12 wk, n=41 Japanese adults aged 30-65, BMI 23-30, 38 completers): VFA/SFA ratio dropped borderline (-0.027 vs +0.01 placebo, p=0.049), while absolute VFA (-2.45 vs +4.44 cm2, p=0.064), waist circumference (-0.95 vs +0.67 cm, p=0.061), HbA1c (p=0.066), glucose, insulin, HOMA-IR, and lipids were non-significant. Limitations include manufacturer supply/co-author affiliation (Ikeda Yakusou), omitted UMIN ID, male-only high-VFA subgroup lacking interaction tests, and minor table inconsistencies. One prior non-PubMed pilot study exists (Akaike et al. 2014).",
  "pk_liver_fr": "Selon PMC8358332, la sudachitine présente une demi-vie plasmatique courte (~2 h) : après 8 à 10 h de jeûne nocturne, ni la sudachitine ni ses métabolites n'étaient détectables dans le sérum humain, empêchant le suivi d'observance. Chez la souris, la spectrométrie de masse confirme une exposition systémique après prise orale (PMID 36829302). Cependant, la biodisponibilité orale absolue (F), Cmax, Tmax, AUC et les isoformes UGT/SULT/CYP impliquées dans le premier passage entéro-hépatique humain ne sont pas publiés. Aucun signal d'hépatotoxicité à 12 semaines (AST/ALT neutres).",
  "pk_liver_en": "PMC8358332 notes a short elimination half-life (~2 h) for sudachitin: after an 8-10 h overnight fast, neither parent sudachitin nor its metabolites were detectable in human serum, preventing compliance biomonitoring. Mouse mass-spec confirms systemic oral exposure (PMID 36829302). However, human oral bioavailability (F), Cmax, Tmax, AUC, clearance, and exact UGT/SULT/CYP first-pass enzymes remain unpublished. No hepatotoxicity signal was observed over 12 weeks in humans (neutral AST/ALT) or in LiverTox.",
  "pmids": [
    "34401059",
    "39392135",
    "36829302",
    "39224336",
    "25114710",
    "39647904",
    "37914361",
    "16933871"
  ],
  "refs": [
    {
      "label": "Food Sci Nutr 2021 RCT (PMID 34401059)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34401059/"
    },
    {
      "label": "PMC8358332 Full Text (2021 RCT)",
      "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8358332/"
    },
    {
      "label": "Akaike et al. 2014 Pilot Study (FFHD)",
      "url": "https://doi.org/10.31989/ffhd.v4i7.5"
    },
    {
      "label": "J Biochem Mol Toxicol 2024 Review (PMID 39392135)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39392135/"
    },
    {
      "label": "Mol Nutr Food Res 2023 (PMID 36829302)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36829302/"
    },
    {
      "label": "NIH LiverTox Database (no sudachitin entry)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```