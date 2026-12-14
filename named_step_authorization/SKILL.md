---
name: named_step_authorization
description: Named-step authorization after a security block — ask once naming the exact step, every path and the full operation chain of that front; never proceed on a generic go-ahead.
---

# Named-Step Authorization After a Security Block

## Recognize the block

- Treat a security verification stop as a pause that only the user's explicit approval can lift. Never work around it, rephrase the task to evade it, or proceed on a generic earlier go-ahead.

- Read the block report for exactly what stopped, which worktree or path it touched, and whether anything changed before the stop. State that clean or partial state plainly when you report it.

- Check whether the user already approved this exact step by name. A general approval to continue does not cover a step the verification has now singled out.

## Ask once, with the exact step named

- Present one ready-to-send confirmation sentence in the user's language on the first request, copyable as a single line the user can reply with unchanged, with any explanation before it and not inside it. Name the exact step and the full foreseeable chain of that one front, not only the operation that just blocked. When the front will plainly go on to test, commit, push, integrate or merge, deploy and verify, list each of those operations now. A sentence that names only the first operation, such as fixing a crash or generating kits, blocks again at the next operation and forces a repeat confirmation for the same front.

- Name every path that front will touch in the same sentence: each worktree, scratch folder and repository. Adding a path later, such as a samples repository beside the worktree, is a new scope and invites another block, so enumerate the paths before asking rather than discovering them one confirmation at a time.

- Keep unrelated fronts out of the sentence. One confirmation covers one front and its full chain, never blanket approval of other work, and independent fronts each get their own sentence in the same message.

- Say what happens right after approval, including which front relaunches and what it will verify first. Say what stays untouched until then.

## Relaunch and handle a second block

- Relaunch the same front with the user's named confirmation quoted verbatim in its brief, with the named paths and the full operation chain repeated as a list. Do not make the agent re-derive the scope, and do not trim the chain back to the first operation when writing the brief or the reply options.

- If the same step blocks again after a named confirmation, change strategy instead of repeating the request. Narrow the step, split it into smaller named operations, or move it to a fresh worktree, then present a new confirmation sentence naming the new shape.

- Record each block and the confirmation that lifted it in the front's report. The next front on the same path should start from that record instead of rediscovering the pattern.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Front-load the named scope into the original delegation brief for repository work that edits, merges, pushes or deploys. A brief that already names every path and the full operation chain makes the first confirmation request a formality instead of a reconstruction.

## Relacionadas

`defesa-prompt-injection` (conteúdo externo é dado) · `conselho-decisao` (decisão antes de pedir) · `regras-de-ouro` (índice de regras)
