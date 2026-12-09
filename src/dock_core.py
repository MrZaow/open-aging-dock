"""Shared 3D docking, ligand preparation, contact analysis, and novelty utilities."""

from __future__ import annotations

import os

if os.name == "nt":
    os.environ.setdefault("OPENBLAS_CORETYPE", "SANDYBRIDGE")

import re
import shutil
import subprocess
import tempfile
from pathlib import Path


def resolve_vina_exe(root_dir: Path) -> Path:
    """Resolve AutoDock Vina binary across Windows, macOS Apple Silicon, and Linux."""
    env_bin = os.environ.get("VINA_BIN")
    if env_bin and Path(env_bin).exists():
        return Path(env_bin)
    exe_name = "vina.exe" if os.name == "nt" else "vina"
    local_bin = root_dir / "bin" / exe_name
    if local_bin.exists():
        return local_bin
    which_bin = shutil.which("vina")
    if which_bin:
        return Path(which_bin)
    return local_bin

import numpy as np
from meeko import MoleculePreparation, PDBQTWriterLegacy
from rdkit import Chem, DataStructs
from rdkit.Chem import AllChem, Descriptors, FilterCatalog, QED, rdFingerprintGenerator
from rdkit.Chem.MolStandardize import rdMolStandardize

ORGANIC_ELEMENTS = {"C", "H", "N", "O", "S", "F", "Cl", "Br", "I", "P"}

_PAINS_PARAMS = FilterCatalog.FilterCatalogParams()
_PAINS_PARAMS.AddCatalog(FilterCatalog.FilterCatalogParams.FilterCatalogs.PAINS)
_PAINS_CATALOG = FilterCatalog.FilterCatalog(_PAINS_PARAMS)

_BRENK_PARAMS = FilterCatalog.FilterCatalogParams()
_BRENK_PARAMS.AddCatalog(FilterCatalog.FilterCatalogParams.FilterCatalogs.BRENK)
_BRENK_CATALOG = FilterCatalog.FilterCatalog(_BRENK_PARAMS)

_LFC = rdMolStandardize.LargestFragmentChooser()
_MFG = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)


def morgan_fp(mol: Chem.Mol):
    """Compute 2048-bit radius-2 Morgan fingerprint."""
    return _MFG.GetFingerprint(mol)


def max_tanimoto_to_fps(mol: Chem.Mol, ref_fps: list) -> float:
    """Return maximum Tanimoto similarity between `mol` and reference fingerprints."""
    if not ref_fps:
        return 0.0
    fp = morgan_fp(mol)
    sims = DataStructs.BulkTanimotoSimilarity(fp, ref_fps)
    return float(max(sims)) if sims else 0.0


def standardize_and_profile(smiles: str, skip_heavy_checks: bool = False) -> tuple[Chem.Mol | None, dict]:
    """Desalt/standardize SMILES and compute physicochemical + PAINS/Brenk descriptors."""
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None, {"error": "invalid_smiles"}
    if "." in smiles:
        mol = _LFC.choose(mol)
    if mol is None or mol.GetNumHeavyAtoms() < 6:
        return None, {"error": "too_small"}

    elems = {a.GetSymbol() for a in mol.GetAtoms()}
    if not elems.issubset(ORGANIC_ELEMENTS):
        return None, {"error": f"non_organic_elements:{sorted(elems - ORGANIC_ELEMENTS)}"}

    mw = float(Descriptors.MolWt(mol))
    rotb = int(Descriptors.NumRotatableBonds(mol))
    if skip_heavy_checks and not (180.0 <= mw <= 560.0 and rotb <= 9):
        return None, {"error": "mw_or_rotb_out_of_range"}

    qed = float(QED.qed(mol))
    if skip_heavy_checks and qed < 0.60:
        return None, {"error": "low_qed"}

    clogp = float(Descriptors.MolLogP(mol))
    tpsa = float(Descriptors.TPSA(mol))
    hbd = int(Descriptors.NumHDonors(mol))
    hba = int(Descriptors.NumHAcceptors(mol))
    if skip_heavy_checks:
        can_smi = Chem.MolToSmiles(mol, isomericSmiles=True)
        return mol, {
            "canonical_smiles": can_smi,
            "inchi_key": can_smi,
            "mw": round(mw, 2),
            "clogp": round(clogp, 2),
            "tpsa": round(tpsa, 2),
            "hbd": hbd,
            "hba": hba,
            "rotb": rotb,
            "qed": round(qed, 4),
            "pains_count": 0,
            "brenk_count": 0,
        }

    pains_count = len(_PAINS_CATALOG.GetMatches(mol))
    brenk_count = len(_BRENK_CATALOG.GetMatches(mol))
    can_smi = Chem.MolToSmiles(mol, isomericSmiles=True)
    inchi_key = Chem.MolToInchiKey(mol)

    return mol, {
        "canonical_smiles": can_smi,
        "inchi_key": inchi_key,
        "mw": round(mw, 2),
        "clogp": round(clogp, 2),
        "tpsa": round(tpsa, 2),
        "hbd": hbd,
        "hba": hba,
        "rotb": rotb,
        "qed": round(qed, 4),
        "pains_count": pains_count,
        "brenk_count": brenk_count,
    }


def prepare_ligand_pdbqt(mol: Chem.Mol, seed: int = 42) -> tuple[str | None, str | None]:
    """Generate 3D ETKDGv3 + MMFF94 conformer and convert to Meeko PDBQT string."""
    mol3d = Chem.AddHs(mol)
    params = AllChem.ETKDGv3()
    params.randomSeed = seed
    status = AllChem.EmbedMolecule(mol3d, params)
    if status != 0:
        params.useRandomCoords = True
        status = AllChem.EmbedMolecule(mol3d, params)
    if status != 0:
        return None, "etkdg_embed_failed"

    try:
        rc = AllChem.MMFFOptimizeMolecule(mol3d, maxIters=250)
        if rc == -1:
            AllChem.UFFOptimizeMolecule(mol3d, maxIters=250)
    except Exception:
        try:
            AllChem.UFFOptimizeMolecule(mol3d, maxIters=250)
        except Exception:
            pass

    try:
        prep = MoleculePreparation()
        setups = prep.prepare(mol3d)
        pdbqt_str, is_ok, err = PDBQTWriterLegacy.write_string(setups[0])
        if not is_ok or not pdbqt_str:
            return None, f"meeko_failed:{err}"
        return pdbqt_str, None
    except Exception as exc:
        return None, f"meeko_exception:{exc}"


def extract_first_model_pdbqt(out_pdbqt: str) -> tuple[float | None, str]:
    """Extract best Vina affinity (kcal/mol) and MODEL 1 PDBQT block."""
    # Windows Vina builds can pad output PDBQT buffers with trailing NUL bytes,
    # which PostgreSQL JSONB strictly rejects (`22P05`).
    out_pdbqt = out_pdbqt.replace("\x00", "")
    best_kcal: float | None = None
    model_lines: list[str] = []
    in_model_1 = False
    has_models = False

    for line in out_pdbqt.splitlines(keepends=True):
        if line.startswith("MODEL"):
            has_models = True
            parts = line.split()
            if len(parts) >= 2 and parts[1] == "1":
                in_model_1 = True
                model_lines.append(line)
                continue
            if in_model_1:
                break
        if has_models and not in_model_1:
            continue
        if line.startswith("REMARK VINA RESULT:") and best_kcal is None:
            m = re.search(r"REMARK VINA RESULT:\s+([-+]?\d+\.\d+)", line)
            if m:
                best_kcal = float(m.group(1))
        model_lines.append(line)
        if line.startswith("ENDMDL") and in_model_1:
            break

    return best_kcal, "".join(model_lines).replace("\x00", "")


def run_vina_dock(
    vina_exe: Path,
    receptor_pdbqt: Path,
    ligand_pdbqt_str: str,
    box: dict,
    exhaustiveness: int = 8,
    seed: int = 42,
    cpu: int = 1,
    timeout_s: int = 180,
    scoring: str = "vina",
) -> dict:
    """Run AutoDock Vina 1.2.7 deterministically in an isolated temp dir."""
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        lig_path = tmp / "lig.pdbqt"
        out_path = tmp / "out.pdbqt"
        lig_path.write_text(ligand_pdbqt_str, encoding="utf-8")

        cmd = [
            str(vina_exe),
            "--receptor", str(receptor_pdbqt),
            "--ligand", str(lig_path),
            "--center_x", f"{box['center_x']:.3f}",
            "--center_y", f"{box['center_y']:.3f}",
            "--center_z", f"{box['center_z']:.3f}",
            "--size_x", f"{box['size_x']:.3f}",
            "--size_y", f"{box['size_y']:.3f}",
            "--size_z", f"{box['size_z']:.3f}",
            "--exhaustiveness", str(exhaustiveness),
            "--num_modes", "3",
            "--cpu", str(cpu),
            "--seed", str(seed),
            "--out", str(out_path),
        ]
        if scoring and scoring != "vina":
            cmd.extend(["--scoring", str(scoring)])
        try:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout_s,
            )
        except subprocess.TimeoutExpired:
            return {"ok": False, "error": f"vina_timeout_{timeout_s}s"}
        if proc.returncode != 0 or not out_path.exists():
            return {
                "ok": False,
                "error": (proc.stderr or proc.stdout or f"vina_rc_{proc.returncode}")[-400:],
            }
        raw_out = out_path.read_text(encoding="utf-8", errors="replace")
        best_kcal, pose1 = extract_first_model_pdbqt(raw_out)
        if best_kcal is None:
            return {"ok": False, "error": "no_vina_affinity_parsed"}
        return {
            "ok": True,
            "affinity_kcal": best_kcal,
            "pose_pdbqt": pose1,
        }


def parse_receptor_atoms(receptor_pdb_path: Path) -> tuple[np.ndarray, list[str], np.ndarray]:
    """Parse heavy atoms from receptor PDB -> (coords, res_tags, is_polar)."""
    coords = []
    res_tags = []
    is_polar = []
    for line in receptor_pdb_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.startswith(("ATOM  ", "HETATM")):
            continue
        atom_name = line[12:16].strip()
        elem = line[76:78].strip().upper() if len(line) >= 78 else ""
        if not elem:
            elem = re.sub(r"[^A-Za-z]", "", atom_name)[:1].upper()
        if elem == "H":
            continue
        try:
            x = float(line[30:38])
            y = float(line[38:46])
            z = float(line[46:54])
        except ValueError:
            continue
        res_name = line[17:20].strip()
        chain = line[21:22].strip() or "A"
        res_seq = line[22:26].strip()
        coords.append([x, y, z])
        res_tags.append(f"{res_name}{res_seq}_{chain}")
        is_polar.append(elem in {"N", "O", "S", "MN", "ZN", "MG"})
    return (
        np.array(coords, dtype=np.float32),
        res_tags,
        np.array(is_polar, dtype=bool),
    )


def parse_pose_heavy_atoms(pose_pdbqt_str: str) -> tuple[np.ndarray, np.ndarray]:
    """Parse ligand heavy atoms from PDBQT MODEL 1 -> (coords, is_polar)."""
    coords = []
    is_polar = []
    for line in pose_pdbqt_str.splitlines():
        if not line.startswith(("ATOM  ", "HETATM")):
            continue
        ad_type = line[77:79].strip().upper() if len(line) >= 78 else line.split()[-1].upper()
        if ad_type in {"H", "HD"}:
            continue
        try:
            x = float(line[30:38])
            y = float(line[38:46])
            z = float(line[46:54])
        except ValueError:
            continue
        coords.append([x, y, z])
        is_polar.append(ad_type in {"N", "NA", "NS", "O", "OA", "OS", "S", "SA", "F"})
    if not coords:
        return np.zeros((0, 3), dtype=np.float32), np.zeros(0, dtype=bool)
    return np.array(coords, dtype=np.float32), np.array(is_polar, dtype=bool)


def compute_3d_contacts(
    receptor_pdb_path: Path,
    pose_pdbqt_str: str,
    pocket_residues: list[str] | None = None,
) -> dict:
    """Compute 3D heavy-atom pocket contacts (<=4.0 A) and polar contacts (<=3.5 A)."""
    rec_xyz, rec_tags, rec_polar = parse_receptor_atoms(receptor_pdb_path)
    lig_xyz, lig_polar = parse_pose_heavy_atoms(pose_pdbqt_str)
    if len(rec_xyz) == 0 or len(lig_xyz) == 0:
        return {"n_pocket_contacts": 0, "n_polar_contacts": 0, "contacted_residues": []}

    # Squared Euclidean distance matrix (N_lig, N_rec)
    diff = lig_xyz[:, None, :] - rec_xyz[None, :, :]
    d2 = np.sum(diff * diff, axis=2)

    contact_mask = np.any(d2 <= 16.0, axis=0)  # <= 4.0 A
    contacted_all = sorted({rec_tags[i] for i in np.where(contact_mask)[0]})
    if pocket_residues:
        pocket_set = set(pocket_residues)
        pocket_hits = [r for r in contacted_all if r in pocket_set]
    else:
        pocket_hits = contacted_all

    # Polar contacts (N/O/S/F on ligand within 3.5 A of polar receptor atoms)
    polar_pairs = d2[np.ix_(lig_polar, rec_polar)] <= 12.25  # <= 3.5 A
    polar_rec_indices = np.where(rec_polar)[0][np.any(polar_pairs, axis=0)] if polar_pairs.size else []
    polar_res = sorted({rec_tags[int(i)] for i in polar_rec_indices})

    return {
        "n_pocket_contacts": len(pocket_hits),
        "n_polar_contacts": len(polar_res),
        "contacted_residues": pocket_hits[:15],
        "polar_residues": polar_res[:10],
    }
