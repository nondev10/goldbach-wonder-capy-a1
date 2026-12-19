#!/usr/bin/env bash
# Chunked parallel download of the Lean toolchain through a GitHub proxy.
# Usage: ./get_lean.sh
set -u
URL="https://gh-proxy.com/https://github.com/leanprover/lean4/releases/download/v4.38.0-rc1/lean-4.38.0-rc1-windows.zip"
TOTAL=1030997672
NCHUNK=24
OUT=/d/lean/lean-windows.zip
DIR=/d/lean/chunks
mkdir -p "$DIR"
CH=$(( (TOTAL + NCHUNK - 1) / NCHUNK ))

for idx in $(seq 0 $((NCHUNK-1))); do
  id=$(printf "%02d" "$idx")
  start=$((idx*CH))
  end=$((start+CH-1))
  [ "$end" -ge "$TOTAL" ] && end=$((TOTAL-1))
  want=$((end-start+1))
  (
    for try in $(seq 1 40); do
      have=$(stat -c %s "$DIR/c$id.bin" 2>/dev/null || echo 0)
      [ "$have" -ge "$want" ] && break
      curl -sL --max-time 240 -r $((start+have))-$end -o "$DIR/t$id.bin" "$URL" 2>/dev/null
      [ -f "$DIR/t$id.bin" ] && cat "$DIR/t$id.bin" >> "$DIR/c$id.bin"
      rm -f "$DIR/t$id.bin"
    done
  ) &
done
wait
cat "$DIR"/c??.bin > "$OUT"
echo "assembled $(stat -c %s "$OUT") bytes"
