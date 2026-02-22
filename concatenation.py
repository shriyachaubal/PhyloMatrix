import os

# making a list of all unique species ids:
file_count = 0
species_list = []
base_path = input("Please enter the location of Gene alignment files here:")

for filename in sorted(os.listdir(base_path)):
    if filename.endswith(".fa"):
        for line in open(os.path.join(base_path, filename)):
            line = line.strip()
            if line.startswith(">"):
                species_name = line[1:].split("_longest")[0]
                if species_name not in species_list:  # keeping only unique species ids
                    species_list.append(species_name)

# double check line:
print(":\n", species_list,"\nSpecies present:", len(species_list))

# Making files for each species to concatenate respective sequences,
# inside the folder species_wise_alns:

ofu_path = os.path.dirname(base_path)
os.makedirs(os.path.join(ofu_path, "species_wise_alns"), exist_ok=True)

for sp in species_list:
    out_filename = sp + "_all_align.txt"
    output_path = os.path.join(ofu_path, "species_wise_alns", out_filename)

    with open(output_path, "w") as out:
        for og_gene_file in sorted(os.listdir(base_path)):
            if og_gene_file.endswith(".fa"):
                inside = False

                for line in open(os.path.join(base_path, og_gene_file)):
                    line = line.strip()

                    if line.startswith(">"):
                        current_sp = line[1:].split("_longest")[0]
                        inside = (current_sp == sp)
                        continue

                    # If we're inside the correct species block, copy sequence lines
                    if inside:
                        out.write(line + "\n")

# Concatenating all files into one supermatrix file:

with open("SCO_concat.txt", "w") as out:
    for aln_file in sorted(os.listdir(os.path.join(ofu_path, "species_wise_alns"))):
        if aln_file.endswith("_all_align.txt"):
            species_name = aln_file.replace("_all_align.txt", "")
            out.write(f">{species_name}\n")

            with open(os.path.join(ofu_path, "species_wise_alns", aln_file)) as species_aln_file:
                for line in species_aln_file:
                    line = line.strip()
                    if line:  # skip empty lines
                        out.write(line)

            out.write("\n")

