# Test Plan — Toolshop (practicesoftwaretesting.com)

## 1. Risks (ranked)

1. **Cart & pricing correctness.** Wrong prices (including `$0.00`), wrong cart totals/quantities, or items that silently fail to add are the most damaging bugs for a store — they cost revenue and trust directly.
2. **Catalog & search/filter correctness.** Categories, brand filters and search returning wrong, empty or mismatched results block the core "browse → find → buy" path before a customer ever reaches the cart.
3. **Broken navigation (404s / dead links).** The menu bar, category links and product links are the site's skeleton; a 404 here blocks everything downstream and is trivial to automate against.
4. **Auth & session handling.** Login failing, or guest/signed-in state leaking into the wrong cart/session, blocks purchases for logged-in users and is a trust/security concern.
5. **Localization regressions.** With 7 languages (EN/DE/EL/ES/FR/NL/TR) offered, missed translations or broken strings on key pages (e.g. buttons reverting to a default locale) degrade the experience for a large share of real users, though the functional impact is usually cosmetic.
6. **Shared-service flakiness.** The app is a free, publicly shared demo with real concurrent users and demo-data resets. Flaky/slow responses are an operational risk to the *suite's* reliability, not necessarily a product bug — the suite must be resilient to this (sensible timeouts/retries, no load testing).

## 2. Scope and layers

| Area | Layer | Why |
|---|---|---|
| Site-up / catalog has products | API + 1 UI smoke | API confirms the backend serves data fast and deterministically; one real page load confirms the front end actually renders for a user — "up" means both. |
| Prices never zero/negative, cart math (add/qty/total) | **API** | Deterministic business logic, best verified directly against response data — no need to pay for browser rendering to check a number. |
| Navigation (menu tabs → correct URL, no 404) | **UI** (Playwright) | Routing/rendering is a browser concern; can only be meaningfully verified by driving real navigation. |
| Categories updating the product filters | **UI** | Same reason — this is about the Angular UI state (checked filter ↔ URL ↔ results), not a pure API concern. |
| Product page localization (button text changes with locale) | **UI** | Translation rendering is an Angular/i18n concern; not observable through the API. |
| Add to cart (guest & signed-in) | **UI** (1 of each) + **API** (deeper cases) | One real end-to-end browser flow per user state proves it actually works for a user; quantity/multi-item/edge cases are cheaper and faster to verify at the API layer. |
| Login | **API** (success/failure) + implicitly exercised by the 2 signed-in UI flows | Fast, deterministic; no need for a dedicated UI login test beyond what the cart flow already covers. |

**UI budget (hard cap: 10 across the whole suite, every parametrized variation counts):**
1–2. Sanity smoke: homepage loads & lists products; guest can add a product to cart.
3–5. Progression: menu tabs (Home / Contact / Sign in) navigate to the right, non-404 URL — parametrized, 3 cases.
6–7. Progression: selecting a category updates the active filter and results — parametrized over 2 categories.
8–9. Progression: product-page action buttons translate when the locale changes — parametrized over 2 locales.
10. Progression: a signed-in user can add a product to cart.

To keep this cap stable regardless of which browser the suite runs on, **browser choice is a run parameter, not a test parametrization** — the same 10 tests run against Chromium or Firefox via `pytest-playwright`'s `--browser` flag / CI matrix, so running on a second browser never multiplies the counted UI cases.

API tests are not capped; they cover product listing/pricing, categories, search, login (valid/invalid), and cart creation/add/quantity/total, including guest vs. authenticated carts.

## 3. Out of scope (deliberately)

- **Checkout/payment completion.** Repeatedly driving real checkout on a shared public demo adds noise/order data for other users and is higher risk for lower marginal confidence than the add-to-cart proof we already have; also keeps the suite within the "no load testing, be considerate" constraint.
- **Full translation coverage** (all 7 languages × all pages) — sampled 2 languages on the one page called out, to stay inside the UI budget.
- **Visual/pixel regression** — no baseline-image tooling budgeted for this exercise.
- **Performance/load testing** — explicitly disallowed (shared free service, ≤4 workers).
- **Responsive/mobile layouts** — a separate viewport matrix we didn't have budget for.
- **Security testing** (SQLi/XSS/auth-bypass probing) — a distinct discipline from functional regression; flagged as a gap, not covered here.
- **Third-party/Google sign-in, forgot-password email flow** — not automatable without a real mailbox/OAuth test identity inside this time box.

## 4. Approach

- **Python + pytest** as the runner: markers, parametrize, fixtures and `pytest-xdist` parallelism are all first-class, and it's a natural fit for both the API and UI layers in one suite.
- **Playwright** (`pytest-playwright`) for the UI layer — reliable auto-waiting, and multi-browser support (Chromium/Firefox) without extra plumbing.
- **`requests`** for the API layer — no abstraction needed for a small, stable set of REST calls against the documented API.
- **`uv`** as the package manager, for fast, reproducible, lockfile-based installs in CI.
- **`allure-pytest`** for reporting; CI publishes the Allure report (with run history) to **GitHub Pages** as the public, login-free dashboard.
- **Test data:** the app's own public demo account (`customer@practicesoftwaretesting.com`) is used for signed-in tests, as explicitly sanctioned by the brief. This is example data belonging to the practice app itself, not a real credential, and nothing secret is committed.
- **Markers:** `sanity` / `progression` (which set), `ui` / `api` (which layer), `guest` / `signed_in` (which user state) — lets CI select subsets (`-m "sanity"`, `-m "progression"`) and lets future contributors filter along any of these axes.
- **Parallelism:** `pytest-xdist -n 4`, matching the brief's 4-worker ceiling for the shared app.

## What changed

The overall risk ranking, scope/layers and out-of-scope list held up as
written. Two things changed once building started (see `llm-log/` for the
full narrative):

- **Product/category ids turned out to be unstable.** While probing the
  API, the same product's category id changed between two calls a few
  minutes apart — this demo app's data is reseeded periodically. The plan
  didn't anticipate that, but it reinforces the layer choices already made:
  every test (UI and API) now resolves any id it needs live, right before
  using it, instead of ever hardcoding one.
- **"Categories updating the filters" meant something slightly different
  in practice than assumed.** The original assumption was that visiting a
  category page leaves that category's own checkbox checked in the filter
  panel. It doesn't — instead, the filter panel's *available subcategory
  options* change to match the category you're in (e.g. Hammer/Hand
  Saw/... for Hand Tools vs. Grinder/Sander/... for Power Tools). The
  category-filter test asserts on that instead, which is a more accurate
  check of the actual behaviour than the original assumption would have
  been.

No change to the UI test budget (still exactly 10) or to the tool/approach
choices in Section 4.

One more thing surfaced after the suite was built and pushed: the shared
public demo account (`customer@practicesoftwaretesting.com`) returned
`423 Account locked, too many failed attempts` after the combination of
manual exploration and repeated local/CI test runs hit its login endpoint
enough times in a short window. This is the real app enforcing its own
account-lockout policy, not a suite bug — but it is a genuine instance of
risk #6 (shared-service flakiness) landing on *our own* signed-in tests
specifically, via a mechanism the original risk entry didn't call out by
name. Considered switching to a disposable, suite-registered account per
run (via `POST /users/register`) to remove the shared-contention risk
entirely, but decided to keep the shared demo account and document the
risk instead — see README "Directions I didn't finish".

A second, more structural issue surfaced on the first real CI run: the
app's host serves a **Cloudflare "Performing security verification"
interstitial to browser traffic from GitHub-hosted runners' IP ranges**
(confirmed from the actual CI failure output — a "Performing security
verification" page with a Cloudflare Ray ID, instead of the real app).
Plain API calls from the same runner were unaffected (the sanity API test
passed in that same job) — this is specifically about browser/Playwright
traffic. This suite does not attempt to get past that challenge (that
would be bot-detection bypass, which is out of bounds regardless of
intent); instead, every page object's `goto()` now checks for that
interstitial and calls `pytest.skip()` with a clear reason if it's shown,
so CI reports "skipped, environment-blocked" rather than a false red for
UI tests. See README "Directions I didn't finish" for what this means in
practice for the published dashboard.

Lastly, CI's trigger was simplified on request from "every push, PRs,
nightly and on demand" down to **push to `main` plus on-demand
(`workflow_dispatch`) only** — there's no PR workflow in this solo
exercise, so the extra triggers were mostly theoretical. A real team
adopting this suite would likely want `pull_request` and a nightly
`schedule` back; noted in the README.

One more pipeline bug, found from two separate runs each getting a
different job cancelled at the exact same step: `timeout-minutes: 5` had
been set at the **job** level, covering environment setup (`uv sync`,
`playwright install --with-deps` — apt-get installing Chromium's system
libraries, not just downloading the browser) *and* the actual test run.
Setup alone can approach 5 minutes on a cold runner, so whichever job
drew the slower runner got force-cancelled mid-install — not a manual
cancel, not a test failure. The brief's 5-minute budget is about actual
test execution against the shared app, not CI bootstrapping, so the fix
moves the 5-minute limit to just the "Run sanity/progression tests" step
and gives each job a more generous 15-minute ceiling overall.
