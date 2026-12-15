# Pro-Log authoring instructions

These rules apply to all new and edited Pro-Log pages.

- Goku's current Markdown renderer does not support pipe-table syntax. Never use Markdown pipe tables in article or index source. Use native HTML <table>, <thead>, <tbody>, <tr>, <th scope="col"> and <td> with allow_html enabled. Escape cell content appropriately.
- Use a horizontally scrollable wrapper for wide data tables; align numerical columns right and use tabular numerals. Use the existing theme variables for text, borders and header surfaces, not hard-coded light-only colors. Preserve the established minimal site typography and spacing.
- Check the generated HTML, not only the Markdown source. Each intended table must produce a real table element and no literal pipe-table separator rows. Inspect mobile layout and both light and dark modes when browser validation is available.
- Commit durable source changes to master and publish the generated site to gh-pages. Verify the expected page and its navigation links in gh-pages before claiming publication; when manual deployment is necessary, keep source and generated output synchronized.
- Preserve experimental results, negative evidence, citations, and explicit limitations. Do not silently change numeric values while editing presentation.

## Multimedia publishing

For every Pro-Log article, read and follow [.agents/skills/pro-log/SKILL.md](.agents/skills/pro-log/SKILL.md). Select the strongest explanatory medium for each major claim: reproducible charts and diagrams, native Goku interactive figures, Manim animations (including narrated MP4 and labeled GIFs when appropriate), and accessible static alternatives. Verify asset fingerprints, media playback, captions and mathematical rendering in generated output. Do not treat Pro-Log as text-only; do not fabricate visual evidence or add decorative media by quota.

## Agent discovery and analytics

After every Zig build run `python3 scripts/vendor-katex.py` (exact Goku KaTeX version, same-origin fonts and rendering) and then `python3 scripts/public-discovery.py` before publishing to gh-pages. The integration is configured by `publishing.json`; its regression suite is `python3 scripts/test-public-discovery.py`. Publish only intentionally public content. Keep valid canonical metadata, robots policy at the origin root, sitemap/feed URLs, llms.txt, research.json, and per-page Markdown text extracts synchronized with the rendered site. Respect noindex/nosnippet exclusions. Cloudflare auto-injection is the default, manual beacon requires a public site token and must not duplicate auto-injection. See [Goku public discovery integration](https://github.com/protimroy/goku/blob/feature/scientific-publishing-foundation/docs/public-discovery.md). Verify live crawl/analytics separately; do not claim model-training inclusion.

## Mobile-first acceptance criteria

Every page must be usable at 320px and 390px phone widths, 768px tablet and 1440px desktop, in light and dark modes. Do not conceal document overflow using body overflow-x:hidden. Wide equations, tables and plots may scroll inside clearly bounded local containers. Use legible 16px mobile body text and input controls, touch-friendly navigation, collapsible contents on narrow screens, responsive media and reduced-motion support. Keep the viewport meta tag and allow pinch zoom. Run `python3 scripts/check-mobile.py` against the production build after installing Playwright Chromium; inspect screenshots and console errors in the mobile-audit workflow artifact. No claim of mobile compatibility until browser tests pass; real Safari/iOS testing is additional.


## Visual reference

The Engineering Log index and Dagster article are the canonical design. Follow `docs/site-design-system.md`; preserve the ordinary Goku/Bulma page shell and use Distill-style scientific components within it. No per-article global typography, palette or shell overrides.

Editorial refinements may adjust type hierarchy, leading, whitespace and component styling, but must preserve Bulma's existing light/dark palette, navbar, title mark and page geometry. Use the shared component classes in `docs/site-design-system.md`; no new page-specific themes.

Use the original Dagster type scale and site identity. Scientific component refinements remain; long articles use the shared sticky right-hand Contents rail on desktop and a collapsible disclosure on mobile. Validate navigation and local scrolling, not a separate page theme.
