#!/bin/bash
# C08: partial downloads (first 16 MB of gzip) of read files.
#  - archive: the 36 SRA runs of PRJNA377574 / SRP100952. ENA's file server (ftp.sra.ebi.ac.uk over HTTPS)
#    answered 403 Forbidden to range requests from this machine on 2026-12-18 (see c08_ena_attempts.txt),
#    so the reads are taken from NCBI SRA's own FASTQ stream (trace.ncbi.nlm.nih.gov/Traces/sra-reads-be/fastq),
#    which interleaves mate 1 and mate 2; the stream is cut after 16 MB.
#  - NASA: the 12 merged R1 files, HTTP range 0-16 MB.
# Usage: c08_fetch_read_heads.sh <ena run table tsv> <out dir> [extra run accessions for controls...]
set -u
TSV="$1"; OUT="$2"; shift 2; UA="generic-research-client (research@example.org)"; N=16000000
mkdir -p "$OUT/sra" "$OUT/nasa"
LOG="$OUT/fetch_log.tsv"; [ -f "$LOG" ] || echo -e "source\tfile\thttp_code_or_status\tbytes\tutc" > "$LOG"
RUNS=$(cut -f1 "$TSV" | tail -n +2 | sort)
for run in $RUNS "$@"; do
  o="$OUT/sra/${run}.interleaved.head.gz"
  [ -s "$o" ] && continue
  timeout 300 curl -s -A "$UA" "https://trace.ncbi.nlm.nih.gov/Traces/sra-reads-be/fastq?acc=$run" | head -c $N > "$o"
  echo -e "SRA\t$run\tstream_${PIPESTATUS[0]}\t$(stat -c %s "$o")\t$(date -u +%FT%TZ)" >> "$LOG"
  sleep 2
done
for s in root_GC_Rep1_GSM2516794 root_GC_Rep2_GSM2516795 root_GC_Rep3_GSM2516796 root_FLT_Rep1_GSM2516797 root_FLT_Rep2_GSM2516798 root_FLT_Rep3_GSM2516799 leaf_GC_Rep1_GSM2516800 leaf_GC_Rep2_GSM2516801 leaf_GC_Rep3_GSM2516802 leaf_FLT_Rep1_GSM2516803 leaf_FLT_Rep2_GSM2516804 leaf_FLT_Rep3_GSM2516805; do
  f="GLDS-217_rna_seq_Atha_Ws_${s}_R1_raw.fastq.gz"; o="$OUT/nasa/${f%.fastq.gz}.head.gz"
  [ -s "$o" ] && continue
  code=$(curl -s -L -A "$UA" -r 0-$((N-1)) -o "$o" -w "%{http_code}" "https://osdr.nasa.gov/geode-py/ws/studies/OSD-217/download?source=datamanager&file=$f")
  echo -e "NASA\t$f\t$code\t$(stat -c %s "$o")\t$(date -u +%FT%TZ)" >> "$LOG"
  sleep 1
done
echo done
