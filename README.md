<p align="center">
  <a href="https://ai.pivoshenko.dev">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pivoshenko/pivoshenko.ai/main/assets/preview_readme_dark.svg" />
      <img alt="pivoshenko.ai - My AI workspace focused on developer productivity and agentic efficiency" src="https://raw.githubusercontent.com/pivoshenko/pivoshenko.ai/main/assets/preview_readme_light.svg" width="640" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://github.com/pivoshenko/pivoshenko.ai/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/License-MIT-0a6847?style=flat-square&logo=opensourceinitiative&logoColor=white"></a>
  <a href="https://stand-with-ukraine.pp.ua"><img alt="Stand with Ukraine" src="https://img.shields.io/badge/Stand_With-Ukraine-ffd700?style=flat-square&labelColor=0057b7"></a>
</p>

## Overview

This repository is a read-only mirror of the maintainer's private monorepo, where every change lands before it syncs here.

This repository is managed with [Kasetto](https://github.com/pivoshenko/kasetto). It pulls personal **and** external skills, MCPs, and instructions from upstream repositories into one synced setup. The full source list lives in [`kasetto.yaml`](kasetto.yaml).

**What's in here?**

- Skills, see [`skills/`](skills)
- MCPs, see [`mcps/`](mcps)
- Global instructions (`CLAUDE.md` / `AGENTS.md` / `.cursor/rules` ... rule fragments), see [`instructions/`](instructions)
- External skills, MCPs, and instructions, see [`kasetto.yaml`](kasetto.yaml)
- Claude Code plugins, see `plugins:` in [`kasetto.yaml`](kasetto.yaml)

## Main Principles

- Minimalism: keep only skills and MCPs that are used daily
- Consistency: same conventions across all locally authored skills
- Composability: skills are small, single-purpose, and chainable
- Source of truth: upstream skills are pulled, not forked, so updates stay free

## Installation

1. Install Kasetto, see the [installation guide](https://github.com/pivoshenko/kasetto#installation)
2. Sync skills and MCPs into your local Claude Code config. Either run:

```shell
kst sync --config https://github.com/pivoshenko/pivoshenko.ai/blob/main/kasetto.yaml
```

Or add the source to `~/.config/kasetto/config.yaml` and then run `kst sync`:

```yaml
source: https://github.com/pivoshenko/pivoshenko.ai/blob/main/kasetto.yaml
```
