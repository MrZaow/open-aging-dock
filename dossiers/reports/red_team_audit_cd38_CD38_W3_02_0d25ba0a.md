<!-- task_key=red_team_audit:cd38_CD38_W3_02 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini) -->

# Red-Team Audit Report: `cd38_CD38_W3_02` (`CD38_W3_02`)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CD38_W3_02` (`phthalazin-1(2H)-one · 78c scaffold-hop`)  
**Canonical SMILES:** `COCCO[C@H]1CC[C@H](Nc2n[nH]c(=O)c3c(C)cc(-c4cncs4)cc23)CC1`  
**Prior Verdict:** `PROMISING_NOVEL`  
**Red-Team Verdict:** **`NEEDS_COUNTER_SCREEN`**

---

## 1. Executive Summary
Independent verification confirms `CD38_W3_02` is genuinely novel (`0` ChEMBL structures `>= 70%` Tanimoto; `PubChem CID = 0`) and represents a rational `78c` (`CHEMBL3426035`, human CD38 `IC50 = 10.0 nM`, `Ki = 0.7 nM`, PMID `25828863`) core scaffold-hop—corroborated by the *N*-desmethyl `78c` analog `CHEMBL3426033` (`IC50 = 3.9 nM` human / `0.62 nM` mouse CD38). However, **four technical and pharmacological risks** prevent confirming `PROMISING_NOVEL` without targeted counter-screening:
1. **PARP1/2 & Tankyrase off-target hypothesis:** Swapping `78c`'s *N*-methyl quinolinone for an unsubstituted `phthalazin-1(2H)-one` (`-NH-C(=O)-`) introduces the canonical nicotinamide-mimetic hinge warhead of clinical PARP1/2 inhibitors (e.g., olaparib `CHEMBL521686`: `PARP1 IC50 = 5.0 nM`, `PARP2 = 1.0 nM`, PMID `18800822`) and tankyrase fragments (`CHEMBL2381525`).
2. **Vina vs. Boltz-2/MD divergence & tautomerism:** Vina consensus (`-9.698 kcal/mol`) falls `0.782 kcal/mol` short of CD38's `-10.48 kcal/mol` cutoff, and `phthalazin-1(2H)-one` / `1-hydroxyphthalazine` tautomerism could alter `GLU226` H-bonding.
3. **Permeability (`MDCK`) trade-off:** Adding a second ring N + NH (as in quinazolinone `CHEMBL3426059`, `PSA = 78.27 Å²`) dropped MDCK permeability 6.5-fold (`195 -> 30 nm/s`, PMID `25828863`).
4. **Unchanged peripheral liabilities & FTO proximity:** Retains `78c`'s exact `trans-4-(2-methoxyethoxy)cyclohexylamino` and `5-thiazolyl` substituents (short IV `T1/2 = 0.46 hr` / PO `1.3 hr` in `78c`, plus GSK patent estate proximity).

---

## 2. ChEMBL Novelty & Exact `78c` / `MK-0159` Lineage Comparison

| ChEMBL ID | Similarity to `CD38_W3_02` | Core Modification | Human CD38 (`CHEMBL4660`) | Mouse CD38 (`CHEMBL3425388`) | Key ADME / Notes (Verified) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **`CHEMBL3426033`** | `66.2%` | *N*-H quinolinone (des-Me `78c`) | **`IC50 = 3.9 nM`** | **`IC50 = 0.62 nM`** | `ALogP = 4.35`, `PSA = 76.24 Å²` (PMID `25828863`) |
| **`CHEMBL3426035` (`78c`)** | `63.0%` | *N*-Me quinolinone | **`IC50 = 10.0 nM`**, `Ki = 0.7 nM` | `IC50 = 1.6 nM` | MDCK `195 nm/s`, Sol `>= 323 µM`, `F = 46%`, IV `T1/2 = 0.46 hr`, PO `1.3 hr` (PMID `25828863`) |
| **`CHEMBL3426059`** | `59.5%` | *N*-Me quinazolinone | `IC50 = 64.0 nM` | `IC50 = 8.0 nM` | `ALogP = 3.44`, `PSA = 78.27 Å²`, **MDCK `30 nm/s`** (6.5x drop vs `78c`, PMID `25828863`) |
| **`CHEMBL5207157` (`MK-0159`)** | `51.9%` | Indole-carboxamide | `IC50 = 54.0 nM` | — | Mouse PO `AUC = 6,985 ng·h/mL` at `3 mg/kg` (PMID `35762533`) |

- **Takeaway:** `CHEMBL3426033` (`IC50 = 3.9 nM`) proves that removing the `N`-Me group on the lactam can actually *improve* CD38 potency ~2.5-fold over `78c`, supporting the `NH`-lactam design hypothesis. However, introducing the extra `N2` atom in the phthalazinone lowers lipophilicity (`cLogP 3.74`) at the potential cost of reduced passive MDCK permeability (as seen in `CHEMBL3426059`, `30 nm/s`).

---

## 3. Critical Off-Target Challenge: Phthalazin-1(2H)-one & PARP1/2 / Tankyrases
- **Olaparib (`CHEMBL521686`, `4-[...]-2H-phthalazin-1-one`):** In `CHEMBL1140140` (PMID `18800822`), the `2H-phthalazin-1-one` lactam (`-NH-C(=O)-` + `N=`) anchors into the nicotinamide pocket of **`PARP1` (`CHEMBL3105`, `IC50 = 5.0 nM`)** and **`PARP2` (`CHEMBL5366`, `IC50 = 1.0 nM`)**, with weaker **`TNKS1` (`CHEMBL6164`, `IC50 = 1,500 nM`)**.
- **Fragment & Kinase Precedents:** Even simple `4-chlorophthalazin-1(2H)-one` (`CHEMBL2381525`) binds **`TNKS2` (`CHEMBL6154`, `ΔTm = +1.3 °C`, `CHEMBL2380224`)**, while `4-aminophthalazin-1(2H)-one` (`CHEMBL2348724`) shows `DYRK1A` inhibition (`IC50 = 4,100 nM`) and cell growth inhibition (`SF-295 6.06 µM`, `HL-60 8.87 µM`, `CHEMBL2346615`).
- **Aging Relevance:** Inhibiting `PARP1/2` impairs base-excision DNA repair—counterproductive for a longevity CD38 program—so `CD38_W3_02` **must** be counter-screened against `PARP1`, `PARP2`, and `TNKS1/2`.

---

## 4. Stereochemistry, Tautomerism & Structural Verification
- **Stereochemistry:** `[C@H]1CC[C@H]` defines the achiral *trans*-1,4-disubstituted cyclohexyl geometric isomer (mirror plane through C1–C4; no optical enantiomers, though *trans*/*cis* diastereomer purity must be controlled in synthesis).
- **Tautomerism & Scoring Discrepancy:** `phthalazin-1(2H)-one` can tautomerize to `1-hydroxyphthalazine`, inverting H-bond donor/acceptor geometry at `GLU226`. This may partly explain why rigid-receptor AutoDock Vina scores `-9.698 kcal/mol` (`0.782 kcal/mol` above CD38's `-10.48 kcal/mol` cutoff) despite strong Boltz-2 (`63.3%`, `GLU226` `2.16 Å`) and 5 ns explicit-water MD (`STABLE_EXPLICIT`, `RMSD = 2.368 Å`).

---

## 5. Required Counter-Screens Before Advancement
1. **Primary validation:** Human & mouse recombinant CD38 NAD⁺ hydrolase `IC50` (benchmarking head-to-head vs. `78c`).
2. **PARP / ADP-ribosyltransferase selectivity:** `PARP1`, `PARP2`, and `TNKS1/2` enzymatic `IC50` at `10 µM` (and `1 µM`).
3. **ADME / PK:** `MDCK` passive permeability (verifying it does not drop to `30 nm/s` like `CHEMBL3426059`), mouse/human hepatocyte `CL` (monitoring `5-thiazolyl` metabolism), and `hERG`.