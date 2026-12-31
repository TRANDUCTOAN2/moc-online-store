#!/bin/bash
set -euo pipefail
umask 077
dir=${1:?backup directory}
mkdir "$dir"
pg_dump --format=custom --no-owner --file="$dir/store.dump" "${DATABASE_URL:?}"
tar czf "$dir/media.tar.gz" media
(cd "$dir" && sha256sum store.dump media.tar.gz >SHA256SUMS)
