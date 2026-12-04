# Workflow: from need to shipped

**State: working draft.** This is how every Bridge Lane Labs project ships today. The full technical version lives in each repo as `docs/WORKFLOW.md` (master copy: the project template).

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
