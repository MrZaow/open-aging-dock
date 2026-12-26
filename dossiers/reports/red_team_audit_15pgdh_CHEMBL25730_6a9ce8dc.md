<!-- task_key=red_team_audit:15pgdh_CHEMBL25730 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: `15pgdh_CHEMBL25730` (`CHEMBL25730`)

## Verdict: `DOWNGRADE_RISK`
Do **not** allocate additional GPU MD compute to `CHEMBL25730`. The prior `PROMISING_NOVEL` assessment overstates experimental readiness, masks serious metabolic/DILI and PK liabilities inherent to its **N-benzyl-sulfisoxazole** scaffold, relies on an unverified `"Catalog"` procurement label, and misframes its `9,800 nM` ET-1 off-target potency without an established 15-PGDH IC50.

---

## 1. Critique of `prior_reason` & Structural / Binding-Site Risks

1. **NAD+ Cofactor-Pocket (`NAD302_A`) Vulnerability**:
   - Docking (`-9.782 kcal/mol`) and MD (`md_rmsd_mean_A = 2.821 Å`, already near the typical 3.0 Å stability ceiling) target the **`NAD302_A` cofactor site** rather than an allosteric or substrate-only pocket.
   - Intracellular NAD+/NADH pools (~0.3–1 mM combined) will strongly compete with a reversible cofactor-site binder, shifting cellular IC50 dramatically rightwards unless true biochemical $K_i$ is low nanomolar.
   - Binding to a conserved Rossmann-fold NAD+ pocket also introduces high off-target risk across short-chain dehydrogenases/reductases (SDRs) and oxidoreductases (e.g., `CBR1`, `11β-HSD1/2`, `3α-HSD`, `ALDH`, `GAPDH`).
2. **Misleading ET-1 "7–11× Attenuation" Claim**:
   - ChEMBL/PubChem confirm `CHEMBL25730` (PMID `8308857` [1994], PMID `7731020` [1995]; AIDs `66057`, `68661`, `66040`, `167576`) has rat vascular smooth muscle ETA receptor binding **`IC50 = 9,800 nM`** (`pChEMBL = 5.01`) and rabbit carotid artery functional **`Kb = 100,000 nM`** (`100 µM`).
   - Removing the naphthalene ring only attenuates ETA affinity relative to potent naphthalene BMS sulfonamides—**not** relative to 15-PGDH, where `CHEMBL25730` has **zero experimental activity data** (`0` records on `CHEMBL1293255`). If biochemical 15-PGDH IC50 lands in the typical unoptimized virtual-hit range (`1–10 µM`), the selectivity margin over ETA (`9.8 µM`) collapses to **~1×**, risking vasodilatory hypotension and reflex tachycardia.
3. **Scaffold Disconnect from Validated 15-PGDH Chemotypes**:
   - Potent ChEMBL 15-PGDH inhibitors (`CHEMBL590265` `IC50 = 31 nM`, `CHEMBL84603` `IC50 = 45 nM`, `CHEMBL599406` `IC50 = 51 nM`) and established tool/clinical scaffolds (`SW033291`, `MF-300`) bear no structural relationship to `N-(3,4-dimethylisoxazol-5-yl)benzenesulfonamides`.

---

## 2. PubMed Novelty & Procurement Reality Check (`"phase": "Catalog"`)

- **Novelty**: `pubmed_novelty` and `pubmed_pk_safety` are empty (`0` hits linking `CHEMBL25730` to 15-PGDH, aging, or PK), and `clinical_trials_count = 0`.
- **Vendor / CAS Access**: Despite `"phase": "Catalog"`, PubChem CID `10021240` (`4-Benzylamino-N-(3,4-dimethyl-5-isoxazolyl)benzenesulfonamide`, InChIKey `HADQVLLXWGMTEP-UHFFFAOYSA-N`) has **no CAS number** (`pubchem_cas: []`) and **no listed Chemical Vendors** (`PUGVIEW.NotFound`). It is a 30-year-old BMS SAR analog from 1994–1995 (closest active ChEMBL neighbor `CHEMBL30078` at `71.7%` similarity, `IC50 = 5,000 nM` on ET-1 receptor) and will likely require **custom synthesis** (e.g., N-benzylation of sulfisoxazole or sulfonylation + benzylamine coupling).

---

## 3. Oral %F, Unbound Plasma $C_{\text{max},u}$ vs IC50 Realism

- **Physicochemical Profile**: MW `357.44` (`C18H19N3O3S`), `alogp = 3.70` (`XLogP = 3.2`), PSA `84.23 Å²`, HBD `2`, HBA `5`, RTB `6`, QED `0.70`, Ro5 violations `0`.
- **Acidic Sulfonamide PPB & Metabolic Clearance Trap**:
  - PMID `7731020` explicitly establishes that this `N-(3,4-dimethyl-5-isoxazolyl)benzenesulfonamide` series requires a **sulfonamide NH $\text{p}K_a < 7$** (anionic at pH 7.4, like sulfisoxazole). Combining a negative charge at physiological pH with `alogp 3.70` drives **very high plasma protein binding (>95–99% PPB, $f_u \le 0.01\text{–}0.05$)**.
  - Even with favorable oral absorption (`%F ~ 30–50%`, total $C_{\text{max}} \sim 1\text{–}5\ \mu\text{M}$), unbound plasma exposure would be only **$C_{\text{max},u} \sim 10\text{–}250\ \text{nM}$**. Because intracellular NAD+ competition further elevates cellular IC50, `CHEMBL25730` cannot achieve meaningful in vivo 15-PGDH engagement unless its intrinsic potency is low-nanomolar ($\le 50\ \text{nM}$).
  - Simultaneously, the **secondary benzylamine (`-NH-CH2-Ph`)** is prone to rapid **CYP-mediated N-debenzylation**, degrading oral `%F` and half-life.

---

## 4. Safety, DILI, hERG, BBB & Chronic vs Pulse Pharmacology

- **DILI & Idiosyncratic Hypersensitivity (Critical Risk)**:
  - `CHEMBL25730` is structurally an **N-benzylated sulfisoxazole**. Metabolic CYP N-debenzylation releases **free sulfisoxazole** (`4-amino-N-(3,4-dimethylisoxazol-5-yl)benzenesulfonamide`), an aromatic amine sulfonamide antibiotic carrying well-documented risks of **bioactivation to reactive hydroxylamine/nitroso intermediates, idiosyncratic DILI, Stevens–Johnson syndrome/TEN, and hematologic toxicity**.
- **hERG**: Anionic/acidic sulfonamides lacking a basic amine typically carry **low hERG block risk** (`0` experimental records), though unverified in vitro.
- **BBB Penetration**: With `PSA = 84.23 Å²`, an ionized sulfonamide at pH 7.4 ($\text{p}K_a < 7$), and expected organic anion efflux, **CNS exposure should be minimal**—acceptable for peripheral sarcopenia/tissue regeneration, unsuitable if central target engagement is desired.
- **On-Target Pharmacology (Chronic vs Pulse Regimen)**:
  - 15-PGDH is a known **tumor suppressor** that catabolizes **PGE2** (frequently silenced in colorectal and lung cancers). Chronic continuous systemic 15-PGDH inhibition risks **tumor promotion in occult neoplasms, GI hyperproliferation, and PGE2-mediated pain/inflammatory sensitization**. Any future viable series requires **pulsed/intermittent dosing** (as pursued clinically for `MF-300`) and malignancy exclusion—making a long-acting or metabolically toxifying sulfonamide poorly suited.

---

## 5. Recommended Gating Actions Before Any Further Compute

1. **Halt GPU MD** on `CHEMBL25730` (do not spend further compute on an unvalidated `2.821 Å` RMSD cofactor-pocket pose with no vendor/CAS).
2. **If pursued experimentally via custom synthesis**, require a 3-assay go/no-go gate first:
   - Human recombinant 15-PGDH (`CHEMBL1293255`) IC50 at **physiological NAD+ (0.5 mM)** vs low NAD+ (threshold `< 200 nM`).
   - **Human hepatocyte stability & metabolite ID** (quantify N-debenzylation to sulfisoxazole) + **plasma $f_u$**.
   - **Counter-screen** against human ETA receptor binding and an **SDR/dehydrogenase selectivity panel** (`CBR1`, `11β-HSD1`, `GAPDH`).