# Proof Before Ready

## Build the route matrix first

- List every route that reaches the changed function before calling it fixed. Cover each app or surface that shares it, each entry point into it, and each skin, theme or state that renders it.

- Treat a fix proven on one route as unproven on the others. The same symptom keeps a different cause per route, such as a label that updates while nothing loads, a catalog that never gets fetched, or a resolver that searches different folders than the listing.

- Name the routes you cannot exercise from here, such as a device or operating system only the user has. Say exactly which build or tag contains the fix, so a retest on an older artifact does not re-fail a fixed defect.

- Inventory the behavior that already works before changing a flow, and put every item on the proof list. Progress feedback per-step, an automatic file or track name, a visible saved file, per machine selections and the chosen processing are the kind of behavior a rewrite silently drops while adding its new function, so the order to keep every improvement means each one is re-proven, not assumed.

- Include the fresh state and the loaded state as separate routes. A fresh instance with nothing loaded can behave differently from the same instance after content loads, such as a single machine plugin playing every machine until a song is loaded, so exercise play, export and selection in both states.

- Verify a claim about what the current app already does before stating it. Walk the exact control path in the real app and name the button the user would press, because a capability that exists in code or in another surface may have no reachable control in the build the user holds, and the user finding no such button breaks trust in every other claim.

## Exercise the control, observe the state

- Open the real app and drive the actual control the way the user does, then check the observable result, not the label, the status line or the code path. A name shown on a panel is not a loaded kit, code tests in the VM are not the standalone clicked, and a passing core test is not a working wrapper. Watch the app output and logs while you exercise it, and prove the sound or state actually changed.

- Swap the samples, preset or track of the loaded item for the chosen one. A control that works from empty can silently do nothing over loaded content.

- Reproduce the full gesture, not a clean click. Press, slide with natural finger drift, scroll the list and lift the finger to choose, because a tap that slides can turn into a drag the control ignores and a dropdown can close the moment the finger lifts after scrolling.

- Screenshot the opening frame before touching anything, and test gesture exclusion zones inside gesture areas. An app that opens cropped or off center instead of whole and centered fails before any interaction, and a double tap that zooms on empty bar must only activate the button when it lands on a control in that bar, however many taps, so exercise the empty area and every button in it separately.

- Check identity, not just change. Confirm the loaded sample, track, preset or value is the one selected, on each machine or instance the control touches, including picking the same item again after a failure.

- Open every secondary window the change touches in its grown state, after content loads and after a selection changes its size. Screenshot it at the smallest and largest surface and confirm it stays centered and fully visible, since a window placed correctly on its first frame can drift as it grows.

- Check indicators and colors in every skin, not only the default. A light, display or accent that works in one skin can stay dead or unreadable in another.

- Treat a mockup as geometry to match, not a mood to approximate. Measure its plates, proportions and colors, build that layout instead of recoloring the existing one, fill empty space with the panel color it belongs to, and invent no new band, strip or tone the user did not ask for. Show a side by side comparison naming every remaining difference plainly, and never call a build close or identical while the comparison shows different plates, columns or proportions.

- Compare against a reference the user sent before claiming the result matches it. Put the reference video, track or image beside the result and check the traits that carry its style, such as framing, type scale, cut rhythm, voice, structure and energy, then name what still differs instead of delivering an approximation the user has to reject.

- Prove published content is discoverable where the user looks for it. Pushing kits, mods, demos or songs to a repository or index is not delivery until the app itself lists and finds them by search, so open the shipped app, clear or refresh its cached index the way a fresh install would, search the exact name the user would type, and confirm the item appears and loads. A stale index, a deploy that never retriggered, or metadata such as a blank title that search cannot match all publish successfully and still leave the user finding nothing.

- Prove the fix is in the exact artifact the user installs, not only in the main branch or another app. A change merged to main or proven on the web can still be absent from the mobile branch, the release asset or the second repository, so check that the branch and build the user actually downloads contain the change, publish that build for update, and name its version in the ready report. Uniform behavior across every app means each app is checked, not inferred from the one that was fixed first.

- Never let an index or web proof carry the headline for an installed app that predates the fetching fix. When the installed release is older than the change that makes it read fresh data, state the result surface by surface, index yes, web yes, installed app version named and not yet able to see it, and publish the build that closes the gap before claiming the item is in the list or arrives without updating. Guessing that closing and reopening the app will pick it up is not proof, and a caveat under a ready headline does not repair the headline.

- When the user asks to certify a defect will not happen again, add a permanent gate and sweep what is already published. Write a test or check that fails if the same class returns, such as a song pointing at a missing mod or the two machines resolving the same kit, run it over the whole published corpus, fix every hit it finds, and report the gate and the sweep result. Fixing the one reported item is not certification.

- Treat approval of a visual concept as approval to mock it up, not approval of the result. Render the control in place, at real size inside the surface it will live in, and show that image before applying it to the build, because a style that sounds right in words can be rejected on sight once drawn.

- Treat a storyboard as a gate, not as packaging delivered beside the finished video. When the user orders a sequence such as storymodel, then script, then storyboard, then video, show the storymodel and storyboard for the user's eye before rendering the full piece, unless the user explicitly asked for everything together. Bundling them wastes the render on a board the user would have rejected in seconds.

- Run an anti-generic frame check before showing a generated video or creative as ready. Inspect frames for the product grounded with contact shadow instead of floating, light on the product matching the scene, a real textured surface instead of clip art or a gradient, framing that actually changes across shots, type that does not read as a system slide, and a story with a person, a place and a reason the product belongs there. Remake before delivery when any of these fails, and after a rejection list the defects frame by frame before remaking, so the next version answers named defects instead of guessing.

- Treat a code drawn scene beside a real product photo as collage, however warm the story. The scene itself must come from a real photo for the piece to read as one image, so when no usable real scene photo exists, stop and report that instead of rendering an illustrated backdrop and letting the user reject it as horrible.

- Measure a creative pack against its source photo and its approved reference before showing it. Confirm the product kept its original aspect ratio in every slide, with no forced resize to fit an area, that the bottle and label in the photo are the named catalog product and not a divergent catalog photo, that no photo rectangle sits on a solid color or a blurred copy of itself, that every scene element maps to a catalog note with nothing decorative without a note, and that text stays legible with contrast and never over the product. Put the pack beside the approved reference standard and name what still falls short before delivery, alternate backgrounds and colors between pieces, and show the individual images at full size. A photo whose label or bottle diverges from the named product holds the piece until a faithful physical bottle photo or a product swap closes it, never a caption that papers over the mismatch.

- Zoom to 100 percent on every small element before approving a creative, piece by piece. Inspect the circular avatar, face and product at full size in the individual image, never only on a contact sheet, and measure the avatar as a true circle with equal width and height. A wrong crop, white band, black artifact, soft focus, pasted rectangle, flattened face or oval avatar rejects the piece, and the fix is proportional scale plus crop, never stretching one axis to fit. A second reviewer approving the same contact sheet is not a second proof, so each side zooms independently and a corrected version replaces the scheduled one only after that zoom passes.

- Measure a fast-cuts video against its approved pattern before showing it. List the cut timestamps beside the transition sound onsets and the narration beats and confirm each cut lands on its sound at the ordered pace, apply the ordered speed factor to cuts, narration and transition sounds together and verify it by the resulting duration, and give each variation in a set its own transition sound sequence instead of repeating one sequence across pieces. Laying narration over existing cuts is not the dynamic pattern, however the report names it, and the user hearing the mismatch is a proof that never ran.

- Prove the proof itself uses the same chain as the product. A render, preview or measurement made with an older engine, a different renderer, or a tool that ignores a processing chunk the app applies is not evidence about what the user will hear or see, so name the engine and every processing stage the proof included, and discard a proof that skipped a stage instead of approving from it.

- Prove export equals playback. Set up the differing state the user actually uses, such as two different kits on two machines plus the chosen mastering, export, then open or listen to the exported file and confirm each part kept its own selection and processing, the progress showed per-step, the name came from the content, and the file visibly exists where the user can find it. A success message is not a saved file.

- Prove the customer route in the browser the customer actually uses. Walk the whole flow inside the in-app browser of the social or messaging app the link opens in, from product to cart to payment handoff, and confirm the cart holds the product and the value at each step, since feedback that looks right can sit over an empty cart only in that browser.

## Prove the states the user actually lives in

- Launch every shipped artifact the plain way, installed and portable, with no demo or debug flag. A build that only opens with a flag, or closes on a download or radio error instead of showing the cause, is not ready, and an error path must leave the app open with a usable choice.

- Keep it running through the background states. Minimize it, switch away, let the browser window lose focus and let the screen turn off where the platform allows, then confirm playback advances to the next item and audio does not crackle, freeze or stop. Foreground proof says nothing about background timers or throttled callbacks.

- Smoke test each operating system artifact in its own CI or runner when you cannot run it here, launching the built executable rather than only compiling it. Name any platform still unproven instead of letting a green build stand in for an opening app.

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

- Open `~/workspace/custom-skills/approval_gated_work_proof/SKILL.md` with `muse.read` when the ready claim is a scheduled slot, upload or backup behind an approval card or marker.

- Open `~/workspace/custom-skills/complete_answer_first_time/SKILL.md` with `muse.read` when the deliverable is an explanation, an opinion or a file the user must be able to download.

- Open `~/workspace/custom-skills/mirror_sanitization_check/SKILL.md` with `muse.read` when the ready claim is that a mirrored repository contains only the branch that belongs there.

- Open `~/workspace/custom-skills/edicao-video/SKILL.md` with `muse.read` for the project video method before the anti-generic frame check on a creative.

- Open `~/workspace/custom-skills/mimi-criativos/SKILL.md` with `muse.read` for the adopted creative pattern and fusion method before measuring a creative pack against its reference.
