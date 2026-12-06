# Workflow: from need to shipped

**State: working draft.** This is how every Bridge Lane Labs project ships today, in plain words.

The pages behind it (each one is the single master copy; repos link here instead of keeping their own):

- [How a project ships, the technical version](shipping.md): stages, servers, addresses, deploys, Cloudflare. Each repo's `docs/WORKFLOW.md` points here.
- [Starting a project](starting-a-project.md): what "started" means, the start checklist, and the baseline check.
- [Local ports and addresses](ports.md): `127.0.0.1` ports, the opt-in dev proxy name, and the port list.
- [Tests and CI](tests-and-ci.md): what CI checks and why.

## The loop

1. **Need heard:** someone asks in a lane's help or ideas forum on Discord.
2. **Story shaped:** it's posted in `#story-inbox` using the [story template](../community/README.md#user-stories), discussed, and accepted or parked.
3. **Built:** an accepted story becomes a GitHub issue; work happens on a branch and a pull request. CI must be green ([what CI checks and why](tests-and-ci.md)).
4. **UAT:** the change runs on the test server at `uat-<project>.bridgelanelabs.com`; the customer or requester tries it and approves.
5. **Production:** the exact approved build is promoted. Nothing is rebuilt for production.
6. **Told:** the person who asked hears it's live, in the same thread.

## Rules we don't bend

- Nothing reaches a server without running locally from a fresh clone first.
- Nothing reaches `main` without a pull request someone approved.
- The customer approves a build, not a description.
- Servers have no open web ports; traffic comes through Cloudflare Tunnel.
- Secrets never go in git, Discord or chat.

## Open questions

- [ ] How do community members test UAT for public products without a customer login?
- [ ] What's a fair turnaround to promise from "accepted" to "shipped"?
- [ ] Should small fixes skip the story step?
