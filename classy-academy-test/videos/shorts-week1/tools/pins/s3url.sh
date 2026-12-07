#!/usr/bin/env bash
# s3url.sh <zapier hydrate url> : prints the storage URL the Zapier file link points to (no download)
case "$1" in https://zapier.com/engine/hydrate/*) ;; *) echo "refused: not a Zapier file link" >&2; exit 2;; esac
curl -s -L -r 0-0 -o /dev/null -w "%{url_effective}\n" "$1"
