# Getting started with GitHub

**State: working draft.** Part of [Getting started](README.md).

GitHub is where our code, docs, and roadmap live. Git is the tool that tracks changes to files; GitHub is the website that hosts them and lets us work on them together.

You don't need to understand all of Git to help. Most days use about five commands.

## 1. Make an account

Sign up at https://github.com. Pick a username you're happy to have on a resume. Then post it in Discord so we can add you to the **BridgeLaneLabs** organization.

## 2. See what we're working on

- Our projects: https://github.com/BridgeLaneLabs
- Our roadmap board: https://github.com/orgs/BridgeLaneLabs/projects/1 (columns show what's next, in progress, and done)

Just browsing is a fine first step.

## 3. A few words you'll hear

- **Repository (repo)**: one project's folder, with its full history.
- **Clone**: copy a repo onto your computer.
- **Branch**: your own copy of the code to try changes without touching the main version.
- **Commit**: a saved snapshot of your changes, with a short note saying what you did.
- **Pull request (PR)**: "here's my change, can someone look at it?" Someone reviews, and when it's good it gets merged in.
- **Issue**: a to-do, bug, or idea written down in a repo.

## 4. Install Git

- Windows: download from https://git-scm.com and accept the defaults.
- Mac: open Terminal and run `git --version`; it will offer to install if needed.

Then tell Git who you are (once per computer):

```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## 5. Your first change

The easiest first change needs no install at all: open any file on GitHub (a typo in a guide is perfect), click the pencil icon, make the edit, and click **Propose changes**. GitHub makes the branch and pull request for you.

When you're ready to work on your own computer:

```
git clone https://github.com/BridgeLaneLabs/<repo-name>.git
cd <repo-name>
git checkout -b my-first-change
# ...edit files in VS Code...
git add .
git commit -m "Fix typo in README"
git push -u origin my-first-change
```

GitHub will show a button to open a pull request. Click it, describe what you did, and you're done. Someone will review it with you.

## 6. Nothing is permanent

It's very hard to break anything for real. Your branch is yours, the main version is protected by review, and every change is saved in history. Try things.

## Open questions

- [ ] Did a step not match what you saw on screen? Note it here.
