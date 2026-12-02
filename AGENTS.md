# Pro-Log authoring instructions

These rules apply to all new and edited Pro-Log pages.

- Goku's current Markdown renderer does not support pipe-table syntax. Never use Markdown pipe tables in article or index source. Use native HTML <table>, <thead>, <tbody>, <tr>, <th scope="col"> and <td> with allow_html enabled. Escape cell content appropriately.
- Use a horizontally scrollable wrapper for wide data tables; align numerical columns right and use tabular numerals. Use the existing theme variables for text, borders and header surfaces, not hard-coded light-only colors. Preserve the established minimal site typography and spacing.
- Check the generated HTML, not only the Markdown source. Each intended table must produce a real table element and no literal pipe-table separator rows. Inspect mobile layout and both light and dark modes when browser validation is available.
- Commit durable source changes to master and publish the generated site to gh-pages. Verify the expected page and its navigation links in gh-pages before claiming publication; when manual deployment is necessary, keep source and generated output synchronized.
- Preserve experimental results, negative evidence, citations, and explicit limitations. Do not silently change numeric values while editing presentation.

## Multimedia publishing

For every Pro-Log article, read and follow [.agents/skills/pro-log/SKILL.md](.agents/skills/pro-log/SKILL.md). Select the strongest explanatory medium for each major claim: reproducible charts and diagrams, native Goku interactive figures, Manim animations (including narrated MP4 and labeled GIFs when appropriate), and accessible static alternatives. Verify asset fingerprints, media playback, captions and mathematical rendering in generated output. Do not treat Pro-Log as text-only; do not fabricate visual evidence or add decorative media by quota.
