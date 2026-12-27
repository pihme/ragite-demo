# Convention
* [Running tests without the browser shell](local-tests.md) - The reference environment has no pytest, and the full suite runs in the browsers shell.
* [The Sonar gate is published after the demo job](sonar-gate.md) - A pull-request quality gate stays HTTP 404 until Sonar publishes the analysis, so an empty issue search is not a clean result.
