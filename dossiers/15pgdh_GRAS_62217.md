## Primary Audit: Beta-Naphthyl Anthranilate (`GRAS_62217` / `CHEMBL3185451`) vs. 15-PGDH (`CHEMBL1293255`)

### 1. Target & Novelty Assessment
- **Target**: Human 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (15-PGDH / HPGD; `CHEMBL1293255`, `UniProt P15428`).
- **Candidate**: Beta-naphthyl anthranilate (2-naphthyl anthranilate / naphthalen-2-yl 2-aminobenzoate; `CHEMBL3185451`, `PubChem CID 62217`, CAS `63449-68-3`, FEMA `2767`, JECFA `1544`, FL `09.801`).
- **PubMed & Database Novelty**: **Novel / Unvalidated.** Zero PubMed papers, zero ChEMBL bioactivity records (`0` assays, no experimental `IC50` or `Ki` in `nM` or `uM` range), and zero ClinicalTrials.gov studies link beta-naphthyl anthranilate to 15-PGDH or aging pathways. Structural novelty relative to known `CHEMBL1293255` ligands is high (`max_tanimoto = 0.1692`).
- **In Silico Docking Profile**: Strong consensus score of **`-10.133 kcal/mol`** (`conf1 = -10.347 kcal/mol`, `conf2 = -9.92 kcal/mol`) with `13` contacts (`2` polar) engaging the catalytic/cofactor pocket (`SER138_A`, `NAD302_A`, `LEU139_A`, `GLN148_A`, `PRO183_A`, `GLY184_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`). Molecular dynamics (`md_verdict`) has not yet been executed.

### 2. Oral Bioavailability, Metabolism & Clinical PK Realism
- **Physicochemical Profile** (`CHEMBL3185451`): `C17H13NO2`, MW `263.30 g/mol`, `ALogP = 3.64`, `TPSA = 52.32 Å²`, `HBD = 1`, `HBA = 3`, `0` Lipinski Ro5 violations, `QED = 0.436`.
- **Oral %F & First-Pass Esterase Liability**: No human oral bioavailability (`%F`) or unbound plasma `Cmax` data exist. Crucially, the molecule is an **aromatic carboxylic ester** of anthranilic acid and **beta-naphthol (2-naphthol)** (`Nc1ccccc1C(=O)Oc1ccc2ccccc2c1`). Such aryl esters are vulnerable to rapid hydrolysis by intestinal and hepatic carboxylesterases during oral absorption and first-pass metabolism, cleaving the parent compound into anthranilic acid and 2-naphthol (which undergoes rapid phase II glucuronidation/sulfation).
- **PK/Dose Realism vs. Affinity**: Because `IC50`/`Ki` against `UniProt P15428` is unmeasured and intact parent `%F` / unbound `Cmax` in humans is unknown (and likely `<< nM` after oral esterase cleavage), achieving systemic `nM–uM` target engagement with the unmodified ester is highly uncertain. Liposomal/sublingual delivery would not prevent circulating plasma esterases from cleaving the aryl ester; an **esterase-stable amide bioisostere** (`-CONH-`) would likely be required if in vitro activity is confirmed.

### 3. Clinical Safety & Regimen Classification
- **Regulatory & Safety Evidence**: Beta-naphthyl anthranilate is **not** an approved pharmaceutical (`max_phase = null` in ChEMBL) or OTC dietary supplement. It is an FDA-GRAS / FEMA `2767` food flavoring and RIFM-assessed fragrance ingredient (`PMID:32640363`, Api et al., *Food Chem Toxicol* 2020; JECFA `1544`, 65th meeting 2005: *"no safety concern at current levels of intake when used as a flavouring agent"*).
- **Systemic Toxicity Gap**: While trace dietary/fragrance exposures are cleared under FEMA/JECFA/RIFM limits, systemic pharmacological dosing is untested—no human NOAEL at therapeutic doses, no hERG/QT assay, and no DILI margin exist, and high-dose oral exposure would stoichiometrically liberate **2-naphthol**.
- **Regimen & Safety Fit**: **Not a `CHRONIC_DAILY_CANDIDATE`** in its current aryl-ester form; classified as **`INTERMITTENT_PULSE_ONLY` (preclinical/in vitro tool compound only)** — and unsuitable for unguided human oral dosing (`REJECTED_CLINICAL_SAFETY` if considered for direct chronic OTC self-administration without systemic PK and 2-naphthol toxicology). Overall audit verdict: **`UNCERTAIN_NEEDS_DATA`**.

### 4. Lab & Commercial Access
- **CAS**: `63449-68-3` (verified via `PMID:32640363`, FEMA `2767`, JECFA `1544`).
- **Sourcing**: Commercially available as a laboratory reference standard / fine chemical from Sigma-Aldrich and Santa Cruz Biotechnology (and fragrance/flavor suppliers); **not** available as an OTC supplement or generic drug.

### 5. Recommended Next Steps
1. Run MD simulation (`md_verdict`) on the docked `CHEMBL1293255` (`UniProt P15428`) complex to verify pose stability around `SER138_A` and `NAD302_A`.
2. Measure biochemical 15-PGDH `IC50`/`Ki` (`nM–uM` range) and human plasma/S9 esterase half-life; if active, design an amide analog replacing the labile aryl ester.