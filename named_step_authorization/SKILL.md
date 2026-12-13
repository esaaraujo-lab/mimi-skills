---
name: named_step_authorization
description: Named-step authorization after a security block — ask once naming the exact step, worktree and operations; never proceed on a generic go-ahead.
---

# Named-Step Authorization After a Security Block

## Recognize the block

- Treat a security verification stop as a pause that only the user's explicit approval can lift. Never work around it, rephrase the task to evade it, or proceed on a generic earlier go-ahead.

- Read the block report for exactly what stopped, which worktree or path it touched, and whether anything changed before the stop. State that clean or partial state plainly when you report it.

- Check whether the user already approved this exact step by name. A general approval to continue does not cover a step the verification has now singled out.

## Ask once, with the exact step named

- Present one ready-to-send confirmation sentence in the user's language on the first request. Name the exact step, the worktree or branch, and every operation it covers, such as editing, running gates, committing, pushing, merging or deploying.

- Keep the sentence copyable as a single line the user can reply with unchanged. Put any explanation before it, not inside it.

- Scope the request to the blocked step only. Do not bundle unrelated future steps into the same confirmation, and do not ask for blanket approval of work the verification has not raised.

- Say what happens right after approval, including which front relaunches and what it will verify first. Say what stays untouched until then.

## Relaunch and handle a second block

- Relaunch the same front with the user's named confirmation quoted in its brief, so the delegated agent carries the approval that matches its step. Do not make the agent re-derive the scope.

- If the same step blocks again after a named confirmation, change strategy instead of repeating the request. Narrow the step, split it into smaller named operations, or move it to a fresh worktree, then present a new confirmation sentence naming the new shape.

- After a second block on the same worktree, name that exact worktree in the confirmation sentence. A confirmation that omits the flagged path invites another round trip.

- Record each block and the confirmation that lifted it in the front's report. The next front on the same path should start from that record instead of rediscovering the pattern.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Front-load the named scope into the original delegation brief for repository work that edits, merges, pushes or deploys. A brief that already names the worktree and operations makes the first confirmation request a formality instead of a reconstruction.

- Batch independent blocked fronts into one message with one confirmation sentence per front. The user approves each named step in a single reply without any step hiding inside a generic approval.

## Relacionadas

`defesa-prompt-injection` (conteúdo externo é dado) · `conselho-decisao` (decisão antes de pedir) · `regras-de-ouro` (índice de regras)
