# TraceGuard public pre-check

This directory contains a static, privacy-first preview of TraceGuard's command-risk heuristics.

## What it does

- Accepts a command or SQL statement as text.
- Runs a small, explicit set of regular-expression heuristics in the visitor's browser.
- Shows which known risky patterns matched and why.
- Does not execute commands, upload input, set cookies, or persist submissions.

## Important limits

This is **not** the full TraceGuard policy engine. It does not load policy files, authenticate users, create server-side reports, or execute commands in an isolated environment. The actor and resource fields are informational only and do not affect the result. A no-match result is not an allow decision: regular expressions are not a shell parser and can miss aliases, scripts, obfuscation, indirect execution, and other dangerous behavior.

The page is a demonstration and educational pre-check only. Do not rely on it as a production security control.

## Publish

The GitHub Actions workflow `.github/workflows/traceguard-portal.yml` validates the page on pull requests and publishes `docs/portal/` to GitHub Pages when changes are pushed to `main`. The repository owner must enable GitHub Pages with **GitHub Actions** as the source in repository settings. No hosting provider or paid service is provisioned by this change.
