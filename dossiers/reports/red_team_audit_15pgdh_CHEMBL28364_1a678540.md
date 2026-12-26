<!-- task_key=red_team_audit:15pgdh_CHEMBL28364 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `15pgdh_CHEMBL28364` (`CHEMBL28364`)

### 1. Challenge to Prior Verdict (`PROMISING_NOVEL`)
The prior rationale classifies `CHEMBL28364` (free carboxylic acid of ethyl ester `CHEMBL31984`) as `PROMISING_NOVEL` binding 15-PGDH (`-10.168 kcal/mol`, MD RMSD `1.581 Å`, QED `0.72`, PAINS `0`) **"without toxicity."** Independent verification refutes both the clean-novelty and zero-toxicity assumptions:

- **Legacy Medicinal Chemistry Identity (`PMID: 6604816`)**: Although `chembl_total_nM_records = 0` for human protein targets, `CHEMBL28364` (`CAS 61439-49-4`, PubChem `CID 13079670`, `4-{[([1,1'-biphenyl]-4-yl)methyl]amino}benzoic acid`) is not an uncharacterized novel hit. It was published in *J. Med. Chem.* (1983, `CHEMBL1122501`, `PMID: 6604816`) as an **(aralkylamino)benzoic acid analogue of cetaben** tested in vivo in `Rattus norvegicus` (`CHEMBL376`, 6 dietary assays, 42–98%) and weakly against `SOAT1` (`CHEMBL285`, 7% inhibition; ethyl ester `CHEMBL31984` showed 19% inhibition).
- **Zero Experimental 15-PGDH Data**: Neither `CHEMBL28364` nor `CHEMBL31984` has any reported biochemical IC50 or cellular PGE2 readout against 15-PGDH. Spending additional GPU MD compute before confirming sub-micromolar biochemical potency is premature.

---

### 2. Pharmacokinetics, Oral %F, Unbound Cmax vs IC50 Realism & BBB
- **Physicochemical Profile**: `MW 303.36` (`303.4`), `XLogP 4.6` (`ALogP 4.66`), `TPSA 49.33 Å²`, `HBD 2`, `HBA 2`, `3` aromatic rings (biphenyl + aminobenzoate), `5` rotatable bonds, `0` Ro5 violations.
- **Oral %F & Unbound Exposure**: As a lipophilic (`XLogP 4.6`) biphenyl-aminobenzoic acid (anionic carboxylate at pH 7.4), `CHEMBL28364` is expected to suffer from **low kinetic/thermodynamic aqueous solubility** at acidic gastric pH, **very high plasma protein binding (>99% albumin binding)**, and active hepatic uptake (OATP) plus Phase II glucuronidation. Even if total oral absorption appears moderate, **unbound plasma $C_{\max,u}$** will be sharply compressed, making sustained systemic IC50 coverage difficult without escalating total hepatic load.
- **BBB Penetration**: An ionized carboxylate at pH 7.4 with `ALogP 4.66` and high PPB typically exhibits **low brain-to-plasma ($K_{p,uu}$) partitioning**. This limits CNS prostaglandin perturbation (favorable for peripheral-only targets) but precludes CNS indications.

---

### 3. Safety, Regimen & Off-Target Liabilities (Chronic vs. Pulse)
1. **DILI & Peroxisome Proliferation Class Risk**:
   - **Cetaben Analogues**: Cetaben and related *(alkyl/aralkylamino)benzoic acids* are documented **atypical (PPARα-independent) peroxisome proliferators** (`PMID: 8005353`, `PMID: 8117320`, `PMID: 8620053`, `PMID: 11455450`, `PMID: 11455451`), inducing peroxisomal enzymes (palmitoyl-CoA oxidase, D-amino acid oxidase) and hepatocellular/organelle morphological changes in rat (`MH1C1`) and human (`HepG2`) hepatoma models.
   - **Acyl Glucuronidation & Secondary Amine Metabolism**: The *4-aminobenzoic acid* carboxylate is prone to UGT-mediated **acyl glucuronide** formation (a classic reactive-metabolite DILI alert via covalent protein adduction), alongside potential CYP oxidative *N*-debenzylation liberating *p*-aminobenzoic acid and biphenyl-4-carboxaldehyde/acid.
2. **On-Target 15-PGDH Primary Pharmacology (Chronic vs. Pulse Dosing)**:
   - 15-PGDH catabolizes $\text{PGE}_2$ and acts as a **tumor suppressor** in colonic/GI epithelia. Whereas acute **pulse dosing** (as studied with tool inhibitor `SW033291` for hematopoietic or injury recovery) captures transient regenerative/antifibrotic $\text{PGE}_2$ signaling, **chronic systemic dosing** raises documented risks of **colorectal carcinogenesis, epithelial hyperproliferation, EMT/metastasis promotion, and prostaglandin-mediated inflammation**.
3. **hERG & Scaffold Off-Target Selectivity**:
   - The carboxylate lowers classical cationic hERG channel block risk relative to basic amines, though high lipophilicity (`ALogP 4.66`) warrants standard hERG patch-clamp verification.
   - ChEMBL similarity (>=70% Tanimoto) highlights neighboring benzoic/biphenyl scaffolds hitting **FFAR1/GPR40** (`CHEMBL233223`, 71.4% sim, `EC50 12.3 µM`), **steroid 5α-reductases** (`CHEMBL381789`, 73.5% sim), and **carbonic anhydrases** (`CHEMBL3264962`, 70.6% sim), alongside potential COX/prostanoid/PPAR cross-reactivity.

---

### 4. Vendor & Sourcing Access
- **CAS**: `61439-49-4` | **PubChem**: `CID 13079670` | **Synonyms/IDs**: `AKOS002633715`, `SCHEMBL11257944`, `DTXSID30517530`.
- PubChem lists `Chemical Vendors` = `True`, confirming commercial catalog accessibility for low-cost physical purchase and direct wet-lab testing rather than further computational triage.

---

### 5. Recommendation
**Verdict: `DOWNGRADE_RISK`**. Do **not** allocate additional GPU MD compute to `CHEMBL28364`. Before any further advancement, run: (1) recombinant human 15-PGDH biochemical IC50 + NAD+/NADH competition, (2) HepG2 cytotoxicity + peroxisomal palmitoyl-CoA oxidase / PPAR / acyl-glucuronide stability assay, and (3) plasma protein binding ($f_{u,p}$) and hepatocyte intrinsic clearance ($CL_{\text{int}}$). If pursued pharmacologically, restrict 15-PGDH inhibition to **short pulse or localized regimens**.