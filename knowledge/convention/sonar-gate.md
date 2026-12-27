---
type: Fact
title: The Sonar gate is published after the demo job
description: "A pull-request quality gate stays HTTP 404 until Sonar publishes the analysis, so an empty issue search is not a clean result."
generated: { by: agent/cli, at: "2026-12-27T13:39:18Z" }
status: stable
---

sonar-project.properties does not set sonar.qualitygate.wait. The GitHub demo job can succeed while Sonar is still computing. Wait until the quality-gate API returns for that pull request, then check the gate and the unresolved pythonsecurity:S5144 count.

The download-URL check returns the regex match of the rebuilt URL. That return value is what cleared pythonsecurity:S5144. Do not mark the issue safe, and do not add a NOSONAR comment.
