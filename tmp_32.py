from Bio import SeqIO

seq_file_in = '/Users/songweizhi/Desktop/Ids_Shan_vs_Tom_data_vs_metadata_20260913_updated/COI_v4_3.fasta'
seq_file_out = '/Users/songweizhi/Desktop/Ids_Shan_vs_Tom_data_vs_metadata_20260913_updated/COI_v4_3_Tom.fasta'

seq_file_out_handle = open(seq_file_out, 'w')
for each_seq in SeqIO.parse(seq_file_in, 'fasta'):
    seq_file_out_handle.write('>%s_Tom\n' % each_seq.id)
    seq_file_out_handle.write('%s\n' % each_seq.seq)
seq_file_out_handle.close()
