# Changelog

All notable changes to the maintained source of the essays and supporting material.
Original Substack publication dates are not changed by edits here.

## Unreleased

- Rewrote the README introduction around the question "As AI makes it easier to build, how do we
  get better at creating value?" and removed the note about the previous series name.
- Essay IV §5: the reusable-assurance example now uses a $15,000 setup cost (break-even at about
  84 changes) to match Figure 4; it previously used $20,000 (about 112 changes). Table updated.
- Added `GLOSSARY.md`: 22 terms quoted verbatim from the essays, each linked to its source
  section, including the three clocks and how ODD differs from test-driven development.
- Renamed the abbreviation FTVO to FTTVO (Feature Time to Validated Outcome) in Essays I, III
  and VI, for consistency with FTTCC and FTTS. Figures 1.5, 3.8, 6.2 and 6.6 still show FTVO
  in the artwork until they are regenerated.
- Essay VI §4 now credits Essay I (not Essay III) with introducing the three clocks.
- Replaced outdated essay titles with the current ones: "The Engineer as a Mini-Founder" is now
  "The Rise of the Mini-Founder" (Essays IV and VI navigation, Essay X table, Appendix A table),
  and "The Power Law of Human Talent in the AI Era" is now "The Power Law of Human Talent"
  (Essay VI navigation). The Essay V URL slug `the-engineer-as-a-mini-founder` is unchanged.
- Linked each essay's Previous/Next lines to the neighbouring essay in this repository
  (Essay I's Next link previously pointed to Substack). Link text is unchanged.
- Added each work's cover plate from `brand/covers/` at the top of the essay, above the series
  line, matching the Substack posts. Alt text comes from `catalog.json`.
- Renamed the series from *The Economics of Execution* to *The Economics of AI-Native Execution*
  in the essays, Appendix A, the field guide and the README (31 mentions in 12 files).
  Essay titles, headings, figure paths and original publication dates are unchanged.
  The brand kit in `brand/kit/` is original reference material and keeps the earlier name.
- Added `edition.json` (series title) and `tools/check_edition.py`, which verifies the current
  edition against the baseline checksums without changing them.
- Filled `published_url` in `catalog.json` for all 11 works with the original Substack posts,
  and added `archive_url` for the copies at christianarredondo.build/writing. Each Substack
  URL was taken from the archive page's "Read the full post" link and confirmed to load with
  the matching title (checked 2026-12-29).
- Added the "Empirical evidence" pointer to Appendix A at the end of Essays VIII and X,
  matching the other essays and the updated Substack posts (2026-12-29).
- Added `CITATION.cff` (version 1.0, released 2026-12-28, with the author's ORCID iD).
- Added README with essay index, CHANGELOG and .gitignore.

## Baseline import — December 2026 edition

- Imported the handoff seed unmodified: 10 essays and Appendix A, 51 figures,
  11 cover plates, the brand kit, the Outcome Review field guide, `catalog.json`
  and `import-sha256.json`.
- The imported text reflects the published prose with restored tables and equations.
- `tools/check_import.py` verifies this baseline against the recorded checksums.
  Those checksums are provenance for the import and are never refreshed.
