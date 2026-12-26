<!-- task_key=red_team_audit:maob_CHEMBL116731 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `maob_CHEMBL116731` (MAO-B)

**Verdict:** `DOWNGRADE_RISK` — Do **not** allocate Tier 4 GPU MD compute on the current `PROMISING_NOVEL` rationale.

### 1. Audit of `prior_verdict` & `prior_reason`
The prior `PROMISING_NOVEL` classification relies on three flawed assumptions:

1. **Misinterpreted ChEMBL / PubChem "0 hits" & "0 off-targets":**
   - PubChem **CID `633102`** (`CHEMBL116731`, InChIKey `MTAUAWKHMHWPLS-UHFFFAOYSA-N`) is **not** a clean, counter-screened molecule. Its 3 PubChem BioAssays (**`AID 135286`**, **`AID 140695`**, **`AID 140698`**) are all *in vivo* subcutaneous *Plasmodium berghei* antimalarial mouse studies (640, 160, and 40 mg/kg SC; outcome `Unspecified`) extracted from **PMID `1404226`** (Kesten et al., *J Med Chem* 1992).
   - There are **zero** experimental biochemical assays in PubChem for MAO-B, MAO-A, hERG, CYPs, Ames, or mammalian targets (`chembl_error` timed out in both pre-fetch and follow-up lookups). Absence of target data was misread as clean selectivity.
2. **Wrong Tautomer & Unresolved Stereocenter in Docking (`-12.75 kcal/mol`):**
   - The queued SMILES (`O=C1CC(c2ccc(C(F)(F)F)cc2)Cc2nc3ccc(F)cc3c(O)c21`) represents the **9-hydroxy-acridin-1-one (enol/aza-enol)** tautomer.
   - PubChem canonicalizes CID `633102` as **`7-fluoro-3-[4-(trifluoromethyl)phenyl]-2,3,4,10-tetrahydroacridine-1,9-dione`** (`N10-H`, `C9=O` 1,9-dione tautomer). Tautomer flipping reverses the H-bond donor/acceptor geometry at N10 and C9=O, undermining the claimed `FAD600 / CYS172 / GLN206 / ILE199` docking pose.
   - Position C3 (`4-(trifluoromethyl)phenyl`) is **chiral with unspecified stereochemistry** (racemate).
3. **PubMed Novelty Check:**
   - **Compound-specific MAO-B novelty:** Verified **0 PubMed hits** for `MTAUAWKHMHWPLS-UHFFFAOYSA-N` and `acridinedione AND (MAO OR monoamine oxidase)`.
   - **Scaffold novelty:** **Low.** `CHEMBL116731` is the **7-fluoro, N10-H** analog of **floxacrine** (`7-chloro-10-hydroxy-3-(4-trifluoromethylphenyl)-3,4-dihydroacridine-1,9(2H,10H)-dione`; **PMID `117747`**) and part of the **dihydroacridinedione** antimalarial series (WR 243251, **PMID `7986005`**; **PMID `1404226`**).

---

### 2. Oral %F, Unbound Plasma $C_{\max}$ vs $\text{IC}_{50}$ Realism & PK
- **PubChem Computed Properties (CID `633102`):** MW **375.3 g/mol**, XLogP3 **3.3**, TPSA **46.2 Å²**, HBD **1**, HBA **7**, Rotatable Bonds **1**.
- **Solubility & Absorption Bottleneck:** While lipophilicity (`XLogP3 = 3.3`) and MW look drug-like on paper, 3-aryl-3,4-dihydro-1,9(2H,10H)-acridinediones exhibit notoriously **poor aqueous solubility** driven by planar tricyclic $\pi$-stacking and intermolecular `N10-H···O=C` crystal packing. In **PMID `1404226`**, compounds in this series were dosed **subcutaneously** in mice (40–640 mg/kg) and required basic **1-[(alkylamino)alkylene]imino** solubilizing chains to improve utility—modifications that would alter MAO-B pocket complementarity and add hERG risk.
- **Unbound $C_{\max}$ vs $\text{IC}_{50}$:** With no measured MAO-B $\text{IC}_{50}$, dissolution-limited oral %F and high plasma protein binding expected from the fluoro-acridinedione + $p\text{-CF}_3$-phenyl motif make achieving therapeutic unbound brain/plasma exposure ($C_{u,\max} \ge \text{IC}_{50}$) via oral dosing speculative.
- **BBB Penetration:** `TPSA = 46.2 Å²`, `MW = 375.3`, `HBD = 1`, and `XLogP3 = 3.3` favor **passive BBB permeability**, which is relevant for CNS MAO-B but simultaneously increases CNS exposure to off-target mitochondrial toxicity.

---

### 3. Chronic vs Pulse Regimen Safety Liabilities
For a chronic aging/neuroprotective MAO-B indication, the dihydroacridinedione class poses high safety barriers:
- **Mitochondrial Cytochrome $bc_1$ (Complex III) Toxicity:** Dihydroacridinediones (floxacrine class) inhibit the **cytochrome $bc_1$ complex ($Q_o$ site)**. Off-target inhibition of mammalian Complex III poses unacceptable **mitochondrial, hepatic (DILI), and systemic toxicity** under chronic daily dosing. Historically, floxacrine caused a **hemorrhagic syndrome** at its 40 mg/kg/day MTD in rhesus monkeys (**PMID `117747`**) and suffered from class-associated vascular toxicity (periarteritis) and rapid resistance.
- **Genotoxicity / Ames & DNA Intercalation:** The planar tricyclic acridinedione scaffold carries an unmitigated **DNA intercalation / Ames mutagenicity** liability (already flagged as unchecked).
- **hERG & On-Target MAO-A/B Selectivity:** No MAO-B vs **MAO-A** selectivity data exist; MAO-A inhibition risks tyramine pressor crises ("cheese effect") and serotonergic interactions. Lipophilic tricyclic fluorocarbons also warrant hERG screening.

---

### 4. CAS & Vendor Access
- **CAS Number:** **None indexed** in PubChem for CID `633102`.
- **Commercial Availability:** Despite `phase: "Catalog"`, PubChem Substance categories list only **ChEMBL** (`CHEMBL116731`), **Nikkaji** (`J509.843B`), and **Legacy Depositors** (**ChemSpider `549649`**, **ABI Chem `AC1LCMCT`**). Active verified off-the-shelf vendor stock is **unconfirmed**; physical testing will likely require **custom synthesis** and **chiral resolution** of the C3 racemate.

---

### 5. Decision & Re-Entry Gating (If Not Abandoned)
1. **Do not run GPU MD** on the current `9-OH` tautomer / racemate.
2. If the team still wishes to salvage this scaffold, require:
   - Re-docking of both **(R)** and **(S)** enantiomers in the canonical **1,9-dione (`N10-H`)** tautomer;
   - Verified vendor/synthetic access;
   - Mandatory experimental **MAO-B / MAO-A $\text{IC}_{50}$**, **mammalian mitochondrial Complex III / HepG2 cytotoxicity**, **kinetic aqueous solubility**, and **Ames** counter-screens before any MD or *in vivo* spend.