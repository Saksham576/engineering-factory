# Security Policy

Engineering Factory is a personal open-source project: agent skills, prompts,
agents and small Python scripts that run locally in your own project. It has
no server, no accounts and no telemetry, and it collects no personal data.
Anything a skill reads stays in your workspace and in the assistant session
you run it in.

## Supported versions

| Version | Supported |
|---|---|
| Latest `main` (0.1.x) | Yes |
| Older snapshots | No — please update first |

Fixes land on `main`; there are no backported release branches yet.

## Reporting a vulnerability

Please do not open a public issue for a security problem.

Use GitHub's private vulnerability reporting for this repository:
**Security tab → Report a vulnerability**
(https://github.com/bhaskar4006/engineering-factory/security/advisories/new).
If that is unavailable, contact the maintainer through their GitHub profile:
https://github.com/bhaskar4006

A useful report includes:

- the file or skill involved and the version or commit you used;
- the smallest synthetic example that shows the problem;
- what an attacker could do with it, and what you expected instead.

Use invented data only. Leave out credentials, private links, customer
information and full logs, as in [CONTRIBUTING](.github/CONTRIBUTING.md).

## What to expect

- Acknowledgement within 7 days.
- A fix, a workaround, or a clear explanation if the report is out of scope.
- Credit in the fix commit or release note, if you want it.

This is a spare-time project, so timelines are best-effort, not a service
level agreement.

## Scope

In scope:

- Skills, prompts and agents (`.claude/`, `.agents/`, `.kiro/`) that could
  make an assistant read, write, run or reveal something the user did not ask
  for — for example prompt injection through files the skills process.
- Scripts and tools (`tools/`, `verify.py`, installers) that could execute
  untrusted input, escape the project folder, or leak local files.
- The plugin and marketplace manifests (`.claude-plugin/`).

Out of scope:

- The behavior of the assistant or client you run the skills in (Claude Code,
  Codex, Kiro) — report those to their vendors.
- Advice a skill gives that you disagree with; that is a normal issue, not a
  vulnerability.
- Social engineering, and attacks that need an already-compromised machine.

## Safe use

Skills instruct an agent that can edit files and run commands in your project.
Review what a skill asks for before running it, prefer read-only first runs,
and keep the project under version control so any change can be undone.
