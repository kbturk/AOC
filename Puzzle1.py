import os, sys, time

def main():
	#----boilerplate----
	input = 'input1.csv'
	
	if not os.path.exists(input):
		print('input file missing.')
		sys.exit()
	
	#----measure how long the process takes.----
	startTime=time.time()
	
	fo=open(input,'r')
	
	#----part 1----
	content= [int(line) for line in fo]

	print(sum(content))
	
	#----part 2----
	freq = 0
	freqlist={}
	i=0
	while True:
		
		freq=content[i]+freq
		if freq not in freqlist:
			freqlist[freq]=int(1)
		else:
			freqlist[freq]=freqlist[freq]+1
			break
		
		i = (i+1)%len(content)
	print('%s, %s' % (freq, freqlist[freq]))
	
	#----total time----
	totalTime=round(time.time()-startTime,4)
	print('total time: %s seconds' % (totalTime))
	
if __name__=='__main__':
	main()