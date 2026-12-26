<!-- task_key=red_team_audit:15pgdh_AI_DES_da3af841 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: `15pgdh_AI_DES_da3af841` (`DESNAPHTYL-AMIDE-ACID`)

**Verdict:** `NEEDS_COUNTER_SCREEN` (Hold GPU MD & challenge `PROMISING_NOVEL` prior rating)  
**SMILES:** `O=C(NC1CCN(c2cccc(C(F)(F)F)c2)C1)c1ccc(C(=O)O)cc1`  
**Formula / MW:** `C19H17F3N2O3` / `378.35 g/mol` (calculated)

---

## 1. Critical Challenge to `prior_verdict` & `prior_reason`
The prior `PROMISING_NOVEL` rating (`-9.756 kcal/mol` consensus docking to `NAD302_A`) has three structural and computational gaps that invalidate proceeding directly to GPU MD as currently parameterized:

1. **Scaffold Misannotation:** `prior_reason` describes a *"piperidine-terephthalamide acid"*, whereas the SMILES `NC1CCN(...)C1` is a **5-membered pyrrolidine ring** (3-aminopyrrolidine core), not a 6-membered piperidine. Moreover, the `c1ccc(C(=O)O)cc1` moiety carries one amide and one carboxylic acid, making it a **terephthalamic mono-amide acid**, not a bis-amide terephthalamide.
2. **Unspecified Stereocenter (Racemate):** C3 of the pyrrolidine ring (`NC1CCN(...)C1`) is a chiral center with no stereochemical specification (`@`/`@@`). Because 15-PGDH active-site binding near the `NAD+` cofactor is stereosensitive, docking/running MD on a racemic or arbitrary enantiomer risks wasted GPU compute and at least a 2-fold potency dilution. Both `(R)` and `(S)` enantiomers must be explicitly enumerated before MD.
3. **Static Docking Without MD or Potency Calibration:** `md_verdict` and `md_rmsd_mean_A` are `null`. Recent 15-PGDH lead-optimization benchmarking (`PMID 42894262`) demonstrated that standard docking scores and ML affinity predictors frequently fail to rank-order novel 15-PGDH chemotypes outside published training series. Known functional tool inhibitors (e.g., **SW033291**, `Ki ≈ 0.1 nM`) require tight-binding sub-nanomolar potency (`-9.756 kcal/mol` docking alone does not guarantee sub-µM inhibition, especially after stripping a hydrophobic bicyclic/naphthyl anchor as implied by `DESNAPHTYL-AMIDE-ACID`).

---

## 2. Novelty, Literature & Vendor / CAS Access
- **Chemical Novelty:** Confirmed high novelty. Pre-fetched PubChem lookup returned `404 PUGREST.NotFound`; direct PUGREST `/cids/JSON` returned `CID: [0]`, and ChEMBL returned **0 molecules at ≥70% similarity**. Pre-fetched `pubmed_novelty`, `pubmed_pk_safety`, and `clinical_trials_count` are all `0` / empty.
- **Literature Context (EuropePMC):** 15-PGDH ("gerozyme") inhibition is actively investigated for musculoskeletal aging/sarcopenia (`PMID 43176735`, `PMID 43017731`) and neuroprotection (`PMID 42398271`), but **no literature precedent** exists for this specific `m-CF3-phenyl-pyrrolidine` terephthalamic acid.
- **CAS & Synthetic / Vendor Access:** No verified CAS number or off-the-shelf catalog vendor entry exists (`CID 0`). However, synthetic tractability is straightforward (2–3 steps via Buchwald-Hartwig coupling of `1-bromo-3-(trifluoromethyl)benzene` with protected `(R)`- or `(S)-3-aminopyrrolidine`, amide coupling with `4-(methoxycarbonyl)benzoic acid`, and ester hydrolysis), making CRO/on-demand synthesis feasible once enantiomer preference is verified.

---

## 3. Oral %F, Unbound Plasma `Cmax` vs `IC50` & BBB Realism
Although Ro5-compliant (`MW 378.35`, `HBD 2`, `RotBonds 5`), the terminal carboxylic acid (`pKa ~3.8–4.2`, >99% anionic at pH 7.4) creates major PK hurdles for an **intracellular cytosolic enzyme**:
- **Permeability & Biochemical-to-Cellular Drop-off:** Anionic benzoates exhibit attenuated passive membrane diffusion (`Papp`) unless actively taken up (e.g., OATP/OAT). Even if biochemical 15-PGDH `IC50` is potent, cellular `IC50` in skeletal muscle myocytes or primary tissues can drop 10–100×.
- **High PPB & Unbound `Cmax,u` Ceiling:** Lipophilic `m-CF3-aryl` carboxylic acids structurally resemble fenamate NSAIDs and typically exhibit high serum albumin binding (`fu < 0.01–0.03`). Achieving `Cmax,u / cellular IC50 ≥ 3–10` via oral dosing will likely fail unless intrinsic potency is single-digit nanomolar or sub-nanomolar.
- **BBB Penetration:** Expected to be **very low (`Kp,uu < 0.1`)** due to ionized carboxylate charge at physiological pH and likely efflux (P-gp/MRP). This is **favorable** for peripheral indications (sarcopenia/osteoarthritis, avoiding CNS PGE2 fever/hyperalgesia) but **disqualifying** for CNS indications (`PMID 42398271`).

---

## 4. Safety, Counter-Screen Priorities & Chronic vs Pulse Regimen
- **Critical Functional Counter-Screen — Fenamate / COX-1/2 Paradox:** PubChem 2D similarity (≥80%) identified **flufenamic acid (`CID 3371`, `2-[3-(trifluoromethyl)anilino]benzoic acid`)** as the top structural neighbor, alongside `m-CF3-phenyl` benzoic acid rhodanines (`CID 504670`, `CID 1554208`). Because `DESNAPHTYL-AMIDE-ACID` shares both the `m-CF3-aniline` and benzoic acid motifs, it risks off-target **COX-1/COX-2 inhibition**—which would **block PGE2 biosynthesis** and directly antagonize 15-PGDH inhibition while adding GI/renal NSAID toxicity.
- **DILI & Metabolic Liabilities:**
  1. *Acyl glucuronidation:* The benzoic acid (`-Ar-COOH`) is subject to Phase II UGT conjugation; reactive acyl glucuronide migration must be evaluated in hepatocyte stability/GSH-trapping assays.
  2. *Arylamine bioactivation:* The `N-(m-CF3-phenyl)pyrrolidine` aniline nitrogen has an unsubstituted *para* position on the phenyl ring, creating a potential CYP oxidative bioactivation/quinone-imine alert.
- **hERG Risk:** Expected to be **low** (`IC50 > 30 µM`) because the molecule lacks a basic aliphatic amine (the pyrrolidine N is an aniline-like arylamine, `pKa < 3`) and carries a net negative charge at pH 7.4. Verify at 10–30 µM alongside broader ion-channel screening given fenamate-class TRP/channel activity.
- **On-Target Pharmacology & Regimen (Chronic vs Pulse):** 15-PGDH (`HPGD`) is a physiological **tumor suppressor in the colon**, and sustained PGE2 elevation drives epithelial proliferation, EMT, and colorectal tumorigenesis/metastasis (`PMID 41465616`) as well as EP1–EP4 mediated hyperalgesia, fever, and edema. Consequently, **chronic daily systemic dosing is unsafe**; development should restrict exposure to **intermittent / pulse regenerative regimens** (e.g., short 5–7 day pulses analogous to SW033291 preclinical repair schedules).

---

## 5. Mandatory Pre-MD & Pre-Synthesis Gate
1. **Correct SMILES metadata & resolve stereochemistry:** Run independent docking + ≥100 ns MD on both `(R)` and `(S)` pyrrolidine enantiomers bound to `15-PGDH + NAD+` (plus FEP/RBFE calibration vs SW033291).
2. **COX-1 / COX-2 & Intracellular PGE2 Counter-Screen:** Confirm >100-fold selectivity over COX-1/2 and verify net cellular PGE2 elevation (not depletion).
3. **ADME / Safety Panel:** Biochemical vs cellular `IC50`, Caco-2 `Papp` (A→B/B→A), plasma `fu`, hepatocyte acyl-glucuronidation/DILI stability, and hERG at 10–30 µM.