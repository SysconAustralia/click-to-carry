---
name: fresh-start
description: Save tokens by moving work out of a long chat - hand a design or build job to a fresh agent with a small skill file, or carry the whole chat forward into a new session from a short hand-over note - and log the saving. Keeps the chat list to two rows per topic by archiving older carry-ons and keeping an index. Use when a chat's context passes about 150k tokens, when the work changes to a new task, when a new self-contained job starts, when asked to save tokens or start fresh, or to go back to an older carry-on.
---

# Fresh start

Every step of a chat re-reads its whole history, so a long chat pays its full size again on each step. Moving the work into a fresh context with only what it needs saves tokens. Small skill files make that possible: **skill first, not tokens.** A new chat should start from the skill for its next task, not from an old chat.

Session tools named here (`get_usage`, `start_session`, `set_session_title`, `list_sessions`, `archive_session`, `unarchive_session`, `search_session_transcripts`) are the Claude desktop app's (Code tab). Where they don't exist, do the same steps by hand: open a new chat, paste the note, rename and archive the old chats.

## When it starts

- **The work changes** (the next task needs a different skill) or **the chat gets heavy** (~150k tokens per step).
- **The user asks:** "carry on" or "optimize this chat".

## Nudge (no hook)

Nothing checks the chat for you, so check it yourself at natural pauses: after you finish a task, before you start a new one, and every ~10 turns in image-heavy work. Use whatever you have: `get_usage`, the session's context figure, or `/context`.

- Past about 150k tokens, offer once, in one line: "This chat re-reads about <N>k tokens on every step. Carry it into a fresh chat?"
- On a yes, carry on (steps below). If declined, offer once more near 200k. Never more than that.

## Where things live

This skill's own files are fixed: read them, never edit them, and never edit other skills. Everything that changes goes in the **notes folder** (the session's shared notes folder, or one the user names): hand-over notes, `CARRY_INDEX_<topic>.md`, `TOKENS_LOG.md` (copy the table from `TOKENS.md` on first use) and `lessons.json` (copy `weights.json` on first use).

## Ask first

Ask the user in one line and wait for a yes before you start a new session, archive, unarchive or rename any chat, or do anything to a chat other than this one. Writing the hand-over note, the token log, the index and the lessons file in the notes folder needs no asking. Never send messages to other chats: list the long ones for the user and say they can type "carry on" there.

## Steps

1. **Measure first**, before reading anything. `get_usage` (self): write down `tokensUsed` and the Messages share.
2. **Pick the move.**
   - **One self-contained job** (a cover, a design check, a script): give it to a fresh agent whose brief names the skill to follow and the files to use.
   - **New task, or over ~150k:** carry forward (steps 3-6).
   - **Neither:** stay; `/compact` is lighter when the user is at the keyboard.
3. **Keep what was learned.** Put new steps and gotchas in the hand-over note and tune `lessons.json` in the notes folder. If a skill file should change, show the user the lines and let them decide.
4. **Write the hand-over note** in the shared notes folder, ~1,300 tokens or less, facts only, applying the active lessons in `lessons.json`:
   ```
   # Hand-over: <topic>: Carry on N (<date>)
   Run get_usage first, before reading anything else.
   Skill for the next task: <name + path>
   Index: <path to CARRY_INDEX_<topic>.md>
   ## Live        URLs, versions, deploy commands
   ## Done        what changed, with paths and commits
   ## Open items  in priority order
   ## Rules       what to ask about, what never to do, what not to redo
   ```
5. **Start the new session** once the user says yes: ask in one line, "Start a new session to carry this on: <title>?", then `start_session` (initiation "user_asked", context "fresh", title **<topic>: Carry on N**; N is the last number in this chain + 1, an unnumbered chat means N = 1). Its brief opens: "Carrying forward from <old session>: read <note path> first. You are <topic>: Carry on N; if your title doesn't say so, rename yourself (`set_session_title`, "self")." The old session stops working on the moved task. **Voice call:** if the user is on a voice call started from this chat, end with a line said plainly: "Your voice call stays with this chat and will stop here. To keep talking, start the call again in <topic>: Carry on N" (link the new chat). A call can't move between chats by itself.
6. **The new session logs, optimizes and tidies:** a line in `TOKENS_LOG.md` (date, move, tokens per step before, after = its first `get_usage`, note size), a line in the index, then `OPTIMIZER.md`, which also offers to archive the chain (its step 5).

## Two rows per topic

- **Archive the chain.** Once Carry on N+1 has logged and optimized, it asks the user first, then archives every older chat of the chain (`archive_session`, which can be undone) except the newest previous one, Carry on N. It renames that one **<topic>: Carry on 1–N (archive)** ("<topic>: Carry on 1 (archive)" when N = 1). The list then shows two rows: the archive row and the live chat under it.
- **Index** `CARRY_INDEX_<topic>.md`, in the notes folder named in the hand-over note, one line per chat:
  `| N | date | session id | hand-over note path | one-line summary | skills/lessons changed |`
- **Going back.** "Go back to Carry on 8": read the index, then ask the user before you `unarchive_session` that id, or `search_session_transcripts` to quote it.

## Nested skills that improve themselves

- **One hub, many small skills.** This skill is the hub. Each kind of work keeps its own small skill; a session reads only the one for its job, never a copy.
- **Learn forward.** After each job, what was learned goes in the hand-over note and `lessons.json`, so the next chat starts from it. Skill files change only when the user edits them.
- **A budget, not growth.** Each SKILL.md stays under about 900 words. Lessons are weighted, never deleted (`OPTIMIZER.md`, a PCT loop): what helps gains weight; what changes nothing rests below 0.3 and comes back if its problem returns. Rare detail goes in a sub-file.
