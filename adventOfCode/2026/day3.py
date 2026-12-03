from utility import *

def parseRows(rows):
  return rows

def validSquare(tree, distance, trees, part):
  if part==1:
    distanceI=1
  else:
    distanceI=distance
  count=0

  for i in range(distanceI):

    found=set()
    tentative=sumTupleValueByValue(tree, (-i,distance-i))
    if(tentative not in trees):
      continue
    found.add(tentative)
    tentative=sumTupleValueByValue(tree, (distance-i, i))
    if(tentative not in trees):
      continue
    
    found.add(tentative)
    tentative=sumTupleValueByValue(tree, (distance-(2*i), distance))
    if(tentative not in trees):
      continue
    found.add(tentative)
    count=count+1
    
  return count

def solve(part):
  rows=openFile("raw.txt") 
  myGrid, _, _=buildGrid(rows)
  trees=set(myGrid.keys())
  count=0
  for distance in range(1, 141):
    for tree in trees:
      count=count+validSquare(tree, distance, trees, part)
  return count

print(solve(1))
print(solve(2))
