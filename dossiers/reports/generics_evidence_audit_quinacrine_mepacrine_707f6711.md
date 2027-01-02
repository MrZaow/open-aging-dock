<!-- task_key=generics_evidence_audit:quinacrine_mepacrine | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Quinacrine (Mepacrine) — `TIER_4` (Rx-Only, Doctor-Discussion Summary)

> **Clinical Scope:** Informational translational audit for physician discussion only. Quinacrine (mepacrine) is **not approved** for aging or longevity; **no personal dosing or self-medication advice** is provided.

## 1. Verdict & Longevity Relevance (`TIER_4` — Avoid for Longevity)
Quinacrine (ex-*Atabrine*) fails the risk-benefit bar for healthy-adult geroprotection. A 2026 *Geroscience* screen reported lifespan extension in *Caenorhabditis elegans* via the IIS pathway, *sod-3* upregulation, and elevated phosphatidylserine (`PMID 40563026`), yet **zero mammalian lifespan studies and zero human aging or biomarker trials exist**. Rare severe toxicities, a 5–14 day half-life with tissue accumulation, CYP2D6 interactions, and discontinued commercial manufacturing outweigh any speculative longevity rationale. Its legitimate role stays confined to specialist rescue care (refractory SLE/CLE and refractory giardiasis).

## 2. Human Clinical Trials & Observational Evidence
- **sCJD Double-Blind RCT (NCT00183092, *Neurology* 2013, `PMID 24122181`):** 425 referred, 69 enrolled, 54 randomized, 51 analyzed. Observed regimen: 300 mg/day orally vs placebo for 2 months. Primary outcome (2-month survival) was **negative** (log-rank `p = 0.43`; Cox HR `1.43`, 95% CI `0.58–3.53`) — Class I evidence of no survival benefit. Less decline on 2/3 secondary scales (mRS, CDR) was exploratory.
- **PRION-1 UK Trial (ISRCTN06722585, *Lancet Neurol* 2009, `PMID 19278902`):** n=107 (only 2 randomized; 40 took 300 mg/day). 78/107 (73%) died; no survival difference after severity adjustment. 2/14 SAEs were judged drug-related.
- **Oncology Phase I/1b:** Refractory mCRC + capecitabine (*Clin Colorectal Cancer* 2021, `PMID 32972830`; n=17, closed after US manufacturing ceased): DLTs in 3 patients at 200 mg BID (MTD 100 mg BID); 1 PR, 5 SD, mTTP 2.12 mo, mOS 5.22 mo. NSCLC + erlotinib (*Invest New Drugs* 2018, `PMID 28971268`): 2/3 DLTs at DL1; MTD/RP2D 50 mg QOD (0/6 DLTs); limited efficacy (1 PR for 6 mo).
- **Real-World Niche Cohorts:** Lupus-Cruces active SLE (*Lupus Sci Med* 2025, `PMID 41436238`; n=106 on HCQ+prednisone): 71% 6-mo DORIS remission (ST 79% vs MT 62%, `p = 0.06`), SLEDAI −4.6 to −5.0, AEs in 17%. CLE/DM toxicity cohort (*J Am Acad Dermatol* 2018, `PMID 28989103`; n=532): **no retinopathy seen with quinacrine** (unlike CQ/CQ-Q); other toxicities similar to HCQ. Global survey (*J Rheumatol* 2026, `PMID 41326167`; n=60): cost/availability are primary barriers. Refractory giardiasis (*BMC Infect Dis* 2026, `PMID 42323544`; n=120, 59 refractory): 3rd-line quinacrine cured 15/15 (100%).

## 3. Pharmacokinetics, Regulatory Status & Observed Regimens
- **PK & Metabolism:** Orally absorbed, ~80–90% plasma protein bound, wide tissue sequestration (liver, spleen, skin, brain), **half-life 5–14 days**. Hepatically metabolized; **CYP2D6 substrate and inhibitor** (interactions with antidepressants, antipsychotics, beta-blockers).
- **Off-Label / Regulatory Status:** Discontinued as an FDA-approved finished tablet. Added to the FDA 503B bulk drug substances list for **oral compounding only** (`88 FR 20531`, Apr 6, 2023) for clinical need (e.g., CLE); compounded products are unapproved, and **intrauterine compounding is prohibited**. UK: unlicensed "special"; France/EU: named-patient compassionate access (ANSM AAC) where available.
- **Observed Regimens (Not Prescriptions):** 300 mg/day in prion trials; 50 mg QOD to 100 mg BID MTDs in oncology combinations; lower specialist regimens (typically 50–100 mg/day) reported in CLE/SLE.

## 4. Safety, Contraindications & Lab Monitoring
- **Contraindications:** G6PD deficiency (acute hemolysis), prior hypersensitivity or marrow suppression, active psychosis, intrauterine use.
- **Major Risks:** Rare potentially fatal **aplastic anemia** (*Lancet* 1955, `PMID 13234351`), idiosyncratic acute hepatotoxicity (especially at higher regimens), neuropsychiatric toxicity/psychosis, GI/skin eruptions, and frequent benign reversible yellow skin/scleral staining (mimics jaundice).
- **Lab Monitoring (For Physician Discussion):** Baseline **G6PD** screen; periodic **CBC/platelets**; **AST/ALT/bilirubin** (separates dye staining from true liver injury); **ophthalmologic check** if combined with HCQ/CQ; routine baseline panel (**eGFR, lipids, HbA1c, K+**) and **CYP2D6** drug-interaction review.

```json
{
  "id": "quinacrine_mepacrine",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Quinacrine (Mépacrine)",
  "name_en": "Quinacrine (Mepacrine)",
  "subtitle_fr": "Acridine hors brevet — niche lupus/giardiase, non retenue pour la longévité",
  "subtitle_en": "Off-patent acridine — specialist lupus/giardiasis niche, unsuitable for longevity",
  "verdict_fr": "Tier 4 — À éviter pour la longévité. Aucune preuve humaine ni mammifère en géroprotection (signal C. elegans uniquement) ; essai randomisé sCJD négatif sur la survie. Spécialité arrêtée, toxicités rares graves (aplasie médullaire, hémolyse G6PD, hépatotoxicité, psychose).",
  "verdict_en": "Tier 4 — Avoid for longevity. Zero human or mammalian aging evidence (C. elegans only); negative Class I survival RCT in sCJD. Commercially discontinued with rare severe toxicities (aplastic anemia, G6PD hemolysis, hepatotoxicity, psychosis).",
  "profile_fr": "La quinacrine (mépacrine, ex-Atabrine) est une acridine de synthèse des années 1930, historiquement antipaludique et antiprotozoaire. Hors AMM/spécialité retirée, elle reste utilisée en recours spécialisé dans le lupus érythémateux cutané ou systémique (CLE/SLE) réfractaire à l'hydroxychloroquine (HCQ) et en 3e ligne dans la giardiase réfractaire aux nitro-imidazolés. Son intérêt en longévité repose uniquement sur un criblage préclinique chez C. elegans (PMID 40563026) via la voie IIS, sod-3 et la phosphatidylsérine, sans données mammifères ni humaines. Aux États-Unis, le produit fini est arrêté ; la FDA autorise seulement le principe actif oral en préparation 503B (88 FR 20531, avril 2023) pour besoin clinique tel que le CLE, en interdisant tout usage intra-utérin. Au Royaume-Uni, elle relève des « specials » sans licence ; en France, d'un accès compassionnel (AAC/ANSM) selon disponibilité.",
  "profile_en": "Quinacrine (mepacrine, formerly Atabrine) is a 1930s synthetic acridine historically used as an antimalarial and antiprotozoal. Although commercially discontinued, it remains a specialist rescue option for hydroxychloroquine (HCQ)-refractory cutaneous or systemic lupus erythematosus (CLE/SLE) and third-line nitroimidazole-refractory giardiasis. Its longevity interest rests solely on a preclinical C. elegans screen (PMID 40563026) implicating the IIS pathway, sod-3 upregulation, and phosphatidylserine elevation—with zero mammalian or human lifespan data. Commercial FDA-approved tablets are discontinued in the US; FDA added oral quinacrine HCl to the 503B bulk drug substances list (88 FR 20531, April 2023) for clinical needs such as CLE, explicitly prohibiting intrauterine compounding. In the UK it is sourced as an unlicensed 'special'; in France/EU access requires named-patient/compassionate pathways (ANSM AAC) where available.",
  "dose_form_fr": "Synthèse pour discussion médicale uniquement — aucune recommandation posologique personnelle. Formes orales (gélules/comprimés préparatoires ou importés, chlorhydrate de quinacrine) ; aucun comprimé commercialisé standardisé. Schémas observés dans la littérature publiée (jamais hors suivi spécialisé) : dans les essais prions sCJD (PMID 24122181) et PRION-1 (PMID 19278902), 300 mg/j per os ont été évalués. En oncologie (phase 1b mCRC + capécitabine, PMID 32972830), des toxicités limitantes sont apparues à 200 mg x2/j (DMT : 100 mg x2/j). Dans l'essai phase I NSCLC + erlotinib (PMID 28971268), la DMT était de 50 mg un jour sur deux. En rhumatologie/dermatologie (CLE/SLE), la littérature décrit généralement des schémas plus faibles (ex. 50 à 100 mg/j en ajout ou relais). L'usage intra-utérin (stérilisation) est proscrit pour risque grave.",
  "dose_form_en": "Doctor-discussion summary only — NO personal dosing or self-medication advice. Available only as oral compounded/imported quinacrine HCl formulations; no standard commercial finished tablet exists. Regimens strictly as observed in published trials/literature: prion trials (sCJD RCT, PMID 24122181; PRION-1, PMID 19278902) tested 300 mg/day orally. In refractory mCRC Phase 1b with capecitabine (PMID 32972830), dose-limiting toxicities occurred at 200 mg twice daily (MTD: 100 mg twice daily). In NSCLC Phase I with erlotinib (PMID 28971268), MTD was 50 mg every other day. In modern CLE/SLE practice, published reports generally describe lower specialist-managed regimens (typically 50–100 mg/day as adjunct or alternative). Intrauterine use for sterilization is explicitly banned due to severe safety risks.",
  "safety_fr": "Contre-indications majeures : déficit en G6PD (risque d'hémolyse aiguë), antécédent d'hypersensibilité/aplasie ou cytopénie, psychose active et voie intra-utérine. Effets graves rares : aplasie médullaire potentiellement fatale (PMID 13234351), hépatotoxicité aiguë idiosyncrasique (surtout à fortes doses), réactions neuropsychiatriques (cauchemars, psychose). Effet très fréquent : coloration jaune bénigne et réversible de la peau/sclères (ne pas confondre avec un ictère). Point distinctif : contrairement à la CQ/HCQ, la rétinopathie n'a pas été observée sous quinacrine seule (PMID 28989103). Bilan/suivi discuté avec le médecin : dépistage G6PD préalable, NFS/plaquettes, transaminases/bilirubine (distinguer coloration et cytolyse), contrôle ophtalmologique si association HCQ/CQ ; bilan général usuel (DFGe, lipides, HbA1c, K+) et revue des interactions CYP2D6.",
  "safety_en": "Key contraindications: G6PD deficiency (acute hemolytic anemia risk), prior hypersensitivity or marrow suppression/cytopenias, active psychosis, and intrauterine administration. Rare severe toxicities: potentially fatal aplastic anemia (PMID 13234351), idiosyncratic acute hepatotoxicity (especially at higher regimens), and neuropsychiatric events (vivid dreams, psychosis). Very common benign reversible yellow skin/scleral discoloration (can mimic jaundice). Notable contrast vs CQ/HCQ: retinopathy was not observed with quinacrine monotherapy (PMID 28989103). Monitoring to discuss with a clinician: baseline G6PD screen, CBC/platelets, AST/ALT and bilirubin (to distinguish dye staining from true liver injury), periodic eye exam when paired with HCQ/CQ; routine general labs (eGFR, lipids, HbA1c, K+) and CYP2D6 drug-interaction review.",
  "human_evidence_fr": "Longévité humaine : AUCUN essai ni cohorte (seul un signal chez le ver C. elegans, PMID 40563026). Essais humains de référence dans d'autres pathologies : (1) RCT UCSF double aveugle vs placebo dans la sCJD (NCT00183092, PMID 24122181 ; n=51 analysés, 300 mg/j) : preuve de classe I d'absence de gain de survie à 2 mois (p=0,43 ; HR 1,43, IC95% 0,58–3,53), malgré un déclin moindre sur 2/3 échelles fonctionnelles ; (2) PRION-1 UK (ISRCTN06722585, PMID 19278902 ; n=107, 40 exposés) : aucun effet sur la mortalité ajustée (2/14 EIG liés) ; (3) Phase 1b mCRC + capécitabine (PMID 32972830 ; n=17, interrompu après arrêt de fabrication US) : réponse partielle unique, survie médiane 5,22 mois ; (4) Cohortes réelles : SLE Lupus-Cruces (PMID 41436238 ; n=106, rémission DORIS 71% à 6 mois, EI 17%) ; CLE/DM (PMID 28989103 ; n=532, pas de rétinopathie sous Q) ; giardiase réfractaire (PMID 42323544 ; 15/15 guérisons).",
  "human_evidence_en": "Human longevity: ZERO RCTs or cohorts (only a C. elegans lifespan screen, PMID 40563026). Landmark non-aging human studies: (1) UCSF double-blind placebo-controlled sCJD RCT (NCT00183092, PMID 24122181; n=51 analyzed, 300 mg/day): Class I evidence of no 2-month survival benefit (p=0.43; HR 1.43, 95% CI 0.58–3.53), though less decline on 2/3 functional scales; (2) UK PRION-1 patient-preference trial (ISRCTN06722585, PMID 19278902; n=107, 40 exposed): no adjusted mortality difference (2/14 SAEs drug-related); (3) Refractory mCRC Phase 1b + capecitabine (PMID 32972830; n=17, closed after US manufacturing ceased): 1 PR, median OS 5.22 mo; (4) Real-world niche cohorts: Lupus-Cruces SLE (PMID 41436238; n=106, 71% 6-mo DORIS remission, 17% AEs); CLE/DM toxicity cohort (PMID 28989103; n=532, no retinopathy with Q); refractory giardiasis (PMID 42323544; 15/15 cured).",
  "pk_liver_fr": "Bonne absorption orale, molécule lipophile cationique fortement liée aux protéines plasmatiques (~80–90 %) avec très grand volume de distribution et accumulation tissulaire marquée (foie, rate, peau, cerveau). Demi-vie d'élimination terminale prolongée de 5 à 14 jours (voire plus par redistribution lente), impliquant plusieurs semaines pour atteindre l'état d'équilibre et s'éliminer après arrêt. Métabolisme hépatique important ; substrat et inhibiteur du CYP2D6 (risque d'interactions avec certains antidépresseurs, antipsychotiques et bêtabloquants, et variabilité pharmacogénétique selon le statut CYP2D6). Sur le plan hépatique (données LiverTox/NCBI), élévations transitoires des transaminases surtout à forte dose et rares atteintes aiguës idiosyncrasiques parfois sévères ; la coloration jaune cutanéo-sclérale liée au colorant acridine peut mimer un ictère sans cytolyse.",
  "pk_liver_en": "Well absorbed orally; lipophilic cationic acridine with extensive plasma protein binding (~80–90%) and a very large volume of distribution, concentrating heavily in liver, spleen, skin, and brain. Prolonged terminal elimination half-life of 5–14 days (sometimes longer due to slow deep-tissue release), requiring weeks to reach steady state and clear after cessation. Extensively metabolized by the liver; acts as both a CYP2D6 substrate and inhibitor (creating drug-interaction potential with antidepressants, antipsychotics, and beta-blockers, plus CYP2D6 pharmacogenetic variability). Hepatotoxicity profile (per LiverTox/NCBI consensus): mild-to-moderate transient enzyme elevations especially at higher regimens and rare clinically apparent acute liver injury, occasionally severe; benign yellow skin/scleral dye staining frequently mimics jaundice without hepatic necrosis.",
  "pmids": [
    "24122181",
    "19278902",
    "28989103",
    "41436238",
    "42323544",
    "32972830",
    "40563026",
    "13234351"
  ],
  "refs": [
    {
      "label": "UCSF sCJD RCT (Neurology 2013, PMID 24122181)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24122181/"
    },
    {
      "label": "PRION-1 Trial (Lancet Neurol 2009, PMID 19278902)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19278902/"
    },
    {
      "label": "Antimalarial Toxicity Cohort (JAAD 2018, PMID 28989103)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28989103/"
    },
    {
      "label": "Lupus-Cruces SLE Cohort (Lupus Sci Med 2025, PMID 41436238)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41436238/"
    },
    {
      "label": "C. elegans Lifespan Study (Geroscience 2026, PMID 40563026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40563026/"
    },
    {
      "label": "FDA 503B Bulk Drug Substances List",
      "url": "https://www.fda.gov/drugs/human-drug-compounding/bulk-drug-substances-used-compounding-under-section-503b-fdc-act"
    }
  ]
}
```