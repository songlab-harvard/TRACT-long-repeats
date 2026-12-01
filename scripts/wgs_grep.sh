#!/bin/bash
# search for top 3 variants in WGS asms and send output to grep_output directory
output=/n/netscratch/grep_output

# downloaded WGS are in an asm folder
for file in /n/netscratch/asm/*; do
    bname=$(basename "$file")
    cleanname="${bname%.fa.gz}"
    if zgrep -qE "GTGTGATTGTAAACTAGTCAGGTCAGGGTC|GTGTGATTGTAAACTAGTCAGGTCAGGATC|GTGTGGTTGTAAACTAGTCAGGTCAGGGTC" "$file"; then
        outpath="$output/${cleanname}_reverse.fasta"
        zgrep -E -C 50 "GTGTGATTGTAAACTAGTCAGGTCAGGGTC|GTGTGATTGTAAACTAGTCAGGTCAGGATC|GTGTGGTTGTAAACTAGTCAGGTCAGGGTC" "$file" | tr -d '\n' >"$outpath"
    else
        outpath="$output/${cleanname}_forward.fasta"
        zgrep -E -C 50 "GACCCTGACCTGACTAGTTTACAATCACAC|GATCCTGACCTGACTAGTTTACAATCACAC|GACCCTGACCTGACTAGTTTACAACCACAC" "$file" | tr -d '\n' >"$outpath"
    fi
    #rm "$file"
done