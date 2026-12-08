from utility import *

def parseRows(rows):
  seed=rows[0].split(": ")[1]
  start=int(rows[1].split(": ")[1])
  end=int(rows[2].split(": ")[1])
  return seed, start, end

def findPervious(num, seed):

  # this sequence is a sequence of triangular number with an offset
  # So it's a closed formula, in particular i've to find the number first
  # and recalculate the real one to find the offset
  step=int((1+((1+8*(num-1-(len(seed)-1)))**(1/2)))/2)
  current=((step*(step-1))//2)+len(seed)-1
  offSet=num-current-1
  previousStep=step-1
  return previousStep+(previousStep-offSet)

def findPassword(seed, start, end):
  solution=""
  for i in range(start,end):
    num=i
    while(num>=len(seed)):
      num=findPervious(num, seed)
    solution=solution+seed[num]
  return solution

def solve(part):
  rows=openFile("raw.txt") 
  text, start, end=parseRows(rows)

  if(part==2):
    start=start+100000000000000

  return findPassword(text, start-1, start+end-1)

print(solve(1))
print(solve(2))
