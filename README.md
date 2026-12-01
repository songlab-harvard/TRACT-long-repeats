# TRACT-long-repeats
# Overview
# Scripts
1. Run the wgs_grep.sh script to extract the TRACT region with flanking sequence from the WGS assemblies.

2. Run the regex_output.py script to remove flanking sequence and identify repeat units for each allele. Clean TRACT sequence and variant proportions per allele are outputted into new directories.

3. Run the df_proportion_prep.py script to identify all unique variants and their proportions per allele. The proportion table is outputted as a tsv file. The classify_tract.R script will classify alleles into TRACT-L or TRACT-S. Alleles with a variant 3 (GACCCTGACCTGACTAGTTTACAACCACAC) proportion > 0.2 were classified as TRACT-L and those with a variant 3 proportion < 0.2 were classified as TRACT-S.

4. The script variant_identifier.py assigns a number to each variant based on its frequency across all samples.

5. To recreate the heatmap for long-read TRACT visualization:\
Figure 1D: heatmap.py\
This script creates a heatmap of repeat units colored by top 10 variants for samples listed in the input file. Input file format:\
sample name \t filepath\
Filepath is to a file of the sample with each repeat unit in the TRACT allele listed sequentially on a separate line. A folder of these long-read sample files is available on Zenodo.\
Also requires the 30mers.toplot file as input which contains the top 10 most common variants across all samples.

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
FASTA files of long-read TRACT sequences, the variant identifier table, and per-allele variant proportion tables for HGSVC3, HPRC, and PP individuals are available on Zenodo: [10.5281/zenodo.24574640](https://zenodo.org/records/24574640)
