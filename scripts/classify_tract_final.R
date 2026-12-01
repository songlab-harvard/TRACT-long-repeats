library(dplyr)

prep.df <- read.csv("prep_df.tsv", sep="\t", header=T)

# classify each allele into either L or S
prep.df <- prep.df %>%
  mutate(Class=ifelse(GACCCTGACCTGACTAGTTTACAACCACAC > 0.2, "TRACT-L", "TRACT-S"))

# export as csv
write.csv(prep.df, "all_variant_proportion.csv", row.names=F)