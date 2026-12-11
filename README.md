# Gaia DR4 Epoch Photometry and ZTF Light Curves of Deep Fades and Ultracool-Dwarf Flare Candidates Absent from the Gaia Flaring-Star Table (AS-038)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** AS-038  
**Paper URL:** `https://slopdealer.com/research/papers/as-038/`  
**License:** MIT

> **Correction notice (9 December 2026).** 1 object is relabelled after a SIMBAD re-check; prior designations are credited for 2 catalogued objects. See the [notice at the end of this file](#correction-notice-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Note (9 December 2026).** Some objects in this study have existing catalogue entries that the text does not mention. See [Further catalogue entries](#further-catalogue-entries-9-december-2026) below.

> **Standard checks notice (9 December 2026).** Notes are added for 4 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 3 objects get a correction or a credit to earlier catalogue entries, with their status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `tables/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Overview

Open-data publication archive for Space Dealer Astronomy Study **AS-038**: a multi-archive investigation of **2,015** extreme-amplitude `gaiadr4.vari_summary` transients (`240` enriched across `AllWISE`, `CatWISE2020`, `2MASS`, `eRASS1`, and `AAVSO VSX`; `72` uncatalogued non-VSX), combining **24 / 24 (`100%`) live 66-month ESA Gaia DR4 Cloud-Parquet `EpochPhotometry` light curves**, live **IRSA ZTF DR23** multi-band monitoring (`2018-2025`), **ESA Gaia DR4 `15"` neighbor isolation audits**, **HEASARC/OpenAlex/arXiv novelty verification**, and **`30" x 30"` optical sky cutouts** (`12 / 12` Gold non-blank, `min pixel_std = 24.0`).

## Headline Findings

1. **Track A (Giant-Disk Occultations, R CrB Star, and Deep UXor Dippers):**
   - **`DR4 4157697328037149440`** (`657.7 pc`, `Teff = 4,946 K`, zero hot inner dust `W1 - W2 = +0.027`, `n_3" = 0`): **`+4.74 mag` Gaia / `5.11 mag` ZTF (`zr = 15.95 -> 21.06`, `tau >= 4.71`)**, **`237.9`-day (`274.9`-day joint)** **fade (depth a lower limit; colour at depth affected by neighbours)** (`BP - RP = 1.509` baseline vs. `1.512` at `+1.72 mag` recovery depth, `Delta(BP-RP) = +0.003 mag`), requiring an opaque circumsecondary disk/ring system with **`D_occ >= 1.16-1.89 AU`** for circular `a = 5-10 AU` orbits.
   - **`DR4 3002178570789362432`** (bright `G = 14.70`, `856.9 pc`, `Teff = 6,148 K`, clean `AllWISE W1 - W3 = +2.359` at `SNR = 45.1, w3rchi2 = 0.929`): `107` Gaia epochs (`3.01 mag`, `16` fade visits over `1,708 d`) + `633` ZTF epochs (`zg = 4.505 mag`, `zr = 3.966 mag`) matching the known ASAS-SN young-star variable ASASSN-V J063346.12-100650.1; its absolute magnitude is 7 to 10 mag too faint for an R CrB star.
   - Plus `370 pc` `248.3`-day flat-bottomed eclipse **`DR4 4158857793840748032`** (`D_occ >= 1.25 AU`, `W1 - W3 = +2.20`, `1,271` ZTF epochs), `171 pc` eRASS1 X-ray UXor with scattered-light blueing **`DR4 5993821788685714944`** (`4.19 mag`, `Delta(BP-RP) = -0.331`), bright zero-warm-dust solar-type dipper **`DR4 5612186697150357120`** (`W1 - W2 = -0.023`, `986` ZTF epochs), and `4.96 mag` dusty F-star UXor **`DR4 3102576519414606464`** (`1,171` ZTF epochs).
2. **Track B (`gaiadr4.vari_flaring_star` Omission Audit, Monster Ultracool M6-L0 Superflares, X-Ray CVs, and 119-Day Blue Outburst):**
   - **Omission Systematic (`N = 2,015`):** `gaiadr4.vari_flaring_star` misses **`69.77%` (`30 / 43`)** of all ultracool bursters, **`96.15%` (`25 / 26`)** of `>= 2.5 mag` ultracool superflares, **`100.00%` (`13 / 13`)** of `>= 3.0 mag` extreme ultracool superflares, and **`100.00%` (`2 / 2`)** of nearby `d <= 100 pc` extreme ultracool superflares (leaving both `phot_variable_best_class = NaN`).
   - **`DR4 1301178591640305408`** (`48.06 pc`, `Teff = 1,928 K` L0/M9, `0` neighbors in `15"`, `NaN`): `-3.55 mag` `G` (`-5.86 mag` `BP_mean`, `9.38 mag` full `BP` range) superflare decaying over `1.78 hr` (`tau = 23.6 min`, `L_bol,peak = 3.30x L_bol,quies`, **`E_bol >= 2.30e33 erg`**) + second `-1.12 mag` Gaia flare `2.67 yr` later + ZTF `zr` flares (`-1.23 mag` `catflags = 0`, plus single-frame `catflags = 1` `-4.16 mag` candidate).
   - **`DR4 138519910841794176`** (`67.66 pc` M7, `n_5" = 0`, `NaN`): 4-consecutive-scan `7.78-hr` two-phase exponential cooling curve (`14.95 -> 16.98 -> 17.72 -> 17.77`, `tau_imp = 46.5 min`, `tau_grad = 3.18 hr`, **`E_bol >= 4.68e34 erg`**) + pristine `catflags = 0` ZTF `zg = 17.66` (`3.96 mag`) and `zr = 17.18` (`2.46 mag`) superflares (`1,138` epochs).
   - **`DR4 3848481977883394048`** (`174.9 pc` M6, `n_5" = 0`, `NaN`): `4.23-hr` Gaia superflare (**`E_bol >= 8.38e34 erg`**) + second `-1.32 mag` Gaia flare + pristine `catflags = 0` **`4.47 mag` ZTF `zg` superflare** (`570` epochs) and `85-min` time-resolved `zr` flare.
   - Plus two candidate `eRASS1` X-ray CVs (**`DR4 5924617526084961920`** and **`DR4 5881264852081787392`**: `3.94-3.99 mag`, `11-12` blue outburst visits) and the unclassified smooth `119.2`-day double-peaked `-2.91 mag` blue accretion outburst (**`DR4 5524633303479997440`**, `abbe = 0.070`, `Delta(BP-RP) = -1.407`).

## Archive Contents

- `tables/gold12_extreme_dippers_and_ultracool_flares.csv`: Gold 12 flagship portfolio with Sky Atlas columns, multi-survey photometry, isolation, novelty, physics lower bounds, and cutout metrics.
- `tables/as038_extreme_vari_enriched_240.csv`: All `240` multi-archive enriched extreme variables (`168` VSX, `72` non-VSX).
- `tables/as038_gaia_66m_epoch_metrics.csv`: Complete 66-month Gaia DR4 + ZTF DR23 metrics and `15"` isolation audit for all `24` vetted targets (`12` Gold, `9` supplemental, `3` close-blend vetoes).
- `tables/as038_flaring_omission_audit.csv`: Cohort breakdown of the `gaiadr4.vari_flaring_star` and `phot_variable_best_class = NaN` omission systematic across `2,015` extreme variables.
- `figures/fig1_extreme_vari_map_and_color_tracks.png`: 300-DPI 3-panel variability landscape, CMD omission gap, and 66-month physical color tracks.
- `figures/fig2_live_gaia_66m_and_ztf_lightcurves.png`: 300-DPI 6-panel joint 66-month Gaia DR4 + ZTF DR23 light-curve gallery.
- `figures/gold12_transients_cutout_sheet.png`: 300-DPI 12-panel `30" x 30"` optical sky cutout contact sheet.
- `verify_as038.py`: Standalone zero-dependency Python 3 verification suite (`16/16 PASS`).
- `manifest.json`: LF-normalized SHA-256 checksum manifest.

## Reproducibility Verification

Run the standalone pure-stdlib verifier from this directory:

```bash
python verify_as038.py
```

Expected result: `SUMMARY: 16/16 PASS`.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 3 objects with a specific SIMBAD type or at least five references: **1** is identified in the literature as a different kind of object, which offers a conventional explanation for the reported signal, and is now listed as under review; **2** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `5612186697150357120` | Gaia DR4 5612186697150357120 | 2MASS J07353433-2725242 | T Tauri star | 3 | **Under Review (Known Object).** The literature identifies this object as H-alpha emission T Tauri star in the CMa region (SIMBAD: 2MASS J07353433-2725242, 3 references). That prior classification offers a conventional explanation for the signal reported here. |
| `1301178591640305408` | Gaia DR4 1301178591640305408 | 2MASS J16443963+2600128 | brown dwarf | 9 | Status unchanged. |
| `3102576519414606464` | Gaia DR4 3102576519414606464 | 2MASS J06583439-0356456 | young stellar object candidate | 2 | Status unchanged. |

## Further catalogue entries (9 December 2026)

The SIMBAD re-check recorded elsewhere in this file searched within 3 arcseconds of the Gaia 2016 position. That radius misses stars with large proper motions, and that re-check did not include the variable-star catalogues. A further check run on the same day found the additional entries below. The check searched SIMBAD at the year-2000 position of each star and matched positions against AAVSO VSX, the ASAS-SN variable star catalogue, the ZTF catalogue of periodic variables (Chen et al. 2020) and the Multiple Star Catalog (Tokovinin 2018).

Where the text above describes one of these objects as uncatalogued, new, absent from VSX or unclassified, this table supersedes that description. The measurements reported in this study are not changed by this section.

| Gaia DR4 source ID | Name used in this study | Existing entry | Catalogue | Listed type | Separation (arcsec) |
|---|---|---|---|---|---|
| `3002178570789362432` | Gaia DR4 3002178570789362432 | ASASSN-V J063346.12-100650.1 | ASAS-SN variable stars | YSO | 0.06 |
| `5881264852081787392` | Gaia DR4 5881264852081787392 | ASASSN-V J145923.94-561401.4 | ASAS-SN variable stars | ROT:; period 207.01 d | 1.62 |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 4 objects of this study are affected: for **4** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `3002178570789362432` | Gaia DR4 3002178570789362432 | Unchanged: Under Review (Known Object) | Listed in ASAS-SN as ASASSN-V J063346.12-100650.1 (young stellar object); its absolute magnitude is 7 to 10 mag too faint for an R CrB star, and the R CrB label came from the Gaia classifier, not a spectrum. This position is in the Kostov et al. (2025, ApJS 279, 50) list of TESS targets selected by machine learning for possible eclipses; that list is not a catalogue of confirmed eclipsing binaries (corrected 11 December 2026). |
| `5881264852081787392` | Gaia DR4 5881264852081787392 | Unchanged: Under Review (Known Object) | Listed in ASAS-SN as ASASSN-V J145923.94-561401.4 (possible rotational variable, 207 d); its absolute magnitude lies on the main sequence and three Gaia sources lie within 4 arcsec. 3 neighbouring Gaia sources lie within 4 arcsec (the closest 2.6 arcsec away, 2.31 mag fainter), close enough for blended light to affect this object's photometry. |
| `5924617526084961920` | Gaia DR4 5924617526084961920 | Unchanged: Gold Discovery | A neighbouring Gaia source lies 2.87 arcsec away (0.69 mag fainter), close enough for blended light to affect this object's photometry. |
| `5993821788685714944` | Gaia DR4 5993821788685714944 | Unchanged: Gold Discovery | Listed as a co-moving young member of the Sco-Cen OB association (A&A 677, A59, 2023); its dusty fade is our finding. The eRASS1 detection likelihood is 7.4, below the reliability floor of 8, and no other X-ray catalogue confirms it, so the X-ray detection is not secure. |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 3 objects get a correction or a credit to earlier catalogue entries, with their status unchanged.

Machine-readable copy: `tables/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `3102576519414606464` | Gaia DR4 3102576519414606464 | Gold Discovery | Also listed as an ATLAS variable (Heinze et al. 2018), with 0.41 mag scatter and a 518 day period. |
| `4157697328037149440` | Gaia DR4 4157697328037149440 | Gold Discovery | Also listed as a low-amplitude ATLAS variable (Heinze et al. 2018, period 0.237 days); ATLAS did not record the deep fade reported here. |
| `4158857793840748032` | Gaia DR4 4158857793840748032 | Gold Discovery | Also listed as an ATLAS variable (Heinze et al. 2018) with a 688 day period. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the eROSITA all-sky survey (eRASS1) on the Spectrum-Roentgen-Gamma mission; the WISE and NEOWISE missions, with data from the NASA/IPAC Infrared Science Archive; the Two Micron All Sky Survey; the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX); the All-Sky Automated Survey for Supernovae; the Multiple Star Catalog (Tokovinin). Earlier designations and papers for individual objects are credited in the tables and notes above.
