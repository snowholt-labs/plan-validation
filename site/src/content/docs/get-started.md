---
title: Get started
description: Install the Plan Validation skills in Claude Code or Codex, and update or remove them.
---

## Requirements

- Claude Code or Codex with filesystem access and command execution.
- Git and Python 3.10 or later available on PATH.
- A repository containing an implementation plan and its approved specification.
- Project dependencies already available for any rehearsal commands.
- A fresh independent reviewer for a Ready verdict. Without one, the report records the missing review and remains Not ready.

This release is verified on Linux. The manual shell commands below target Linux/macOS shells; native Windows installation has not been verified. The renderer has no third-party Python dependencies, API keys or account of its own. Your agent host may incur normal model charges.

## Claude Code plugin

In your terminal:

```bash
claude plugin marketplace add snowholt-labs/plan-validation
claude plugin install plan-validation@snowholt-plugins
claude plugin list
claude plugin details plan-validation
```

Look for all four skills in the component inventory. Start a fresh session in your project. The plugin commands are:

```text
/plan-validation:validation-args
/plan-validation:validate-plan
/plan-validation:revise-prompt
/plan-validation:check-implementation
```

This is the project's own marketplace, not Anthropic's official directory. Installation follows the [Claude marketplace mechanism](https://code.claude.com/docs/en/plugin-marketplaces).

To inspect locally before installing, clone the repository and run `claude plugin validate .` from its root. A temporary local session can load it with `claude --plugin-dir /absolute/path/to/plan-validation`.

### Editions

The plugin above is the full edition, and the recommended install. A second, directory edition is generated from the same skill sources for Anthropic's plugin directory; you can install it from that directory once it is listed. Both use the name `plan-validation`, so their commands clash: install one edition only. The directory edition is for Claude Code only and leaves out the HTML report (`validate-plan` writes `report.md` and its handoff files instead), the renderer checks (the agent runs a written self-check), Codex support and artifact publishing. See the [directory edition README](https://github.com/snowholt-labs/plan-validation/blob/main/directory-edition/README.md).

### Optional: private report artifacts

The full plugin has one setting, **Publish validation reports as private artifacts** (`publish_artifact`). It is off by default. An install from inside Claude Code (`/plugin`) may ask for it; `claude plugin install` in a shell does not. Change it later in `/config` (or, for a marketplace install, with `/plugin configure plan-validation@snowholt-plugins`), then start a new session. When it is on, each new report is also uploaded, with its local file paths, to your claude.ai account as a private artifact that only you can see. The skill never shares it. The report folder on your machine stays the full record; use it to print or download, which the artifact viewer does not allow. Publishing needs a Claude Code session that offers the Artifact tool and a scratchpad folder; without it, the skill says so in one line and keeps the report local. Codex and standalone skill installs have no such setting and never publish.

### Update or remove

```bash
claude plugin marketplace update snowholt-plugins
claude plugin update plan-validation@snowholt-plugins
```

Restart Claude Code after updating.

The repository moved from `snowholt/plan-validation` to `snowholt-labs/plan-validation`. Older installations still work through GitHub's redirect, which stops if the old path is reused. Run `claude plugin marketplace list`; if `snowholt-plugins` shows the old source, add it again from the new location:

```bash
claude plugin marketplace remove snowholt-plugins
claude plugin marketplace add snowholt-labs/plan-validation
claude plugin install plan-validation@snowholt-plugins
```

To remove the plugin:

```bash
claude plugin uninstall plan-validation@snowholt-plugins
```

Your project's plan/spec edits and saved reports remain your files. Review them separately; uninstalling a skill does not undo a validation.

## Codex skills

Inside Codex, request all four skills from the built-in installer:

```text
$skill-installer install validate-plan, validation-args, revise-prompt and check-implementation from https://github.com/snowholt-labs/plan-validation, using skills/validate-plan, skills/validation-args, skills/revise-prompt and skills/check-implementation.
```

Resolve an existing installation instead of overwriting it. If skills do not appear, restart Codex. Invoke with `$validation-args`, `$validate-plan`, `$revise-prompt` and `$check-implementation`. Keep `check-implementation` beside `validate-plan`: it reads the user interface checklist there. A packaged plugin may expose a namespace; use the exact name shown by its skill picker.

### Manual clone and symlinks

Use this alternative when you want an inspectable checkout and straightforward updates. The script stops before creating anything if its destination paths are already in use. It does not replace existing skills.

```bash
bash <<'SH'
set -eu
pv_checkout="$HOME/.local/share/plan-validation-skills"
pv_skills="$HOME/.agents/skills"
for pv_path in "$pv_checkout" "$pv_skills/validate-plan" "$pv_skills/validation-args" "$pv_skills/revise-prompt" "$pv_skills/check-implementation"; do
  if [ -e "$pv_path" ] || [ -L "$pv_path" ]; then
    printf 'Already exists; inspect before installing: %s\n' "$pv_path" >&2
    exit 1
  fi
done
mkdir -p "$HOME/.local/share" "$pv_skills"
git clone https://github.com/snowholt-labs/plan-validation.git "$pv_checkout"
ln -s "$pv_checkout/skills/validate-plan" "$pv_skills/validate-plan"
ln -s "$pv_checkout/skills/validation-args" "$pv_skills/validation-args"
ln -s "$pv_checkout/skills/revise-prompt" "$pv_skills/revise-prompt"
ln -s "$pv_checkout/skills/check-implementation" "$pv_skills/check-implementation"
SH
```

Codex supports user skills at `~/.agents/skills` and follows symlinked skill folders. See the [official skills documentation](https://learn.chatgpt.com/docs/build-skills). The clone tracks `main`; inspect changes before updating. For a fixed pilot revision, check out `v0.10.0` in the clone instead.

### Update or disable

For the manual clone on `main`:

```bash
git -C "$HOME/.local/share/plan-validation-skills" pull --ff-only
```

A clone made before `check-implementation` was added has no link for it yet. After the update, add the one that is missing. The command changes nothing when that path is already in use:

```bash
[ -e "$HOME/.agents/skills/check-implementation" ] || [ -L "$HOME/.agents/skills/check-implementation" ] || ln -s "$HOME/.local/share/plan-validation-skills/skills/check-implementation" "$HOME/.agents/skills/check-implementation"
```

A clone made before the move to `snowholt-labs/plan-validation` can point at the new location first:

```bash
git -C "$HOME/.local/share/plan-validation-skills" remote set-url origin https://github.com/snowholt-labs/plan-validation.git
```

An installer-created copy does not follow that clone. Use the installer to prepare a replacement version after preserving any local changes; do not overwrite a customized skill without reviewing the diff.

To disable a skill without deleting it, add a `[[skills.config]]` entry to your existing `~/.codex/config.toml`, using the exact absolute `SKILL.md` path shown by Codex, with `enabled = false`. Preserve the rest of your configuration and restart Codex. [Official enable/disable guidance](https://learn.chatgpt.com/docs/build-skills#enable-or-disable-local-codex-skills).

To remove the manual symlink installation, first verify that each path is a symlink to this clone. Remove those four symlinks only; keep the clone if it contains changes. Do not delete a skill folder from another installation. The built-in installer route may use a different user skill location; inspect its actual installed path.

## Plugin package for Codex

The repository includes `.codex-plugin/plugin.json`, referencing the same `skills/` directory. It is a compatibility package for hosts that support that layout. The quick start uses standalone skills; live Codex plugin installation and public directory acceptance are not claimed. See [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins) for current host-specific authoring and submission routes.
