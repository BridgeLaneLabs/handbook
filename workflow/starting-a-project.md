# Starting a project

**State: working draft.** What "started" means, so an unfinished template never looks like a real project.

## Why this page exists

A new repo made from the template once had vision docs and a README describing the planned app in the present tense, but the template setup had never been run. An AI assistant read the README, believed the app existed, and built a side feature on an empty template. Nothing was wrong with the assistant. The repo was telling a story the code didn't back up.

So: a project is **started** only when every box below is ticked, and a robot checks the parts a robot can check.

## The start checklist

- [ ] **Template setup run, then deleted.** `init.ps1` has filled in the name, product name, address and port, and `init.ps1` / `init.sh` are gone.
- [ ] **Port taken from the list.** A row for this repo is in [the port list](ports.md), and `compose.yaml` uses that port on `127.0.0.1`.
- [ ] **Dev proxy name set up** (optional on other people's computers). `compose.dev-proxy.yaml` has the `.localhost` address; your `.env` turns it on.
- [ ] **README tells the truth.** It opens with a `## Status` section: *What works today* and *Planned*. Until there's a real feature, it says **Status: scaffold only**.
- [ ] **First real route, with a test.** One thing the product actually does, beyond `/health`, and a test in `tests/` that proves it.
- [ ] **CI green**, including the baseline check.

Until then the README's Status says "scaffold only", and anyone (person or AI) should treat the repo as empty.

## The baseline check

A shared GitHub check, kept once in [`BridgeLaneLabs/.github`](https://github.com/BridgeLaneLabs/.github) and called by every repo's CI. It fails the pull request if:

- `init.ps1` or `init.sh` is still there,
- the words `project-template` or `Project Template`, or the placeholder port `8199`, are left anywhere,
- `compose.yaml` publishes a port that isn't on `127.0.0.1`,
- the `127.0.0.1` port in `compose.yaml` isn't the one [the port list](ports.md) gives this repo,
- `README.md` has no `## Status` section,
- there's no `AGENTS.md` (the one rules file every AI tool reads),
- `docs/WORKFLOW.md` is a full copy instead of a pointer to [the master](shipping.md).

The template itself is the only repo allowed to keep the template words; it tells the check so.

## Which AI starts a project?

Either. Claude and Gemini both work, and we don't standardize on one. The checklist and the baseline check are the referee: they judge the repo, not who wrote it. Every repo carries one set of instructions for all of them: **`AGENTS.md` is the master** (Copilot, Codex, Cursor and others read it directly). `CLAUDE.md` and `GEMINI.md` are two-line files that import it with `@AGENTS.md`, plus anything only that tool needs. They all say: **trust the code over the docs, and keep README's Status true.**

## Open questions

- [ ] Should the "first real route with a test" box be checked by a robot too (for example, a test file other than `test_app.py` exists)?
- [ ] Should a repo that's still "scaffold only" after a month get a reminder?
