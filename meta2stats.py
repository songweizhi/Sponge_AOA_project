import numpy as np
from scipy import stats
from scipy.stats import mannwhitneyu

########################################################################################################################

meta_data_txt   = '/Users/songweizhi/Desktop/Sponge_r232/00_metadata/AOA_metadata_20260712.txt'
gnm_id_txt      = '/Users/songweizhi/Desktop/Sponge_r232/00_metadata/AOA_r232_2383.txt'

# gtdb_gnm_id_txt = '/Users/songweizhi/DB/GTDB/r232/ar53_metadata_r232_only_id.txt'
# gnm_id_1679_txt = '/Users/songweizhi/Desktop/Sponge_r232/13_Abundance_by_mapping/AOA-mapping/3mapping/AOA_2279_dRep99_1679_id.txt'

########################################################################################################################

df = '/Users/songweizhi/Desktop/Sponge_r232/11_Functional_enrichment_analysis/fun_KEGG_BCAA_transporter_df.txt'

all5_set = set()
non_set = set()
for each_line in open(df):
    each_line_split = each_line.strip().split('\t')
    if each_line_split.count('NA') == 5:
        non_set.add(each_line_split[0])
    elif each_line_split.count('NA') <= 1:
        all5_set.add(each_line_split[0])

genome_transposase_dict = dict()
genome_arCOG_Transposase_53_df = '/Users/songweizhi/Desktop/Sponge_r232/11_Functional_enrichment_analysis/arCOG_Transposase_53_df.txt'
for each_line in open(genome_arCOG_Transposase_53_df):
    if not each_line.startswith('\t'):
        each_line_split = each_line.strip().split('\t')
        value_list = each_line_split[1:]
        value_list_num = []
        for each_v in value_list:
            if each_v == 'NA':
                value_list_num.append(0)
            else:
                value_list_num.append(float(each_v))
        genome_transposase_dict[each_line_split[0]] = value_list_num

########################################################################################################################

# gnm_id_1679_set = set()
# for each_line in open(gnm_id_1679_txt):
#     gnm_id_1679_set.add(each_line.strip())

# gtdb_gnm_id_set = set()
# for each_gnm in open(gtdb_gnm_id_txt):
#     gtdb_gnm_id = each_gnm.strip().split()[0]
#     gtdb_gnm_id_only_num = gtdb_gnm_id[3:][:-2]
#     gtdb_gnm_id_set.add(gtdb_gnm_id_only_num)

group_set = set()
for each_grp in open('/Users/songweizhi/Desktop/Sponge_r232/06_AOA_tree_r232_Topo/AOA_r232_genus_level_topo1_1_leaves.txt'):
    group_set.add(each_grp.strip())

gnm_id_set = set()
for each_gnm in open(gnm_id_txt):
    gnm_id_set.add(each_gnm.strip().split()[0])

gnm_contributor_dict = dict()
sym_family_num = []
nonsym_family_num = []
sym_gene_pct = []
nonsym_gene_pct = []
vaule_list_1 = []
vaule_list_2 = []
symbiont_y = 0
symbiont_n = 0
freeliving_y = 0
freeliving_n = 0
grp_dict = dict()
stats_dict = dict()
deepsea_sponge = 0
shallow_water_sponge = 0
m = 0
n = 0
habitat_set= set()
habitat_dict_f = dict()
habitat_dict_Nitrosopumilaceae = dict()
life_style_dict_f = dict()
life_style_dict_Nitrosopumilaceae = dict()
host_species_set = set()
genus_to_host_species_dict = dict()
host_grp_dict = dict()
genus_set = set()
genus_stats_dict_all = dict()
genus_stats_dict_sym = dict()
col_index = dict()
for each_gnm in open(meta_data_txt):
    each_gnm_split = each_gnm.strip().split('\t')
    if each_gnm.startswith('Genome\t'):
        col_index = {key: i for i, key in enumerate(each_gnm_split)}
    else:
        gnm_id = each_gnm_split[col_index['Genome']]
        if  gnm_id in gnm_id_set:
            host_species         = each_gnm_split[col_index['Host_Species']]
            host_grp             = each_gnm_split[col_index['Host_Group']]
            host_taxon_str       = each_gnm_split[col_index['Host_Taxon']]
            host_taxon_str_split = host_taxon_str.split(';')
            gnm_size             = each_gnm_split[col_index['Size_Mbp_adjusted_by_cpl']]
            gc_content           = float(each_gnm_split[col_index['GC']])
            gnm_taxon            = each_gnm_split[col_index['GTDB_Taxon_r226']]
            gnm_taxon_r232       = each_gnm_split[col_index['GTDB_Taxon_r232']]
            gnm_habitat_1        = each_gnm_split[col_index['Habitat_1']]
            gnm_habitat_2        = each_gnm_split[col_index['Habitat_2']]
            gnm_habitat_3        = each_gnm_split[col_index['Habitat_3']]
            gnm_habitat_4        = each_gnm_split[col_index['Habitat_4']]
            gnm_dbscc            = each_gnm_split[col_index['DBSCC']]
            gnm_cpl              = each_gnm_split[col_index['Completeness']]
            gnm_ctm              = each_gnm_split[col_index['Contamination']]
            gnm_deepsea          = each_gnm_split[col_index['Deepsea']]
            gnm_contributor      = each_gnm_split[col_index['Contributor']]

            aoa_f_r232 = ''
            aoa_g_r232 = ''
            for each_r in gnm_taxon_r232.split(';'):
                if each_r.startswith('f__'):
                    aoa_f_r232 = each_r
                if each_r.startswith('g__'):
                    aoa_g_r232 = each_r

            host_c = ''
            host_sc = ''
            host_o = ''
            host_f = ''
            host_g = ''
            for each_hr in host_taxon_str.split(';'):
                if each_hr.startswith('c__'):
                    host_c = each_hr
                if each_hr.startswith('sc__'):
                    host_sc = each_hr
                if each_hr.startswith('o__'):
                    host_o = each_hr
                if each_hr.startswith('f__'):
                    host_f = each_hr
                if each_hr.startswith('g__'):
                    host_g = each_hr

            ############################################### glass sponge ###############################################

            if 'c__Hexactinellida' in host_taxon_str:
                print(gnm_contributor)
                if gnm_contributor not in gnm_contributor_dict:
                    gnm_contributor_dict[gnm_contributor] = 0
                gnm_contributor_dict[gnm_contributor] += 1







            ##################################### Sponge-associated vs free-living #####################################

            te_list = genome_transposase_dict[gnm_id]
            te_gene_family_num = len(te_list) - te_list.count(0)
            te_total_pct = sum(te_list)

            if aoa_f_r232 == 'f__UBA213':

                if host_grp == 'Sponge':
                    sym_family_num.append(te_gene_family_num)
                    sym_gene_pct.append(te_total_pct)
                elif host_grp == 'Freeliving':
                    nonsym_family_num.append(te_gene_family_num)
                    nonsym_gene_pct.append(te_total_pct)

            ############################################################################################################

            # if host_grp == 'Sponge':
            #     if aoa_g_r232 == 'g__WTHC01':
            #         vaule_list_1.append(gc_content)
            #     else:
            #         vaule_list_2.append(gc_content)

            if aoa_g_r232 == 'g__Nitrosopumilus':
                if gnm_dbscc == 'na':
                    vaule_list_2.append(gc_content)
                else:
                    vaule_list_1.append(gc_content)

            # if host_grp == 'Sponge':
            #     if gnm_id in all5_set:
            #         symbiont_y += 1
            #     else:
            #         symbiont_n += 1
            #
            # elif host_grp == 'Freeliving':
            #     if gnm_id in all5_set:
            #         freeliving_y += 1
            #     else:
            #         freeliving_n += 1

            ############################################################################################################

            # if aoa_g_r232 == 'g__WTHC01':
            #     print(each_gnm.strip().strip())

            # if aoa_f_r232 in ['f__Nitrosocaldaceae', 'f__Nitrososphaeraceae', 'f__UBA213']:
            #
            #     if aoa_f_r232 not in grp_dict:
            #         grp_dict[aoa_f_r232] = set()
            #     grp_dict[aoa_f_r232].add(gnm_id)
            #     m += 1
            # elif gnm_id == 'JL311_B03_bin5':
            #     grp_dict['JL311_B03_bin5'] = set()
            #     grp_dict['JL311_B03_bin5'].add('JL311_B03_bin5')
            #     m += 1
            # else:
            #     if aoa_g_r232 not in grp_dict:
            #         grp_dict[aoa_g_r232] = set()
            #     grp_dict[aoa_g_r232].add(gnm_id)
            #     m += 1

            ############################################################################################################

            # if gnm_deepsea in ['Deep-sea sponge', 'Deep-sea', 'deep-sea sediment', 'Deep-sea sediment', 'deep-sea', 'deep-sea coral']:
            #     pass
            # elif gnm_deepsea in ['Mediterranean Sea', 'Baltic Sea', 'Black Sea', 'Caspian sea ', 'Caspian sea', 'Shallow-water', 'Shallow-water Sponge', 'Shallow-water sponge', 'Shallow-water coral', 'shallow-water coral', 'shallow-water annelid', 'Shallow-water annelid', 'surface seawater', 'Shallow-water algae', 'Shallow-water Coral']:
            #     pass
            # elif gnm_deepsea in ['not applicable']:
            #     pass
            # elif gnm_deepsea in ['marine', 'na', 'marine sponge', 'arctic', 'antarctica', 'antarctic']:
            #     pass
            # else:
            #     print(gnm_deepsea)
            #
            # if aoa_f_r232 in ['f__Nitrosocaldaceae', 'f__Nitrososphaeraceae', 'f__UBA213']:
            #
            #     if aoa_f_r232 not in stats_dict:
            #         stats_dict[aoa_f_r232] = dict()
            #         stats_dict[aoa_f_r232]['deep'] = 0
            #         stats_dict[aoa_f_r232]['shallow'] = 0
            #         stats_dict[aoa_f_r232]['NA'] = 0
            #
            #     if gnm_deepsea in ['Deep-sea sponge', 'Deep-sea', 'deep-sea sediment', 'Deep-sea sediment', 'deep-sea', 'deep-sea coral']:
            #         stats_dict[aoa_f_r232]['deep'] += 1
            #     elif gnm_deepsea in ['Mediterranean Sea', 'Baltic Sea', 'Black Sea', 'Caspian sea ', 'Caspian sea', 'Shallow-water', 'Shallow-water Sponge', 'Shallow-water sponge', 'Shallow-water coral', 'shallow-water coral', 'shallow-water annelid', 'Shallow-water annelid', 'surface seawater', 'Shallow-water algae', 'Shallow-water Coral']:
            #         stats_dict[aoa_f_r232]['shallow'] += 1
            #     else:
            #         stats_dict[aoa_f_r232]['NA'] += 1
            # else:
            #     if gnm_dbscc != 'na':
            #         if gnm_dbscc in ['D11a', 'D11b', 'D11c', 'D11d']:
            #             if 'g__Nitrosopumilus' not in stats_dict:
            #                 stats_dict['g__Nitrosopumilus'] = dict()
            #                 stats_dict['g__Nitrosopumilus']['deep'] = 0
            #                 stats_dict['g__Nitrosopumilus']['shallow'] = 0
            #                 stats_dict['g__Nitrosopumilus']['NA'] = 0
            #
            #             if gnm_deepsea in ['Deep-sea sponge', 'Deep-sea', 'deep-sea sediment', 'Deep-sea sediment', 'deep-sea', 'deep-sea coral']:
            #                 stats_dict['g__Nitrosopumilus']['deep'] += 1
            #             elif gnm_deepsea in ['Mediterranean Sea', 'Baltic Sea', 'Black Sea', 'Caspian sea ', 'Caspian sea', 'Shallow-water', 'Shallow-water Sponge', 'Shallow-water sponge', 'Shallow-water coral', 'shallow-water coral', 'shallow-water annelid', 'Shallow-water annelid', 'surface seawater', 'Shallow-water algae', 'Shallow-water Coral']:
            #                 stats_dict['g__Nitrosopumilus']['shallow'] += 1
            #             else:
            #                 stats_dict['g__Nitrosopumilus']['NA'] += 1
            #         else:
            #             if gnm_dbscc not in stats_dict:
            #                 stats_dict[gnm_dbscc] = dict()
            #                 stats_dict[gnm_dbscc]['deep'] = 0
            #                 stats_dict[gnm_dbscc]['shallow'] = 0
            #                 stats_dict[gnm_dbscc]['NA'] = 0
            #
            #             if gnm_deepsea in ['Deep-sea sponge', 'Deep-sea', 'deep-sea sediment', 'Deep-sea sediment', 'deep-sea', 'deep-sea coral']:
            #                 stats_dict[gnm_dbscc]['deep'] += 1
            #             elif gnm_deepsea in ['Mediterranean Sea', 'Baltic Sea', 'Black Sea', 'Caspian sea ', 'Caspian sea', 'Shallow-water', 'Shallow-water Sponge', 'Shallow-water sponge', 'Shallow-water coral', 'shallow-water coral', 'shallow-water annelid', 'Shallow-water annelid', 'surface seawater', 'Shallow-water algae', 'Shallow-water Coral']:
            #                 stats_dict[gnm_dbscc]['shallow'] += 1
            #             else:
            #                 stats_dict[gnm_dbscc]['NA'] += 1
            #     else:
            #         if aoa_g_r232 not in stats_dict:
            #             stats_dict[aoa_g_r232] = dict()
            #             stats_dict[aoa_g_r232]['deep'] = 0
            #             stats_dict[aoa_g_r232]['shallow'] = 0
            #             stats_dict[aoa_g_r232]['NA'] = 0
            #
            #         if gnm_deepsea in ['Deep-sea sponge', 'Deep-sea', 'deep-sea sediment', 'Deep-sea sediment', 'deep-sea', 'deep-sea coral']:
            #             stats_dict[aoa_g_r232]['deep'] += 1
            #         elif gnm_deepsea in ['Mediterranean Sea', 'Baltic Sea', 'Black Sea', 'Caspian sea ', 'Caspian sea', 'Shallow-water', 'Shallow-water Sponge', 'Shallow-water sponge', 'Shallow-water coral', 'shallow-water coral', 'shallow-water annelid', 'Shallow-water annelid', 'surface seawater', 'Shallow-water algae', 'Shallow-water Coral']:
            #             stats_dict[aoa_g_r232]['shallow'] += 1
            #         else:
            #             stats_dict[aoa_g_r232]['NA'] += 1

            ############################################################################################################

            # if aoa_f_r232 in ['f__Nitrosocaldaceae', 'f__Nitrososphaeraceae', 'f__UBA213']:
            #
            #     if aoa_f_r232 not in stats_dict:
            #         stats_dict[aoa_f_r232] = dict()
            #         stats_dict[aoa_f_r232]['sponge'] = 0
            #         stats_dict[aoa_f_r232]['freeliving'] = 0
            #         stats_dict[aoa_f_r232]['others'] = 0
            #
            #     if host_grp == 'Freeliving':
            #         stats_dict[aoa_f_r232]['freeliving'] += 1
            #     elif host_grp == 'Sponge':
            #         stats_dict[aoa_f_r232]['sponge'] += 1
            #     else:
            #         stats_dict[aoa_f_r232]['others'] += 1
            #
            # else:
            #     if gnm_dbscc != 'na':
            #         if gnm_dbscc in ['D11a', 'D11b', 'D11c', 'D11d']:
            #             if 'g__Nitrosopumilus' not in stats_dict:
            #                 stats_dict['g__Nitrosopumilus'] = dict()
            #                 stats_dict['g__Nitrosopumilus']['sponge'] = 0
            #                 stats_dict['g__Nitrosopumilus']['freeliving'] = 0
            #                 stats_dict['g__Nitrosopumilus']['others'] = 0
            #
            #             if host_grp == 'Freeliving':
            #                 stats_dict['g__Nitrosopumilus']['freeliving'] += 1
            #             elif host_grp == 'Sponge':
            #                 stats_dict['g__Nitrosopumilus']['sponge'] += 1
            #             else:
            #                 stats_dict['g__Nitrosopumilus']['others'] += 1
            #         else:
            #             if gnm_dbscc not in stats_dict:
            #                 stats_dict[gnm_dbscc] = dict()
            #                 stats_dict[gnm_dbscc]['sponge'] = 0
            #                 stats_dict[gnm_dbscc]['freeliving'] = 0
            #                 stats_dict[gnm_dbscc]['others'] = 0
            #
            #             if host_grp == 'Freeliving':
            #                 stats_dict[gnm_dbscc]['freeliving'] += 1
            #             elif host_grp == 'Sponge':
            #                 stats_dict[gnm_dbscc]['sponge'] += 1
            #             else:
            #                 stats_dict[gnm_dbscc]['others'] += 1
            #
            #     else:
            #         if aoa_g_r232 not in stats_dict:
            #             stats_dict[aoa_g_r232] = dict()
            #             stats_dict[aoa_g_r232]['sponge'] = 0
            #             stats_dict[aoa_g_r232]['freeliving'] = 0
            #             stats_dict[aoa_g_r232]['others'] = 0
            #
            #         if host_grp == 'Freeliving':
            #             stats_dict[aoa_g_r232]['freeliving'] += 1
            #         elif host_grp == 'Sponge':
            #             stats_dict[aoa_g_r232]['sponge'] += 1
            #         else:
            #             stats_dict[aoa_g_r232]['others'] += 1

            ############################################################################################################

            # host genus level
            # if host_g not in ['', 'g__']:
            #     # print(aoa_f_r232, aoa_g_r232, host_g, host_f, host_o, host_sc, host_c)
            #     key_str = '%s___%s___%s' % (aoa_g_r232, host_g, host_f)
            #
            #     #sankey_txt_handle.write('%s\t%s\n' % (aoa_f_r232.replace('f__', ''), aoa_g_r232.replace('g__', '')))
            #
            #     #sankey_txt_handle.write('%s\t%s\n' % (aoa_g_r232.replace('g__', ''), host_g.replace('g__', '')))
            #     #sankey_txt_handle.write('%s\t%s\n' % (host_g.replace('g__', ''), host_f.replace('f__', '')))
            #     # sankey_txt_handle.write('%s\t%s\n' % (host_f.replace('f__', ''), host_o.replace('o__', '')))
            #     # sankey_txt_handle.write('%s\t%s\n' % (host_o.replace('o__', ''), host_sc.replace('sc__', '')))
            #     # sankey_txt_handle.write('%s\t%s\n' % (host_sc.replace('sc__', ''), host_c.replace('c__', '')))
            #     #
            #
            #     if key_str not in stats_dict:
            #         stats_dict[key_str] = 0
            #
            #     stats_dict[key_str] += 1

            # if ';g__' in host_taxon_str:
            #
            #     print(aoa_f_r232, aoa_g_r232, host_taxon_str)

            ############################################################################################################

            # if 'g__Nitrosopumilus' in gnm_taxon_r232:
            #     if host_species not in ['Freeliving']:
            #         if gnm_deepsea in ['Shallow-water sponge', 'Shallow-water Sponge', 'Shallow-water coral', 'shallow-water coral', 'Shallow-water Coral', 'shallow-water annelid', 'Shallow-water annelid']:
            #             shallow_water_sponge += 1
            #         elif gnm_deepsea in ['Deep-sea sponge', 'deep-sea coral', 'Deep-sea']:
            #             deepsea_sponge += 1
            #         else:
            #
            #             print(gnm_deepsea)

            # if 'g__Nitrosoabyssus' in gnm_taxon_r232:
            #     if gnm_id in gnm_id_1679_set:
            #         print(gnm_id)

            ############################################################################################################

            # if host_grp in ['Freeliving']:
            #     m += 1
            #     if 'f__Nitrososphaeraceae' in gnm_taxon_r232:
            #         print('mv %s.fna f__Nitrososphaeraceae/' % gnm_id)
            # else:
            #     n += 1
            #
            # ############################################################################################################
            #
            # if aoa_f_r232 not in life_style_dict_f:
            #     life_style_dict_f[aoa_f_r232] = dict()
            #     life_style_dict_f[aoa_f_r232]['Free-living'] = 0
            #     life_style_dict_f[aoa_f_r232]['Host-associated'] = 0
            # if host_grp not in ['NA', 'Na', 'na']:
            #     if host_grp == 'Freeliving':
            #         life_style_dict_f[aoa_f_r232]['Free-living'] += 1
            #     else:
            #         life_style_dict_f[aoa_f_r232]['Host-associated'] += 1
            #
            # ############################################################################################################
            #
            # if aoa_f_r232 == 'f__Nitrosopumilaceae':
            #
            #     if aoa_g_r232 not in life_style_dict_Nitrosopumilaceae:
            #         life_style_dict_Nitrosopumilaceae[aoa_g_r232] = dict()
            #         life_style_dict_Nitrosopumilaceae[aoa_g_r232]['Free-living'] = 0
            #         life_style_dict_Nitrosopumilaceae[aoa_g_r232]['Host-associated'] = 0
            #     if host_grp not in ['NA', 'Na', 'na']:
            #         if host_grp == 'Freeliving':
            #             life_style_dict_Nitrosopumilaceae[aoa_g_r232]['Free-living'] += 1
            #         else:
            #             life_style_dict_Nitrosopumilaceae[aoa_g_r232]['Host-associated'] += 1
            #
            # ############################################################################################################
            #
            # if host_grp not in ['Freeliving']:
            #     if host_grp not in host_grp_dict:
            #         host_grp_dict[host_grp] = 0
            #     host_grp_dict[host_grp] += 1
            #
            # ############################################################################################################
            #
            # habitat_to_use = gnm_habitat_4
            # if aoa_f_r232 not in habitat_dict_f:
            #     habitat_dict_f[aoa_f_r232] = dict()
            # if habitat_to_use not in habitat_dict_f[aoa_f_r232]:
            #     habitat_dict_f[aoa_f_r232][habitat_to_use] = 0
            # habitat_set.add(habitat_to_use)
            # habitat_dict_f[aoa_f_r232][habitat_to_use] += 1
            #
            # ############################################################################################################
            #
            # habitat_to_use = gnm_habitat_4
            # if aoa_f_r232 == 'f__Nitrosopumilaceae':
            #     if aoa_g_r232 not in habitat_dict_Nitrosopumilaceae:
            #         habitat_dict_Nitrosopumilaceae[aoa_g_r232] = dict()
            #     if habitat_to_use not in habitat_dict_Nitrosopumilaceae[aoa_g_r232]:
            #         habitat_dict_Nitrosopumilaceae[aoa_g_r232][habitat_to_use] = 0
            #     habitat_set.add(habitat_to_use)
            #     habitat_dict_Nitrosopumilaceae[aoa_g_r232][habitat_to_use] += 1


# print('-----------------------------------------------------------------------------------------------------------------')
# print('\tFree-living\tHost-associated')
# for each_f in life_style_dict_f:
#     print(each_f, life_style_dict_f[each_f]['Free-living'], life_style_dict_f[each_f]['Host-associated'], sep='\t')
# print('-----------------------------------------------------------------------------------------------------------------')
#
#
# print('-----------------------------------------------------------------------------------------------------------------')
# print('\tFree-living\tHost-associated')
# for each_g in life_style_dict_Nitrosopumilaceae:
#     print(each_g, life_style_dict_Nitrosopumilaceae[each_g]['Free-living'], life_style_dict_Nitrosopumilaceae[each_g]['Host-associated'], sep='\t')
# print('-----------------------------------------------------------------------------------------------------------------')
#
# for each_host in host_grp_dict:
#     print('%s(%s)\t%s' % (each_host, host_grp_dict[each_host], host_grp_dict[each_host]))
#
# # print('-----------------------------------------------------------------------------------------------------------------')
#
# habitat_list_sorted = sorted(list(habitat_set))
# print('\t%s'% '\t'.join(habitat_list_sorted))
# for each_f in habitat_dict_f:
#     current_dict = habitat_dict_f[each_f]
#     value_list = [each_f]
#     for each_habitat in habitat_list_sorted:
#         value_list.append(str(current_dict.get(each_habitat, 0)))
#     print('\t'.join(value_list))

# print('-----------------------------------------------------------------------------------------------------------------')
# habitat_list_sorted = sorted(list(habitat_set))
# print('\t%s'% '\t'.join(habitat_list_sorted))
# for each_g in habitat_dict_Nitrosopumilaceae:
#     current_dict = habitat_dict_Nitrosopumilaceae[each_g]
#     value_list = [each_g]
#     for each_habitat in habitat_list_sorted:
#         value_list.append(str(current_dict.get(each_habitat, 0)))
#     print('\t'.join(value_list))

# print('-----------------------------------------------------------------------------------------------------------------')

# print(m)
# print(n)

# # print('deepsea_sponge', deepsea_sponge)
# # print('shallow_water_sponge', shallow_water_sponge)
# # print(deepsea_sponge + shallow_water_sponge)
# #
# # print(gnm_id_1679_set)
# # print(len(gnm_id_1679_set))
# sankey_txt = '/Users/songweizhi/Desktop/Sankey.txt'
# sankey_txt_handle = open(sankey_txt, 'w')
# for each_key in stats_dict:
#     each_value = stats_dict[each_key]
#     if each_value >= 3:
#         each_key_split = each_key.replace('g__', '').replace('f__', '').replace('o__', '').split('___')
#         write_times = 0
#         while write_times < each_value:
#             i = 0
#             while i < (len(each_key_split)-1):
#                 sankey_txt_handle.write('%s\t%s\n' % (each_key_split[i], each_key_split[i+1]))
#                 i += 1
#             write_times += 1
# sankey_txt_handle.close()

# print(stats_dict)
# op_handle = open('/Users/songweizhi/Desktop/aoa_genus_freeliving_num.txt', 'w')
# op_handle2 = open('/Users/songweizhi/Desktop/aoa_genus_genome_num.txt', 'w')
# op_handle.write('Genome\tFreeliving\tSponge\tOthers\n')
# for each_leaf in stats_dict:
#     value_dict = stats_dict[each_leaf]
#     freeliving_num = value_dict['freeliving']
#     sponge_num   = value_dict['sponge']
#     others_num   = value_dict['others']
#     op_handle.write('%s\t%s\t%s\t%s\n' % (each_leaf, freeliving_num, sponge_num, others_num))
#     op_handle2.write('%s\t%s\n' % (each_leaf, (freeliving_num + sponge_num + others_num)))
# op_handle.close()
# op_handle2.close()

# print(stats_dict)
# op_handle = open('/Users/songweizhi/Desktop/aoa_genus_deepsea_num.txt', 'w')
# op_handle.write('Genome\tDeep-sea\tShallow-water\tNA\n')
# for each_leaf in stats_dict:
#     value_dict = stats_dict[each_leaf]
#     deep_num = value_dict['deep']
#     shallow_num   = value_dict['shallow']
#     na_num   = value_dict['NA']
#     op_handle.write('%s\t%s\t%s\t%s\n' % (each_leaf, deep_num, shallow_num, na_num))
# op_handle.close()

# op_handle = open('/Users/songweizhi/Desktop/gnm_grp.txt', 'w')
# for each_grp in grp_dict:
#     grp_member_set = grp_dict[each_grp]
#     for each_gnm in grp_member_set:
#         op_handle.write(each_gnm + '\t' + each_grp + '\n')
# op_handle.close()

# print('symbiont_y', symbiont_y*100/(symbiont_y+symbiont_n))
# print('symbiont_n', symbiont_n*100/(symbiont_y+symbiont_n))
# print('freeliving_y', freeliving_y*100/(freeliving_y + freeliving_n))
# print('freeliving_n', freeliving_n*100/(freeliving_y + freeliving_n))

# print(vaule_list_1)
# print(vaule_list_2)

# arr1 = np.array(vaule_list_1)
# arr2 = np.array(vaule_list_2)

# # Perform Welch's t-test
# t_stat, p_value = stats.ttest_ind(arr1, arr2, equal_var=False)

# print(np.mean(vaule_list_1))
# print(np.std(vaule_list_1))
# print(np.mean(vaule_list_2))
# print(np.std(vaule_list_2))

# print(f"T-statistic: {t_stat:.4f}")
# print(f"P-value: {p_value:.4e}")

# u_stat, p_value = mannwhitneyu(vaule_list_1, vaule_list_2, alternative='two-sided')
# print(u_stat)
# print(p_value)

#
# import numpy as np
# from scipy import stats
#
# print('sponge-associated (num)\t%s +/- %s'  % (np.mean(sym_family_num), np.std(sym_family_num)))
# print('free-living (num)\t\t%s +/- %s'      % (np.mean(nonsym_family_num), np.std(nonsym_family_num)))
#
# print('sponge-associated (pct)\t%s +/- %s'  % (np.mean(sym_gene_pct), np.std(sym_gene_pct)))
# print('free-living (pct)\t\t%s +/- %s'      % (np.mean(nonsym_gene_pct), np.std(nonsym_gene_pct)))
#
# u_stat, p_value = mannwhitneyu(sym_gene_pct, nonsym_gene_pct, alternative='two-sided')
# print(u_stat)
# print(p_value)






print(gnm_contributor_dict)


