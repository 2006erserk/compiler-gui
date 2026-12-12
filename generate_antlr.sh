#!/usr/bin/env bash
# Перегенерация Python-классов из grammar/ComplexDeclaration.g4.
set -euo pipefail
cd "$(dirname "$0")"

ANTLR_JAR="${ANTLR_JAR:-/tmp/antlr-4.13.2-complete.jar}"
if [ ! -f "$ANTLR_JAR" ]; then
    echo "Не найден ANTLR jar: $ANTLR_JAR" >&2
    echo "Скачайте antlr-4.13.2-complete.jar или задайте ANTLR_JAR." >&2
    exit 1
fi

generated_dir=$(mktemp -d)
trap 'rm -rf "$generated_dir"' EXIT

java -jar "$ANTLR_JAR" -Dlanguage=Python3 -listener \
    -o "$generated_dir" grammar/ComplexDeclaration.g4
cp "$generated_dir/grammar/"* core/antlr_generated/

echo "ANTLR-классы обновлены в core/antlr_generated/"
