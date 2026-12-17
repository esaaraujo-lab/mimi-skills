# Proof Before Ready

## Build the route matrix first

- List every route that reaches the changed function before calling it fixed. Cover each app or surface that shares it, each entry point into it, and each skin, theme or state that renders it.

- Treat a fix proven on one route as unproven on the others. The same symptom keeps a different cause per route, such as a label that updates while nothing loads, a catalog that never gets fetched, or a resolver that searches different folders than the listing.

- Name the routes you cannot exercise from here, such as a device or operating system only the user has. Say exactly which build or tag contains the fix, so a retest on an older artifact does not re-fail a fixed defect.

## Exercise the control, observe the state

- Drive the actual control end to end and check the observable result, not the label, the status line or the code path. A name shown on a panel is not a loaded kit, and a passing core test is not a working wrapper.

- Check identity, not just change. Confirm the loaded sample, track, preset or value is the one selected, on each machine or instance the control touches, including picking the same item again after a failure.

- Open every secondary window the change touches in its grown state, after content loads and after a selection changes its size. Screenshot it at the smallest and largest surface and confirm it stays centered and fully visible, since a window placed correctly on its first frame can drift as it grows.

- Check indicators and colors in every skin, not only the default. A light, display or accent that works in one skin can stay dead or unreadable in another.

- Compare any mockup against the surface it imitates before showing it. Fill empty space with the panel color it belongs to and invent no new band, strip or tone the user did not ask for.

## Report only what was proven

- Report ready route by route, with the evidence for each, and list the unproven routes as unproven. Gates passing on one platform never stand in for the function working on another.

- When the user reports the same symptom again on another route, reopen the whole matrix instead of patching that route alone. Search the remaining routes for the same class of cause before the next ready claim.

- Record the lesson in the project error log before reporting ready, naming the route that hid the defect. The next front on that function starts from the matrix, not from memory.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Automate the matrix as route-level tests through the public API of each surface, so the proof reruns on every change instead of depending on a manual pass. Keep the manual screenshot and identity checks for what the API cannot observe.

## Relacionadas

- Open `~/workspace/custom-skills/qc-reborn-338/SKILL.md` with `muse.read` for the project QC gate this proof feeds, before reporting a Reborn front ready.

- Open `~/workspace/custom-skills/reborn-erros-acertos/SKILL.md` with `muse.read` for the recorded causes per route before starting a fix, and to record the new lesson.

- Open `~/workspace/custom-skills/reborn-layout-anti-overflow/SKILL.md` with `muse.read` when the proof is about windows, overflow or containment.
