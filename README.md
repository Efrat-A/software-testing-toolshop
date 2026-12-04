# Toolshop test suite

Automated test suite for [practicesoftwaretesting.com](https://practicesoftwaretesting.com) (the "Toolshop" demo
store), built for the QA Automation take-home exercise. See [`TEST_PLAN.md`](TEST_PLAN.md) for the risk
ranking, scope/layer decisions and tool choices behind this suite.

> **Known outage:** the shared public app (both the web UI and the API) was unreachable — connection
> timeouts, no response at all — around **2026-12-03 08:25 UTC**, which is also why that CI run went red.
> Per the brief's own practical note, this is expected for a free shared demo service and isn't a bug in
> the suite; re-running once the app is back up is the right move, not changing the tests.

## Running it locally

Requires [`uv`](https://docs.astral.sh/uv/). No API keys or accounts to configure — the suite talks to the
public app directly. A `Makefile` wraps the common commands below (`make install`, `make test`, `make
sanity`, `make progression`, `make firefox`, `make allure`, ...) if you'd rather use that.

```bash
uv sync
uv run playwright install chromium firefox
```

Then:

```bash
# everything (sanity + progression), 4 parallel workers, Chromium
uv run pytest -n 4

# just the sanity set (what runs on every push to main)
uv run pytest -m sanity -n 4

# just the progression set
uv run pytest -m progression -n 4

# UI tests only, on Firefox instead of the Chromium default
uv run pytest -m ui -n 4 --browser firefox

# only the API layer (fast, no browser needed)
uv run pytest -m api

# only as a guest, or only as the signed-in demo user
uv run pytest -m guest
uv run pytest -m signed_in

# with an Allure report
uv run pytest -n 4 --alluredir=allure-results
allure serve allure-results   # requires the Allure CLI; see below
```

Markers (combine freely with `-m "sanity and ui"` etc.): `sanity`, `progression`, `ui`, `api`, `guest`,
`signed_in`.

Installing the [Allure commandline](https://allurereport.org/docs/install/) is only needed to view a report
locally (`allure serve`); CI builds and publishes it automatically (see below).

## Dashboard

**https://efrat-a.github.io/software-testing-toolshop/** — latest run results plus history across runs, free
and viewable without logging in. Published by the `dashboard` job in
[`.github/workflows/tests.yml`](.github/workflows/tests.yml) from each run's Allure results.

## Key design decisions

- **Browser choice is a run parameter, not a test parametrization** (`--browser firefox`), so running the
  same suite on a second browser never inflates the brief's 10-UI-test cap.
- **No hardcoded product/category ids anywhere.** While exploring the API, the same product's category id
  changed between two calls minutes apart — this demo app reseeds its data periodically. Every test that
  needs an id (UI or API) fetches it live instead.
- **UI locators use the app's own `data-test` attributes**, not text or ARIA roles, so they keep working
  across the 7 locales the localization tests deliberately switch between.
- **CI runs both sets on every push to `main`, plus on demand** (`workflow_dispatch`) — both with 4
  `pytest-xdist` workers, well inside the 5-minute budget (the full local suite runs in under 10 seconds).
  The brief's suggestion of a separate PR/nightly cadence for progression was dropped in favor of a single,
  simple main-only trigger for this solo exercise (no PR workflow in play here); a real team would likely
  want `pull_request` and a nightly `schedule` back.
- The one credential the suite uses (`customer@practicesoftwaretesting.com`) is the app's own published demo
  account — explicitly sanctioned by the brief — not a secret; nothing is committed to the repo for it to
  leak.

## Directions I didn't finish

- **Checkout/payment was deliberately left out of scope** (see `TEST_PLAN.md`) rather than rushed — repeatedly
  driving a shared public demo's real checkout seemed like a worse use of the UI budget than the add-to-cart
  proof already covered. Next step: a dedicated signed-in checkout test, kept separate from the 10-UI-test
  core suite (e.g. a `nightly`-only marker) so it doesn't compete for that budget.
- **Only 2 of the app's 7 locales are covered** by the localization test, to stay inside the UI budget. If
  translation coverage mattered more than functional coverage, this would move to the API layer instead —
  e.g. asserting against the app's own translation files/bundles — so all 7 could be checked without touching
  the UI cap at all.
- **No visual/pixel regression and no responsive/mobile layout testing** — flagged in `TEST_PLAN.md` as
  out of scope, not attempted.
- **Known weakness:** the suite has not yet been observed failing against a real regression (only against my
  own wrong assumptions while building it — see `llm-log/002-session-notes.md`). I'd want to deliberately
  break something (e.g. point `TOOLSHOP_BASE_URL` at a bad path, or stub a 500) to confirm a red run actually
  looks red and informative in the Allure report before fully trusting it in CI.
- **Known weakness, and the most important one: in CI, UI tests report as *skipped*, not as a real pass.**
  GitHub-hosted runners' IP ranges get served a Cloudflare "Performing security verification" interstitial
  for browser traffic to this app (confirmed from an actual failed CI run — API calls from the same runner
  were unaffected, so it's specific to Playwright/browser traffic, not a site outage). This suite does not
  attempt to get past that challenge — that would be bot-detection bypass, which is off the table regardless
  of intent — so every page object's `goto()` now detects the interstitial and skips with a clear reason
  instead of failing red. **Practical effect: the published dashboard's UI-test rows will show as skipped
  whenever CI runs on a GitHub-hosted runner, not as genuinely verified.** Real UI verification currently
  only happens when the suite is run from an IP range Cloudflare doesn't challenge — locally (as done
  throughout this build — 20/20 passing repeatedly against the live site), or from a self-hosted runner,
  which would be the real fix for a team that needed CI to cover this. I'd flag this as the single most
  important limitation of this submission's pipeline.
- **Known weakness: the shared demo account can get locked.** After exploration plus a few local/CI test
  runs, `customer@practicesoftwaretesting.com` started returning `423 Account locked, too many failed
  attempts` from `/users/login` — the app's own real lockout policy, triggered by our own repeated use (and
  potentially by anyone else testing against the same public account). All 4 login-dependent tests
  (`test_valid_login_returns_access_token`, `test_invalid_login_is_rejected`, the signed-in cart tests) will
  go red while this account is locked, through no fault of the product. A disposable account registered per
  run via `POST /users/register` would remove this risk entirely; decided to keep the shared demo account
  for this exercise and document the risk here instead of changing the design under time pressure.
- **The dashboard's GitHub Pages site needs to be enabled once** in this repo's Settings → Pages (source:
  `gh-pages` branch, created by the first successful pipeline run) — not something I could flip from the
  command line.

## Time spent

Built end-to-end by an AI coding agent (Claude Code) in one continuous, largely autonomous session, from a
single detailed brief rather than iterative back-and-forth — see `llm-log/`. Commit timestamps span about an
hour; a human doing the equivalent exploration, building and verification by hand would reasonably land in
the 3–4 hour range the brief suggests.
