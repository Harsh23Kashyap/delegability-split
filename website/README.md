# website

The public site: a first screen with the question, the finding and the control, a factor bench over the Table 2 values for both surveys (compare, step-through, export), and closed disclosures for method and limits. Vite and TypeScript, no framework.

- build/project_data.py writes public/data.json from claims.json and results/eval/eval.json; build/check_projection.py checks every value against those files.
- tools/check_export.py checks a downloaded export.
- UI-SPEC.md and palette.json hold the design; UNSLOP_REVIEW.md the design review.

```
npm ci
npm run build
npm run check
npm run preview
```

`SITE_BASE` sets the base path (default `./`). The preview binds 127.0.0.1.
