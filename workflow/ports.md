# Local ports and addresses

**State: working draft.** How every project runs on your own computer, and the one list of who has which port.

## The standard

Every project, open source or not:

1. **`compose.yaml` publishes one port, on `127.0.0.1` only:** `"127.0.0.1:<port>:8000"`. The port comes from the list below. Open `http://localhost:<port>`.
2. **The friendly name is opt-in.** A second file, `compose.dev-proxy.yaml`, joins the shared [dev proxy](https://github.com/BridgeLaneLabs/dev-proxy) and sets `VIRTUAL_HOST` to the production address with `.localhost` in place of the ending (`dentlines.bridgelanelabs.com` → `dentlines.bridgelanelabs.localhost`). Turn it on for your computer with one line in `.env`:

   ```
   COMPOSE_FILE=compose.yaml;compose.dev-proxy.yaml
   ```

   (On Mac or Linux use `:` instead of `;`.) Then plain `docker compose up --build -d` uses both files. Start the dev proxy first; it creates the network the file joins.
3. **Never `0.0.0.0`.** A port written as `"8000:8000"` or `"0.0.0.0:8000:8000"` is open to every machine on your network. Always put `127.0.0.1:` in front, databases too.

### Why not "proxy only"?

For a while projects published no port at all and only worked through the dev proxy. That broke our first rule: *it runs from a fresh clone*. Most of our repos are public, and someone who clones one doesn't have our dev proxy, so `docker compose up` failed with "network dev-proxy not found". CI had to fake the network too. A `127.0.0.1` port works everywhere; the proxy name is a nicety on top for us.

The cost is keeping a port list. The [baseline check](starting-a-project.md#the-baseline-check) keeps it honest: a pull request fails if its `compose.yaml` port isn't the one listed here for that repo.

## The port list

**This table is the master copy.** Taking a port: add a row here in a pull request first, then use it. Pick the next free number. Never reuse a retired port.

| Port | Repo | Notes |
|---|---|---|
| 80 | dev-proxy | The shared nginx-proxy, `127.0.0.1:80` |
| 8100 | bridgelanelabs-web | |
| 8101 | spadesys | Landing page (reserved) |
| 8102 | dentlines | |
| 8103 | rantface | Reserved |
| 8104 | diyreal | |
| 8105 | tradetracker | Retired 2026-12-31 |
| 8106 | idea2git | Health check only; the bot needs no page |
| 8107 | bll-video-wrapper | |
| 8108 | local-lanes | |
| 8109 | meter-reader | Private, local-only tool. Opt-in proxy name: meter-reader.bridgelanelabs.localhost |
| 8110 | windows-demo | Browser view of a Windows 11 PC running in Docker |
| 8199 | project-template | Placeholder only. `init.ps1` replaces it; the baseline check fails if it's left in. |

Run `python scripts/check_ports.py` to check the table (no port or repo twice). CI runs it on every pull request.

### Three checks keep it honest

| Check | Where it runs | Catches |
|---|---|---|
| **Baseline check** | Every pull request in a repo that calls it | This repo's `compose.yaml` doesn't use its listed port, or any of its compose files publishes a port the list gives to another repo |
| **Port audit** | Every day in [`BridgeLaneLabs/.github`](https://github.com/BridgeLaneLabs/.github), across **all** org repos and their open pull request branches | Clashes in repos that don't call the baseline check yet, unlisted ports, the 8199 placeholder left in |
| **Live check** | Your PC, before `docker compose up`: `python D:\dev\.github\scripts\baseline_check.py --live` | The port is already in use by a container from another project right now |

The dev proxy can't fix a clash: it routes by name, but each project's `127.0.0.1` port is still a real port on your PC, so two projects on one port can't both start. The list is what keeps them apart.

## Open questions

- [ ] Should databases and other side containers get their own registered ports, or stay unpublished unless needed?
- [ ] Repos still on personal accounts (spadesys, td_move, pp_targets and others) aren't listed until they move to the org.
