import os, sys, time

def main():
	#----boilerplate----
	input = 'input2.csv'
	
	if not os.path.exists(input):
		print('input file missing.')
		sys.exit()
	
	#----measure how long the process takes.----
	startTime=time.time()
	#----Part 1---
	
	fo=open(input,'r')
	content= [line.rstrip() for line in fo]
	
	freq = 0
	TwoIds=[]
	ThreeIds=[]
	for i in range(len(content)):
		dict={}
		word=content[i]
		for j in range(len(word)):
			if word[j] not in dict:
				dict[word[j]]=int(1)
			else:
				dict[word[j]]=dict[word[j]]+1
		if 2 in dict.values():
			TwoIds.append(word)
		if 3 in dict.values():
			ThreeIds.append(word)
	tot=len(TwoIds)*len(ThreeIds)
	
	print(tot)
	
	#----Part 2----
	l=[]
	for j in range(len(content)-1):
		for i in range(j+1,len(content)):
			count = sum(1 for a,b in zip(content[i], content[j]) if a !=b)
			if count <=1:
				l.append(content[i])
				l.append(content[j])
				break
	print(l)
	
	#----total time----
	totalTime=round(time.time()-startTime,4)
	print('total time: %s seconds' % (totalTime))
	#----
if __name__=='__main__':
	main()