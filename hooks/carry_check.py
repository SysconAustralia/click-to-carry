"""Click-to-Carry hook for Claude Code (UserPromptSubmit).

On every message you send, it reads the chat's last recorded context size from
the transcript. Past the threshold (default 150,000 tokens), it tells Claude to
carry the chat forward first, as the next "Carry on N" session. It fires once
per chat. It reads only token counts, never the conversation text, and sends
nothing anywhere.

Settings: CLICK_TO_CARRY_THRESHOLD (tokens), CLICK_TO_CARRY_OFF=1 to pause.
"""
import json
import os
import sys
from pathlib import Path

THRESHOLD = int(os.environ.get("CLICK_TO_CARRY_THRESHOLD", "150000"))
STATE = Path.home() / ".claude" / "click-to-carry" / "fired"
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
    note = (
        f"Click-to-Carry: this chat re-reads about {tokens:,} tokens on every step "
        f"(over the {THRESHOLD:,} limit). Before anything else, follow the "
        "fresh-start skill (~/.claude/skills/fresh-start/SKILL.md): write a short "
        "hand-over note, start the next session titled 'Carry on N: <topic>' "
        "(N = this chat's number + 1, or 1), and tell the user in one line. "
        "Then answer the user's message in the new session's brief, not here."
    )
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "UserPromptSubmit",
        "additionalContext": note,
    }}))


if __name__ == "__main__":
    main()
