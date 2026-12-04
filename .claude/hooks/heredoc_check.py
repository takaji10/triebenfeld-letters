"""PreToolUse hook on Bash: refuse a heredoc whose body holds a backslash.

The editor (2026-12-04): "The heredoc causes a lot of problems. Can't you do something about this so it
doesn't happen each time?" On the desktop the Bash tool runs Git Bash, and a heredoc passed through it can
lose backslashes: a Python heredoc halved the "\\" of a replacement (2026-12-01), wrote a backspace into
pipeline/numerals.py for "\b" (2026-12-02), and turned regexes and "\r" in a path into something else
(2026-12-04), quoted delimiter or not. WORKING_NOTES has said since 2026-12-01 to write such a script with
the Write tool; this hook holds Claude to it.

It looks at the command for a heredoc (<<WORD, <<'WORD', <<"WORD", <<-WORD) and, if the body of any of them
contains a backslash, denies the call and says what to do instead. Heredocs without a backslash pass.
"""
import json
import re
import sys


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    cmd = (data.get('tool_input') or {}).get('command') or ''
    if '<<' not in cmd or '\\' not in cmd:
        return
    lines = cmd.split('\n')
    hits = []
    i = 0
    while i < len(lines):
        for m in re.finditer(r"<<-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1", lines[i]):
            if lines[i][m.start() - 1:m.start()] == '<':      # "<<<" is a here-string, not a heredoc
                continue
            word = m.group(2)
            body = []
            j = i + 1
            while j < len(lines) and lines[j].strip() != word:
                body.append(lines[j])
                j += 1
            if any('\\' in b for b in body):
                hits.append(word)
        i += 1
    if not hits:
        return
    reason = ("A heredoc in this command (<<{}) holds a backslash. In this environment a heredoc can lose or "
              "change backslashes (\\\\ halved, \\b turned into a backspace), whatever the delimiter's quoting "
              "(docs/WORKING_NOTES.md). Write the script or file with the Write tool (scripts to the scratchpad "
              "or scratch/), then run it with a short command.").format(hits[0])
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse',
                                             'permissionDecision': 'deny',
                                             'permissionDecisionReason': reason}}))


if __name__ == '__main__':
    main()
