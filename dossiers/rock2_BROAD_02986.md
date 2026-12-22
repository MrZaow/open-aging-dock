# Primary Audit: Nemiralisib (`rock2_BROAD_02986`) vs. ROCK2

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification:** `INTERMITTENT_PULSE_ONLY` *(contingent on biochemical ROCK2 validation; unsuited for chronic daily systemic ROCK2 dosing due to 55 h half-life and sub-nM PI3Kδ immunosuppression)*

---

## 1. Compound Identity, Regulatory Status & Commercial Availability
- **Name / Synonyms:** Nemiralisib (`GSK2269557`)
- **Identifiers:** CAS `1254036-71-9` | PubChem CID `49784002` | ChEMBL `CHEMBL2216859` (also `CHEMBL5314409`; succinate salt `CHEMBL4297193`)
- **Physicochemical Profile:** MW `440.5 g/mol`, XLogP `3.9`, QED `0.4068`, LogD7.4 `3.49`, basic pKa `8.26` (`CHEMBL2362975`).
- **Clinical & Commercial Status:** Investigational **Phase 2** inhaled dry-powder small molecule developed by GlaxoSmithKline (`NCT02593539`, `NCT02130635`, `NCT01762878`, `NCT01462617`, `NCT03398421`). **Not FDA/EMA-approved and not OTC**; available exclusively as a research chemical or clinical-trial material.

---

## 2. Target & PubMed Novelty Assessment
- **Intended Aging Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **In Silico Docking (`BroadHub · windows-arm64`):** Consensus score `-10.607 kcal/mol` (`conf1`: `-10.49`, `conf2`: `-10.725 kcal/mol`, corresponding to a theoretical $\Delta G$-derived $K_d \approx 16.6\text{ nM}$ at 298 K), forming 16 contacts (1 polar) across hinge/P-loop residues (`ILE98_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LYS121_A`, `MET169_A`, `GLU170_A`, `LEU221_A`, `ALA231_A`, `ASP232_A`).
- **Novelty:** `max_tanimoto = 0.2159` against known `ROCK2` ligands indicates a structurally distinct scaffold. PubMed/EuropePMC and ChEMBL queries return **0 publications or bioassays** linking nemiralisib to `ROCK2` (`O75116`) or direct lifespan/healthspan extension, establishing this as a **novel, unvalidated computational repurposing hypothesis** (while PI3Kδ inhibition itself has indirect ties to immune senescence in APDS/PASLI; `PMID: 36841351`).

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Nemiralisib is a highly potent, isoform-selective **PI3Kδ (`CHEMBL3130`) inhibitor** (`PMID: 26301626`):
- **PI3Kδ (`CHEMBL3130`):** $K_i = 0.1259\text{ nM}$ (enzyme $\text{IC}_{50} < 100\text{ nM}$ in ChEMBL; ~0.8 nM in literature).
- **Class I Isoform Selectivity:** >1,000-fold selective over PI3Kβ (`CHEMBL3145`, $\text{IC}_{50} = 1,584.89\text{ nM}$), PI3Kα (`CHEMBL4005`, $\text{IC}_{50} = 5,011.87\text{ nM}$), and PI3Kγ (`CHEMBL3267`, $\text{IC}_{50} = 6,309.57\text{ nM}$).
- **Implication for Repurposing:** Any systemic concentration high enough to engage a hypothetical ~17 nM `ROCK2` binding site would saturate `PI3Kδ` (`CHEMBL3130`) by >100-fold, causing sustained systemic `PI3Kδ` immunosuppression rather than selective `ROCK2` modulation.

---

## 4. Human PK, Oral Bioavailability (%F) & Unbound $C_{\max}$ vs. Predicted Affinity
- **Human Oral & Inhaled Bioavailability (`PMID: 31649125`):** Using a `10 µg` IV `[14C]`-microtracer plus `800 µg` oral `[14C]` and `1,000 µg` inhaled dosing in healthy men, human **oral bioavailability ($F$) was `35%`** ($F_{\text{abs}} = 0.48$, gut-wall escape $F_g = 0.83$, low hepatic extraction $E_h = 0.10$; contrast with `<2%` rat $F$ in `CHEMBL612558`). Inhaled $F$ was `38%` ($F_{\text{lung}} = 29\%$; ~23% of inhaled systemic AUC stems from swallowed drug, `PMID: 30055824`).
- **Systemic Disposition (`PMID: 31649125`):** Low blood clearance (`10.0 L/h`), high $V_{ss}$ (`728 L`), and long terminal $t_{1/2}$ (`55 hours`) with enterohepatic recirculation; steady state reached around Day 6 with 2–4-fold accumulation (`PMID: 30055824`).
- **Unbound Plasma $C_{\max,u}$ vs. Affinity:**
  - At clinical inhaled doses of `100 µg` and `200 µg` (`PMID: 30055824`, `NCT02691325`), single-dose total plasma $C_{\max}$ is `174.3 pg/mL` (`0.40 nM`) and `398.9 pg/mL` (`0.91 nM`), respectively (~`1.8–3.6 nM` total at steady state for `200 µg/day`, or ~`7–14 nM` total extrapolated to `750–1,000 µg/day`).
  - Human plasma protein binding (`CHEMBL612558`) is `96.42%–97.0%` ($f_u \approx 0.030\text{–}0.036$).
  - Thus, clinical **unbound $C_{\max,u}$ is only `~0.012–0.13 nM`** at `100–200 µg` (and `~0.2–0.5 nM` at `750–1,000 µg` steady state)—matching `PI3Kδ` ($K_i = 0.1259\text{ nM}$) locally/systemically, but **~30× to >1,000× below the docking-predicted `ROCK2` $K_d$ (`~16.6 nM`)**.

---

## 5. Clinical Safety & DDI Profile
- **Tolerability:** Generally well tolerated across Phase 1/2 inhaled trials up to `750–1,000 µg/day` for 4–12 weeks in COPD (`PMID: 34113095`, $N=938$), asthma (`PMID: 30217958`, $N=50$), and APDS (`PMID: 36841351`, `NCT02593539`), with no clinical hERG/DILI/black-box warnings observed at inhaled doses (`PMID: 38503629`). However, the COPD dose-ranging trial failed primary/secondary efficacy endpoints, and dose-related **post-inhalation cough** was the most common adverse event (`PMID: 34113095`).
- **DDI Liability (`PMID: 32009006`, `NCT03398421`):** Nemiralisib is a P-gp substrate and both a **CYP3A4 substrate and potent metabolism-dependent inhibitor**; itraconazole coadministration increased inhaled nemiralisib $\text{AUC}_{0-\infty}$ by `2.01-fold`.

---

## 6. Audit Conclusion & Required Next Steps
1. **Experimental Gate:** Measure biochemical `ROCK2` (`CHEMBL2973` / `O75116`) $\text{IC}_{50}/K_i$ via enzymatic kinase assay alongside `PI3Kδ` (`CHEMBL3130`) counter-screening to verify whether any meaningful `ROCK2` inhibition exists.
2. **Regimen Verdict (`INTERMITTENT_PULSE_ONLY`):** Chronic daily systemic oral dosing (`35%` human $F$, `55 h` $t_{1/2}$) at multiples high enough to achieve `>15 nM` unbound `ROCK2` exposure is pharmacologically constrained by off-target `PI3Kδ` saturation ($K_i = 0.1259\text{ nM}$) and CYP3A4 DDI risk; unless biochemical data reveal sub-nanomolar `ROCK2` potency, systemic repurposing is unlikely to be viable.