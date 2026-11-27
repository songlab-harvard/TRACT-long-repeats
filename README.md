# TRACT-long-repeats
# Overview
# Scripts
1. Run the hprc_download_grep.sh script to extract the TRACT region with flanking sequence from the WGS assemblies.

2. Run the regex_output.py script to remove flanking sequence and identify repeat units for each allele. Clean TRACT sequence and variant proportions per allele are outputted into new directories.

3. To classify alleles, run the df_proportion_prep.py script to identify all unique variants and their proportions per allele. The proportion table is outputted as a tsv file. Alleles with a variant 3 (X) proportion > 0.2 were classified as TRACT-L and those with a variant 3 proportion < 0.2 were classified as TRACT-S.

4. The script variant_identifier.py assigns a number to each variant based on its frequency across all samples.

5. To recreate manuscript figures:
Figure X (heatmap): heatmap.py
Figure X (CDF): plot_reptracts_cp.py
Figure X (boxplots): reptracts_boxplot.R

# Dependencies
tract_regex.yml
list versions here

# Data Availability
FASTA files of long-read TRACT sequences and the variant identifier file are available on Zenodo: 10.5281/zenodo.24574640
