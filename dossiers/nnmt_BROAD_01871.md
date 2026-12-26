# Primary Audit: Fosfosal (`BROAD_01871`) vs. Nicotinamide N-methyltransferase (NNMT)

## 1. Executive Verdict & Regimen Fit
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** *(unsuitable as `CHRONIC_DAILY_CANDIDATE` at anti-inflammatory salicylate doses due to nonlinear elimination, GI/bleeding/renal class liabilities, and rare idiosyncratic hepatotoxicity; additionally, oral administration fails to deliver intact fosfosal systemically).*
- **Key Bottleneck:** Fosfosal (`CAS 6064-83-1`, `CHEMBL287275`, PubChem `CID 3418`) is a rapidly hydrolyzed **oral prodrug of salicylic acid**. Because intact fosfosal is cleaved presystemically into salicylic acid (`PMID:2719746`, `PMID:30246144`), the docked aryl O-phosphate pharmacophore does not survive oral absorption. There is **zero experimental evidence** that either intact fosfosal or its circulating metabolite salicylic acid (`CHEMBL424`) inhibits human NNMT (`CHEMBL2346486`, UniProt `P40261`).

---

## 2. Structural Hypothesis & Target Novelty
- **Target:** Human Nicotinamide N-methyltransferase (NNMT; `CHEMBL2346486`, UniProt `P40261`, EC `2.1.1.1`, cytosolic `GO:0005737`/`GO:0005829`).
- **In Silico Profile:** Strong consensus docking (`-8.501 kcal/mol`; `conf1 = -8.523 kcal/mol`, `conf2 = -8.479 kcal/mol`), high scaffold novelty (`max_tanimoto = 0.1667`), and stable MD binding (`STABLE_BINDER`, `md_rmsd_mean_A = 1.316 Å`, `md_interaction_kcal = -17.38 kcal/mol`) with 13 contacts (5 polar) across `LEU164_A`, `ASP167_A`, `ALA168_A`, `ASP197_A`, `ALA198_A`, `SER201_A`, `TYR203_A`, `TYR204_A`, `SER213_A`, and `ALA247_A`.
- **PubMed & ChEMBL Novelty:** **0 PubMed articles** link fosfosal, salicylphosphate, or salicylic acid/salicylate to NNMT (`pubmed_novelty: []`), and **0 ChEMBL bioactivities** exist for `CHEMBL287275` (fosfosal) or `CHEMBL424` (salicylic acid) on `CHEMBL2346486`.

---

## 3. Pharmacology, Off-Targets & Prodrug Pharmacokinetics
- **Commercial / Regulatory Status:** `CAS 6064-83-1` (`O=C(O)c1ccccc1OP(=O)(O)O`, MW `218.10 g/mol`, `XLogP = 0`, `PSA = 104.06 Å²`, `QED = 0.6495`). Cataloged as `Launched` in BroadHub and `max_phase = 2.0` (`first_approval = None`) in ChEMBL (`CHEMBL287275`). Historically marketed in Spain under the brand **Disdolen** (also `UR-1521`, `NSC-46475`) as a water-soluble, non-acetylated salicylate analgesic/anti-inflammatory (`PMID:6794911`, `PMID:7012470`), it is **discontinued / absent from active AEMPS registries** and is neither FDA-approved nor OTC.
- **Oral Bioavailability (%F) & Unbound $C_{max}$ Mismatch:**
  - **Intact Fosfosal:** In rats (`100 mg/kg`) and dogs (`80 mg/kg`), IV fosfosal exhibits ultra-short plasma half-lives of `2.7 min` and `6.7 min`, respectively, and **after oral dosing only salicylic acid is detected in plasma** (`PMID:2719746`). Alkaline phosphatase rapidly hydrolyzes the phosphate ester (`PMID:30246144`). Thus, oral `%F` of **intact fosfosal is ~0%**, yielding negligible unbound plasma $C_{max}$ (`~0 µM`), and its di-anionic polarity (`XLogP = 0`, `PSA = 104.06 Å²`) further restricts passive membrane permeation into cytosolic NNMT (`P40261`).
  - **Active Metabolite (Salicylic Acid):** Oral fosfosal delivers complete absorption of the salicylate moiety (`PMID:2719746`). In humans (`PMID:3264273`, n=6; `PMID:2777424`, n=10 at `1,200 mg`), a `2,400 mg t.i.d.` regimen achieved salicylic acid $C_{max,ss} = 276\ \mu\text{g/mL}$ (`~2.0 mM`) and $C_{min,ss} = 184\ \mu\text{g/mL}$ (`~1.33 mM`), with saturable albumin binding ($f_u \approx 0.10\text{--}0.20$ at low doses, rising up to `~0.70` above `100 µg/mL` → unbound salicylate $C_{max} \sim 200\text{--}1,400\ \mu\text{M}$). However, salicylic acid lacks the phosphate group responsible for fosfosal's polar docking contacts and protein-domain selectivity (`PMID:21797253`, `PMID:32227557`).
- **Known ChEMBL Off-Targets (`CHEMBL287275`, 104 records; 0 curated mechanisms):**
  - `STAT5b` SH2 domain selective inhibitor over `STAT5a` via `Arg566` (`PMID:21797253`, `PMID:32227557`).
  - Weak micromolar PubChem qHTS hits: `USP2a` (`CHEMBL1293227`, Potency `3.98 µM` / `3,981.1 nM`), `KDM4E` (`CHEMBL1293226`, `14.1–28.2 µM`), `HPGD` (`CHEMBL1293255`, `22.4 µM`), `ALDH1A1` (`CHEMBL3577`, `37.7 µM`), `HSD17B4` (`CHEMBL4159`, `39.8 µM`), `Src` (`CHEMBL267`, `IC50 = 2,000 µM` / `2,000,000 nM`), plus `OATP1B1` (`CHEMBL1697668`, `68.7%` inhibition) and `OATP1B3` (`CHEMBL1743121`, `92.8%` inhibition).

---

## 4. Clinical Safety Assessment
- **Regulatory Flags:** ChEMBL reports `withdrawn_flag = False`, `black_box_warning = 0`, and `drug_warnings = []` (`CHEMBL287275`). `0` active ClinicalTrials.gov entries.
- **Hepatotoxicity (DILI) & Cytotoxicity:** Two published case reports document acute/toxic **fosfosal-induced hepatitis** (`PMID:8008964` [1994], `PMID:8465053` [1993]). In vitro CellTiter-Glo screens show colon cancer cell viability `IC50 = 20 µM` (`20,000 nM`) across 7 lines (`CHEMBL612545`).
- **Cardiotoxicity & Salicylate Class Risks:** No primary clinical hERG/Long-QT signal is established, and local GI tolerance is superior to aspirin (`PMID:2719746`, `PMID:6794911`). However, nonlinear salicylate accumulation at multi-gram regimens (`PMID:3264273`) carries class-wide bleeding/anticoagulant interaction, GI mucosal, and renal risks.

---

## 5. Required Validation Gates
1. **Biochemical NNMT Enzymatic Assay (`P40261`):** Test both **intact fosfosal** (`CHEMBL287275`) and **salicylic acid** (`CHEMBL424`) for human NNMT `IC50`/`Ki`.
2. **Cellular Target Engagement:** Verify whether extracellular fosfosal (without phosphatase hydrolysis) penetrates cells to inhibit cytosolic NNMT, or if a protected/non-hydrolyzable phosphonate analog is required.