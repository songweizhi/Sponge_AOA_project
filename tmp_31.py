
tax_dict = dict()
for each in open('/Users/songweizhi/DB/WoRMS/WoRMS_taxonomy_GTDB_format.txt'):
    each = each.strip()
    each_split = each.strip().split(';')
    genus_name = ''
    for r in each_split:
        if r.startswith('g__'):
            genus_name = r
    tax_dict[genus_name] = '%s;%s' % (each.split(';g__')[0], genus_name)


id_to_name_dict = dict()
for each in open('/Users/songweizhi/Desktop/SMP/Sponge_marker_gene_from_Tom/Hexactinellida_v4_trees/id_to_species.txt'):
    ea_split = each.strip().split('\t')
    id_to_name_dict[ea_split[0]] = ea_split[1].replace(' ', '_')

set = set()
for each in open('/Users/songweizhi/Desktop/SMP/Sponge_marker_gene_from_Tom/Hexactinellida_v4_trees/uniq.txt'):
    each = each.strip()
    seq_id = each
    if each in id_to_name_dict.keys():
        each = id_to_name_dict[each]
    genus_name = each.split('_')[0]
    if not genus_name.startswith('JL'):
        print(genus_name)
        tax_str = tax_dict.get('g__' + genus_name, genus_name)
        print(tax_str)
        print()
        if ('g__' + genus_name) not in tax_dict:
            set.add(genus_name)


print(len(set))
print(set)