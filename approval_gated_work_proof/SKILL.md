# Approval Gated Work Proof

## Audit the gate before the slot

- List every scheduled item that needs an approval card, a marker or a live confirmation before it can run, including one-off extra slots that no daily schedule covers. An extra slot with no job created for it, or a job whose approval will expire before it fires, is a silent loss waiting for its hour.

- Check each item end to end before declaring a day or week ready. Confirm the media or payload exists, the schedule exists for that exact time, the approval marker or card is in place, and the approval will still be valid when the item fires, not only when the plan was approved.

- Audit ahead of the next period while there is still time to fix it. A plan for next week with no payloads, no markers and an extra slot with no schedule is found in the audit, not at the hour it should have fired.

- Never combine two routes to the same outcome. Scheduling an item for later and also leaving the marker that makes a live run publish it creates a duplicate, so pick one route per-item and remove the other.

## Batch the approval, never multiply it

- Put bulk work behind one approval. Package many files or actions into a single batch upload or a single run so the user approves once, and count what the batch holds before sending it.

- Stop and redesign when a run starts asking for a card per file or per-item. A stream of approval cards is not productive and the user will pause the whole job, so pause it yourself, build the batch route, prove it with a dry run count, and only then resume.

- Keep the recurring version in the same batch shape, one card per run and zero when nothing changed. A daily job that regresses to per-item cards has failed even if every file eventually arrives.

- Post an approved sequence all at once. Approval given in chat is the approval, so a sequence of stories or slides goes out in one run with at most one card for the whole lot, never a card per item, and when a tool forces cards mid sequence, batch everything remaining behind one.

- Execute an explicit approval given in chat for a named piece before spawning its variations or other side fronts. A further approval card the runtime generates is a blocking step to surface and watch to completion in the same run, never a background detail left to expire while variation work is delivered and reported. Check the card and the visible end state before reporting the side work, because an approved piece that never posted is the headline, not the variations.

## Recover a blocked slot by the known route first

- When the official route blocks a slot on a limit or a rejected login, take the known fallback before exploring new clients. The mobile page in the house browser is the default fallback for posting, ahead of desktop routes and ahead of installing anything, and file selection is its critical step, so prove the editor actually opens with the file before counting the route as working.

- Check three prerequisites before installing an alternative client for a blocked service. Its network route must reach the service from where it runs, the credential must be enterable through the secure flow or a takeover screen the user can reach, and file selection must work there. A client that fails any of these is a dead end that costs an install and an uninstall, and a store login never goes into an untrusted browser or third party client.

- Treat a browser task that is still running or waiting on sign in as pending, not as a lost slot. Keep the same task alive through the sign in, check the visible feed before any retry or failure report, and report the pending state plainly, because declaring the item dead while its task later completes teaches the user the slot was lost when it was not.

## Prove the outcome, not the plan

- Verify the visible end state after each run, in the feed, the destination folder or the record the user checks. A marker present, a job created or a morning summary saying all slots are ready proves nothing about what actually went out.

- Treat a pending or expired approval card as a failed item, not a delayed success. Check the end state before any retry, because the card may still publish late, and retrying without that check duplicates the item.

- Report the count that actually landed against the count planned, naming every missing item and the exact step that ate it. The user must never discover a silently lost slot or a partial backup on their own.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep a single checklist per period that joins plan, payload, schedule, approval and verified outcome per-item. One joined view exposes the missing job or expiring card that separate lists each look complete without.

## Relacionadas

- Open `~/workspace/custom-skills/proof_before_ready/SKILL.md` with `muse.read` for the route matrix and real use proof that a scheduled or batched item also needs before it is called ready.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
