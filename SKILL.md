---
name: fresh-start
description: Save tokens by moving work out of a long chat. Either hand a design or build job to a fresh agent with a small skill file, or carry the whole chat forward into a new numbered session (Carry on 1, 2, 3...) from a short hand-over note. Then log the saving and run a self-tuning optimizer loop. Use when a chat's context passes about 150k tokens, when a new self-contained job starts, or when asked to save tokens or start fresh.
---

# Fresh start

Every step of a chat re-reads its whole history, so a long chat pays its full size again on each step. Moving the work into a fresh context with only what it needs saves tokens, and small skill files are what make that possible.

Session tools named here (`get_usage`, `start_session`, `set_session_title`, `list_sessions`, `SendMessage`) are the Claude desktop app's (Code tab). Where they don't exist, do the same steps by hand: open a new chat, paste the note, rename the chat.

## When it starts

- **With the hook on:** the chat is checked when it opens, and again on your first message. Opening a chat may not count as an event in every app, so if no question shows, send any message (even "hi"). The question "Optimize this chat?" then comes before anything else. It acts only on a yes, and asks once per chat.
- **Without the hook:** nothing runs on its own. Type "carry on" or "optimize this chat" to start it.

## Steps

1. **Measure first**, before reading anything else. `get_usage` (self): write down `tokensUsed` and the Messages share.
2. **Pick the move.**
   - **One self-contained job** (a cover, a design check, a script): give it to a fresh agent. Its brief names the skill file to follow and the files to use. Its result comes back here.
   - **Whole chat over ~150k, or a new phase of work:** carry it forward into a new session (steps 3–4).
   - **Neither:** stay. `/compact` is the lighter option.
3. **Write the hand-over note**: goal, what is done (file paths, live URLs), open items in priority order, decisions and standing rules, and what not to redo. Facts only, no history. Apply the active lessons in `weights.json`. Done when it is ~1,300 tokens or less and a stranger could continue from it.
4. **Start the new session**, titled **Carry on N: <topic>**. N is the old session's number + 1; an old title without "Carry on" means N = 1. Its brief opens: "Carrying forward from <old session>: read <note path> first. You are Carry on N: <topic>; rename yourself if your title doesn't say so." The old session stops working on the moved task.
5. **Log the saving** in `TOKENS.md`: date, move, tokens per step before, tokens per step after (the new session's first `get_usage`), note size.
6. **Optimize.** The new session runs `OPTIMIZER.md`. It checks every open chat and nudges any idle one past ~150k to carry on the same way. It tunes the lesson weights from this hand-over and runs the same loop on every skill the chat used. The chain then repeats: Carry on N+1, N+2...

## Nested skills that improve themselves

- **One hub, many small skills.** This skill is the hub every session reaches. Each kind of work keeps its own small skill (design checks, a website, video editing). A session reads only the skill its job needs.
- **New kind of work, no skill yet:** after the job, write a small one (steps, checks, gotchas found) and add it to your list.
- **Learn back.** After each job, the agent writes what it learned into the skill it used, plus a line in that skill's log. The next fresh agent starts from the improved file.
- **Weighted, never deleted.** Each SKILL.md stays under about 900 words. Lessons carry weights (`OPTIMIZER.md`, a perceptual control loop). What helps gains weight. What changes nothing loses weight and rests: it is kept, and it comes back if its problem returns.

**Any skill can join:** [ADOPT.md](ADOPT.md) shows how to give a skill its own weights, log and targets, so it tunes itself after every job.
