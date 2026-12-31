#!/bin/bash
set -euo pipefail
dir=${1:?backup directory}
target=${2:?new directory}
: "${RESTORE_URL:?empty database URL required}"
[[ "$RESTORE_URL" != "${DATABASE_URL:-}" ]]
(cd "$dir" && sha256sum -c SHA256SUMS)
mkdir "$target"
pg_restore --exit-on-error --single-transaction --no-owner --no-acl -d "$RESTORE_URL" "$dir/store.dump"
tar xzf "$dir/media.tar.gz" -C "$target"
