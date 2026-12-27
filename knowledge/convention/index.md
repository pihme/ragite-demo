# Convention
* [Running tests without the browser shell](local-tests.md) - The reference environment has no pytest, and the full suite runs in the browsers shell.
* [The Sonar gate is published after the demo job](sonar-gate.md) - Before Sonar publishes the pull-request analysis, the quality-gate API can return HTTP 200 with status NONE, so neither that nor an empty issue search is a clean result.
