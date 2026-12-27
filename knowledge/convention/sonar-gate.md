---
type: Fact
title: The Sonar gate is published after the demo job
description: "Before Sonar publishes the pull-request analysis, the quality-gate API can return HTTP 200 with status NONE, so neither that nor an empty issue search is a clean result."
generated: { by: agent/cli, at: "2026-12-27T13:39:18Z" }
status: stable
---

sonar-project.properties does not set sonar.qualitygate.wait. The GitHub demo job can succeed while Sonar is still computing. Before Sonar publishes the pull-request analysis, qualitygates/project_status can return HTTP 200 with status NONE, while issues/search returns HTTP 200 with total 0. HTTP 404 (pull request not found) is returned for pull-request numbers that SonarCloud has no pull-request analysis for. Neither HTTP 404 nor HTTP 200 with status NONE, nor an empty issue search before publication, is a clean result. Wait until project_status publishes a real status (OK or ERROR), then check the gate and the unresolved pythonsecurity:S5144 count.

The download-URL check returns the regex match of the rebuilt URL. That return value is what cleared pythonsecurity:S5144. Do not mark the issue safe, and do not add a NOSONAR comment.
