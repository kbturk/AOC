import os, sys, time

def main():
	#----boilerplate----
	input = 'input3.csv'
	
	if not os.path.exists(input):
		print('input file missing.')
		sys.exit()
	
	#----measure how long the process takes.----
	startTime=time.time()
	#----Part 1----
	fo=open(input,'r')
	
	def parse_spec(spec):
		id,_,corner, size=spec.split()
		id=int(id[1:])
		left, top = corner[:-1].split(',')
		left=int(left)
		top=int(top)
		w,h=size.split('x')
		w=int(w)
		h=int(h)
		return (id, left, top, w,h)
	
	content = [parse_spec(l.rstrip()) for l in fo]
	#print(content[0:10]) # should be a list of tuples (ID,x,y,w,h)
	
	# coords will output a list of ids[0] and then a list of tuple coordinates[1]
	def coords(square):
		result=[]
		for i in range(square[3]):
			for j in range(square[4]):
				w=square[1]+i
				l=square[2]+j
				result.append((w,l))
		return (square[0],result)
		
	pair={}
	dpair=0
	l=[]
	ld=[]
	for square in content:	
		c=coords(square)
		for j in range(len(c[1])):
			if c[1][j] not in pair:
				pair[c[1][j]]=int(1)
			else:
				pair[c[1][j]]+=1
		l.append(c)
	#print(l[0:3])
	#print(len(l))
	for v in pair.values():
		if v>1:
			dpair+=1
	print(dpair)
	#----Part 2----	
	#for i in range(len(l)):
		#for j in range(len(l[i][1])):
			
	for (id, coords) in l:
		if all(pair[c] == 1 for c in coords):
			print(id)
	#----total time----
	totalTime=round(time.time()-startTime,4)
	print('total time: %s seconds' % (totalTime))
	#----
if __name__=='__main__':
	main()