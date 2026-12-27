---
name: vercel-hygiene
description: Audit and harden every project in a Vercel team. Use for "audit vercel", "harden the sites", "check my security headers", "is my CSP ready", "check analytics coverage", "what do I have on vercel". Speed and cost are `vercel-optimize`'s, and releasing is `ship`'s.
tags: [vercel, nextjs, deploy]
updated_at: 2026-12-27
---

# Vercel Hygiene

Inventory -> sweep -> report -> confirm -> apply -> verify.

## Inventory

1. `mcp__vercel__list_teams`, then `mcp__vercel__list_projects` for the team, to the last page. Tools missing or signed out -> ask the user to connect Vercel with `/mcp`, then stop
2. `mcp__vercel__get_project` and `mcp__vercel__list_project_domains` for each one
3. Match each project to its local checkout, through its linked Git repository and root directory. No checkout -> run the live and account checks, and mark the code checks `skipped`

Show the list before the checks. Never work from a remembered one, because a project that nobody listed is what this audit is for.

## Sweep

Read-only. The live site is the evidence, and the code explains it. Run the projects in parallel.

| Check                 | Wanted                                                                                                                    | Where                                                |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| Security headers      | `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `Strict-Transport-Security`, and `X-Frame-Options`     | `curl -sI https://<domain>`                          |
| CSP                   | `Content-Security-Policy`, enforced. Report-only -> `attention`, with what still blocks enforcing it                      | Same                                                 |
| Shared configuration  | Sites that share a package take headers from it. A site's exception narrows the shared set, and never copies it           | `next.config.*`, `vercel.json`, the shared package   |
| Analytics             | Analytics and Speed Insights are both installed **and** rendered. A package that nothing renders collects nothing         | `package.json`, the root layout                      |
| Domains               | Each one is verified and expected, and there is one primary with the rest redirecting to it                               | `mcp__vercel__list_project_domains`, `curl -sIL`     |
| Unused project        | Has a production domain in use and a recent deployment. Two projects for one site -> name the one that serves it          | The inventory, `mcp__vercel__list_deployments`       |
| Production deployment | `READY`, and made the way the repository's docs say, such as from a release tag                                           | `mcp__vercel__list_deployments`, the deployment docs |
| Errors                | No repeated runtime error                                                                                                 | `mcp__vercel__get_runtime_errors`                    |
| Node version          | `engines.node` names one major, such as `26.x`. An open range like `>=26` moves to the next major by itself               | `package.json`, compared with the project setting    |
| Project settings      | Framework, build command, and root directory match the repository                                                         | `mcp__vercel__get_project`, `vercel.json`            |
| Environment variables | Each one the code reads is set, each one set is read, and no secret is in `vercel.json`, in Git, or behind `NEXT_PUBLIC_` | `mcp__vercel__filter_project_envs`, names only       |

A header that is missing on purpose, such as `X-Frame-Options` on a page made to be embedded, is `ok` when the code or the docs say so.

## Report

One table: a row per check, a column per project, with `ok`, `attention`, `action`, or `skipped`. Below it, one line for each finding that is not `ok`: what is there, what is wanted, and the fix. Then offer the actions with `AskUserQuestion`, multiSelect, with the side effect in each option. Nothing to fix -> say so and stop.

## Apply

One confirmed change at a time. Prefer the shared package over the same edit in every site. A change in code is live only after a release, so say so, and leave the release to `ship`. After it, repeat the check on the live site.

Risks to state before asking:

- **Enforcing a CSP** - blocks everything that it does not list. First load the main pages in a browser with the report-only policy, and clear every violation in the console. Do it one site at a time
- **Pinning Node** - the next major then needs an edit. Vercel must support the version
- **Removing a domain** - links to it stop working. Check for redirects and DNS first
- **Deleting a project** - its deployments and domains go with it. Confirm that nothing resolves to it, and give the user the link from `mcp__vercel__get_project_deletion_link`
- **Changing an environment variable** - takes effect on the next deployment only

## Rules

- Verdicts come from this run, never from this file. A check that could not run is `skipped` with the reason, never `ok`
- Never print or decrypt the value of an environment variable
- Never trigger, promote, or roll back a deployment here
