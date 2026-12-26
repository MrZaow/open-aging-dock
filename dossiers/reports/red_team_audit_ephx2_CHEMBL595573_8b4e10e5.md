<!-- task_key=red_team_audit:ephx2_CHEMBL595573 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit: MK-0557 (`CHEMBL595573`) → Soluble Epoxide Hydrolase (`EPHX2` / sEH, `CHEMBL2409`)

**Verdict:** `DOWNGRADE_RISK` *(revises `prior_verdict`: `UNCERTAIN_NEEDS_DATA`)* | **Queue:** `tier_d_uncertain_resolution` | **Primary Target:** NPY5R (`CHEMBL4561`, `Ki=1.3–1.6 nM`)

## 1. Challenge to Prior Verdict
Prior deferral cited unknown EPHX2 `IC50/Ki`, `MARGINAL_BINDER` MD (`3.539 A` RMSD), and unpublished human PK. Integrating 153 ChEMBL records, Haga et al. (`PMID:19720539`), Fichtner et al. (`PMID:22445286`), 5 ClinicalTrials.gov trials, EUbOPEN panels, `UniProt:P34913`/`PDB:3ANS`, and sEH incumbents resolves this to **`DOWNGRADE_RISK`**:
- **MD failure mode:** Docking (`-11.203 kcal/mol`) over-scores a rigid lipophilic core; MD (`3.539 A` RMSD, `-22.08 kcal/mol`) **omits both obligate catalytic tyrosines (`TYR383`, `TYR466`)**.
- **Exposure gap closed:** Rat PK/CSF/MDR1 (`CHEMBL1152582`) shows high BBB access (`CSF:plasma=0.096`), exposing **severe selectivity inversion vs `1.3 nM` NPY5R** at any plausible sEH `IC50>=50 nM` (`97.5%–99.9%` CNS NPY5R RO).
- **No analog support; pM incumbents:** **0/61** ChEMBL analogs (`>=40%` sim) hit `EPHX2`; `GSK2256294` and `EC5026` dominate cleanly.
- **Artifact debunked:** `114%` U2OS ER-phagy induction (`CHEMBL5724700`) is a flat 60 h concentration-independent glitch.

## 2. Identity, Properties & Structural Alerts
- **IDs:** `MK-0557` (`MK0557`, `DB12168` per `PMID:42793211`), `CHEMBL595573` (duplicate `CHEMBL4591460`, 3 inactive SARS-CoV-2 rows), **CAS `328232-95-7`**, `InChIKey`: `RMYZIRFUCOMQRH-CAJLXGCNSA-N`.
- **Core:** *trans*-*N*-[1-(2-fluorophenyl)-1*H*-pyrazol-3-yl]-3-oxospiro[6-azaisobenzofuran-1(3*H*),1'-cyclohexane]-4'-carboxamide.
- **Props (ChEMBL):** `C22H19FN4O3`, `MW 406.42`, `ALogP 3.60`, **`LogD7.4 3.2`** (`CHEMBL1152582`), `TPSA 86.11 A^2`, `HBD 1`, `HBA 6`, `RotB 3`, `3` aromatic rings, `30` HA, `Ro5=0`, `QED 0.6719`. Scalable Merck synthesis: `DOI:10.1021/jo0512709`.
- **Alerts:** (1) *Azaphthalide lactone* (`furo[3,4-c]pyridin-1-one`): potential GI/microbiota hydrolysis (cf. 127-drug GPCR screen `PMID:40181149`; specific MK-0557 metabolite unreported), though rat hepatocyte `CL` is low (`9.0 mL/min/kg`). (2) *Pyrazol-3-yl amide*: hydrolysis yields **1-(2-fluorophenyl)-1*H*-pyrazol-3-amine** (not free 2-fluoroaniline directly); secondary ring cleavage/oxidation warrants reactive-metabolite tracking above `10 mg/d`. (3) *Lipophilic 3-ring spiro core*: prone to *in silico* false-positive docking/ML hits (e.g., IRAK4 `PMID:42793211`; SLC15A1 `PMID:42946394`).

## 3. Structural Biology, MD Critique & SAR (`CHEMBL2409`)
Human sEH (`UniProt:P34913`, 555 aa; `AB hydrolase-1` aa 259–531) binds substrates/inhibitors via **nucleophile `ASP335`**, **proton donor `TYR466`**, **proton acceptor `HIS524`**, and **oxyanion H-bond donor `TYR383`** (`PDB:3ANS`, `1.98 A` non-urea amide co-crystal; `144` EPHX2 PDB entries). Although non-urea secondary amides can inhibit sEH, MK-0557 carries only **`1 HBD`** (vs `2–3` in ureas `EC5026`/`GSK2256294`), and MD contacts (`ASP335_A, GLN384_A, LEU499_A, MET339_A, MET419_A, PHE267_A, PHE381_A, PRO361_A, THR360_A, TRP336_A`) **lack `TYR383`, `TYR466`, and `HIS524`**. Hydrophobic channel packing explains docking inflation without canonical transition-state anchoring (`3.539 A` RMSD). ChEMBL contains **`3,544` `CHEMBL2409` IC50s** (`3,177` exact `=`): MK-0557 has `max_tanimoto=0.2414`, **`0`** EPHX2 records, and **`0/61`** analogs (`>=40%` sim) active on sEH.

## 4. PK, CNS Penetration & Free-Concentration Math
Human `%F`, `Cmax`, `AUC`, `t1/2`, and exact `fu,p` are **unpublished** in peer-reviewed sources, but preclinical ADME (`CHEMBL1152582`/`PMID:19720539`; `CHEMBL2016500`/`PMID:22445286`) and PET RO (`[11C]MK-0233`, `PMID:17011500`) constrain exposure:

| Parameter | Value | Context / Source |
| :--- | :--- | :--- |
| Rat hepatocyte `CL` / `LogD7.4` | `9.0 mL/min/kg` / `3.2` | Low CL (`CHEMBL1152582`) |
| Rat `Cplasma` (`10 mg/kg po`, 2 h) | `1.59 uM` (`646.2 ng/mL`) | `CHEMBL1152582` (`PMID:19720539`) |
| Rat brain / `Kp,brain` (2 h) | `2.15 nmol/g` / **`1.35`** | High BBB access (`CHEMBL1152582`) |
| Rat CSF / `CSF:plasma` (2 h) | **`0.152 uM`** / **`0.096`** | `fu,p` proxy ~`9.6%` (`CHEMBL1152582`) |
| LLC-PK1 MDR1 (`B->A/A->B`, 3 h) | **`1.05`** (hu) / `1.74` (mu) | Not hu P-gp substrate (`CHEMBL1152582`) |
| Mouse brain RO plasma level | `10–20 ng/mL` (`24.6–49.2 nM`) | `Cu ~2.4–4.7 nM` (`CHEMBL1152582`) |
| DIO rat `5 mg/kg bid` `Cu,brain/Ki` | **`20.0`** (`Cu,brain = 32 nM`) | vs `1.6 nM` Ki (`CHEMBL2016500`) |
| Rat `[D-Trp34]NPY` food intake | `27/43/61/83%` (`0.3/1/3/10 mg/kg`) | MED `1` (abst) / `3 mg/kg` (ChEMBL) |
| Human PET RO (`1 mg/d`, 24 h) | `~90%–98%` (`[11C]MK-0233`) | Implies `Cu ~11.7–63.7 nM` (`PMID:17011500`) |

Using `RO = Cu/(Cu+Ki)` (`NPY5R Ki=1.3 nM`), `90%` RO requires **`Cu=11.7 nM`** (`Ctotal~122 nM`, `49.7 ng/mL` at `fu,p=0.096`) and `98%` RO **`63.7 nM`** (`~666 nM`, `270.8 ng/mL`). Naive linear rat-`C2h` scaling of `1 mg/d` (`0.0143 mg/kg`) gives `2.3 nM` total (or `22.7 nM` total / `2.2 nM` free at `10x` lower human CL). Achieving clinically relevant sEH coverage (`90%`, cf. `GSK2256294` reaching `99.8%` @ `20 mg`, `PMID:26620151`) causes severe selectivity inversion:

| Hypoth. sEH `IC50` | `Cu` (50% sEH) | `Ctotal` (`fu=0.096`) | NPY5R RO @ `1x` | `Cu` (90% sEH) | `Ctotal` (`fu=0.096`) | `DRD3` Margin (`Ki=3,566 nM`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`10 nM`** | `10 nM` | `105 nM` (`43 ng/mL`) | **`88.5%`** | `90 nM` | `941 nM` | `40x` |
| **`50 nM`** | `50 nM` | `523 nM` (`213 ng/mL`) | **`97.5%`** | `450 nM` | `4,707 nM` | `7.9x` |
| **`100 nM`** | `100 nM` | `1,046 nM` (`425 ng/mL`) | **`98.7%`** | `900 nM` | `9,414 nM` | `4.0x` |
| **`500 nM`** | `500 nM` | `5,230 nM` (`2,126 ng/mL`) | **`99.7%`** | `4,500 nM` | `47,072 nM` | **`0.79x` (hit)** |
| **`1,000 nM`** | `1,000 nM` | `10,461 nM` (`4,251 ng/mL`) | **`99.9%`** | `9,000 nM` | `94,145 nM` | **`0.40x` (hit)** |

## 5. Off-Target Selectivity & Clinical Safety
**ChEMBL (153 records, 7 docs; `drug_warnings=[]`):**
- **NPY5R:** `IC50=1.3 nM` (`CHEMBL4561`, `PMID:19720539`), `1.259 nM` (FLIPR, `PMID:20951033`), `Ki=1.6 nM` (Sf9, `PMID:22445286`), `IC50=2.1 nM` (rat `CHEMBL2548`); catalogs note Y1/Y2/Y4/mY6 inactive to `10 uM`.
- **PDSP 43-target panel @ `10 uM` (`CHEMBL5442219`/`5442175`):** Clean (`<25%` inhib, incl. `5-HT2B 17.5%`) except **`DRD3` (`CHEMBL234`: `73.2%`, confirmed `Ki=3,566.15 nM`, `pChEMBL 5.45`; `2,743x` selective vs NPY5R)**.
- **GPCR PRESTO-Tango (13 GPCRs @ `10 uM`, `CHEMBL5209801`):** Clean except **`C5AR1` (`CHEMBL2373`): `49.53%` inhib** (`%Max=3.25%`, unconfirmed single-pt).
- **DNA glycosylases (`CHEMBL5665443`, 10 enzymes):** Inactive (`<=3.2%` inhib). **hERG/CYP:** Public IC50s absent (gap noted).
- **ER-Phagy Artifact (`CHEMBL5724696`, `PMID:37558952`):** `CHEMBL5724700` stays `-2.6%` to `+4.0%` at `12/24/36 h` (`0.5, 2, 10 uM`), then spikes identically to **`114.17%`, `114.41%`, `114.45%` at `60 h`** (concentration-independent glitch); replicate `CHEMBL5724701` reads **`-10.43%`, `+2.55%`, `-12.63%`**.

**Clinical Trials (Merck; `DailyMed=0`, `openFDA=404`, all `hasResults=false`):**

| NCT (`Protocol`) | Phase / `n` | Regimen | Key Efficacy & Safety Readout |
| :--- | :---: | :--- | :--- |
| `NCT00092859` (`0557-011`) | Ph3 / `1,500` (`1,661` pub) | `1 mg/d` × 52 wk | Not clinically meaningful loss; no major safety signal (`PMID:17011500`) |
| `NCT00092872` (`0557-012`) | Ph3 / `359` (post-VLCD) | `1 mg/d` × 52 wk | Regain `+1.5` vs `+3.1 kg` pbo (`p=0.014`); **null BP, lipids, insulin, leptin, QoL** (`PMID:17426325`) |
| `NCT00533481` (`0557-015`) | Ph2 / `497` | `1 mg/d` ± sib/orl × 24 wk | Null add-on (`p=0.892/0.250`); **0 drug-related SAEs**; `76–79%` completion (`PMID:17712121`) |
| `NCT00533598` (`0557-006`) | Ph2 / NR | `0.2–25 mg/d` × 12 wk | Plateau @ `1 mg/d` (`-2.2` vs `-0.7 kg`); AE table unpublished |
| `NCT00482430` (`0557-027`) | Ph2a / `50` | **`10 mg/d`** × 4 wk (CIAS) | **Unpublished** — tolerability & cognitive readout undisclosed |

**Chronic vs Pulse Risk:** `1 mg/d` is well tolerated for 52 wk, but **chronic `>=10–25 mg/d` CNS NPY5R blockade lacks 1-yr safety data**. NPY mediates endogenous anticonvulsant/stress-buffering tone via Y2/Y5, and Y5R blockade blunts phoenixin-20-driven hypothalamic GnRH expression (`PMID:41508570`). *(Note: Y5R blockade inhibits low-BMI lung-cancer brain metastasis, `PMID:40595538` — oncology upside, not toxicity.)*

## 6. Incumbents, Novelty, Delivery & FTO

| Agent (`ChEMBL`) | Ph | `MW`/`TPSA`/`HBD` | Human sEH `IC50` (`Ki`) | Human `t1/2` / PK | Liability |
| :--- | :-: | :---: | :---: | :---: | :--- |
| **`GSK2256294`** (`CHEMBL3818875`) | 2 | `447.5`/`115.6`/**`3`** | **`0.027 nM`** (MNPC); `0.028 nM` (EET); `6.83 nM` (WB) | `25–43 h`; `99.8%` @ `20 mg` (`PMID:26620151`) | Headache/dermatitis |
| **`EC5026`** (`CHEMBL4752759`) | 1/2 | `405.4`/`70.7`/**`2`** | **`0.4 nM`** (CMNPC); `1.73 nM` (EET); `Ki<0.05 nM` | `41.8–59.1 h`; `Cmax 742 nM` @ `24 mg` (`PMID:39300734`) | No drug-related AEs |
| **`MK-0557`** (`CHEMBL595573`) | 3* | `406.4`/`86.1`/**`1`** | **Unknown** (MD `MARGINAL`) | Human PK NR; rat `CSF:pl 0.096` | **`1.3 nM` NPY5R** |

*\*Discontinued for obesity efficacy.* **Novelty:** `0` EuropePMC hits (`45` total; `6` exact PubMed) link MK-0557 to `EPHX2`/sEH. **Delivery:** Oral uptake is already adequate; peripheral restriction cannot fix neuroinflammatory aging use and fights intrinsic `Kp,brain=1.35`. **FTO:** Polymorph patent **`EP1912642`** (filed Jul 2006, priority Jul 2005) reaches 20-yr expiry **Jul 2026** (never approved → no SPC/PTE; note `WO2003082190` is a CB1 patent, *not* MK-0557). Aging/sEH use is unpatented.

## 7. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **MD / Structural Fit** | `MARGINAL_BINDER` (`3.539 A`, `-22.08 kcal/mol`); lacks obligate `TYR383`/`TYR466`/`HIS524`; `1 HBD` | **CRITICAL** | Task MD; `UniProt:P34913`; `PDB:3ANS` |
| **EPHX2 SAR / Data** | `0` MK-0557 & `0/61` analog hits (`>=40%` sim); `max_tanimoto=0.2414` | **HIGH** | `CHEMBL2409` (`3,544` IC50s) |
| **Selectivity Inversion** | `1.3 nM` NPY5R (`88.5%–99.9%` RO) at any sEH `IC50>=10 nM`; `DRD3`/`C5AR1` clash at `9x IC50` | **CRITICAL** | `CHEMBL4561`, `5442175`, `5209801` |
| **Human PK Gap** | Exact `%F`, `Cmax`, `t1/2`, `fu,p` & `NCT00482430` (`10 mg/d`) unpublished | **MEDIUM** | `CHEMBL1152582`; `NCT00482430` |
| **Chronic High-Dose Safety** | `1 mg/d`×52 wk safe, but `>=10 mg/d` chronic CNS Y5R/GnRH/seizure & hERG/CYP unproven | **MEDIUM** | `PMID:17011500`, `17426325`, `41508570` |
| **Incumbent Gap** | `GSK2256294` & `EC5026` deliver pM sEH potency with clean human PK/safety | **HIGH** | `PMID:26620151`, `PMID:39300734` |
| **Artifact / Chem Alerts** | `114%` ER-phagy is a 60 h glitch; lactone & pyrazol-3-amine hydrolysis caveats | **MEDIUM** | `CHEMBL5724700/01`; `PMID:40181149` |
| **Novelty & FTO** | `0` sEH hits; `EP1912642` baseline expiry Jul 2026; published GMP route | **LOW** | EuropePMC; `EP1912642`; `DOI:10.1021/jo0512709` |

## 8. Final Decision & Conditional Gate
**`DOWNGRADE_RISK`.** Prioritize `EC5026`/`GSK2256294` over MK-0557; do **not** fund resynthesis or *in vivo* aging studies. Only if MK-0557 is already in-hand, run a recombinant human sEH (`CHEMBL2409`) fluorogenic `CMNPC`/`PHOME` screen (`100 nM` & `10 uM`; controls `EC5026`, `GSK2256294`), advancing to `14,15-EET` LC-MS `IC50` + whole-blood shift **only if `IC50 <= 10 nM`** (staying inside the `1 mg/d` envelope without `DRD3`/`C5AR1` or `>99%` NPY5R saturation).