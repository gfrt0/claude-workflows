#!/bin/bash
# Open files in their Windows default application from WSL (PDFs and images open in Chrome).
#   show.sh FILE [FILE...]
[ $# -gt 0 ] || { echo "usage: show.sh FILE [FILE...]" >&2; exit 2; }
PS=/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe
[ -x "$PS" ] || { echo "show.sh: no Windows PowerShell on this machine" >&2; exit 3; }
rc=0
for f in "$@"; do
  [ -f "$f" ] || { echo "show.sh: not a file: $f" >&2; rc=1; continue; }
  w=$(wslpath -w "$(realpath "$f")") || { rc=1; continue; }
  q=${w//\'/\'\'}
  if (cd /mnt/c && timeout 20 "$PS" -NoProfile -Command "\$ErrorActionPreference='Stop'; Invoke-Item -LiteralPath '$q'") </dev/null; then
    echo "opened: $w"
  else
    echo "show.sh: Windows could not open $w" >&2; rc=1
  fi
done
exit $rc
