<img src="images/click-to-carry-logo.png" alt="Click-to-Carry logo: a faded chat bubble carried by an arrow into a fresh chat bubble with a loop inside" width="128">

# Click-to-Carry

**Save millions of tokens.** Carry a long AI chat forward into a fresh one, with 44–75% fewer tokens on every step, and let it tune itself as it goes. It's a free skill for Claude Code and other agents that read skills, from [Syscon Australia](https://sysconaustralia.com.au).

**Quick install (Claude desktop app), 3 steps:**

1. Click **[Download click-to-carry-plugin.zip](https://github.com/SysconAustralia/click-to-carry/raw/main/click-to-carry-plugin.zip)**. Don't unzip it.
2. In Claude, open **Customize → Plugins → Upload plugin** and choose that zip as it is.
3. In any long chat, type **"carry on"**.

Use only that link. GitHub's green **Code → Download ZIP** button gives you the whole project (two plugin versions, pictures, hooks), and Claude refuses it.

## Why

Every step of an AI chat re-reads the whole conversation. A chat at 300k tokens pays for 300k tokens on every single step, even for a one-line reply. Click-to-Carry keeps chats short without losing the work.

## How it works

1. **Carry on.** When a chat passes about 150k tokens, the agent writes a short hand-over note (~1,300 tokens: facts, file paths, open items, rules, no history). It then starts a new session titled after its topic, for example **Redesign tools: Carry on 1**. The next one is **Carry on 2**, then **3**, and so on.
2. **Optimize.** Each new session runs a small optimizer built as a **perceptual control (PCT) loop**: perceive a number, compare it with its target, act, then tune.
   - It checks every open chat and nudges any long, idle one to carry on the same way.
   - It compares its own fresh-start token count and note size with their targets.
   - It tunes **weighted lessons**. A lesson that helped gains weight. One that changed nothing loses weight and rests, but it is never deleted, and it comes back if its problem returns.
3. **Nest.** One loop's output (the token log and the tuned weights) is the next loop's input, so each Carry on starts a little smarter than the last.
4. **Spread.** Any other skill can take on the same loop with its own weights, log and targets ([ADOPT.md](skills/fresh-start/ADOPT.md)).
5. **Skill first.** A chat also carries on when the work changes, not only when it gets heavy. Before handing over, it merges what it learned into the skill for the next task, so a new chat rarely needs an old one.
6. **Two rows per topic.** The new chat archives the older ones itself (archiving can be undone). It keeps only **Carry on 1–N (archive)** and the live chat under it, and adds a line to an index note (`CARRY_INDEX_<topic>.md`). Ask "go back to Carry on 8" and it finds that chat in the index and brings it back.
7. **Quiet by default.** It acts without asking, except for risky or irreversible steps: deleting, spending, publishing, sending, changing settings.

```
Carry on 1  →  Carry on 2  →  Carry on 3  →  (Carry on 4 only if needed)
 ↻ perceive      ↻ perceive      ↻ perceive
   compare         compare         compare
   act             act             act
   tune weights    tune weights    tune weights
        └────────── shared weighted lessons + token log ──────────┘
```

## What your chat list looks like

Each topic keeps just two rows, however many times it has carried on:

```
Redesign tools: Carry on 1–6 (archive)   ← every older chat, archived and indexed
Redesign tools: Carry on 7               ← the live chat
```

**Going back:** say "go back to Carry on 4". The chat reads the topic's index (`CARRY_INDEX_<topic>.md`), then brings that chat back from the archive, or searches it and quotes what you need. You don't have to find it yourself.

## Use it in Claude

- **Claude desktop app, Code tab:** fully automatic. The skill measures the chat, starts the next Carry on, archives and renames the old chats, and keeps the index, using the app's own session tools.
- **Claude Code in a terminal:** the skill and hook work. Without the desktop app's session tools, start the new chat yourself from the hand-over note, and archive old ones by hand.
- **Claude.ai chats:** add the skill folder as a custom skill. It writes the hand-over note for you; paste it into a new chat and name the chat "Topic: Carry on N".

The first time it archives a chat, your app may ask you to allow it. Archiving can always be undone.

## Results so far

Six real carry-forwards (18 Dec 2026), measured with the Claude desktop app's context meter:

| Chat | Tokens per step before | After | Saved |
|---|---|---|---|
| Website tools and connector | 320,472 | 118,166 | 63% |
| Video production | 295,874 | 119,191 | 60% |
| Website traffic | 227,916 | 128,304 | 44% |
| Book publishing | 300,728 | 116,937 | 61% |
| Building this skill (a chain: Carry on 1 → 2) | ~275,000 | 116,632 | 58% |
| Image-heavy analysis | 438,514 | 110,634 | 75% |

About 75k of each "after" figure is the app's own fixed setup (tools, connectors, skills), not the note. These are our results from six runs, not a guarantee. Details are in [TOKENS.md](skills/fresh-start/TOKENS.md).

## Install

**Claude desktop app (easiest):** upload [click-to-carry-plugin.zip](https://github.com/SysconAustralia/click-to-carry/raw/main/click-to-carry-plugin.zip) under **Customize → Plugins → Upload plugin**. It's the [directory/](directory) version as one ready-made plugin, shown as **Click-to-Carry** (its skill inside is called fresh-start).

**Plugin (recommended): two commands in Claude Code.** This installs the skill and the automatic check together:

```
/plugin marketplace add SysconAustralia/click-to-carry
/plugin install click-to-carry@syscon-australia
```

**Claude directory version** (folder [directory/](directory)): the same skill with no automatic check. Claude offers to carry on at about 150k tokens, and once more near 200k. Install from GitHub (above) for the automatic check.

**Or just ask Claude Code:**

> Install the Click-to-Carry skill from https://github.com/SysconAustralia/click-to-carry: copy its `skills/fresh-start` folder into my skills folder, then add its one line to my global CLAUDE.md.

**Or by hand:** copy [skills/fresh-start](skills/fresh-start) to `~/.claude/skills/fresh-start/` (Windows: `C:\Users\<you>\.claude\skills\fresh-start\`), and add this line to your global `CLAUDE.md`:

> When a session's context passes about 150k tokens, follow the `fresh-start` skill and carry the chat forward as "Topic: Carry on N", archiving older ones as "Topic: Carry on 1–N (archive)".

### The automatic check (hook)

[carry_check.py](skills/fresh-start/hooks/carry_check.py) runs when a chat opens and when you send a message. It reads only the chat's token count from the local transcript, never the text, and sends nothing anywhere. If the chat is over 150k tokens, it shows: *"This chat re-reads about 270k tokens on every step. Optimize it?"* Say yes, and the chat carries itself into a fresh **Carry on N** session and sets up its own self-tuning skill. Say no or ignore it, and nothing happens. It asks once per chat. It needs Python 3.

The plugin turns it on for you. With a by-hand install, add it to `~/.claude/settings.json`, using the full path to where you copied the folder:

```json
{
  "hooks": {
    "SessionStart": [
      { "hooks": [ { "type": "command", "command": "python /full/path/to/.claude/skills/fresh-start/hooks/carry_check.py" } ] }
    ],
    "UserPromptSubmit": [
      { "hooks": [ { "type": "command", "command": "python /full/path/to/.claude/skills/fresh-start/hooks/carry_check.py" } ] }
    ]
  }
}
```

Opening a chat may not count as an event in every app. If no question shows when you open a long chat, send any message (even "hi") and the question comes first.

Set `CLICK_TO_CARRY_THRESHOLD` to change the limit, or `CLICK_TO_CARRY_OFF=1` to pause it.

The automatic parts (measuring tokens, starting, renaming and archiving sessions, messaging other chats) use the Claude desktop app's session tools. In any other chat app, do the same steps by hand: copy the note into a new chat and name it "Topic: Carry on N".

## Files

| File | What it is |
|---|---|
| [skills/fresh-start/SKILL.md](skills/fresh-start/SKILL.md) | The steps: measure, merge lessons into the skill, hand over, start Carry on N, log, optimize, archive and index |
| [skills/fresh-start/OPTIMIZER.md](skills/fresh-start/OPTIMIZER.md) | The PCT loop that runs in every new Carry on session, ending with the two-rows tidy |
| [skills/fresh-start/weights.json](skills/fresh-start/weights.json) | Weighted lessons for writing hand-over notes |
| [skills/fresh-start/ADOPT.md](skills/fresh-start/ADOPT.md) | How any other skill takes on the same self-tuning loop |
| [skills/fresh-start/TOKENS.md](skills/fresh-start/TOKENS.md) | Our measured savings; add your own lines |
| [skills/fresh-start/hooks/carry_check.py](skills/fresh-start/hooks/carry_check.py) | The automatic check: offers to optimize any long chat |
| [.claude-plugin/](.claude-plugin) and [hooks/hooks.json](hooks/hooks.json) | Plugin and marketplace files, so Claude Code can install it with `/plugin` |

## Licence

[MIT](LICENSE). Copyright (c) 2026 Syscon Australia. You may use, change and share the skill files, as long as you keep the copyright notice and licence with them. The Click-to-Carry name and logo belong to Syscon Australia and are not covered by the licence.

## Also by Syscon Australia

[Click-to-Frame](https://github.com/SysconAustralia/click-to-frame) is a set of free photo tools: frames, cut-outs, logo mock-ups and text on photos, with a connector for Claude.
