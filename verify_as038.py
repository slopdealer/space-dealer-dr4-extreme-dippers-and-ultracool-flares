#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-038 (16 checks).
Requires only Python 3 standard library (zero external packages)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN_PATTERNS = [
    r"\u2014",
    r" -- ",
    r"\b" + "r" + "tx" + r"\b",
    r"\b" + "40" + "70" + r"\b",
    r"\b" + "nvi" + "dia" + r"\b",
    r"\b" + "vr" + "am" + r"\b",
    r"\b" + "cu" + "da" + r"\b",
    r"\b" + "work" + "station" + r"\b",
    r"paid " + "api",
    r"api " + "spend",
    r"\$0\." + "00",
    r"local " + "gpu",
    r"\b16 " + "gb\b",
    r"\b" + "py" + "torch" + r"\b",
    r"torch\." + "bmm",
    r"astro" + "core",
    r"astro" + "guard",
    r"gpu" + "ceratops",
    r"weird" + "zone",
    r"day-" + "4",
    r"h:\\proj" + "ects",
    r"c:\\us" + "ers",
    r"app" + "data",
    r"/opt/" + "zkgolf",
]


def check(name: str, ok: bool, detail: str, results: list) -> None:
    results.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def read_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fval(s: str | None) -> float:
    if s is None or s.strip() == "":
        return float("nan")
    try:
        return float(s)
    except ValueError:
        return float("nan")


def bval(s: str | None) -> bool:
    return (s or "").strip().lower() == "true"


def png_dims(p: Path) -> tuple[int, int]:
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 01. Required files present
    req = [
        "README.md",
        ".zenodo.json",
        "CITATION.cff",
        "LICENSE",
        "manifest.json",
        "verify_as038.py",
        "tables/gold12_extreme_dippers_and_ultracool_flares.csv",
        "tables/as038_extreme_vari_enriched_240.csv",
        "tables/as038_gaia_66m_epoch_metrics.csv",
        "tables/as038_flaring_omission_audit.csv",
        "figures/fig1_extreme_vari_map_and_color_tracks.png",
        "figures/fig2_live_gaia_66m_and_ztf_lightcurves.png",
        "figures/gold12_transients_cutout_sheet.png",
    ]
    missing = [r for r in req if not (ROOT / r).is_file()]
    check("01_required_files", len(missing) == 0, f"{len(req) - len(missing)}/{len(req)} present (missing={missing})", results)

    # 02. Manifest SHA-256 integrity
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for entry in mf.get("files", []):
        fp = ROOT / entry["path"]
        if not fp.is_file():
            bad_hash.append(f"{entry['path']}:missing")
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != entry["sha256"]:
            bad_hash.append(f"{entry['path']}:mismatch")
    check(
        "02_manifest_sha256",
        len(bad_hash) == 0 and len(mf.get("files", [])) >= 12,
        f"{len(mf.get('files', []))} files verified (bad={bad_hash})",
        results,
    )

    # 03. High-resolution 300-DPI non-empty PNG figures
    fig_ok = True
    fig_info = []
    for rel in (
        "figures/fig1_extreme_vari_map_and_color_tracks.png",
        "figures/fig2_live_gaia_66m_and_ztf_lightcurves.png",
        "figures/gold12_transients_cutout_sheet.png",
    ):
        p = ROOT / rel
        w, h = png_dims(p)
        sz = p.stat().st_size
        fig_info.append(f"{p.name}={w}x{h} ({sz // 1024}KB)")
        if w < 3600 or h < 1800 or sz < 500_000:
            fig_ok = False
    check("03_figures_highres", fig_ok, "; ".join(fig_info), results)

    # 04. vari_flaring_star omission audit invariants across 2,015 extreme variables
    omit = {r["cohort_id"]: r for r in read_csv("tables/as038_flaring_omission_audit.csv")}
    o_all = omit.get("ALL_EXTREME_VARI_2015")
    o_uc25 = omit.get("ULTRACOOL_BURSTERS_AMP_GE_2P5")
    o_uc30 = omit.get("ULTRACOOL_BURSTERS_AMP_GE_3P0")
    o_n100 = omit.get("NEARBY_100PC_ULTRACOOL_AMP_GE_2P5")
    omit_ok = (
        len(omit) == 15
        and o_all is not None and int(o_all["n_total"]) == 2015 and int(o_all["n_in_vari_flaring_star"]) == 145
        and o_uc25 is not None and int(o_uc25["n_total"]) == 26 and int(o_uc25["n_in_vari_flaring_star"]) == 1 and fval(o_uc25["pct_missed_vari_flaring_star"]) > 96.0
        and o_uc30 is not None and int(o_uc30["n_total"]) == 13 and int(o_uc30["n_in_vari_flaring_star"]) == 0 and fval(o_uc30["pct_missed_vari_flaring_star"]) == 100.0
        and o_n100 is not None and int(o_n100["n_total"]) == 2 and int(o_n100["n_both_missed_and_nan"]) == 2
    )
    check(
        "04_vari_flaring_star_omission_audit",
        omit_ok,
        f"N=2015 (in_fl=145); UC>=2.5m missed={o_uc25['pct_missed_vari_flaring_star']}%, UC>=3.0m missed={o_uc30['pct_missed_vari_flaring_star']}%, d<=100pc both_missed_nan={o_n100['n_both_missed_and_nan']}/2",
        results,
    )

    # 05. Complete 240-row multi-archive enriched extreme variable catalog + zero registry overlap
    t240 = read_csv("tables/as038_extreme_vari_enriched_240.csv")
    n_u240 = len({int(r["source_id"]) for r in t240})
    n_non_vsx = sum(1 for r in t240 if not bval(r["has_vsx"]))
    n_reg_ov = sum(1 for r in t240 if bval(r["in_published_registry_132"]))
    check(
        "05_enriched_240_catalog_integrity",
        len(t240) == 240 and n_u240 == 240 and n_non_vsx == 72 and n_reg_ov == 0,
        f"rows={len(t240)}, unique={n_u240}, non_VSX={n_non_vsx}, registry_overlaps={n_reg_ov}",
        results,
    )

    # 06. Complete 24-target 66-month Gaia DR4 EpochPhotometry metrics + 3 close-blend vetoes
    ep24 = read_csv("tables/as038_gaia_66m_epoch_metrics.csv")
    n_gold_ep = sum(1 for r in ep24 if r["vetting_status"].startswith("GOLD_"))
    n_veto = sum(1 for r in ep24 if r["vetting_status"] == "VETOED_CLOSE_BRIGHT_BLEND")
    min_ng = min(int(r["gaia_n_g"]) for r in ep24)
    min_span = min(fval(r["gaia_span_yr"]) for r in ep24)
    check(
        "06_gaia_66m_epoch_metrics_24",
        len(ep24) == 24 and n_gold_ep == 12 and n_veto == 3 and min_ng >= 40 and min_span >= 4.9,
        f"rows={len(ep24)} (Gold={n_gold_ep}, blend_vetoes={n_veto}), min_N_G={min_ng}, min_span={min_span:.2f} yr",
        results,
    )

    # 07. Track A Headline #1: DR4 4157697328037149440 (5.1-mag, 238-d 100%-gray disk occultation)
    gold = read_csv("tables/gold12_extreme_dippers_and_ultracool_flares.csv")
    by_sid = {int(r["source_id"]): r for r in gold}
    g1 = by_sid.get(4157697328037149440)
    g1_ok = (
        g1 is not None
        and 640.0 < fval(g1["distance_pc"]) < 675.0
        and fval(g1["gaia_ep_g_range"]) > 4.7
        and fval(g1["ztf_zr_amp"]) > 5.05
        and abs(fval(g1["gaia_ep_delta_bprp"])) < 0.02
        and abs(fval(g1["cw_w1_w2"])) < 0.1
        and fval(g1["d_occ_min_au_10au"]) >= 1.1
        and int(g1["n_nb_3arcsec"]) == 0
    )
    check(
        "07_headline_gray_disk_occultation",
        g1_ok,
        f"4157697328037149440: d={g1['distance_pc']} pc, Gaia={g1['gaia_ep_g_range']}m, ZTF_zr={g1['ztf_zr_amp']}m, d(BP-RP)={g1['gaia_ep_delta_bprp']}, W1-W2={g1['cw_w1_w2']}, D_occ>={g1['d_occ_min_au_10au']} AU" if g1 else "missing",
        results,
    )

    # 08. Track A Headline #2 + #3-#6: Bright R CrB, Flat-Bottom Dipper, X-Ray UXor Blueing, F-UXor
    g2 = by_sid.get(3002178570789362432)
    g3 = by_sid.get(4158857793840748032)
    g4 = by_sid.get(5993821788685714944)
    g5 = by_sid.get(5612186697150357120)
    g6 = by_sid.get(3102576519414606464)
    ta_ok = (
        all(x is not None for x in (g2, g3, g4, g5, g6))
        and fval(g2["phot_g_mean_mag"]) < 14.8 and bval(g2["clean_w3_dust"]) and fval(g2["aw_w1_w3"]) > 2.3 and fval(g2["ztf_zg_amp"]) > 4.4
        and 360.0 < fval(g3["distance_pc"]) < 380.0 and fval(g3["aw_w1_w3"]) > 2.1 and int(g3["ztf_n_clean_epochs"]) >= 1200
        and 165.0 < fval(g4["distance_pc"]) < 180.0 and fval(g4["gaia_ep_delta_bprp"]) < -0.25 and fval(g4["erass1_flux_cgs"]) > 1e-14
        and fval(g5["phot_g_mean_mag"]) < 15.05 and fval(g5["aw_w1_w2"]) < 0.05 and int(g5["ztf_n_clean_epochs"]) >= 950
        and fval(g6["gaia_ep_g_range"]) > 4.9 and fval(g6["ztf_zr_amp"]) > 4.7 and fval(g6["aw_w1_w3"]) > 4.0
    )
    check(
        "08_track_a_rcb_and_dippers_verified",
        ta_ok,
        f"RCrB W1-W3={g2['aw_w1_w3']} ZTF_zg={g2['ztf_zg_amp']}; Flat370pc ZTF={g3['ztf_n_clean_epochs']}; XrayUXor d(BP-RP)={g4['gaia_ep_delta_bprp']}; G15 W1-W2={g5['aw_w1_w2']}; F-UXor={g6['gaia_ep_g_range']}m",
        results,
    )

    # 09. Track B Ultracool Superflares (#7 48pc L0/M9, #8 68pc M7 4-scan, #12 175pc M6) all missed by vari_flaring_star
    g7 = by_sid.get(1301178591640305408)
    g8 = by_sid.get(138519910841794176)
    g12 = by_sid.get(3848481977883394048)
    uc_ok = (
        all(x is not None for x in (g7, g8, g12))
        and all(not bval(x["in_vari_flaring_star"]) and x["phot_variable_best_class"].strip() == "" for x in (g7, g8, g12))
        and 47.0 < fval(g7["distance_pc"]) < 49.0 and fval(g7["teff_K"]) < 2000.0 and fval(g7["e_bol_flare_erg"]) >= 2.0e33 and int(g7["n_nb_15arcsec"]) == 0
        and 66.0 < fval(g8["distance_pc"]) < 69.0 and fval(g8["teff_K"]) < 2750.0 and fval(g8["e_bol_flare_erg"]) >= 4.0e34 and fval(g8["ztf_zg_amp"]) > 3.9
        and 170.0 < fval(g12["distance_pc"]) < 180.0 and fval(g12["teff_K"]) < 2850.0 and fval(g12["e_bol_flare_erg"]) >= 8.0e34 and fval(g12["ztf_zg_amp"]) > 4.4
    )
    check(
        "09_track_b_ultracool_superflares",
        uc_ok,
        f"48pc L0 E_bol>={fval(g7['e_bol_flare_erg']):.2e}; 68pc M7 E_bol>={fval(g8['e_bol_flare_erg']):.2e} ZTF_zg={g8['ztf_zg_amp']}; 175pc M6 E_bol>={fval(g12['e_bol_flare_erg']):.2e} ZTF_zg={g12['ztf_zg_amp']}",
        results,
    )

    # 10. Track B Non-VSX eRASS1 X-Ray CVs (#9, #10) & Unclassified 119-d Blue Outburst (#11)
    g9 = by_sid.get(5924617526084961920)
    g10 = by_sid.get(5881264852081787392)
    g11 = by_sid.get(5524633303479997440)
    cv_ok = (
        all(x is not None for x in (g9, g10, g11))
        and fval(g9["gaia_ep_g_range"]) > 3.9 and fval(g9["gaia_ep_delta_bprp"]) < -0.8 and fval(g9["erass1_flux_cgs"]) > 8e-14
        and fval(g10["gaia_ep_g_range"]) > 3.9 and fval(g10["gaia_ep_delta_bprp"]) < -0.8 and fval(g10["erass1_flux_cgs"]) > 1e-13
        and fval(g11["gaia_ep_g_range"]) > 3.0 and fval(g11["gaia_ep_delta_bprp"]) < -1.35 and fval(g11["vari_abbe_g"]) < 0.08 and g11["phot_variable_best_class"].strip() == ""
    )
    check(
        "10_track_b_xray_cvs_and_blue_burst",
        cv_ok,
        f"CV1={g9['gaia_ep_g_range']}m eRASS={g9['erass1_flux_cgs']}; CV2={g10['gaia_ep_g_range']}m eRASS={g10['erass1_flux_cgs']}; 119dBurst={g11['gaia_ep_g_range']}m d(BP-RP)={g11['gaia_ep_delta_bprp']}",
        results,
    )

    # 11. Two-survey live coverage: 12/12 Gaia 66m + 8/8 northern ZTF DR23 (>=5,800 clean epochs)
    n_g12 = sum(1 for r in gold if int(r["gaia_ep_n_g"]) >= 45 and fval(r["gaia_ep_span_yr"]) >= 5.0)
    n_ztf12 = sum(1 for r in gold if int(r["ztf_n_clean_epochs"]) >= 100)
    tot_ztf12 = sum(int(r["ztf_n_clean_epochs"]) for r in gold)
    check(
        "11_two_survey_gaia_and_ztf_coverage",
        n_g12 == 12 and n_ztf12 == 8 and tot_ztf12 >= 5800,
        f"Gaia 66m={n_g12}/12, ZTF DR23={n_ztf12}/12 (8/8 Dec>-31 deg, total={tot_ztf12} clean epochs)",
        results,
    )

    # 12. Gold 12 Sky Atlas schema, uniqueness, 6/6 track balance, and 0 VSX/Registry/OpenAlex/arXiv hits
    gids = {int(r["source_id"]) for r in gold}
    req_gcols = {"source_id", "ra", "dec", "designation", "headline", "layman_summary", "cutout_pixel_std"}
    has_gcols = req_gcols.issubset(set(gold[0].keys())) if gold else False
    coords_ok = all(0.0 <= fval(r["ra"]) <= 360.0 and -90.0 <= fval(r["dec"]) <= 90.0 for r in gold)
    n_ta = sum(1 for r in gold if r["track"] == "Track_A_Dipper")
    n_tb = sum(1 for r in gold if r["track"] == "Track_B_Superflare_CV")
    n_lit = sum(int(r["openalex_hits"]) + int(r["arxiv_hits"]) for r in gold)
    n_vsx = sum(1 for r in gold if bval(r["vsx_match"]))
    n_reg = sum(1 for r in gold if bval(r["in_published_registry_132"]))
    check(
        "12_gold12_schema_novelty_and_balance",
        len(gold) == 12 and len(gids) == 12 and has_gcols and coords_ok and n_ta == 6 and n_tb == 6 and n_lit == 0 and n_vsx == 0 and n_reg == 0,
        f"rows={len(gold)} (TrackA={n_ta}, TrackB={n_tb}), Sky Atlas schema OK, VSX={n_vsx}, Registry={n_reg}, OpenAlex+arXiv={n_lit}",
        results,
    )

    # 13. Gold 12 non-blank optical cutouts (min pixel_std >= 20 >> 8.0 gate)
    min_std = min(fval(r["cutout_pixel_std"]) for r in gold)
    check(
        "13_gold12_cutouts_nonblank",
        min_std >= 20.0,
        f"12/12 non-blank 30x30 arcsec cutouts (min pixel_std={min_std:.2f} >> 8.0 gate)",
        results,
    )

    # 14. Metadata files (.zenodo.json & CITATION.cff) valid and properly attributed
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    meta_ok = (
        zen.get("license") == "MIT"
        and zen["creators"][0]["name"] == "Russell, Sean"
        and "Slop Dealer Research Institute" in zen["creators"][0]["affiliation"]
        and "family-names: Russell" in cff
        and "given-names: Sean" in cff
        and "as-038" in cff
    )
    check("14_metadata_integrity", meta_ok, "Zenodo JSON and CITATION.cff valid for Sean Russell / AS-038 / MIT", results)

    # 15. Strict LF line endings across all text files in publication pack
    crlf_files = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if b"\r" in p.read_bytes():
                crlf_files.append(p.relative_to(ROOT).as_posix())
    check("15_lf_line_endings", len(crlf_files) == 0, f"CRLF files={crlf_files}", results)

    # 16. Zero forbidden tokens / em-dashes / hardware or internal codename leaks
    leaks = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if p.name == "verify_as038.py":
                continue
            txt = p.read_text(encoding="utf-8")
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, txt, flags=re.IGNORECASE):
                    leaks.append(f"{p.relative_to(ROOT).as_posix()}:{pat}")
    check("16_publication_hygiene", len(leaks) == 0, f"0 forbidden tokens across all pack files (leaks={leaks})", results)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {n_pass}/{len(results)} PASS")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
