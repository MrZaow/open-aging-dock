<!-- task_key=generics_evidence_audit:hydralazine_isosorbide_dinitrate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Hydralazine + Isosorbide Dinitrate (H-ISDN) — TIER_3

> **Scope notice:** Prescription-only (`rx: true`), **doctor-discussion summary ONLY**. This audit gives **no personal dosing or self-medication advice**. Trial regimens below are cited solely as historical protocols studied in randomized clinical trials.

### 1. Why Tier 3
- **No human longevity RCTs:** No trial evaluates H-ISDN for healthy aging, healthspan, or primary prevention in non-heart-failure adults. Lifespan signals (~25% extension via NRF2/SKN-1 in *C. elegans*, PMID: 29263362; plus PKA–SIRT1/5 follow-up in *Nat Commun* 2019) are strictly **preclinical**, test **hydralazine alone**, and lack mammalian lifespan confirmation.
- **Context-restricted human mortality benefit:** Survival gains appear in HFrEF and remain subgroup- and era-dependent—robust in self-identified Black patients on 2004-era therapy (A-HeFT), **inferior to ACE inhibitors** (V-HeFT II; Farag 2015), and **neutral on the primary composite** in contemporary, predominantly White HFrEF (H-HeFT, 2026).
- **High clinical friction & safety burden:** Strict PDE5i/riociguat contraindications, NAT2-dependent drug-induced lupus, peripheral neuropathy, TID dosing, and frequent vasodilator side effects limit broader repurposing.

### 2. Landmark Human RCTs & Meta-Analyses
| Study | Population & Background | Observed Trial Regimen (NOT advice) | Key Outcome |
| :--- | :--- | :--- | :--- |
| **V-HeFT I** (1986, PMID: 3520315) | n=642 men, CHF on digoxin + diuretic | Hydralazine 300 mg/d + ISDN 160 mg/d vs prazosin 20 mg/d vs placebo | 2-yr mortality 25.6% vs 34.3% (-34%, P<0.028); 3-yr -36% |
| **V-HeFT II** (1991, PMID: 2057035) | n=804 men, CHF on digoxin + diuretic | H 300 mg/d + ISDN 160 mg/d vs enalapril 20 mg/d | 2-yr mortality 25% vs 18% favoring **enalapril** (P=0.016); peak VO2 rose only with H-ISDN (P<0.05) |
| **A-HeFT** (2004, PMID: 15533851) | n=1,050 self-identified Black NYHA III–IV HFrEF, 2004 standard therapy | Fixed-dose ISDN 20 mg / H 37.5 mg, 1–2 tabs TID vs placebo | Halted early: mortality **6.2% vs 10.2%** (HR 0.57, P=0.01); 1st HF hosp 16.4% vs 22.4% (-33%, P=0.001) |
| **Farag 2015** (PMID: 26073215) | Meta-analysis, 7 RCTs (n=2,626 CHF) | Combined H-ISDN vs placebo or ACEi | vs placebo: all-cause OR 0.72 (0.55–0.95, P=0.02), CV OR 0.75 (0.57–0.99); **vs ACEi: OR 1.35 (1.03–1.76, P=0.03)** |
| **H-HeFT** (2026, PMID: 42978512) | n=592 predominantly White HFrEF (LVEF ≤40%, NYHA II–IV, elevated NT-proBNP), 23 Danish sites | Target H 75 mg + ISDN 40 mg TID vs placebo (3.7-yr mean follow-up) | **Neutral primary composite:** 30.6% vs 30.5% (HR 0.90; 95% CI 0.67–1.21; P=0.48); death HR 0.72 (0.51–1.02) |

*(Monotherapy arms in Farag 2015 showed no clear benefit: nitrates alone OR 2.13 [0.88–5.13]; hydralazine alone OR 0.96 [0.37–2.47].)*

### 3. Regulatory & Off-Label Status
- **FDA (BiDil, NDA 020727):** Approved solely as adjunct HF therapy in self-identified Black patients.
- **2022 AHA/ACC/HFSA Guideline (PMID: 35363499):** Class 1, Level A in self-identified Black patients with NYHA III–IV HFrEF on GDMT; Class 2b when ACEi/ARB/ARNi are not tolerated. Core contemporary HFrEF therapy (ARNi + BB + MRA + SGLT2i) remains foundational.
- **EU / France:** No centralized EMA approval for fixed-dose BiDil; separate generic components (e.g., ISDN) are used off-label in specialist cardiology.
- **Longevity / HFpEF / non-HFrEF:** Strictly off-label; unsupported by human outcome trials.

### 4. Pharmacokinetics, NAT2 & Monitoring
- **Metabolism & NAT2:** Rapid oral absorption (Tmax ~1 h) and extensive hepatic first-pass metabolism. ISDN (t1/2 ~2 h) forms active mononitrate metabolites (t1/2 ~4–6 h). Hydralazine (t1/2 ~3–4 h) undergoes polymorphic **NAT2 acetylation**; per the **2025 CPIC guideline (PMID: 40974042)**, NAT2 poor metabolizers ("slow acetylators") experience higher plasma exposure, raising hemodynamic effect and dose-dependent risks of **drug-induced lupus (DILE)** and peripheral neuritis.
- **Contraindications:** Co-administration with **PDE5 inhibitors** (sildenafil, tadalafil, vardenafil) or **sGC stimulators** (riociguat) — life-threatening hypotension — and hypersensitivity to nitrates or hydralazine.
- **Physician monitoring:** Seated/orthostatic BP, heart rate (reflex tachycardia), **eGFR/creatinine and K+** (especially alongside RAAS/MRA agents), CBC, ANA/autoimmune testing if arthralgia/fever/rash/serositis develop, neuropathy screening (anti-pyridoxine/B6 effect), and baseline **lipids / HbA1c** for CV context.

```json
{
  "id": "hydralazine_isosorbide_dinitrate",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Hydralazine + Dinitrate d'isosorbide",
  "name_en": "Hydralazine + Isosorbide Dinitrate",
  "subtitle_fr": "Association vasodilatatrice (BiDil) · Preuves ciblées ICFEr, aucune étude longévité humaine",
  "subtitle_en": "Dual vasodilator combo (BiDil) · Subgroup HFrEF benefit, zero human longevity RCTs",
  "verdict_fr": "Niveau 3 — Médicament de prescription hors AMM longévité. Bénéfice de mortalité majeur chez des patients noirs avec ICFEr avancée (A-HeFT), mais critère principal neutre dans H-HeFT (2026) et infériorité face aux IEC.",
  "verdict_en": "Tier 3 — Prescription-only, off-label for longevity. Strong mortality benefit in self-identified Black patients with advanced HFrEF (A-HeFT), but neutral primary endpoint in H-HeFT (2026) and inferior to ACE inhibitors.",
  "profile_fr": "Association d'un vasodilatateur artériolaire direct (hydralazine) et d'un donneur d'oxyde nitrique veino-artériel (dinitrate d'isosorbide, ISDN). L'hydralazine réduit la postcharge et atténuerait le stress oxydatif vasculaire impliqué dans la tolérance aux dérivés nitrés. En préclinique (hydralazine seule), une extension de durée de vie (~25 %) est observée chez C. elegans via NRF2/SKN-1 (et l'axe PKA-SIRT1/5), mais aucune donnée mammifère ni aucun essai humain de géroprotection n'est disponible. Fiche informative pour discussion médicale uniquement, jamais d'automédication.",
  "profile_en": "Dual vasodilator pairing a direct arteriolar vasodilator (hydralazine) with a nitric oxide donor (isosorbide dinitrate, ISDN). Hydralazine lowers afterload and is proposed to limit vascular oxidative stress driving nitrate tolerance. Preclinically (hydralazine alone), ~25% lifespan extension is reported in C. elegans via NRF2/SKN-1 (and PKA-SIRT1/5 pathways), yet no mammalian lifespan data or human geroprotection trials exist. Doctor-discussion summary only; not personal medical or self-medication advice.",
  "dose_form_fr": "Aucun schéma de longévité validé. Régimes observés dans les essais cliniques (à discuter avec un cardiologue uniquement) : comprimés fixes BiDil (non commercialisés en association fixe dans l'UE/France) à 20 mg ISDN / 37,5 mg hydralazine, titrés de 1 à 2 comprimés 3×/j (jusqu'à 120 mg ISDN / 225 mg hydralazine/j) dans A-HeFT et le RCP FDA. H-HeFT (2026) ciblait 75 mg hydralazine + 40 mg ISDN 3×/j. V-HeFT I/II utilisaient 300 mg/j d'hydralazine + 160 mg/j d'ISDN. En Europe, seuls les composants séparés existent hors AMM fixe.",
  "dose_form_en": "No validated longevity regimen. Observed clinical trial regimens only (for physician discussion, never self-dosing): FDA-labeled fixed-dose BiDil tablets (20 mg ISDN / 37.5 mg hydralazine) titrated from 1 to 2 tablets three times daily (up to 120 mg ISDN / 225 mg hydralazine/day) in A-HeFT. H-HeFT (2026) targeted 75 mg hydralazine + 40 mg ISDN three times daily. Historical V-HeFT I/II used 300 mg/day hydralazine + 160 mg/day ISDN. Fixed-dose BiDil lacks centralized EU authorization; separate generics are used off-label.",
  "safety_fr": "Contre-indications strictes : inhibiteurs de la PDE5 (sildénafil, tadalafil, vardénafil) et stimulateurs sGC (riociguat) — risque d'hypotension sévère potentiellement fatale — ainsi que l'hypersensibilité aux nitrés ou à l'hydralazine. Effets indésirables fréquents : céphalées, vertiges, hypotension orthostatique, tachycardie réflexe, nausées, fatigue. Risques spécifiques : lupus induit (DILE) et neuropathie périphérique (effet anti-pyridoxine/vitamine B6). Suivi médical : PA couchée/debout, FC, DFGe/créatinine, K+, NFS, bilan auto-immun (ANA si symptômes) ; HbA1c et lipides selon contexte cardiovasculaire.",
  "safety_en": "Strict contraindications: PDE5 inhibitors (sildenafil, tadalafil, vardenafil) and sGC stimulators (riociguat) due to potentially life-threatening hypotension, plus nitrate/hydralazine hypersensitivity. Common effects: headache, dizziness, orthostatic hypotension, reflex tachycardia, nausea, asthenia. Notable risks: hydralazine-induced lupus (DILE) and peripheral neuritis (anti-pyridoxine/vitamin B6 effect). Suggested physician monitoring: seated/standing BP, heart rate, eGFR/creatinine, K+, CBC, ANA if lupus symptoms arise, plus routine HbA1c and lipids for CV risk context.",
  "human_evidence_fr": "A-HeFT (2004, n=1 050 patients noirs ICFEr NYHA III–IV, traitement pré-ARNi/SGLT2i) : arrêt précoce, mortalité toutes causes 6,2 % vs 10,2 % (HR 0,57 ; P=0,01) et -33 % de 1re hospitalisation IC (P=0,001). V-HeFT I (1986, n=642 hommes) : mortalité à 2 ans -34 % vs placebo (P<0,028). V-HeFT II (1991, n=804) : inférieur à l'énalapril (mortalité à 2 ans 25 % vs 18 %, P=0,016). Méta-analyse Farag 2015 (7 ECR, n=2 626) : OR mortalité 0,72 vs placebo (P=0,02) mais 1,35 vs IEC (P=0,03). H-HeFT (2026, n=592 majorité blanche sous traitement moderne) : critère composite neutre (HR 0,90 ; IC 95 % 0,67–1,21 ; P=0,48 ; décès HR 0,72 [0,51–1,02]). Recommandé AHA/ACC 2022 (Classe 1A sous-groupe noir ; 2b si intolérance IEC/ARA2/ARNi). Zéro ECR longévité humaine.",
  "human_evidence_en": "A-HeFT (2004, n=1,050 self-identified Black NYHA III–IV HFrEF on pre-ARNi/SGLT2i therapy): halted early; mortality 6.2% vs 10.2% (HR 0.57; P=0.01), first HF hospitalization reduced 33% (P=0.001). V-HeFT I (1986, n=642 men): 2-year mortality -34% vs placebo (P<0.028). V-HeFT II (1991, n=804): inferior to enalapril (2-year mortality 25% vs 18%, P=0.016). Farag 2015 meta-analysis (7 RCTs, n=2,626): mortality OR 0.72 vs placebo (P=0.02) but OR 1.35 vs ACEi (P=0.03). H-HeFT (2026, n=592 predominantly White HFrEF on modern therapy): neutral primary composite (HR 0.90; 95% CI 0.67–1.21; P=0.48; death HR 0.72 [0.51–1.02]). 2022 AHA/ACC/HFSA: Class 1A in Black HFrEF; Class 2b for ACEi/ARB/ARNi intolerance. Zero human longevity RCTs.",
  "pk_liver_fr": "Absorption orale rapide (Tmax ~1 h pour les deux molécules) et fort effet de premier passage hépatique. Hydralazine : demi-vie terminale ~3–4 h, métabolisation hépatique polymorphe par la NAT2 (acétylation) et hydroxylation, élimination urinaire des métabolites. Selon la recommandation CPIC 2025, les métaboliseurs lents NAT2 présentent une exposition plasmatique accrue, majorant l'efficacité mais aussi le risque dose-dépendant de lupus induit et de neuropathie. ISDN : demi-vie ~2 h, transformé en métabolites actifs (isosorbide-2- et 5-mononitrate, demi-vie ~4–6 h) ; <1 % excrété inchangé dans les urines. Prudence en insuffisance hépatique ou rénale.",
  "pk_liver_en": "Rapid oral absorption (Tmax ~1 h for both agents) with extensive hepatic first-pass metabolism. Hydralazine: terminal half-life ~3–4 h, cleared via polymorphic hepatic NAT2 acetylation and hydroxylation with urinary metabolite excretion. Per the 2025 CPIC guideline, NAT2 poor metabolizers (slow acetylators) experience higher plasma exposure, amplifying both hemodynamic effect and dose-dependent risks (drug-induced lupus, neuritis). ISDN: terminal half-life ~2 h, converted to active isosorbide-2- and 5-mononitrate metabolites (~4–6 h half-life); <1% excreted unchanged in urine. Use caution in hepatic or renal impairment.",
  "pmids": [
    "15533851",
    "3520315",
    "2057035",
    "42978512",
    "26073215",
    "40974042",
    "35363499",
    "29263362"
  ],
  "refs": [
    {
      "label": "A-HeFT Trial — Taylor et al., N Engl J Med 2004 (PMID 15533851)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15533851/"
    },
    {
      "label": "H-HeFT Trial — Køber et al., Eur Heart J 2026 (PMID 42978512)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42978512/"
    },
    {
      "label": "V-HeFT I — Cohn et al., N Engl J Med 1986 (PMID 3520315)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3520315/"
    },
    {
      "label": "Meta-Analysis — Farag et al., Int J Cardiol 2015 (PMID 26073215)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26073215/"
    },
    {
      "label": "CPIC NAT2-Hydralazine Guideline 2025 (PMID 40974042)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40974042/"
    },
    {
      "label": "FDA BiDil Label (PDF, NDA 020727s010, 2019)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/020727s010lbl.pdf"
    }
  ]
}
```