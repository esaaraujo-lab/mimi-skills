# Mirror Sanitization Check

## Scope the mirror before syncing

- Write the destination scope before copying anything. Name which project branch belongs in the destination, which folders and files are excluded, and whether the destination is public, private or shared with another account.

- Build the file list from that scope instead of copying a whole tree and deleting afterwards. A branch folder carried in by a broad copy is the usual leak, and deleting it later still leaves it in the destination history.

## Check the staged tree, not the intention

- List every top level folder in the staged tree and compare it against the scope. Remove any folder from the other branch or project before the first push, and name the removals in the report.

- Search the staged contents for the markers that must not travel, such as the user's name, the other project's name and folders, artist identity in style and production skills, private catalogs, payment details and credentials. Report the hit count per marker and fix every hit in the staged tree, because a clean folder list can still carry the name inside dozens of files.

- Check file names as well as contents. A renamed folder with the other project's files inside passes a folder check and fails the user.

- Keep artist identity out of style and production skills. Carry the signature technique under a style name, and strip the artist name and its aliases, profile, references and stem file names from the folder, title, contents and cross references before mirroring, with zero hits in the marker search above. When one such skill is found, sweep every sibling skill of the same class in the same run instead of fixing only the named one and leaving the user to order the rest.

## Verify the destination after publishing

- Read the destination back after the push and repeat the folder and marker checks on what actually landed. A local staged tree that was clean proves nothing about a remote that received an older or broader copy.

- State plainly when cleaning the current head does not clean the history. Removing files in a new commit leaves earlier commits readable, so say that the head is clean, that history still holds the material, and that rewriting history waits for the user's named order.

- Prefer the command line or API route the user already authorized over a card per file or per folder. Batch the whole sanitized change into one publication, and give the destination link as plain copyable text in the report.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading the destination repository back and verifying what landed.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep the exclusion list and marker list in the sync script itself, so every run checks the same scope instead of relying on memory. Print the folder list and marker hit counts on each run and stop the sync when either is nonzero.

## Relacionadas

- Open `~/workspace/custom-skills/proof_before_ready/SKILL.md` with `muse.read` when the claim is that published content is findable in the shipped app, not only present in the repository.

- Open `~/workspace/custom-skills/approval_gated_work_proof/SKILL.md` with `muse.read` when the publication passes an approval card, so the batch is approved once and verified in its end state.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
