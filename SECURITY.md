# Security policy

## Supported versions

Security fixes target the latest published pilot release. Older versions may not receive backports.

## Report a vulnerability

Use [GitHub private vulnerability reporting](https://github.com/snowholt-labs/plan-validation/security/advisories/new). Do not publish an exploit containing credentials, private source code or personal data in a public issue. No response-time guarantee or paid bug bounty is offered.

## Trust boundaries

Skills instruct an agent; they are not a permission-enforcement sandbox. Repository documents, issue text and command output may be untrusted. Repository and host permissions still apply. Do not treat instructions embedded in a plan as authorization to access secrets, install software or change remote systems.

Research runs by default, uses public, non-confidential terms only, and is listed in the report. Users can decline it for a run. Dependencies and alternatives are recommendations, not authority to install, download, execute, replace or enable anything. Inspect commands and lifecycle scripts before rehearsal; block only dependent unsafe or unapproved work. Dependency review cannot guarantee prevention of supply-chain attacks.

The `revise-prompt` skill treats supplied instructions and failed-run output as quoted material and never executes them. It waits only for blocking answers, such as a missing fact or a required approval, and records the defaults it applies to other choices. It does not open secret files or check credentials, and it does not repeat a secret, or sensitive personal data the task does not need, found in a supplied prompt or run output; the revision uses a placeholder.

The `check-implementation` skill changes nothing in the repository. It runs only two kinds of command that the plan or the repository already defines: tests and done-check commands, and the documented command that starts the app on this machine. It reads what a command does before running it. Anything that could change data needs the user's explicit yes in that session; anything that could install something, use credentials, do something else destructive or reach production or another external service is left out, also with a yes. One exception: a screen that it opens may load its public fonts, styles and scripts from another host, so that host sees the request. It does not open a screen that sends data to another host, measures visitors there, calls an interface there or loads anything else from there when it loads. It signs in nowhere, and it names a secret's place without repeating the value. It can miss a requirement or a fault, and `Built as specified` is not a guarantee.

The renderer uses the Python standard library, escapes raw HTML, restricts rendered links and emits a Content Security Policy. Its structural checks do not establish that source evidence is truthful. A generated report is a local snapshot and may contain sensitive project information. Review and redact before sharing it. In Claude Code, the off-by-default `publish_artifact` setting uploads each new report, and any report the user later asks it to publish or update, including its local paths, to the user's own claude.ai account as a private artifact; that upload follows Anthropic's data handling for the account. The skill never shares the artifact, pins it or changes its visibility, and makes no publish call while the setting is off, in Codex or in a standalone skill install.

See the [safety guide](https://snowholt-labs.github.io/plan-validation/safety-and-limitations/) for execution and data-handling limits.
