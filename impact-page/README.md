# /impact — combined impact page (T.R.U.T.H. Not D.A.R.E. campaign + impact model)

Same set-up as `budget-page/`.

- `impact-block.html` — the full block. **Generated**: edit `src/impact-mockup.dc.html` (the design mockup), then run
  `python3 impact-page/src/build_impact.py impact-page/src/impact-mockup.dc.html impact-page/impact-block.html <IMG_SHA>`
  where IMG_SHA is a commit that holds `impact-page/img/` (images are served from jsDelivr pinned to it).
- `VERSION` — the commit the site loads. `squarespace-loader-block.html` — pasted into the /impact Code Block.
- Design mockup (Claude artifact): https://claude.ai/artifact/ED57aCg3hhY76KfDJGGGKV

Publish: commit `impact-block.html`, push, write that commit's SHA into `VERSION`, commit, push. Roll back: older SHA in `VERSION`.

Direct links: `/impact#campaign`, `/impact#model`, `/impact#give`. `/impactmodel` should redirect to `/impact#model`
(Squarespace Settings → Developer tools → URL mappings: `/impactmodel -> /impact#model 301`).

"Philanthropy so far" uses the same live sum as /budget: 75K base + Pledge total (Apps Script) + the matching pool
(cap 135K from 112,770). Change `POOL` in `src/build_impact.py` together with budget-page's `OSTER`.
