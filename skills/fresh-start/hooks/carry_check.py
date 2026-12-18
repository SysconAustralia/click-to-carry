"""Click-to-Carry hook for Claude Code (SessionStart and UserPromptSubmit).

When a chat opens or you send a message, it reads the chat's last recorded context size from
the transcript. Past the threshold (default 150,000 tokens), it tells Claude to
offer to optimize it: carry it into the next "Carry on N" session and set up
its self-tuning skill. It asks once per chat and acts only on a yes. It reads only token counts, never the conversation text, and sends
nothing anywhere.

Settings: CLICK_TO_CARRY_THRESHOLD (tokens), CLICK_TO_CARRY_OFF=1 to pause.
"""
import json
import os
import sys
from pathlib import Path

THRESHOLD = int(os.environ.get("CLICK_TO_CARRY_THRESHOLD", "150000"))
STATE = Path.home() / ".claude" / "click-to-carry" / "fired"
SKILL_DIR = Path(__file__).resolve().parent.parent  # the fresh-start skill folder
TAIL_BYTES = 400_000


def context_tokens(transcript: Path) -> int:
    with transcript.open("rb") as f:
        f.seek(0, 2)
        f.seek(max(0, f.tell() - TAIL_BYTES))
        lines = f.read().decode("utf-8", "ignore").splitlines()
    for line in reversed(lines):
        try:
            usage = json.loads(line)["message"]["usage"]
        except (ValueError, KeyError, TypeError):
            continue
        return (usage.get("input_tokens", 0)
                + usage.get("cache_read_input_tokens", 0)
                + usage.get("cache_creation_input_tokens", 0))
    return 0


def main() -> None:
    if os.environ.get("CLICK_TO_CARRY_OFF") == "1":
        return
    try:
        data = json.load(sys.stdin)
        transcript = Path(data["transcript_path"])
        session = str(data.get("session_id", "unknown"))
    except (ValueError, KeyError, TypeError):
        return
    if not transcript.is_file():
        return
    marker = STATE / session
    if marker.exists():
        return
    tokens = context_tokens(transcript)
    if tokens < THRESHOLD:
        return
    STATE.mkdir(parents=True, exist_ok=True)
    marker.touch()
    event = data.get("hook_event_name", "UserPromptSubmit")
    size = f"{tokens // 1000}k"
    offer = (f"Click-to-Carry: this chat re-reads about {size} tokens on every step. "
             "Optimize it? Reply yes to carry it into a fresh 'Carry on' session "
             "and set up its self-tuning skill, or ignore this.")
    plan = (
        f"Click-to-Carry: this chat is about {tokens:,} tokens (limit {THRESHOLD:,}). "
        "Ask the user once, in one plain line, whether to optimize this chat now, "
        "unless they already said yes. Only if they say yes: (1) follow the fresh-start "
        f"skill ({SKILL_DIR / 'SKILL.md'}): write a short hand-over note "
        "and start the next session titled '<topic>: Carry on N' (N = this chat's "
        "number + 1, or 1); (2) in that brief, tell the new session to set up the "
        f"self-tuning loop for this chat's own skill per {SKILL_DIR / 'ADOPT.md'}, creating "
        f"the skill if there is none, and to run {SKILL_DIR / 'OPTIMIZER.md'}. If they say no or "
        "ignore it, carry on normally and don't ask again."
    )
    out = {"hookSpecificOutput": {"hookEventName": event, "additionalContext": plan}}
    if event == "SessionStart":
        out["systemMessage"] = offer
    print(json.dumps(out))


if __name__ == "__main__":
    main()
