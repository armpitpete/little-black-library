# Volume 001 — Production proof

**Status:** First typeset proof generated; final proof inspection and corrections remain in progress.  
**Trim:** 110 × 178 mm.  
**PDF:** 16 pages, 1,165,161 bytes.  
**First proof SHA-256:** `805aca464fa35c34aaa0f00e0fa9c789eb02d5cec622215a0a9563720010f544`.

## Existing production toolchain

This proof uses the already-installed Pandoc and XeLaTeX toolchain used by Book System OS. It adds a volume-specific template and Lua filter only; no new publishing service or software has been introduced. Miniature Book Imposer is retained for later imposition, but its currently accepted profiles are A6/A7/A8, not this 110 × 178 mm trim. No custom profile has been added and no imposition or print run has been authorised.

## Design

- Black front-cover proof with collection number, title and author.
- Blank versos before the interior title page and essay opening.
- Interior title page adapted from the 1729 title-page wording and typography.
- EB Garamond, 10 pt body, 1.12 line spacing.
- Inner margin 15 mm; outer margin 11 mm; top 13 mm; bottom 14 mm.
- 3.5 mm paragraph indent, running headers and centred page numbers.
- Original floral rules, opening landscape woodcut and decorated initial.
- Actual small-cap styling for IRELAND, LAPLANDERS, TOPINAMBOO and ENGLAND.
- One concise edition note at the end.

## Build

Run `python3 build_volume_001.py` from this directory. Required tools are Pandoc, XeLaTeX, Poppler utilities and EB Garamond. The build script checks page geometry, embedded fonts, the complete word sequence and punctuation sequence against the accepted manuscript, small-cap markup, missing characters and overfull lines.

## Proof boundary

This is a single-page reading proof with a front-cover concept, not a printer-imposed file or final cover wrap. Spine width, back cover, bleed and printer-specific settings require measured binding specifications. No printing is authorised.

The first visual review covered the full 16-page proof in page contact sheets and a closer inspection of the cover, title page and opening. No obvious clipping or missing page furniture was seen. A final print-size page-by-page proof remains outstanding.

**Packaging status:** the build script, edition note, rights record and inspection record are committed. The first proof PDF and four source ornament assets are currently in the isolated production worktree on Merrin; the Merrin SentinelX connection dropped before those binary files could be transferred into this branch. Do not treat the repository as a complete reproducible package until the assets and PDF are committed.
