# Tools

**State: seed.** What we use and why. Add a tool by explaining the job it does and what it replaced.

**New here?** Start with the [getting-started guides](getting-started/README.md): Discord, VS Code, GitHub and Docker, about 10 to 30 minutes each.

| Job | Tool | Why | Cost |
|---|---|---|---|
| Code and reviews | GitHub (BridgeLaneLabs org) | Pull requests, CI, container registry in one place | Free for public repos |
| Running everything | Docker | Same container on a laptop, CI and servers | Free |
| Editor | VS Code + tasks | Every workflow step is a task: Local, Review, Ship, UAT, Prod | Free |
| AI pair | Claude (chat) and Claude Code (VS Code) | Planning and design in chat; hands-on building in the editor | Paid |
| Servers | Oracle Cloud, Always Free Arm VMs | Real servers at no cost for our own projects | Free tier |
| Getting online | Cloudflare (DNS, Tunnels, Access, email forwarding) | HTTPS, no open ports, logins in front of UAT | Free plan |
| Community | Discord | Forums, onboarding by lane, voice | Free |
| Starting a project | `BridgeLaneLabs/project-template` | Every repo starts the same, so learning one teaches all | Free |

## Open questions

- [ ] Uptime monitoring: which tool, and where do alerts land?
- [ ] Backups for projects that store data: what and how often?
- [ ] A shared design system for product pages, or each product on its own?
