#!/bin/bash
# UserPromptSubmit hook: put this session's goal file (written by /start) in front of Claude.
# Prints nothing when the session has no goal, and never blocks a prompt.
ID=$(python3 -c 'import json,sys; print(json.load(sys.stdin).get("session_id",""))' 2>/dev/null)
case "$ID" in ""|*[!A-Za-z0-9-]*) exit 0 ;; esac
F="$HOME/.claude/state/goals/$ID.md"
[ -s "$F" ] || exit 0
echo "Session goal set with /start. Label suggestions on goal / side question / idle compute, and say so if STOP WHEN already holds."
head -c 2000 "$F"
exit 0
