<!-- task_key=red_team_audit:rock2_BROAD_01132 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Cipargamin (`BROAD_01132` / `CHEMBL1082723`) for ROCK2

**Verdict:** `DOWNGRADE_RISK` (challenge to `PROMISING_NOVEL`; hold GPU MD compute until biochemical validation)

### 1. Novelty & Target Plausibility Challenge
- **PubMed & ChEMBL gap:** Zero PubMed hits link cipargamin (`KAE609` / `NITD609`) to `ROCK2`, `ROCK1`, or aging/senescence (`PMID:34930267`, `PMID:32561392`, `PMID:40120754`). Across **307 curated ChEMBL records** for `CHEMBL1082723`, there are **0 human kinase assays** (and 0 ROCK1/ROCK2 data). Its established primary mechanism is selective inhibition of *Plasmodium falciparum* `PfATP4` ($\text{IC}_{50} = 0.5\text{--}1.4\text{ nM}$).
- **In vitro human selectivity:** ~40 human GPCR/transporter/COX/PDE panel assays in ChEMBL are inactive ($\text{IC}_{50} > 10\text{--}30\,\mu\text{M}$), with weak binding only at Adenosine A3 ($\text{IC}_{50} = 8,300\text{ nM}$) and `CYP2C9` ($\text{IC}_{50} = 5,420\text{ nM}$).
- **Docking skepticism:** While consensus docking scores `-10.971 kcal/mol` (Tanimoto `0.1954`), cipargamin (`CID 44469321`, MW `390.2`, `XLogP 3.9` / ChEMBL `LogP 4.7`, `RotatableBondCount 0`) is a rigid, lipophilic spiroindolone lacking a canonical ATP-competitive kinase hinge-binding scaffold. Rigid scaffolds frequently yield optimistic docking scores without true nanomolar biochemical affinity, and `md_verdict` is currently `null`.

### 2. Severe PK & Unbound Exposure Bottleneck
- **Absorption & half-life:** Oral absorption is high (`72.5%` in human; preclinical $F = 68\%$ dog, $85\text{--}100\%$ rat/mouse), with terminal human $t_{1/2} \approx 20.8\text{--}33\text{ h}$ (`24 h` at 300 mg PO; `PMID:26921387`, `PMID:39058022`), compatible with intermittent dosing.
- **Total vs. unbound $C_{\max}$ mismatch:** In humans, oral 10–30 mg doses yield total $C_{\max} \approx 247\text{--}597\text{ ng/mL}$ (~633–1,530 nM); high 150 mg x 3d or 300 mg single doses reach total $C_{\max} = 2,998\text{--}5,356\text{ nM}$ (ChEMBL). However, human **plasma protein binding (PPB) is `99.7%` to `>99.7%`** ($f_u \le 0.003$), capping **unbound plasma $C_{\max,u}$ at only ~1.9–4.6 nM (10–30 mg) and $\le 13.6\text{--}16.1\text{ nM}$ (150–300 mg)**.
- **Repurposing gap:** Sub-nanomolar `PfATP4` potency works at ~2–16 nM unbound, whereas an unoptimized off-target kinase hit would require an improbable **biochemical ROCK2 $\text{IC}_{50} \lesssim 15\text{ nM}$** to achieve meaningful systemic target engagement in humans.

### 3. Safety & Regimen Critique (`INTERMITTENT_P`)
- **hERG (`KCNH2`):** Confirmed clean in ChEMBL ($\text{IC}_{50} = 30,440\text{ nM}$ / $\ge 30,000\text{ nM}$ by patch clamp; >1,800-fold margin over unbound $C_{\max,u}$).
- **Hepatic safety nuance:** The prior citation `PMID:34930267` (`NCT03334747`) showed comparable $\ge 2$ CTCAE grade ALT/AST elevations between cipargamin (2/135) and artemether-lumefantrine (2/51) over 4 weeks. However, `PMID:34930267` and `PMID:32314694` explicitly note prior transient, asymptomatic ALT/AST elevations in Asian malaria patients and volunteer infection studies. Critically, all sampled Phase 2 trials (`NCT07811882`, `NCT04675931`, `NCT01860989`, `NCT05750628`, `NCT01524341`, `NCT03334747`) evaluated **acute 1–3 day regimens**, providing no validation for repeated intermittent dosing in aging populations. In vitro, `HepG2` CellTiter-Glo $\text{IC}_{50} = 10,800\text{ nM}$ (`THP-1` $\text{CC}_{50} = 14,000\text{ nM}$) and `CYP2C9` $\text{IC}_{50} = 5,420\text{ nM}$ (potential DDI risk at high total plasma levels).
- **On-target ROCK1/2 liability:** Uncharacterized; potent systemic ROCK1/2 inhibition would carry dose-limiting vasodilation/hypotension risk.
- **Sourcing:** Commercially accessible (`CAS 1193314-23-6` active `(1R,3S)` enantiomer; `CAS 1252008-89-1` isomer/racemate).

### 4. Recommended Gate Before GPU MD
Do **not** spend Tier 4 GPU MD compute yet. Gate progression on a wet-lab **biochemical ROCK2/ROCK1 $\text{IC}_{50}$ counter-screen** (using enantiopure `CAS 1193314-23-6`): proceed only if human ROCK2 $\text{IC}_{50} \le 15\text{ nM}$ (matching human unbound $C_{\max,u}$).