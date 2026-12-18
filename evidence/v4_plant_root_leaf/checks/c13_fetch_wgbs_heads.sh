#!/bin/bash
# C13: first 16 MB of the NCBI SRA FASTQ stream for bisulfite runs (one run per GEO sample).
# OSD-217 WGBS: first run of each of GSM2517002-013 (PRJNA377802). Controls / test: OSD-416 (GSE118483) runs.
# Usage: c13_fetch_wgbs_heads.sh <out dir> <run> [run ...]
set -u
OUT="$1"; shift; UA="generic-research-client (research@example.org)"; N=16000000
mkdir -p "$OUT"; LOG="$OUT/fetch_log.tsv"; [ -f "$LOG" ] || echo -e "run\tstatus\tbytes\tutc" > "$LOG"
for run in "$@"; do
  o="$OUT/${run}.interleaved.head.gz"; [ -s "$o" ] && continue
  timeout 300 curl -s -A "$UA" "https://trace.ncbi.nlm.nih.gov/Traces/sra-reads-be/fastq?acc=$run" | head -c $N > "$o"
  echo -e "$run\tstream_${PIPESTATUS[0]}\t$(stat -c %s "$o")\t$(date -u +%FT%TZ)" >> "$LOG"; sleep 2
done
echo done
