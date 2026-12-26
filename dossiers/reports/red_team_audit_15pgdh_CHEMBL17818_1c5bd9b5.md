<!-- task_key=red_team_audit:15pgdh_CHEMBL17818 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `15pgdh_CHEMBL17818` (`CHEMBL17818`)

**Verdict: `DOWNGRADE_RISK`** — Halt additional GPU MD compute. The `PROMISING_NOVEL` designation rests on an unvalidated NAD(+)-pocket pose (`NAD302_A`), a misread *in vivo* CysLT1 literature datapoint, unverified `"Catalog"` availability (no CAS RN or commercial vendor SIDs), and significant DMPK/DILI/on-target chronic safety liabilities.

---

### 1. Challenge to `prior_reason`: Misread Bioactivity & Cofactor-Pocket Risk
- **CysLT1 "42% inhibition" is NOT a mild biochemical screen:** Pre-fetched ChEMBL shows `0` nM records, and `prior_reason` cites a *"mild benign CysLT1 (42% inhib) profile"*. Querying ChEMBL (`CHEMBL1124479`, PMID `2498516`, *J. Med. Chem.* 1989) and PubChem BioAssay `AID 76253` reveals this datapoint is **42% inhibition of LTD4-induced bronchoconstriction in guinea pig at 50 mg/kg intraduodenal (i.d.)**—an *in vivo* pharmacodynamic readout from a dedicated orally active leukotriene D4 antagonist series (`Q9NS75`/`Q9Y271`), not a weak micromolar *in vitro* counter-screen. No biochemical IC50/Ki curve exists for CysLT1 or CysLT2 in ChEMBL/PubChem.
- **`NAD302_A` Rossmann-fold binding liability:** `CHEMBL17818` (`-9.832 kcal/mol`, MD RMSD `1.044 Å`) docks into `NAD302_A`, the **conserved NAD(+)/NADH cofactor site**. Unlike allosteric/uncompetitive 15-PGDH inhibitors, an NAD(+)-competitive binder must overcome high intracellular NAD(+) (~0.3–1 mM) in cells and carries substantial **short-chain dehydrogenase/reductase (SDR) family promiscuity** risk (e.g., 11β-HSDs, 17β-HSDs, other NAD(+)-dependent dehydrogenases).
- **PubMed Novelty:** `0` PMIDs link `CHEMBL17818` (or CID `13912279`) to `15-PGDH`/`HPGD`, confirming computational novelty—but with **zero orthogonal biochemical or biophysical evidence** of 15-PGDH inhibition.

---

### 2. Oral %F, Unbound Plasma `Cmax,u` vs. IC50 Realism
- **Absorption precedent:** In vivo activity at 50 mg/kg i.d. (PMID `2498516`) plus favorable Ro5 metrics (MW `341.43`, 0 Ro5 violations, PSA `55.40 Å²`, HBD `1`, HBA `3`, RB `6`, QED `0.73`) indicate plausible oral/duodenal absorption.
- **Unbound exposure bottleneck:** High lipophilicity (`ALogP 4.18`, `XLogP 4`) and `3` aromatic rings (2-naphthyl + *meta*-sulfonamidophenyl) strongly predict **high plasma protein binding (>98–99%)** and modest kinetic solubility. Even if `CHEMBL17818` achieves sub-micromolar biochemical IC50, low unbound `Cmax,u` combined with intracellular mM NAD(+) competition makes target engagement in vivo unrealistic without substantial potency/solubility optimization.
- **Metabolic soft spots:** The **2-naphthylmethoxy aryl ether** (`OCc2ccc3ccccc3c2`) is susceptible to CYP-mediated *O*-dealkylation, clearing parent drug while generating 2-naphthaldehyde/naphthoic acid and *N*-(3-hydroxyphenyl)ethanesulfonamide.

---

### 3. Chronic vs. Pulse Regimen Safety (On-Target, DILI, hERG, BBB)
- **On-target primary pharmacology (15-PGDH / PGE2):** 15-PGDH is a recognized **colorectal tumor suppressor**; sustained systemic inhibition elevates PGE2, promoting adenoma/carcinoma proliferation, EMT, and metastasis. While clinical development of the 15-PGDH inhibitor **MF-300** (`NCT07613684` SAD/MAD completed; `NCT07921420` age-related sarcopenia, not yet recruiting) supports regenerative potential, **chronic daily systemic dosing in aging populations poses an unacceptable oncogenic promotion risk**—requiring **intermittent/pulse regimens** and polyp/dysplasia exclusion.
- **DILI & reactive metabolites:** Although PAINS-free, the **2-naphthyl** ring (epoxidation risk) paired with *O*-dealkylation to a *meta*-aminophenol sulfonamide raises **reactive metabolite / DILI** concerns requiring hepatocyte/GSH-trapping evaluation.
- **hERG:** Lipophilic 3-ring scaffolds (`ALogP 4.18`, PSA `55.40 Å²`) carry moderate hERG risk (partially tempered by absence of a basic amine, since the ethanesulfonamide NH is neutral/weakly acidic), but remains untested.
- **BBB penetration:** PSA `55.40 Å²`, MW `341.43`, and `1` HBD fall squarely within the **CNS-penetrant** window, implying likely brain exposure and central PGE2/off-target effects.

---

### 4. CAS & Commercial Procurement Check
- **`"Catalog"` status is unverified:** Despite `"phase": "Catalog"`, pre-fetched `pubchem_cas` is `[]`, PubChem `RN` is `[]`, and PubChem SIDs (`33208582` ChemSpider, `54056871` DiscoveryGate, `103181946` ChEMBL, `236008741` SureChEMBL) list **no active commercial catalog vendors**—only legacy 1987 patent records (`US-4675405-A`, `EP-0232954-A2`, `JP-S62190159-A`, `HU-198021-B`). Custom synthesis would likely be required.

---

### 5. Recommended Gating Before Any Further Compute
1. **Do not allocate additional GPU MD compute** to `CHEMBL17818` in its current state.
2. Verify commercial stock/custom synthesis feasibility given missing CAS RN.
3. If sourced, run a minimal gate: **(a)** recombinant 15-PGDH enzymatic IC50 with high/low NAD(+) shift, **(b)** human CysLT1/CysLT2 radioligand/FLIPR IC50 + SDR panel counter-screen, and **(c)** mouse/human liver microsome stability + hERG patch-clamp.