# Click-to-Carry privacy

Click-to-Carry is a set of instructions (a skill) for Claude Code, made by Syscon Australia.

- It runs on your own computer, inside your own Claude Code. Syscon Australia runs no server for it and receives nothing.
- It writes plain text files on your computer: hand-over notes, a token log (`TOKENS.md`), an index of carried-forward chats and its lesson weights. They stay on your computer.
- It sends no data to any service. What Claude itself sends to Anthropic is covered by Anthropic's own privacy policy.
- The GitHub install also adds an automatic check (`carry_check.py`). It reads only the token count of the current chat from the local transcript, never the text, and sends nothing anywhere. The Claude directory version has no such check.

Questions: open an issue at https://github.com/SysconAustralia/click-to-carry/issues
