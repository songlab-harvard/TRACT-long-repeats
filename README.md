# TRACT-long-repeats
# Overview
# Scripts
1. Run the hprc_download_grep.sh script to extract the TRACT region with flanking sequence from the WGS assemblies.

2. Run the regex_output.py script to remove flanking sequence and identify repeat units for each allele. Clean TRACT sequence and variant proportions per allele are outputted into new directories.

3. Run the df_proportion_prep.py script to identify all unique variants and their proportions per allele. The proportion table is outputted as a csv file. The classify_tract.R script classifies alleles into TRACT-L or TRACT-S. Alleles with a variant 3 (GACCCTGACCTGACTAGTTTACAACCACAC) proportion > 0.2 were classified as TRACT-L and those with a variant 3 proportion < 0.2 were classified as TRACT-S.

4. The script variant_identifier.py assigns a number to each variant based on its frequency across all samples.

5. To recreate manuscript figures for long-read TRACT visualization:\
Figure 1D: heatmap.py\
Input file:\
30mers.toplot\
Figure 3A: plot_reptracts_cp.py\
Input files:\

# Dependencies
python=3.12.8\
biopython=1.86\
regex=2025.7.34\
pandas=2.3.3\
matplotlib=3.10.7\
numpy=2.3.4\
scipy=1.16.3\
R=4.4.1

# Data Availability
FASTA files of long-read TRACT sequences and the variant identifier file are available on Zenodo: 10.5281/zenodo.24574640
