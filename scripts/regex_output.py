import regex
from Bio.Seq import Seq
import os

main_dir = "/n/netscratch/grep_output"
regex_output = "/n/netscratch/all_regex"

# directories listed are already created
allrepeats = os.path.join(regex_output, "all_units")
all30only = os.path.join(regex_output, "exact_30")
alltr = os.path.join(regex_output, "repeat_seq")
allprop = os.path.join(regex_output, "proportions")

for filename in os.listdir(main_dir):
    filename_clean = os.path.splitext(filename)[0]
    filepath = os.path.join(main_dir, filename)
    with open(filepath, "r") as f:
        sequence = f.read()
    if "reverse" in filename:
        # deletions reverse
        patterndel = r"(GTGTGATTGTAAACTAGTCAGGTCAGGGTC){d<=5,s<=5}"
        # insertions reverse
        patternins = r"(GTGTGATTGTAAACTAGTCAGGTCAGGGTC){i<=5,s<=5}"
    elif "forward" in filename:
        # deletions forward
        patterndel = r"(GACCCTGACCTGACTAGTTTACAATCACAC){d<=5,s<=5}"
        # insertions forward
        patternins = r"(GACCCTGACCTGACTAGTTTACAATCACAC){i<=5,s<=5}"

    matchesdel = regex.finditer(patterndel, sequence)
    matchesins = regex.finditer(patternins, sequence)

    seq_length = len(sequence)
    seqs = []
    not30_seqs = []
    num_30 = 0
    num_not30 = 0
    occupied_pos = set()
    starts = []

    # deletions
    for match in matchesdel:
    # if exactly 30bp, include
        if len(match.group()) == 30:
            seqs.append(match.group())
            occupied_pos.update(range(match.start(),match.end()+1))
            num_30 += 1
        else:
            # don't include if repeat starts or ends sequencing read
            if match.start() != 0 and match.end() != seq_length:
                occupied_pos.update(range(match.start(),match.end()+1))
                num_not30 += 1
                not30_seqs.append(match.group())
    
    # insertions
    for match in matchesins:
    # if >30bp, check it is not just including extra bases
        if len(match.group()) > 30:
            if bool(set(range(match.start(),match.end()+1)) & set(occupied_pos)) == False:
                occupied_pos.update(range(match.start(),match.end()+1))
                num_not30 += 1
                not30_seqs.append(match.group())

    seq_strip30 = []
    seq_strip_non30 = []

    # reverse complement if the grep output is on the reverse strand
    if "reverse" in filename:
        rseqs = []
        for seq in seqs:
            seq_new = Seq(seq)
            rseq = seq_new.reverse_complement()
            rseqs.append(str(rseq))

        rseqs = rseqs[::-1]
        seq_strip30 = "".join(rseqs)
        seqs = rseqs

        for item in not30_seqs:
            seq_strip_non30 = "".join(not30_seqs)
            seq_strip_non30 = Seq(seq_strip_non30)
            rseq_non30 = seq_strip_non30.reverse_complement()
            seq_strip_non30 = rseq_non30
    else:
        seq_strip30 = "".join(seqs)
        seq_strip_non30 = "".join(not30_seqs)

    # output both non 30 bp and 30 bp repeat units
    totalunits_30 = len(seqs)
    totalunits_not30 = len(not30_seqs)

    output_allrepeats = f"{filename_clean}_all_repeats.txt"
    output_path_allrepeats = os.path.join(allrepeats, output_allrepeats)

    with open(output_path_allrepeats, "w") as file:
        file.write("30 bp\n")
        file.write(f"{totalunits_30}\n")
        for seq in seqs:
            file.write(f"{seq}\n")
        file.write("Non-30 bp\n")
        file.write(f"{totalunits_not30}\n")
        for seq in not30_seqs:
            file.write(seq)

    # output 30 bp units only
    output_30only = f"{filename_clean}_30only.txt"
    output_path_30only = os.path.join(all30only, output_30only)

    with open(output_path_30only, "w") as file:
        for seq in seqs:
            file.write(f"{seq}\n")

    # output full TRACT sequence
    output_tr = f"{filename_clean}_full.txt"
    output_path_tr = os.path.join(alltr, output_tr)

    with open(output_path_tr, "w") as file:
        file.write(f"{seq_strip30}\n")

    # calculate unique variant proportions
    output_prop = f"{filename_clean}_proportions.txt"
    output_path_prop = os.path.join(allprop, output_prop)
    
    counts = {}
    for item in seqs:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1

    with open(output_path_prop, "w") as file:
        for key in counts:
            file.write(key)
            file.write(f" - {counts[key]/totalunits_30:.3f} - {counts[key]}\n")