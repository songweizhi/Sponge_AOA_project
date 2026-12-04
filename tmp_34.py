
sample_description_txt  = '/Users/songweizhi/Desktop/Sponge_r232/13_Abundance_by_mapping/sample_description.txt'
aaa_txt                 = '/Users/songweizhi/Desktop/aaa.txt'

aaa_txt_cat                 = '/Users/songweizhi/Desktop/cat.txt'


all_set = set()
sample_description_dict = dict()
for each in open(sample_description_txt):
    each_split = each.strip().split('\t')
    sample_description_dict[each_split[0]] = each_split[1]
    all_set.add(each_split[0])

aaa_dict = dict()
for each in open(aaa_txt):
    each_split = each.strip().split('\t')
    aaa_dict[each_split[0]] = each_split[1]
    all_set.add(each_split[0])

aaa_txt_cat_handle = open(aaa_txt_cat, 'w')
for each_id in all_set:
    sample_desc = sample_description_dict.get(each_id, 'na')
    sample_aaa = aaa_dict.get(each_id, 'na')
    print('%s\t%s\t%s' % (each_id, sample_desc, sample_aaa))
    label_list = []
    if sample_desc != 'na':
        label_list.append(sample_desc)
    if sample_aaa != 'na':
        label_list.append(sample_aaa)
    print(label_list)
    aaa_txt_cat_handle.write('%s\t%s\n' % (each_id, '_'.join(label_list)))

aaa_txt_cat_handle.close()
