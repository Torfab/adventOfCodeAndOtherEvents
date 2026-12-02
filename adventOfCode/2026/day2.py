from utility import *

def parseRows(rows):
  return rows[0]

def evaluate(row):
  path={"r":1, "o":2, "y":3, "g":4, "b":5, "v":6}
  result=0
  lastColor="r"
  for element in row:
    tentative=(path[element]-path[lastColor])%6
    if(tentative==0):
      result=result+6
    else:
      result=result+tentative
    lastColor=element
  return result

def evaluate2(row):
  result=0
  currentColor="r"
  matrix="roygbv"
  countRow={}

  for char in row:
    countRow[char]=countRow.get(char,0)+1

  for _ in range(len(countRow)):
    result=result+6
    while(countRow.get(currentColor)==None):
      result=result-1
      currentColor=matrix[matrix.index(currentColor)-1]
    result=result+6*(countRow[currentColor]-1)
    countRow.pop(currentColor)

  return result

def solve(part):
  rows=openFile("raw.txt")
  row=parseRows(rows)
  if part==1:
    return evaluate(row)
  else:
    return evaluate2(row)

print(solve(1))
print(solve(2))