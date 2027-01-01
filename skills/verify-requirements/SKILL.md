---
name: verify-requirements
description: Checks code against written requirements. Writes requirements with ids, links each one to its code and tests, builds one small review package per requirement with a script, has a fresh model that did not write the code review it, and finds reviews that later changes made stale. Use when the user asks to verify, trace or independently review code against requirements, or to set up a verification process for a project. Not for style review, or for running the tests only.
license: MIT
compatibility: Needs Python 3.9 or newer, and a way to start a fresh agent or chat for the review.
metadata:
  version: "0.1.0"
---

# Verify requirements

This is the short form of the Verification Compiler, a proposal for reviewing code one requirement at a time. A script
decides what a reviewer sees. A model only judges it. You keep the record of what was judged, and on which version.

`SKILL` below is the folder that holds this file. Run every command from the root of the user's project.

## 1. Write the requirements

Create `verification/requirements.md`. Ask the user what must be true of the project, or take it from their
documents. Do not derive a requirement from the code: code always meets a description of itself. Start with the
three to five that would hurt most if they broke. Say which ones you wrote yourself, so the user can correct them.

```markdown
Test command: `python3 -m unittest -q`

## REQ-001: The shares add up
For every total of 0 cents or more and every group of 1 or more people, the shares add up to exactly the total.

- code: split_bill.py#split_bill
- test: test_split_bill.py#SplitBill.test_shares_add_up
```

- One requirement states one behaviour that a test could show to be false. Write the rule, not one example of it.
- Say which inputs it covers, and what is out of scope. A reviewer tries every case that the words allow.
- Each needs at least one `code:` and one `test:` link. If no test exists, write one.
- `PATH` links a whole file. `PATH#NAME` links one Python function, class or method. For anything else, such
  as a Python constant or another language, put the comments `verify:begin NAME` and `verify:end NAME` around the part.
- Link a part rather than a whole file when a few parts decide the answer: an edit elsewhere then leaves the review
  standing. If it takes most of the file, link the file.
- Use `context:` for anything else a reviewer needs, such as a helper the code calls or a page of a specification.

## 2. Build the packages

```
python3 SKILL/scripts/verify.py build
```

This runs the test command, then writes `verification/packages/REQ-001.md` and so on. Do not write or edit a package
by hand. If the script refuses, correct what it names and run it again.

## 3. Have each package reviewed by a fresh model

The reviewer must not be you, and must not see this conversation. For each package, start a new agent with no history
and give it only this:

> Read the file verification/packages/REQ-001.md, follow the instructions in it, and return the reply it asks for.

Do not tell the reviewer what you changed or what you expect. Save its whole reply, unchanged, to
`verification/replies/REQ-001.md`. If you cannot start a fresh agent, stop here: give the user the package paths and
ask them to paste each one into a new chat. Never write a reply yourself.

## 4. Record the reply

```
python3 SKILL/scripts/verify.py record REQ-001 verification/replies/REQ-001.md --reviewer "MODEL, fresh agent"
```

The script refuses a reply about any other version. Record every reply, also a `fail`, before you change anything. Then:

- **The finding is right and small, such as a missing test:** correct it, and repeat steps 2 to 4 for that requirement.
- **Correcting it would change how existing code behaves, in a way the user did not ask for:** do not. Report it, and
  name the test that is missing. Do not add a test that fails.
- **The finding is wrong, or about a case nobody needs:** propose clearer words for the requirement. Do not weaken one
  to get a pass: that is the user's decision.

Review each requirement at most twice for one request from the user. If the second review is not a `pass`, stop
there: change nothing more for it, and report what it found. The user can then ask for another round. Asking again about
an unchanged package does not clear a fail.

Commit `verification/requirements.md` and `verification/records.jsonl`. The packages and replies need not be committed:
the script can build a package again, and the record holds the reply.

## 5. After every later change

If the change alters what must be true, correct the requirement first, and tell the user. Then:

```
python3 SKILL/scripts/verify.py status
```

It lists each requirement as `pass`, `fail`, `unclear`, `stale`, `unreviewed` or `broken link`, and says what changed.
Repeat steps 2 to 4 for each one that is `stale` or `unreviewed`, within the limit of two reviews.

## What to tell the user

Give them the `status` output, what each failed review found and whether you corrected it, and which requirements you
wrote yourself. Say "reviewed on this version", not "verified", "safe", "certified" or "correct". A pass means one
model found no fault in the evidence it was shown. It does not show that the requirements are the right ones, or cover
a change in code that no requirement links.

## Read only when you need it

- [references/formats.md](references/formats.md): every rule of the files and of the script's output.
- [references/customize.md](references/customize.md): fit the process to a project; start a fresh reviewer from a
  command line; compare an agent with and without it.
- [references/background.md](references/background.md): the full idea, its limits, and where to read more.
- [example/](example/): a small finished project with its requirements, packages and records.
