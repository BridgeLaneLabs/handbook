# Tests and CI: what, why, and how to add them

**State: working draft.** A walkthrough for anyone, no experience needed. Read it once, then try the exercise at the bottom.

## What

- A **test** is a few lines of code that use your app and check one thing is true. "The home page loads." "Selling everything closes the trade."
- **CI** (continuous integration) is GitHub running every test by itself, on a clean computer, every time someone opens a pull request or pushes to `main`. The recipe lives in each repo at `.github/workflows/ci.yml`. In GitHub's **Actions** tab it's called **Test, build & ship to UAT**, and its **Run workflow** button rebuilds UAT by hand if a merge didn't start a run.
- The pull request shows the result: a green tick or a red cross. **Red means don't merge.**

## Why

Our flow is local, then UAT, then production ([the loop](README.md#the-loop)). CI is the gate in the middle:

- Only a green `main` builds the image that goes to UAT.
- Only an image that passed UAT is promoted to production, without rebuilding.

So a test that fails stops a bug before any customer, or any UAT tester, sees it. Nobody has to remember to run anything, and it runs the same way for everyone.

## What every repo checks

Every project made from `project-template` runs two stages:

1. **`tests`**, about a minute: Python tests in `tests/`. They talk to the app directly with no Docker and no internet, so they're fast.
   - `test_app.py`: the app starts, `/health` says ok, pages load, plus whatever matters for that product.
   - `test_site_links.py`: every link and image on our own pages points at a file that exists.
2. **`build-and-check`**: builds the Docker image and starts it exactly like you do locally, then checks `/health` and the home page.

Some repos test more. Dent Lines checks production gets the free line board and UAT gets the full one. Trade Tracker runs a whole trade (open, add, trim, close, undo) on a throwaway database. SpadeSys runs its Python tests and builds its React UI. Each repo explains its own in `docs/CI.md`.

## Run the tests yourself

From the repo folder:

```
pip install -r requirements-dev.txt
python -m pytest
```

You'll see dots for passing tests and a summary like `12 passed`. A failure prints which line and what it expected.

## Write your first test

1. Open `tests/test_app.py` in any project repo.
2. Add this at the bottom:

   ```python
   def test_home_page_mentions_us():
       r = client.get("/")
       assert "Bridge Lane Labs" in r.text
   ```

   A test is a function whose name starts with `test_`. It does something, then `assert`s what should be true.
3. Run `python -m pytest`. It should pass.
4. Now break it on purpose: change `"Bridge Lane Labs"` to `"Banana"` and run again. Read the red output. That's what CI shows on a pull request.
5. Put it back, make a branch, push, and open a pull request. Watch the checks run on GitHub.

## Habits

- **Fixed a bug? Add the test that would have caught it**, so it can't quietly come back.
- Tests never touch real data, real servers or the internet. Use a temporary folder and fake the outside world (see `tradetracker/tests/` for examples).
- Keep each test about one thing, with a name that says what it proves.

## Open questions

- [ ] Do we want browser tests (clicking through pages) for the apps, or is this enough for now?
- [ ] Should CI also check that UAT is healthy after each deploy?
