# Tier 1 Primary Audit: CC-401 (`maob_BROAD_00944`) vs. Monoamine Oxidase B (`CHEMBL2039`)

## 1. Executive Summary & Audit Verdict
- **Overall Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for `CHRONIC_DAILY_CANDIDATE` aging prophylaxis; not viable as `INTERMITTENT_PULSE_ONLY` for reversible MAO-B target occupancy)
- **Rationale:** CC-401 (`CHEMBL1614713`, PubChem CID `10430360`) exhibits strong *in silico* docking to MAO-B (`-11.393 kcal/mol`) and high structural novelty (`max_tanimoto = 0.2133`), with zero prior literature linking it to MAO-B. However, it has **never been assayed against MAO-B** experimentally, its sole human clinical trial (`NCT00126893`, Phase 1 AML) was **terminated** without published human PK or safety data, and proteome-wide profiling shows **single-digit nanomolar multi-kinase polypharmacology** (`DYRK1A` `Kd = 3.3 nM`, `CLK1` `Kd = 6.0 nM`, `JNK1` `Ki = 25 nM`, `PKD2` `Kd = 56 nM`), precluding safe chronic systemic exposure without experimental selectivity and human PK validation.

---

## 2. Compound Identity, Physicochemistry & Commercial Status
| Field | Verified Value |
| :--- | :--- |
| **Name / ID** | CC-401 (`BROAD_00944`, `CHEMBL1614713`, PubChem CID `10430360`) |
| **CAS Numbers** | `862832-38-0` (free base), `395104-30-0` |
| **UNII / InChIKey** | `NOE38VQA1W` / `XDJCLCLBSGGNKS-UHFFFAOYSA-N` |
| **SMILES** | `c1cc(OCCN2CCCCC2)cc(-c2n[nH]c3ccc(-c4nnc[nH]4)cc23)c1` |
| **Properties** | MW `388.5`, XLogP `3.8`, TPSA `82.7 Å²`, HBD `2`, HBA `5`, Rotatable bonds `6`, QED `0.5237` |
| **Availability** | **Research chemical only** (Cayman Chemical, Axon Medchem, InVivoChem); **not approved / not OTC** |

---

## 3. Target Novelty & In Silico Binding Assessment (`CHEMBL2039`)
- **Literature Novelty:** `0` PubMed hits for CC-401 + MAO-B (`pubmed_novelty = []`), and `0` MAO-A/MAO-B bioassays across `649` PubChem BioAssay records for CID `10430360`. Unlike the DYRK1A inhibitor harmine (which has known MAO cross-reactivity, `PMID:42766004`), CC-401 lacks published MAO-B validation.
- **Docking & Pose:** Consensus score `-11.393 kcal/mol` (`conf1 = -11.201`, `conf2 = -11.586 kcal/mol`), `15` contacts (`2` polar) engaging canonical MAO-B substrate/entrance-cavity residues (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `PRO104_A`).
- **Structural Note:** CC-401 lacks a covalent warhead (e.g., propargylamine), implying any real MAO-B inhibition would be **reversible** and require sustained unbound plasma/brain exposure. MD validation is pending (`md_verdict = null`).

---

## 4. ChEMBL / PubChem Pharmacology & Off-Target Burden
CC-401 is a potent, ATP-competitive multi-kinase inhibitor originally developed by Celgene as a pan-JNK inhibitor (`PMID:32038782`, `PMID:17202416`), subsequently shown to inhibit DYRK1A/B (`PMID:29514186`) and numerous off-target kinases at nanomolar concentrations:
- **DYRK / CLK Family (`PMID:36876904`):** `DYRK1A` (`UniProt:Q13627`) `Kd = 3.312 nM`, `IC50 = 50.4–166.5 nM` (also Kinobeads `Kd = 161 nM`, `PMID:29191878`); `CLK1` (`P49759`) `Kd = 5.966 nM`, `IC50 = 441.1 nM`; `CLK4` (`Q9HAZ1`) `IC50 = 154 nM`; `DYRK1B` (`Q9Y463`) `IC50 = 218.2–249.8 nM`.
- **JNK Family:** `JNK1` (`P45983`) `Ki = 25 nM` (`PMID:39303278`; pan-JNK `Ki = 25–50 nM`); Kinobeads `Kd = 340 nM` (`JNK2`/`P45984`), `636 nM` (`JNK1`), `3.243 µM` (`JNK3`/`P53779`) (`PMID:29191878`).
- **Additional Kinobeads / Kinase Hits (`PMID:29191878`, `PMID:28351607`):** `PKD2` (`Q9BZL6`) `Kd = 56 nM`; `PKD3` (`O94806`) `Kd = 90 nM`; `CK1γ3` (`Q9Y6M4`) `Kd = 97 nM`; `CK1γ2` (`P78368`) `Kd = 105 nM`; `MELK` (`Q14680`) `Kd = 217 nM` (`IC50 = 340 nM`); `CK1γ1` (`Q9HCP0`) `Kd = 282 nM`; `CK1ε` (`P49674`) `Kd = 285 nM`; `CK1δ` (`P48730`) `Kd = 287 nM`.
- **CYP Profiling (PubChem qHTS):** Weak antagonism of `CYP3A4` (`13.45 µM`, AID `1645841`), `CYP2D6` (`15.09 µM`, AID `1645840`), and `CYP3A7` (`19.00 µM`, AID `1963596`); inactive at `CYP2C9` (AID `1645842`).

---

## 5. Human PK, Bioavailability & Exposure vs. Affinity
- **Human Clinical PK:** **Unpublished / Missing.** Celgene's Phase 1 dose-escalation study (`NCT00126893`, `n = 36`, refractory AML, Oct 2005–Sep 2006) was **TERMINATED**; neither oral `%F`, clinical dose, nor human unbound `Cmax` was published.
- **Preclinical Mouse PK (30 mg/kg PO, vendor/preclinical data):** Oral `%F ≈ 40%`, `Tmax ≈ 1 h`, total `Cmax ≈ 2.1 µg/mL` (`≈ 5.4 µM`), `t1/2 ≈ 2.5 h`, primarily CYP-oxidized with ~70% urinary metabolite excretion within 24 h. Unbound plasma fraction (`fu,p`) and BBB penetration (`Kp,uu`) are unreported.
- **PK/PD Margin:** Even if human free plasma levels reach ~10–100 nM, CC-401 will strongly engage `DYRK1A`, `CLK1`, `JNK1/2`, `PKD2/3`, and `CK1` isoforms before any unverified MAO-B target occupancy is achieved.

---

## 6. Clinical Safety & Regimen Classification
- **Clinical Trial Status:** `NCT00126893` **TERMINATED** in Phase 1 (`whyStopped` undisclosed; development discontinued). While related JNK inhibitor CC-930 was later halted for hepatotoxicity/transaminase elevation, CC-401-specific human DILI/MTD data remain unpublished.
- **Preclinical / In Vitro Safety:** Mouse oral `LD50 = 350 mg/kg`, IP `LD50 = 180 mg/kg`; 28-day PO `30 mg/kg/day` was tolerated in mice, though high-dose acute body weight loss was noted (`PMID:29514186`). General qHTS cytotoxicity (`PMID:31498718`, AID `1296008`) was inactive/inconclusive, with antiproliferative activity in multiple myeloma/sarcoma lines at `5.26–23.49 µM` (`PMID:37356470`).
- **Missing Cardiac / Safety Data:** **No hERG patch-clamp `IC50`** is reported in ChEMBL/PubChem; the basic piperidinylethoxy moiety (`XLogP 3.8`) represents an uncharacterized hERG risk flag.
- **Regimen Decision:** Classified as **`REJECTED_CLINICAL_SAFETY`** for chronic daily aging/MAO-B prophylaxis (nanomolar pan-kinase inhibition of cell-cycle, mitotic, and stress pathways + terminated Phase 1 development + absent human PK/hERG data). Any further consideration requires: (1) recombinant human MAO-B `IC50`/`Ki` assay, (2) hERG patch-clamp `IC50`, and (3) unbound human/rodent brain PK (`Kp,uu`).