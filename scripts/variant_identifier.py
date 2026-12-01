import os
import pandas as pd
from collections import Counter

# directory containing variant files
variants_path = "/n/netscratch/all_regex/exact_30"

# count occurrences of each variant
variant_counts = Counter()

for filename in os.listdir(variants_path):
    filepath = os.path.join(variants_path, filename)
    with open(filepath, "r") as f:
        for line in f:
            variant = line.strip()
            if variant:
                variant_counts[variant] += 1

# sort variants by frequency across all samples
sorted_variants = sorted(variant_counts.items(), key = lambda x: x[1], reverse = True)

# assign a number to each variant based on its frequency
variant_df = pd.DataFrame({
    "Variant": [variant for variant, count in sorted_variants],
    "Identifier": range(1, len(sorted_variants) + 1),
    "Frequency": [count for variant, count in sorted_variants]
})

# output df as tsv
variant_df.to_csv("variant_identifiers.tsv", sep = "\t", index = False)