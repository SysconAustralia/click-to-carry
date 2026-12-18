# Adopt the loop in any skill

Any session can give its own skill the same self-tuning PCT loop that fresh-start uses. It takes three files and one habit.

## Set up (once per skill)

In the skill's folder, next to its SKILL.md:
1. **`weights.json`**: the skill's lessons, each with `id`, `text`, `weight` (0 to 1, new ones start at 0.5) and `evidence`. Copy the format from `fresh-start/weights.json`.
2. **A log** (`LOG.md` or `TESTS.md`): one line per job, with date, what was made, the numbers checked, and which lessons were used.
3. **References** at the top of SKILL.md: 2 to 4 measurable targets for this kind of work. For example, contrast at least 4.5, render under 2 minutes, at most 2 rounds, or zero user corrections.

## After every job (the habit)

1. **Perceive:** measure the job against each reference.
2. **Compare:** for each lesson used, decide whether its target was met.
3. **Tune:** +0.2 if a lesson was followed and its target met; −0.1 if it was followed and nothing moved. Add a new lesson at 0.5 for a miss that nothing explains. Never delete a lesson: below 0.3 it rests, and it comes back if its problem returns.
4. **Log** one line.

Read only the active lessons (0.3 and above) when starting a job, so the skill stays small as it learns.

## Chain it

When the work changes or the chat passes ~150k tokens, follow fresh-start. First merge what this chat learned into the skill and its `weights.json`, then write a hand-over note that names the skill, ask the user before you start **Carry on N+1**, and have the new session run `OPTIMIZER.md`. The next loop starts from the skill, not from the old chat, which is listed in the topic's index and archived once the user says yes.
