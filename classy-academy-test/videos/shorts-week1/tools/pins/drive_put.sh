#!/usr/bin/env bash
# drive_put.sh <num> <file> <drive-resumable-url> : sends a rendered Short into a Google Drive upload slot; appends "num id name" to drive_ids.txt
set -euo pipefail
n="$1"; f="$2"; u="$3"
case "$u" in https://www.googleapis.com/upload/drive/v3/files\?uploadType=resumable\&upload_id=*) ;; *) echo "refused: not a Drive upload slot" >&2; exit 2;; esac
r=$(curl -sS --fail-with-body -X PUT -H "Content-Type: video/mp4" --data-binary @"$f" "$u")
id=$(printf '%s' "$r" | python3 -c 'import json,sys;d=json.load(sys.stdin);print(d["id"],d["name"])')
echo "$n $id" | tee -a drive_ids.txt
