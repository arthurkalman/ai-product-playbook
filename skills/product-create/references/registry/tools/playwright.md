# Playwright · Recommended for web

[Playwright Test](https://playwright.dev/docs/intro) · Apache-2.0 · Optional [axe-core](https://github.com/dequelabs/axe-core) engine MPL-2.0 · Docs reviewed 2026-12-14 · Runtime unverified.

Use an existing project suite first. For an opted-in npm project without a suite, `npm init playwright@latest` scaffolds files and may offer browser downloads. Inspect generated config. Optional axe integration uses `npm install -D @axe-core/playwright`.

Both hosts can run these terminal commands in an initialized project. Substitute the actual spec path.

```sh
npx playwright test --list
npx playwright test tests/export.spec.ts
npx playwright show-report
```

Request “Run the protected export journey with a synthetic clerk account. Assert the resulting file contents and compare the dialog under matching conditions. Report failures without refreshing snapshots.” Use role-based locators, isolated fixtures and a configured test URL. Reports and traces can contain personal data.

For [visual comparisons](https://playwright.dev/docs/test-snapshots) keep platform, fonts, browser version, viewport, motion and data stable. Review intended differences before accepting a new baseline. For [accessibility checks](https://playwright.dev/docs/accessibility-testing), exercise dynamic states and inspect `await new AxeBuilder({ page }).analyze()` after each state becomes visible. Add manual keyboard, zoom and assisted-use checks. A clean scan covers only automated rules.

For native apps or inaccessible browsers use [project scenarios](project.md) with the platform's existing tools. A browser controller for exploration does not replace reproducible project tests.
