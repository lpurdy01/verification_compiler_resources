# Fit it to a project

## What to change

| If | Then |
|---|---|
| The project is a quick experiment | Write three requirements and review only those. Or do not use this at all. |
| A mistake would cost money or data | Cover every behaviour that touches it, and have a person read each review. |
| There is already a specification or issue list | Keep its ids. Copy each requirement's words, and add the links. |
| The tests are slow | Give `Test command:` a quick subset here, and run the full suite elsewhere. |
| Reviews keep saying `unclear` | The package lacks something. Add a `context:` link, or make the requirement more exact. |
| Reviews ask for more than the project needs | Say in the requirement what is out of scope. |
| You want other questions asked | Edit `INSTRUCTIONS` in `scripts/verify.py`. Every earlier review then becomes stale. |

To have an agent always use it, add a line to the project's `AGENTS.md` or `CLAUDE.md`:

> After changing code that `verification/requirements.md` links, use the verify-requirements skill and show me its
> `status` output.

## Start a fresh reviewer from a command line

Each of these starts a new session and gives it the package. Run it from an empty folder so that the tool does not
load the project's own instructions. The first also leaves out your personal settings and instructions. The other two
may load yours, if you have any. `PROJECT` is the full path of the project. A model from another vendor than the
one that wrote the code is a more independent reader, though two vendors' models can still share a mistake.

```
claude -p --tools "" --setting-sources "" < PROJECT/verification/packages/REQ-001.md > PROJECT/verification/replies/REQ-001.md
codex exec --skip-git-repo-check --sandbox read-only - < PROJECT/verification/packages/REQ-001.md > PROJECT/verification/replies/REQ-001.md
agy --mode plan -p "$(cat PROJECT/verification/packages/REQ-001.md)" > PROJECT/verification/replies/REQ-001.md
```

These are Claude Code, Codex and Antigravity. We ran the first and the third. We checked the second only against
Codex's own help text.

Create `PROJECT/verification/replies` first. This sends your code to that vendor. Check that you may.

## Does it help you?

Nobody has measured that yet, and the answer may depend on your project. A fair small comparison:

1. Pick a task of an hour or less whose result you can check with tests that the agent does not see.
2. Run it several times with the skill and several times without, each in a new session from the same commit, with the
   same model and the same prompt.
3. Count the hidden tests that fail, the tokens used and your own minutes.

One run of each shows nothing: agents differ that much from run to run.
