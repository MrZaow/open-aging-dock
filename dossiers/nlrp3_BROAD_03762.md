# Primary Scientific Audit: Risdiplam (`BROAD_03762`) on NLRP3 (`CHEMBL1741208`)

## 1. Compound & Target Identity
- **Candidate**: Risdiplam (`BROAD_03762`, `CHEMBL4297528`, PubChem `CID:118513932`, CAS `1825352-65-5`, brand name Evrysdi / RO7034067).
- **Physicochemical Profile**: `C22H23N7O`, MW `401.47` g/mol (`401.5` g/mol in PubChem), XLogP `0.5` (ALogP `1.96`), PSA `79.83` A^2, HBD `1`, HBA `8`, rotatable bonds `2`, Lipinski Ro5 violations `0`, QED `0.5532`.
- **Commercial / Regulatory Status**: FDA-approved prescription-only oral therapy for spinal muscular atrophy (SMA; Max Phase `4`; e.g., `NCT05115110`, `NCT05808764`, `NCT07403214`). **Not available OTC.**
- **Target**: Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, `UniProt: Q96P20`).

---

## 2. Novelty & Structural Assessment vs. NLRP3
- **PubMed & ChEMBL Novelty**: **0** PubMed records linking risdiplam to NLRP3 or the inflammasome, and **0** experimental bioactivity entries for `CHEMBL4297528` against `CHEMBL1741208`. In SMA literature, secondary microglial/NLRP3 neuroinflammation is studied as an orthogonal pathway not directly resolved by SMN2 splicing modifiers.
- **In Silico Docking & MD Summary**:
  - Consensus docking score: `-9.785 kcal/mol` (`conf1`: `-9.779`, `conf2`: `-9.792`), corresponding to a theoretical $K_d \approx 66\text{ nM}$ at $298.15\text{ K}$.
  - MD simulation (`STABLE_BINDER`): mean RMSD `2.447` A, interaction energy `-36.28 kcal/mol`.
  - Binding pocket residues: `ALA227_A, ALA228_A, GLY229_A, MET408_A, ILE411_A, LEU413_A, ARG578_A, LEU628_A, GLU629_A, ASP662_A` (canonical NACHT / MCC950 allosteric pocket).
  - **Structural Caveat**: Despite 8 HBA and 1 HBD, the pose forms only **1 polar contact** (out of 12 total contacts) and has low fingerprint similarity to known NLRP3 ligands (`max_tanimoto = 0.1546`). No biochemical (`IC50`/`Ki`) or cellular inflammasome validation exists.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Mechanism**: Selective `SMN2` pre-mRNA splicing positive modulator (`CHEMBL3826841`, `PMID:30044619` / `CHEMBL4382198`, *J Med Chem* 2018).
- **Documented Off-Target Splicing**: ChEMBL (`CHEMBL3826841`) and the FDA label note concentration-dependent alternative splicing of non-target human transcripts including **`FOXM1`**, **`MADD`**, **`APLP2`**, and **`STRN3`**.
- **hERG (`CHEMBL240`, KCNH2)**: Low cardiac liability with `IC20 = 5.0 uM` (`5,000 nM`, `CHEMBL4382198`), giving a >90-fold margin over unbound clinical $C_{\max}$.

---

## 4. Human Pharmacokinetics & Exposure vs. Predicted Affinity
- **Clinical Dosing**: **5 mg/day** oral solution or tablet for patients $\ge 20\text{ kg}$.
- **Oral Bioavailability & Absorption**: Population PK/absorption modeling indicates high fraction absorbed ($f_a \approx 94\%$), median $T_{\max}$ **1–4 hours**, food-independent.
- **Metabolism & Elimination**: Primarily metabolized by **FMO1 and FMO3**, with minor contributions from **CYP3A4** (and CYP1A1, CYP2J2, CYP3A7). Terminal/effective half-life is long: **$t_{1/2} \approx 50\text{ hours}$**.
- **Plasma Exposure vs. Docking Affinity**:
  - Steady-state $\text{AUC}_{0-24\text{h}}$: `1,700–2,070 ng*h/mL`.
  - Steady-state total $C_{\max}$: `129–194 ng/mL` (**321–483 nM** at MW `401.47` g/mol).
  - Unbound fraction ($f_{u,p}$): **~11%** (89% bound to serum albumin) $\implies$ **unbound $C_{\max,u} \approx 35\text{–}53\text{ nM}$** (`0.035–0.053 uM`).
  - While $C_{\max,u}$ (`35–53 nM`) approaches the theoretical docking $K_d$ (`~66 nM`), true `IC50`/`Ki` against NLRP3 (`Q96P20`) is unmeasured, and systemic drug exposure simultaneously drives potent `SMN2` and off-target pre-mRNA splicing.

---

## 5. Clinical Safety & Regimen Fit Classification
- **Regimen Classification**: **`REJECTED_CLINICAL_SAFETY`**
- Although risdiplam is clinically tolerated in SMA patients (`PMID:43188042`, `PMID:43158895`, `PMID:42807701`) without an FDA boxed warning or clinical QT/retinal toxicity at 5 mg/day, its FDA toxicology and off-target pharmacology are incompatible with geroprotective or chronic anti-aging NLRP3 repurposing:
  1. **Clastogenicity / Aneugenicity**: Positive *in vitro* (mouse lymphoma) and *in vivo* rat bone marrow **micronucleus** assays (Ames-negative and *in vivo* comet-negative, consistent with indirect mitotic disruption linked to off-target **`FOXM1`** mis-splicing).
  2. **2-Year Rodent Carcinogenicity**: Increased **preputial gland squamous cell carcinomas** (male rats) and **thyroid follicular cell adenomas/carcinomas** (female rats) at high oral doses (negative in 26-week Tg.rasH2 mice up to 9 mg/kg/day).
  3. **Embryo-Fetal & Reproductive Toxicity**: Teratogenic in rabbits (~4x clinical exposure; hydrocephaly) and embryotoxic in rats (~2x exposure), plus preclinical male germ-cell/testicular toxicity.
  4. **Unsuitable for Pulse Dosing**: Long **$t_{1/2} \approx 50\text{ h}$** prevents clean pharmacokinetic pulsing, and chronic systemic RNA-splicing modulation (`SMN2`, `FOXM1`, `MADD`) carries unacceptable baseline risk in aging adults without disease-specific benefit, compounded by zero experimental NLRP3 inhibition data.