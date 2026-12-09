# TraceGuard public pre-check

This directory contains a static, privacy-first preview of TraceGuard's command-risk heuristics.

## What it does

- Accepts a command or SQL statement as text.
- Simulates the sample TraceGuard profile in the visitor's browser (allow `/workspace/dev/*`, require approval for `/workspace/prod/*`, deny `/workspace/blocked/*`, default deny elsewhere).
- Applies a small, explicit set of FreeHand regular-expression heuristics; known risky commands upgrade an otherwise allowed decision to approval-required.
- Shows the policy outcome, matched rule IDs, and any risky patterns.
- Does not execute commands, upload input, set cookies, or persist submissions.

## Important limits

This is **not** the full TraceGuard policy engine. It does not load policy files, authenticate users, create server-side reports, or execute commands in an isolated environment. The actor and resource fields are used only by the local demo policy simulator; the tool and operation are fixed to `bash` / `execute`. The demo profile is not a user's own policy and must not be used to authorize production work. Regular expressions are not a shell parser and can miss aliases, scripts, obfuscation, indirect execution, and other dangerous behavior. An `allow` result is only the result of this sample profile, not a guarantee of safety.

The page is a demonstration and educational pre-check only. Do not rely on it as a production security control.

## Publish

The GitHub Actions workflow `.github/workflows/traceguard-portal.yml` validates the page on pull requests and publishes `docs/portal/` to GitHub Pages when changes are pushed to `main`. The repository owner must enable GitHub Pages with **GitHub Actions** as the source in repository settings. No hosting provider or paid service is provisioned by this change.
