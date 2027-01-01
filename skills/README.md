# Skills

`verify-requirements` is a short, working form of the Verification Compiler for a coding agent or a chat. Your agent
writes down what must be true of your project, a script builds one small package per requirement, a fresh model that
did not write the code reviews each package, and a later change shows which reviews no longer count.

It is a development aid and a research proposal. It is not a certified process, and nobody has measured yet whether it
improves an agent's work. [Try it on your own project and compare](verify-requirements/references/customize.md#does-it-help-you).

| Take | For |
|---|---|
| [verify-requirements/](verify-requirements/SKILL.md) | coding agents, and apps that take a skill |
| [verify-requirements-paste.md](verify-requirements-paste.md) | any chat: copy it into a new conversation |

## Install in a coding agent

It needs Python 3.9 or newer. From your project's root:

```
git clone --depth 1 https://github.com/lpurdy01/verification_compiler_resources /tmp/vcr
mkdir -p .claude/skills .agents/skills
cp -r /tmp/vcr/skills/verify-requirements .claude/skills/   # Claude Code
cp -r /tmp/vcr/skills/verify-requirements .agents/skills/   # Codex and Antigravity
```

Keep only the line for your agent. Then start a new session and say what you want, for example:

> Use the verify-requirements skill on this project. Start with the three requirements that would hurt most if they broke.

| Agent | Call it by name | For all your projects, copy it to | Tried |
|---|---|---|---|
| Claude Code | `/verify-requirements` | `~/.claude/skills/` | From a project folder: called by name, and a whole trial. |
| Codex CLI | `$verify-requirements` | `~/.agents/skills/` | From a project folder: a whole trial, asked for in words. Not the `$` call. |
| Antigravity CLI | `/verify-requirements` | `~/.agents/skills/` | From a project folder: called by name, and a whole trial. |

We have not tried the folders for all your projects; they come from each vendor's documentation.

## Add to an app

These steps come from each vendor's help pages, read on 1 January 2027. We have not tried them: each needs a signed-in
account. Make the ZIP first, in this folder: `zip -r verify-requirements.zip verify-requirements`.

| App | Steps | What the vendor says you need |
|---|---|---|
| Claude | Plugins, Add, Upload plugin, then choose the ZIP. If your sidebar still has Customize: Customize, Skills, +, Create skill, Upload a skill. [Help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Any plan. Code execution and file creation switched on: under Settings, Capabilities, or by an owner in the organization's settings on Team and Enterprise. |
| ChatGPT | Plugins, Skills, Add, Upload from your computer. [Help page](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | A Business, Enterprise, Healthcare or Edu workspace that allows uploads. |
| ChatGPT desktop app | Copy the folder to `~/.agents/skills/`, as for Codex. [Help page](https://developers.openai.com/codex/skills) | The desktop app. |
| Gemini | At gemini.google.com or in the Mac app: Customize (perhaps under More), Skills, then upload the folder. [Help page](https://support.google.com/gemini/answer/17094296?hl=en) | Signed in, 18 or older. Not on a phone. |

In an app the script runs only if the app can run Python on your files. If it cannot, use the
[paste version](verify-requirements-paste.md).

## Check what you install

A skill is instructions and code that your agent will follow. Read [SKILL.md](verify-requirements/SKILL.md) and
[the script](verify-requirements/scripts/verify.py) first. The script runs the test command you write in
`verification/requirements.md`, reads the files you link and writes inside `verification/`. It uses no network.
