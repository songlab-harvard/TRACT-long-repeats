import matplotlib
matplotlib.use('Agg')
from matplotlib import colors
import pylab as pl
import numpy as np
import os

def calculate_bp_proportion(count,a,c,g,t):
	total = float(sum(count.values()))
	a.append(float(count["A"])/total)
	c.append(float(count["C"])/total)
	g.append(float(count["G"])/total)
	t.append(float(count["T"])/total)
	return a,c,g,t

def graph_repeat_type(names, inds,output_file):
	print(output_file)

	loc = 0
	count = {"A":0,"C":0,"G":0,"T":0}
	for i,seq in sorted(repeats.keys()):
		num = repeats[(i,seq)]
		if i == loc:
			count[seq] = num
		else:
			a,c,g,t = calculate_bp_proportion(count,a,c,g,t)

			loc = i
			count = {"A":0,"C":0,"G":0,"T":0}
			count[seq] = num

	a,c,g,t = calculate_bp_proportion(count,a,c,g,t)

	a = np.array(a)
	c = np.array(c)
	g = np.array(g)
	t = np.array(t)

	fig,ax = pl.subplots()

	ind = np.arange(30)
	width = 0.6

	pa = ax.bar(ind,a,width,color='r')
	pc = ax.bar(ind,c,width,color='b',bottom=sum([a]))
	pg = ax.bar(ind,g,width,color='g',bottom=sum([a,c]))
	pt = ax.bar(ind,t,width,color='y',bottom=sum([a,c,g]))
	
	ax.set_ylabel("Proportion")
	ax.set_title("Nucleotide composition")
	ax.set_xticks(ind+width/2.)
	ax.set_xticklabels(ind)
	ax.set_ylim([0,1])
	ax.set_xlabel("Position in repeat sequence")
	lgd = ax.legend( (pa[0],pc[0],pg[0],pt[0]), ('A','C','G','T'), bbox_to_anchor=(1.05,1), loc=2, borderaxespad=0. )

	#pl.show()
	pl.savefig(output_file+".pdf", format='pdf', bbox_extra_artists=(lgd,), bbox_inches='tight')

def heatmap(names,inds,output_file):
	print(output_file)

	#cmap = colors.ListedColormap(['white','gold','#943187','deepskyblue', 'gray', 'black', 'crimson', 'black'])
	cmap = colors.ListedColormap(['white','black', '#FFFF00', '#0080FF', '#FF8000', '#FF00FF', 'darkgreen', '#00FFFF', 'red', '#8000FF', '#0000FF','#00FF00', 'gray'])
	bounds=[-0.5, 0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5, 8.5, 9.5, 10.5, 11.5, 12.5]
	norm = colors.BoundaryNorm(bounds, cmap.N)

    ### hardcoded figure dimensions:
	# long: (100, 15)
	# long and short: (100, 38)
	fig,ax = pl.subplots(figsize=(100, 38))
	heatmap = ax.pcolor(inds, cmap=cmap, norm=norm)
	
	print(inds.shape[0],inds.shape[1])
	
	pl.tick_params(axis='both',which='both',bottom='off',top='off',labelbottom='off')
	ax.invert_yaxis()
	#ax.xaxis.tick_top()
	ax.get_xaxis().set_visible(False)
	ax.get_yaxis().set_visible(False)
	ax.set_frame_on(False)

	pl.savefig(output_file+".pdf",format='pdf')

if __name__ == '__main__':
	input_file = "/n/netscratch/txt_files/30mers.toplot"
	output_file = os.path.join("/n/netscratch/plots", "all_heatmap")
	input_flist = "/n/netscratch/txt_files/f_list_all.txt"
	# list of sorted files
	print(input_file, input_flist, output_file)

	# hardcoded dimensions max number of repeats:
	# long: 2100
	# short: 500
	n = 2100
	# number of files
	f = 59

	inds = np.zeros([f,n])

	# catalog all ID'ed repeats
	repeats = {}
	with open(input_file,'r') as input_f:
		for line in input_f:
			line_spl = line.strip().split("\t")
			repeats[line_spl[1]] = int(line_spl[0])
	print(repeats)

	# go through list of files and attach a string of repeat IDs to each
	names = []
	with open(input_flist,'r') as input_fl:
		j = 0
		for ifile in input_fl:
			name,path = ifile.strip().split("\t")
			names.append(name)
			with open(path,'r') as line_f:
				linecount = 0

				i = 0
				for line in line_f:
					line_spl = line.strip()

					# for repeats that are not 30bp
					if "N" in line_spl:
						inds[j][i] = 11
					elif len(line_spl) != 30:
						inds[j][i] = 11
					# for repeats in input file
					elif line_spl in repeats.keys():
						inds[j][i] = repeats[line_spl]
					# for repeats not in input file
					else:
						inds[j][i] = 12
					i=i+1
			j=j+1
	print(names)
	print(inds)

	heatmap(names,inds,output_file)
