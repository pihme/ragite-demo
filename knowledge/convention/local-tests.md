---
type: Runbook
title: Running tests without the browser shell
description: "The reference environment has no pytest, and the full suite runs in the browsers shell."
generated: { by: agent/cli, at: "2026-12-27T13:39:24Z" }
status: stable
---

AGENTS.md binds the full suite to nix develop ./nix/browsers -c make test. nix/reference-env is Python 3.12, pip, and GNU make, and it does not include pytest.

A unit file can run inside the reference shell after python -m pip install pytest. That install writes to .pip/, which .gitignore ignores. Do not commit .pip.

# Related Concepts
- [The Sonar gate is published after the demo job](sonar-gate.md): Both describe checks that finish after the local unit file does.
