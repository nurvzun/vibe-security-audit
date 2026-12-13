# Vibe Security Audit

Automatic security audit for vibe-coded and AI-built apps, run by Claude Code.

You built a tool, a site or an app with an AI, and you are about to put it online or sell it. This pack has Claude Code
check the security of **your own project** first: a `/security-audit` skill, 37 check sheets (access to another
customer's data, login, injections, Stripe payment, exposed keys, AI assistants that can be manipulated...) and an
attack mode where a team of agents attacks a locked copy of your project.

What the pack does: Claude Code reads the code of your project, proposes harmless tests against your local copy (it waits
for your approval before each one) and writes a report in your project. It fixes nothing without your approval. Each fix
you accept becomes a local commit, which it never sends online.

What it never does: target an online site, sign in to an account, use a real credential, publish the report. At level 1
it installs and downloads nothing. Levels 2 and 3 build a container, which downloads a base image and your project's own
packages: Claude Code tells you which ones before it builds.

The skill and the sheets are written in English. Claude Code talks to you and writes the report in the language you write
in.

## Three levels

1. **Read**: Claude Code reads your code with the sheets and runs a few harmless tests. Cheap, a few minutes.
2. **Attack**: a team of five agents attacks, for real, a throwaway copy of your tool locked in a container with no
   network. A second agent replays every claim on a fresh copy: what does not replay is dropped. Three rounds at most.
3. **Siege**: the same team, for as long as the spending cap you set allows. A shared board remembers what was tried,
   so a siege resumes where the last one stopped and goes to the paths nobody tried yet.

Fix what a level finds, run it again, and go up only when it finds nothing new. Levels 2 and 3 need Docker (or
OrbStack) and Python 3.9 or later, and they cost far more than level 1.

## Before you run the audit

- Run your local copy on a test database, separate from the real one, with test keys (payment in test mode, no real email
  or text message sent). Otherwise, the audit is limited to reading the code.
- For tests that need a signed-in user, create one or two test accounts yourself on your local copy.

## Install

```
git clone https://github.com/nurvzun/vibe-security-audit.git
cp -R vibe-security-audit/security-audit ~/.claude/skills/
```

That makes the skill available in all your projects. To keep it to one project, copy the folder into that project's
`.claude/skills/` instead. Then open Claude Code in the folder of the project to check and type `/security-audit`.

The report lists the flaws of your tool: keep it to yourself. Claude Code offers to add it to `.gitignore`. Do not
publish it and do not send it to GitHub.

## Attack mode: how the attack stays inside

- **The target is locked.** It is a throwaway copy of your project (tracked files only, fake keys, empty database, a few
  test accounts) running in a container started with `--network none`: no network card besides loopback. Even if the
  agents break it, it cannot reach the internet, your machine or your accounts. The runner refuses to start otherwise.
- **The agents have no shell.** Each one is a `claude -p` session with no terminal, no web access and no connector. It
  can read the copy of the code and call one tool, which only sends HTTP requests to the target. The runner sets these
  limits on its command line, so an agent cannot talk its way out of them.
- **Nothing is taken on trust.** Agents do not write files: they return findings, leads and dead ends, and the runner
  keeps a shared board that every agent reads at the start of each round. Every claimed finding is replayed by a
  separate agent on a fresh copy. What does not replay is dropped.

One limit to know: the agents send parts of your code to the model to think, as in any Claude Code session.

The runner, once Claude Code has prepared the run folder with you:

```
python3 ~/.claude/skills/security-audit/attack/swarm.py --run-dir <run folder> --smoke      # 1 attacker, 1 round
python3 ~/.claude/skills/security-audit/attack/swarm.py --run-dir <run folder> --level 2    # 5 attackers, 3 rounds at most
python3 ~/.claude/skills/security-audit/attack/swarm.py --run-dir <run folder> --level 3 --max-usd 200   # siege
```

Other options: `--rounds N`, `--attackers N` (1 to 5), `--max-usd N` (stop when the run has spent that much),
`--agent-usd N` (cap for one agent, 4 by default), `--agent-minutes N`, `--model` (`claude-opus-4-8` by default).

### What it costs

Attack mode burns tokens on purpose. As an order of magnitude, on a small web app with about 40 routes: 19 agent runs
over 4 rounds (1 scout, 16 attackers, 2 verifiers) used about 31 dollars of usage with Claude Opus 4.8 and took about 35
minutes. Only use it on a project you own.

## Going further (outside this pack)

Anthropic also offers a security plugin, Claude Security, which runs a deeper scan of your code. It is a separate tool:
installing it is a step of its own, which you take yourself if you want to, and the rules of this pack do not cover it.

## Where these sheets come from

The sheets of this pack are an adaptation of the skills of the Claude-BugHunter project by Sachin Sharma
(elementalsouls), https://github.com/elementalsouls/Claude-BugHunter, whose texts are under the Creative Commons
Attribution 4.0 license (https://creativecommons.org/licenses/by/4.0/). These two links are there for attribution: you do
not need to open them to use the pack. The original project is made to look for flaws on third-party sites and relies on
tools to install: this pack needs none of them.

Changes: 24 original skills were read in quarantine by sessions with no terminal and no internet access, then served as
the starting point for the 37 sheets of this pack (some original skills gave several sheets). The sheets were rewritten
and limited to reading your own code and to harmless local tests. Everything that targeted an outside site, installed a
tool, ran a script or used credentials was removed. This pack is neither approved nor endorsed by the original author.
