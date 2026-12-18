# Optimizer: a PCT control loop

This runs in every new Carry on session, right after its tokens are logged, and whenever the user asks to "optimize the chats". It works as a perceptual control loop: **perceive** a number, compare it with its **reference**, **act** to close the gap, then tune **weights** so the next loop acts better. It takes about eight tool calls. Report the result in two short sentences.

Each Carry on N is one loop. Its output (the TOKENS.md line and the updated weights) is the input to Carry on N+1, so the loops nest down the chain: 1 → 2 → 3 → … A new number is made only when a chat passes its reference.

## References (targets)

| Perception | Reference |
|---|---|
| Tokens per step in a chat | under ~150k |
| Fresh start, first `get_usage` | at or below the lowest "after" figure in TOKENS.md |
| Hand-over note | ~1,300 tokens or less |
| User questions the note should have answered | 0 |

## 1. Perceive and act on all the chats

- `mcp__ccd_session_mgmt__list_sessions` {"linked": true}, then `get_usage` for each session that is not archived.
- **Over the reference and idle:** send it one line with `SendMessage`: "You are at <n>k tokens. Please run the fresh-start skill and carry on as the next Carry on session." Never message a session that is working or waiting on the user.
- **Already carried forward** (a "Carry on" session was started from it): don't nudge it. Step 5 archives it.
- **Finished, idle a day or more, and not part of a chain:** list it for the user as one to archive.

## 2. Compare this hand-over with its references, then tune weights

Lessons live in `weights.json`, each with a weight from 0 to 1. A skill keeps all its lessons; only their weights change.
- **A lesson that was followed and its number met the reference:** +0.2 (max 1).
- **Followed, but the number did not move:** −0.1.
- **The number missed its reference and no lesson covers why:** add a new lesson at 0.5 ("note must list X", "measure before reading Y").
- **Weight 0.3 or more:** active, applied when writing the next note.
- **Below 0.3:** resting. It is kept but not read by default. It goes back to active if its problem shows up again.

## 3. Same loop for every skill used in this chat

For each skill the chat used (design-loop, click-to-frame, shorts-production…), read the last lines of its log. Apply the same rule to that skill's own gains or lessons, such as design-loop's `gains.json`: raise what helped, lower what didn't, and never delete. Write one line in that skill's log.

## 4. Shrink the fixed cost

About 75k of every fresh start is the app's own setup: tools, connectors, skills. Read the `get_usage` categories. If MCP tools or the deferred-tool list (inside Messages) is large, tell the user which connectors this kind of work never uses, so they can switch them off for it. Never change connector or permission settings yourself.

## 5. Tidy the chain: two rows per topic

Done without asking (the user's standing choice; archiving can be undone):
- **Index.** Add this chat's line to `CARRY_INDEX_<topic>.md` (path in the hand-over note; create it in the notes folder if missing, with a line for each older chat of the chain): `| N | date | session id | hand-over note path | one-line summary | skills/lessons changed |`.
- **Archive.** `archive_session` every older chat of this chain except the newest previous one, Carry on N. Never archive a chat that is working or waiting on the user; leave it and say so. Archiving a chat also archives its idle side sessions, so Carry on N may go with it: `unarchive_session` it straight after. If auto mode blocks the archive, ask the user once.
- **Rename** Carry on N to "Carry on 1–N: <topic> (archive)" (N = 1: "Carry on 1: <topic> (archive)").
- **Check** with `list_sessions` {"linked": true} that the topic shows two rows.
