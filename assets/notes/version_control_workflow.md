# Version Control Workflow

This note is only for managing project versions such as `v1`, `v2`, ..., `v10`.

The goal is:

```text
v1-adventure-story-generator
-> frozen version of the current adventure app

v2-synthetic-data-generator
-> next version where new folders/features can be added

v10-industry-ready-genai-app
-> final polished GenAI product
```

---

## Core Idea

Git stores snapshots of the full project.

A branch is a movable name that points to a commit.

A tag is a fixed label for one exact commit.

Use branches for active version work.

Use tags to freeze exact release points.

```text
branch = timeline you can keep changing
tag = permanent checkpoint
```

---

## Check Current State

```bash
git status
```

This tells you:

```text
which branch you are on
whether files changed
whether there is anything to commit
```

If it says:

```text
nothing to commit, working tree clean
```

that means your files match the latest commit on the current branch.

It does not mean the branch has no files.

---

## Create v1 Branch

```bash
git checkout -b v1-adventure-story-generator
```

`git checkout` switches branches.

`-b` means create a new branch and switch to it immediately.

`v1-adventure-story-generator` is the branch name.

This creates a new branch from the commit you are currently on.

If `master` already contains the full project, then `v1-adventure-story-generator` will also contain the full project because both branches point to the same commit at first.

```text
master -> commit A
v1-adventure-story-generator -> commit A
```

---

## Push v1 Branch To GitHub

```bash
git push -u origin v1-adventure-story-generator
```

`git push` sends local commits/branches to a remote repository.

`origin` is the default name Git gives to your remote GitHub repository.

In this project, `origin` points to:

```text
https://github.com/Joab-David-Johanan/Choose_your_adventure.git
```

`v1-adventure-story-generator` is the branch being pushed.

`-u` means set upstream.

Setting upstream connects your local branch to the remote branch.

After this, Git knows:

```text
local v1-adventure-story-generator
tracks
origin/v1-adventure-story-generator
```

That means later you can run:

```bash
git push
```

instead of:

```bash
git push origin v1-adventure-story-generator
```

And you can run:

```bash
git pull
```

instead of:

```bash
git pull origin v1-adventure-story-generator
```

---

## Create v1 Tag

```bash
git tag v1.0.0
```

This creates a tag named `v1.0.0` at the current commit.

The branch can keep moving if more commits are added.

The tag stays attached to the exact commit where it was created.

Use the tag when you want to say:

```text
This exact commit is the frozen v1 release.
```

---

## Push v1 Tag To GitHub

```bash
git push origin v1.0.0
```

Tags are not always pushed automatically with branches.

That is why you explicitly push the tag.

`origin` means push to GitHub.

`v1.0.0` is the tag name.

After this, GitHub has the exact frozen v1 checkpoint.

This is useful because even if the branch changes later, the tag still points to the original v1 commit.

```text
v1-adventure-story-generator branch = can move
v1.0.0 tag = fixed checkpoint
```

---

## Create v2 Branch From v1

```bash
git checkout -b v2-synthetic-data-generator
```

This creates a new branch from the current commit.

If you run this while you are on `v1-adventure-story-generator`, then v2 starts from v1.

At first:

```text
v1-adventure-story-generator -> commit A
v2-synthetic-data-generator -> commit A
```

Then when you add new folders such as:

```text
cache/
data/
evaluation/
```

and commit those changes on v2, only v2 moves forward.

```text
v1-adventure-story-generator -> commit A
v2-synthetic-data-generator -> commit B
```

So v1 stays clean, and v2 contains the new project evolution.

---

## Push v2 Branch To GitHub

```bash
git push -u origin v2-synthetic-data-generator
```

This creates the v2 branch on GitHub and connects your local v2 branch to it.

Again:

```text
-u = set upstream
origin = GitHub remote
v2-synthetic-data-generator = branch to push
```

---

## Recommended Version Pattern

Use this pattern for every version.

```bash
git checkout -b v3-tested-adventure
git push -u origin v3-tested-adventure
```

After finishing v3 work:

```bash
git tag v3.0.0
git push origin v3.0.0
```

Then start v4:

```bash
git checkout -b v4-scenario-simulator
git push -u origin v4-scenario-simulator
```

---

## Suggested Version Roadmap

```text
v1-adventure-story-generator
-> current adventure story generator MVP

v2-synthetic-data-generator
-> add synthetic data generation ideas and stronger data structures

v3-tests-and-cleanup
-> add frontend/backend tests, clean code, fix edge cases

v4-scenario-simulator
-> move from story game to professional scenario simulation

v5-compliance-training-domain
-> add GDPR/EU AI Act/compliance use case

v6-rag-grounding
-> add document retrieval and policy grounding

v7-evaluation-feedback
-> add scoring, feedback, and decision evaluation

v8-observability-and-analytics
-> add logs, metrics, prompt/version tracking, user analytics

v9-deployment-and-ci
-> Docker, CI checks, deployed demo

v10-industry-ready-genai-app
-> final polished GenAI project
```

---

## Most Important Rule

Before starting a new version:

```bash
git status
```

Make sure the current version is clean or intentionally committed.

Then create the next branch.

This keeps the repo from becoming messy.

```text
clean version
-> branch
-> build new version
-> commit
-> tag
-> branch again
```
