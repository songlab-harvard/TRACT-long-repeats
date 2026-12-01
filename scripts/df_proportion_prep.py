import os
import pandas as pd

# set to proportions directory
allprop_path = "/n/netscratch/all_regex/proportions"

# create a set of all variants
all_variants = []
for filename in os.listdir(allprop_path):
    with open(os.path.join(allprop_path, filename), "r") as f:
        for line in f:
            var = line.split(" - ")[0]
            if var not in all_variants:
                all_variants.append(var)

# loop through and create sample names; if variant found in set, add its proportion
indivs = []
all_props = []

for filename in os.listdir(allprop_path):
    if "hap1" in filename:
        clean = filename.split('.')[0] + "_hap1"
    elif "hap2" in filename:
        clean = filename.split('.')[0] + "_hap2"
    else:
        clean = filename.split('.')[0]
    indivs.append(clean)

    with open(os.path.join(allprop_path, filename), "r") as f:
        # initialize prop_list with all_variants at 0
        prop_dict = {var: 0 for var in all_variants}

        for line in f:
            var = line.split(" - ")[0]
            if var in prop_dict:
                prop_dict[var] = line.split(" - ")[1]
        
        prop_list = [prop_dict[var] for var in all_variants]
        all_props.append(prop_list)

# convert to df for R
prep_df = pd.DataFrame(all_props, columns = all_variants, index = indivs)
prep_df.to_csv("prep_df.tsv", sep = "\t")