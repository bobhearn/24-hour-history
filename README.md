# 24-hour record history

IAU 24-hour world and age-group records for women and men, with the full progression of each, published at
https://bobhearn.github.io/24-hour-history/.

## Files

- `data/marks.py` — every record mark: athlete, distance, date, place, surface, and source notes.
- `src/page.html` — the page template. `scripts/build.py` adds the data and writes `site/index.html`.
- `scripts/iau_check.py` — compares IAU's current 24-hour tables with ours.

Pushing to `main` rebuilds and publishes the page. To preview locally: `python scripts/build.py`, then open `site/index.html`.

## Sources and rules

- Age-group and world records are the marks in IAU's record tables, read from every copy archived on the Wayback
  Machine from October 2010 to November 2026.
- Until 2016 IAU kept separate road, track, and indoor tables. A mark from those years is included only if it was the
  best on any surface in at least one table. Marks IAU listed and later dropped are left out.
- Age groups are by age on the first day of the race.
- The world record progression before IAU's tables (status `WB`, shown as "world best") comes from the DUV
  ultramarathon statistics database, plus Charles Rowell's 1882 mark from Adrian Stott's history on iRunFar (2023). These are
  the best marks known at the time, not ratified records.
- `EVENTS` in `data/marks.py` gives the DUV event of each mark's race; the page links the place to it. For a split, it is DUV's 24-hour split event.
- Surfaces come from IAU's tables, or from DUV where IAU gives none.
- Where IAU and DUV disagree on a date of birth or race date, we use DUV's.
- IAU's tables show Sorokin's 2021 mark as 309.339 km; we use the race result, 309.399 km.

## Weekly check

Every Monday a GitHub Action reads https://iau-ultramarathon.org/iau-records.html and compares each current 24-hour
record with ours. If anything differs, the run fails and GitHub emails the repo owner; the run's summary lists the
new marks. Add a new record to `data/marks.py` and push.
