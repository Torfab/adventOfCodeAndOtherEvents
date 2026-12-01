from utility import *

def parseRows(rows):
  return [int(x) for x in rows]

def evaluateRow(row):
  return 1

def solve(part):
  rows=openFile("raw.txt")
  rows=parseRows(rows)

  myScores={}
  for row in rows:
    myScores[row]=myScores.get(row,0)+1

  result=[(y,x) for x,y in myScores.items()]

  result.sort()

  if part==1:
    return result[-1][1]*result[-2][1]*result[-3][1]
  else:
    return result[0][1]*result[1][1]*result[2][1]
    
print(solve(1))
print(solve(2))
