"""Generate 1-click downloadable Lab Packs (.zip with 3D .sdf, .pdb receptor/poses, PyMOL .pml, .csv & 1-page protocol)."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import csv
import io
import json
from pathlib import Path
import sys
from typing import Any
import zipfile

from rdkit import Chem
from rdkit.Chem import AllChem

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR / "src") not in sys.path:
    sys.path.insert(0, str(ROOT_DIR / "src"))

from autobalance import _is_clinical_phase  # noqa: E402

DOCS_DIR = ROOT_DIR / "docs"
LAB_PACKS_DIR = DOCS_DIR / "lab_packs"
POSES_DIR = DOCS_DIR / "poses"
TARGETS_DIR = ROOT_DIR / "targets"

TARGET_ASSAY_PROTOCOLS: dict[str, dict[str, str]] = {
    "15pgdh": {
        "positive_control": "SW033291 (IC50 ~1.5 nM, CAS 459147-39-8)",
        "assay": "Recombinant human 15-PGDH + PGE2 + NAD+ -> NADH fluorescence (Ex 340 nm / Em 460 nm); counter-screen p38a MAPK.",
    },
    "cd38": {
        "positive_control": "78c (IC50 ~5-7 nM, CAS 1700637-55-3)",
        "assay": "Recombinant human CD38 ectodomain + epsilon-NAD+ -> etheno-ADP-ribose fluorescence (Ex 300 nm / Em 410 nm); counter-screen BST-1 / PARP-1 / SIRT1.",
    },
    "nlrp3": {
        "positive_control": "MCC950 / CRID3 (IC50 ~7.5 nM, CAS 210826-40-7)",
        "assay": "THP-1 or murine BMDM macrophages primed with LPS + nigericin -> IL-1beta ELISA & LDH pyroptosis readout.",
    },
    "nnmt": {
        "positive_control": "JBSNF-000088 / 6-methoxynicotinamide (IC50 ~1.8 uM) or 5-amino-1MQ",
        "assay": "Recombinant human NNMT + SAM + nicotinamide -> SAH / 1-MNA LC-MS or SAHH-coupled fluorometric assay.",
    },
    "hsd11b1": {
        "positive_control": "AZD4017 / Carbenoxolone (IC50 < 20 nM)",
        "assay": "Human 11beta-HSD1 microsomes/recombinant + cortisone + NADPH -> cortisol HTRF/ELISA; counter-screen 11beta-HSD2.",
    },
    "ephx2": {
        "positive_control": "t-AUCB / TPPU (IC50 ~1-3 nM, CAS 1222780-33-7)",
        "assay": "Recombinant human sEH (EPHX2) + PHOME fluorogenic substrate (Ex 330 nm / Em 465 nm).",
    },
    "maob": {
        "positive_control": "Selegiline / Safinamide (reversible IC50 ~100 nM, CAS 133865-89-1)",
        "assay": "Recombinant human MAO-B + kynuramine or Amplex Red H2O2 coupled assay; counter-screen MAO-A.",
    },
    "rock2": {
        "positive_control": "Belumoduil / KD025 (IC50 ~105 nM, CAS 911417-87-3)",
        "assay": "Recombinant human ROCK2 kinase + ATP + peptide substrate (ADP-Glo / TR-FRET); counter-screen ROCK1.",
    },
}


def _pdbqt_to_pdb(pdbqt_text: str) -> str:
    """Convert a docked model-1 PDBQT string into clean standard heavy-atom PDB."""
    lines: list[str] = []
    in_model = False
    has_models = "MODEL " in pdbqt_text
    for raw in pdbqt_text.splitlines():
        if has_models:
            if raw.startswith("MODEL"):
                if in_model:
                    break
                in_model = True
                continue
            if raw.startswith("ENDMDL"):
                break
            if not in_model:
                continue
        if not raw.startswith(("ATOM  ", "HETATM")):
            continue
        aname = raw[12:16].strip()
        # Strip Vina AutoDock atom-type suffix and keep standard PDB 1..66 + element
        ad_type = raw[77:79].strip() if len(raw) >= 79 else ""
        elem = "".join(c for c in ad_type if c.isalpha())[:2].upper()
        if not elem:
            elem = "".join(c for c in aname if c.isalpha())[:1].upper()
        if elem in ("H", "HD"):
            continue
        if elem in ("OA", "NA", "SA"):
            elem = elem[0]
        elif elem in ("A",):
            elem = "C"
        base = raw[:66].ljust(66)
        lines.append(f"{base}          {elem:>2s}  ")
    if lines:
        lines.append("END")
    return "\n".join(lines) + ("\n" if lines else "")


def _mol3d_from_smiles(smiles: str, name: str) -> Chem.Mol | None:
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    mol_h = Chem.AddHs(mol)
    params = AllChem.ETKDGv3()
    params.randomSeed = 42
    rc = AllChem.EmbedMolecule(mol_h, params)
    if rc == 0:
        try:
            AllChem.MMFFOptimizeMolecule(mol_h, maxIters=120)
        except Exception:
            pass
        out = Chem.RemoveHs(mol_h)
    else:
        out = Chem.Mol(mol)
        AllChem.Compute2DCoords(out)
    out.SetProp("_Name", str(name or "candidate"))
    return out


def _pack_phase_rank(phase: Any) -> int:
    pl = str(phase or "").strip().lower()
    if pl in {"otc/nutra", "otc", "nutraceutical", "gras", "launched", "approved", "phase 4"}:
        return 0
    if "phase 3" in pl:
        return 1
    return 2


def _select_top_candidates(
    t: dict[str, Any],
    enr_map: dict[str, dict[str, Any]],
    purch_by_id: dict[str, dict[str, Any]],
    limit: int = 15,
) -> list[dict[str, Any]]:
    ranked: list[tuple[int, int, int, float, dict[str, Any]]] = []
    merged: list[dict[str, Any]] = list(t.get("pearls", []))
    seen = {str(x.get("id") or "") for x in merged}
    for h in t.get("top_hits", []):
        hid = str(h.get("id") or "")
        if hid and hid not in seen:
            merged.append(h)
            seen.add(hid)
    for p in merged:
        pid = str(p.get("id") or "")
        if not pid:
            continue
        if not _is_clinical_phase(p.get("phase")):
            continue
        av = str(p.get("audit_verdict") or "")
        if av == "REJECTED_CLINICAL_SAFETY":
            continue
        mdv = str(p.get("md_verdict") or "")
        pur = purch_by_id.get(pid) or {}
        enr = enr_map.get(pid) or {}
        in_stock = bool(pur.get("in_stock") or (enr.get("sourcing") or {}).get("in_stock"))
        if mdv == "STABLE_EXPLICIT":
            tier = 0
        elif av == "PROMISING_NOVEL":
            tier = 1
        elif mdv == "STABLE_BINDER":
            tier = 2
        else:
            tier = 3
        ph_rank = _pack_phase_rank(p.get("phase"))
        stock_rank = 0 if in_stock else 1
        sc = float(p.get("consensus_kcal") if p.get("consensus_kcal") is not None else (p.get("score_kcal") if p.get("score_kcal") is not None else 0.0))
        ranked.append((tier, ph_rank, stock_rank, sc, p))
    ranked.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    return [x[4] for x in ranked[:limit]]


def _build_pymol_script(tid: str, primary_pdb: str, pose_files: list[str], pocket_residues: list[str]) -> str:
    res_nums = sorted(
        {
            "".join(ch for ch in tag.split("_")[0] if ch.isdigit())
            for tag in (pocket_residues or [])[:25]
            if any(ch.isdigit() for ch in tag)
        }
    )
    res_sel = " or ".join(f"resi {n}" for n in res_nums) if res_nums else "all"
    lines = [
        f"# OpenAgingLab 1-Click PyMOL Session for {tid.upper()} ({primary_pdb})",
        "reinitialize",
        "bg_color white",
        "set ray_opaque_background, 1",
        "set cartoon_transparency, 0.2",
        f"load {tid}_receptor.pdb, receptor",
        "show cartoon, receptor",
        "color slate, receptor",
        f"select pocket, receptor and ({res_sel})",
        "show sticks, pocket",
        "util.cbaw pocket",
        "select cofactors, receptor and hetatm",
        "show sticks, cofactors",
        "color yelloworange, cofactors",
    ]
    for idx, pf in enumerate(pose_files[:5], start=1):
        obj = f"hit_{idx}_{Path(pf).stem[:24]}"
        lines.extend(
            [
                f"load {pf}, {obj}",
                f"show sticks, {obj}",
                f"distance hbonds_{idx}, {obj}, receptor, 3.5, mode=2",
                f"hide labels, hbonds_{idx}",
            ]
        )
    if pose_files:
        lines.append("zoom receptor within 10 of hit_1_" + Path(pose_files[0]).stem[:24])
    else:
        lines.append("zoom pocket")
    return "\n".join(lines) + "\n"


def build_lab_packs(
    targets_out: list[dict[str, Any]],
    finalist_enrichment: dict[str, dict[str, Any]],
    purchasable_catalog: dict[str, Any] | list[dict[str, Any]] | None,
) -> list[dict[str, Any]]:
    """Build docs/lab_packs/<tid>_lab_pack.zip for every validated target with >= 1 pearl."""
    LAB_PACKS_DIR.mkdir(parents=True, exist_ok=True)
    if isinstance(purchasable_catalog, dict):
        pur_list = list(purchasable_catalog.get("items") or [])
    elif isinstance(purchasable_catalog, list):
        pur_list = purchasable_catalog
    else:
        pur_list = []
    purch_by_id: dict[str, dict[str, Any]] = {str(x.get("id")): x for x in pur_list if x.get("id")}

    manifest: list[dict[str, Any]] = []
    for t in targets_out:
        if not t.get("benchmark_passed") or not (t.get("pearls") or t.get("top_hits")):
            continue
        tid = str(t.get("target_id") or "")
        if not tid:
            continue

        top_cands = _select_top_candidates(t, finalist_enrichment, purch_by_id, limit=15)
        if not top_cands:
            continue
        clinical_ids = {
            str(x.get("id") or "")
            for x in (list(t.get("pearls") or []) + list(t.get("top_hits") or []))
            if _is_clinical_phase(x.get("phase"))
        }

        t_json_path = TARGETS_DIR / tid / "target.json"
        t_meta = json.loads(t_json_path.read_text(encoding="utf-8")) if t_json_path.exists() else {}
        confs = t_meta.get("conformations") or t.get("conformations") or []
        c0 = confs[0] if confs else {}
        primary_pdb = str(c0.get("pdb_id") or "")
        rec_pdb_rel = str(c0.get("receptor_pdb") or "")
        rec_pdb_path = ROOT_DIR / rec_pdb_rel if rec_pdb_rel else (TARGETS_DIR / tid / f"{primary_pdb}_receptor.pdb")
        pocket_residues = list(c0.get("pocket_residues") or [])

        proto = TARGET_ASSAY_PROTOCOLS.get(
            tid,
            {
                "positive_control": "Known ChEMBL nanomolar reference inhibitor (IC50 <= 100 nM)",
                "assay": f"Biochemical enzymatic / target engagement assay for {t.get('name', tid.upper())}.",
            },
        )

        # Build rows (main candidates + SAR panel rows from finalist_enrichment if present for this target)
        csv_rows: list[dict[str, Any]] = []
        sdf_mols: list[Chem.Mol] = []
        pose_entries: list[tuple[str, str]] = []
        n_in_stock = 0

        for p in top_cands:
            pid = str(p["id"])
            enr = finalist_enrichment.get(pid) or {}
            pur = purch_by_id.get(pid) or {}
            sc = enr.get("scoring") or {}
            src_info = enr.get("sourcing") or {}
            xm = p.get("md_extra_metrics") or {}

            vina_kcal = sc.get("vina_kcal") if sc.get("vina_kcal") is not None else p.get("consensus_kcal")
            vinardo_kcal = sc.get("vinardo_kcal") if sc.get("vinardo_kcal") is not None else pur.get("vinardo_kcal")
            le = sc.get("le") if sc.get("le") is not None else pur.get("le")
            lle = sc.get("lle") if sc.get("lle") is not None else pur.get("lle")
            cas = str(src_info.get("cas") or pur.get("cas") or "")
            pub_cid = int(src_info.get("pubchem_cid") or pur.get("pubchem_cid") or 0)
            in_stock = bool(src_info.get("in_stock") or pur.get("in_stock"))
            if in_stock:
                n_in_stock += 1
            mmgbsa = xm.get("mmgbsa_kcal_mean") if xm.get("mmgbsa_kcal_mean") is not None else p.get("md_interaction_kcal")

            row = {
                "ID": pid,
                "NAME": p.get("name") or pid,
                "TARGET": tid,
                "ROLE": "primary_candidate",
                "SMILES": p.get("smiles") or "",
                "VINA_KCAL": vina_kcal if vina_kcal is not None else "",
                "VINARDO_KCAL": vinardo_kcal if vinardo_kcal is not None else "",
                "LE": le if le is not None else "",
                "LLE": lle if lle is not None else "",
                "MD_VERDICT": p.get("md_verdict") or "",
                "RMSD_A": p.get("md_rmsd_mean_A") if p.get("md_rmsd_mean_A") is not None else "",
                "MMGBSA_KCAL": mmgbsa if mmgbsa is not None else "",
                "CAS": cas,
                "IN_STOCK": "YES" if in_stock else "NO",
                "PUBCHEM_CID": pub_cid if pub_cid > 0 else "",
                "AUDIT_VERDICT": p.get("audit_verdict") or "",
                "NOTE": p.get("audit_reason") or "",
            }
            csv_rows.append(row)

            m3 = _mol3d_from_smiles(row["SMILES"], str(row["NAME"]))
            if m3 is not None:
                for k, v in row.items():
                    if k != "SMILES":
                        m3.SetProp(k, str(v))
                sdf_mols.append(m3)

            pose_src = POSES_DIR / f"{pid}.pdbqt"
            if pose_src.exists():
                pdb_txt = _pdbqt_to_pdb(pose_src.read_text(encoding="utf-8", errors="replace"))
                if pdb_txt.strip():
                    pose_entries.append((f"poses/{pid}_pose.pdb", pdb_txt))

        # Append SAR mini-panel analogs & negative controls for clinical finalists targeting tid
        sar_notes: list[str] = []
        for fid, enr in finalist_enrichment.items():
            if str(enr.get("target_id") or "") != tid or str(fid) not in clinical_ids:
                continue
            sar = enr.get("sar_panel") or {}
            lead_name = str(enr.get("name") or fid)
            sar_items = list(sar.get("analogs") or [])
            if sar.get("negative_control"):
                sar_items.append(sar["negative_control"])
            if sar_items:
                sar_notes.append(f"### SAR Mini-Panel around `{lead_name}` ({fid})")
            for sitem in sar_items:
                s_row = {
                    "ID": sitem.get("id") or "",
                    "NAME": f"{lead_name}_{sitem.get('id')}",
                    "TARGET": tid,
                    "ROLE": sitem.get("role") or "sar_analog",
                    "SMILES": sitem.get("smiles") or "",
                    "VINA_KCAL": sitem.get("vina_kcal") if sitem.get("vina_kcal") is not None else "",
                    "VINARDO_KCAL": sitem.get("vinardo_kcal") if sitem.get("vinardo_kcal") is not None else "",
                    "LE": sitem.get("le") if sitem.get("le") is not None else "",
                    "LLE": "",
                    "MD_VERDICT": "",
                    "RMSD_A": "",
                    "MMGBSA_KCAL": "",
                    "CAS": sitem.get("cas") or "",
                    "IN_STOCK": "YES" if sitem.get("has_vendors") else "NO",
                    "PUBCHEM_CID": sitem.get("pubchem_cid") or "",
                    "AUDIT_VERDICT": "SAR_PANEL",
                    "NOTE": sitem.get("rationale") or sitem.get("origin") or "",
                }
                csv_rows.append(s_row)
                sm3 = _mol3d_from_smiles(s_row["SMILES"], s_row["NAME"])
                if sm3 is not None:
                    for k, v in s_row.items():
                        if k != "SMILES":
                            sm3.SetProp(k, str(v))
                    sdf_mols.append(sm3)
                sar_notes.append(
                    f"- `{s_row['ROLE']}` **{s_row['ID']}**: Vina `{s_row['VINA_KCAL']}` kcal/mol | "
                    f"CAS `{s_row['CAS'] or '-'}` | InStock `{s_row['IN_STOCK']}` — {s_row['NOTE']}"
                )

        # Build 1-page printable README_LAB_PROTOCOL.md
        md_lines = [
            f"# OpenAgingLab Wet-Lab Pack — {t.get('name', tid.upper())} (`{tid}`)",
            "",
            f"- **UniProt / ChEMBL**: `{t.get('uniprot','')}` / `{t.get('chembl_target_id','')}`",
            f"- **Structures**: " + ", ".join(f"{c.get('pdb_id','')} ({c.get('resolution','')} A)" for c in confs),
            f"- **Blind Benchmark**: **AUROC = {t.get('auroc','')}** | EF10% = {t.get('ef10','')}x | Cutoff = `{t.get('pearl_cutoff','')} kcal/mol`",
            f"- **Positive Control**: {proto['positive_control']}",
            f"- **Recommended Assay**: {proto['assay']}",
            f"- **Biological Rationale**: {t.get('aging_rationale','')}",
            "",
            "## Top Screened Candidates",
            "| Candidate | Vina (kcal/mol) | Vinardo | LE | MD / RMSD | CAS | In Stock | Audit |",
            "| :--- | :---: | :---: | :---: | :--- | :--- | :---: | :--- |",
        ]
        for r in csv_rows:
            if r["ROLE"] != "primary_candidate":
                continue
            md_str = f"{r['MD_VERDICT']} ({r['RMSD_A']} A)" if r["MD_VERDICT"] else "-"
            md_lines.append(
                f"| `{r['NAME']}` | {r['VINA_KCAL']} | {r['VINARDO_KCAL'] or '-'} | {r['LE'] or '-'} | "
                f"{md_str} | {r['CAS'] or '-'} | {r['IN_STOCK']} | {r['AUDIT_VERDICT'] or '-'} |"
            )
        if sar_notes:
            md_lines.extend(["", *sar_notes])
        md_lines.extend(
            [
                "",
                "## Files Included",
                f"- `{tid}_candidates.sdf`: 3D SDF for Maestro / DataWarrior / PyMOL / ChimeraX",
                f"- `{tid}_candidates.csv`: Full tabular summary",
                f"- `{tid}_receptor.pdb` + `poses/*.pdb`: Prepared receptor & docked Vina poses",
                "- `view_in_pymol.pml`: Open directly in PyMOL (`pymol view_in_pymol.pml`)",
                "",
                "## Open Collaboration & Co-Authorship",
                "Zero patent claims on repurposing leads. Labs testing any candidate (positive or negative) can submit results via https://openaginglab.org/wetlab.html or mailto:contact@openaginglab.org.",
            ]
        )

        csv_buf = io.StringIO()
        fieldnames = list(csv_rows[0].keys())
        writer = csv.DictWriter(csv_buf, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(csv_rows)

        sdf_buf = io.StringIO()
        sdf_writer = Chem.SDWriter(sdf_buf)
        for m in sdf_mols:
            sdf_writer.write(m)
        sdf_writer.close()

        pml_text = _build_pymol_script(tid, primary_pdb, [pe[0] for pe in pose_entries], pocket_residues)

        zip_path = LAB_PACKS_DIR / f"{tid}_lab_pack.zip"
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("README_LAB_PROTOCOL.md", "\n".join(md_lines) + "\n")
            zf.writestr(f"{tid}_candidates.csv", csv_buf.getvalue())
            zf.writestr(f"{tid}_candidates.sdf", sdf_buf.getvalue())
            if rec_pdb_path.exists():
                zf.write(rec_pdb_path, arcname=f"{tid}_receptor.pdb")
            for pose_rel, pdb_txt in pose_entries:
                zf.writestr(pose_rel, pdb_txt)
            zf.writestr("view_in_pymol.pml", pml_text)

        manifest.append(
            {
                "target_id": tid,
                "name": str(t.get("name") or tid.upper()),
                "zip_rel": f"lab_packs/{tid}_lab_pack.zip",
                "size_kb": round(zip_path.stat().st_size / 1024.0, 1),
                "n_candidates": len(top_cands),
                "n_sar_rows": sum(1 for r in csv_rows if r["ROLE"] != "primary_candidate"),
                "n_poses": len(pose_entries),
                "n_in_stock": n_in_stock,
                "positive_control": proto["positive_control"],
                "auroc": t.get("auroc"),
            }
        )

    return manifest
