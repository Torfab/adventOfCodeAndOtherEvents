from utility import *

def parseRows(rows):
  myGrid={}
  for row in rows:
    rowSplitted=row.split("-")
    start=int(rowSplitted[0])
    for end in [int(x) for x in rowSplitted[1].split(",")]:
      myGrid[start]=myGrid.get(start, [])+[end]
      myGrid[end]=myGrid.get(end, [])+[start]

  return myGrid

def destroyOuterLayer(grid):
  all=[x for x,y in grid.items() if len(y)==2 or len(y)==3]
  for element in all:
    for start in grid[element]:
      grid[start].remove(element)
    
    grid.pop(element)
  
  return grid

directions={(1,0):(0,1), (0,1):(-1,0), (-1,0):(0,-1), (0,-1):(1,0)}

def destroyBuild(grid, newGrid, step, start0=None, start1=None):
  move=(1,0)
  if start0==None:
    current=[x for x,y in grid.items() if len(y)==2][0]
  else:
    current=start0
  cursor=(step,step)

  newGrid[current]=cursor
  toRemove=[current]

  if(start1!=None):
    current=start1
  else:
    current=grid[current][0]
  cursor=sumTupleValueByValue(cursor, move)
  newGrid[current]=cursor
  toRemove.append(current)

  temp=None
  for element in grid[current]:
    if len(grid[element])==4:
      start0=element
    if len(grid[element])==3:
      temp=element

  if(temp):
    for element in grid[temp]:
      if len(grid[element])==4:
        start1=element

  while(True):
    good=False
    for element in grid[current]:
      if element in toRemove:
        continue
      lenGrid=len(grid.get(element))
      if(lenGrid==4):
        continue
      cursor=sumTupleValueByValue(cursor, move)
      newGrid[element]=cursor
      toRemove.append(element)
      if(lenGrid==2):
        move=directions[move]
      current=element
      good=True
      break
    if(good==False):
      break
  destroyOuterLayer(grid)
  return start0, start1
  

def solve():
  rows=openFile("raw.txt") 
  grid=parseRows(rows)
  print(len(grid)**(1/2))
  step=0
  while(len(grid)!=1):
    step=step+1
    grid=destroyOuterLayer(grid)
    print(step)
    # print(len(grid))
  return grid

def buildCircleCoordinatesFromDistance(coordinate, distance):
  circle=set()
  for i in range(0, distance+1):
    circle.add(sumTupleValueByValue(coordinate, (i, distance-i)))
    circle.add(sumTupleValueByValue(coordinate, (i, -(distance-i))))
    circle.add(sumTupleValueByValue(coordinate, (-i, distance-i)))
    circle.add(sumTupleValueByValue(coordinate, (-i, -(distance-i))))
  return circle

def moveNewGridAt0(newGrid, coord):
  movement=(-coord[0], -coord[1])

  for k,v in newGrid.items():
    newGrid[k]=sumTupleValueByValue(v, movement)

def rotateGridValues90(newGrid):
  for k, v in newGrid.items():
    newGrid[k]=simpleRotation(v[0], v[1], 90)

def rotateAndFlip(newGrid, real1, real2, real3):
  for _ in range(2):
    for _ in range(4):
      if (real1==newGrid[1] and real2==newGrid[2] and real3==newGrid[3]):
        return
      rotateGridValues90(newGrid)
    for k,v in newGrid.items():
      newGrid[k]=(v[1], v[0])
    newGrid={x:(y[1], y[0]) for x,y in newGrid.items()}

def solve(part):
  rows=openFile("raw.txt") 
  grid=parseRows(rows)
  newGrid={}
  step=0
  start0=None
  start1=None
  while(len(grid)!=1):
    start0, start1=destroyBuild(grid, newGrid, step, start0, start1)
    step=step+1

  keyLastElement, _=grid.popitem()
  newGrid[keyLastElement]=(step, step)
  if part==1:
    return keyLastElement
  
  real1=(47,30)
  real2=(29,59)
  real3=(56,35)

  if part==3:
    d1=eucledianDistance(newGrid[1], newGrid[2026])
    d2=eucledianDistance(newGrid[2], newGrid[2026])
    d3=eucledianDistance(newGrid[3], newGrid[2026])

    result=triangulate((real1,d1), (real2,d2), (real3,d3))

    return ",".join([str(x) for x in result])

  #normalize putting coord 1 as origin
  movement= (-real1[0], -real1[1])
  real1=sumTupleValueByValue(real1, movement)
  real2=sumTupleValueByValue(real2, movement)
  real3=sumTupleValueByValue(real3, movement)

  #normalize putting coord 1 as origin
  moveNewGridAt0(newGrid, newGrid[1])

  #find correct flip and rotation
  rotateAndFlip(newGrid, real1, real2, real3)

  #find correctResult in moved coords
  myResult= newGrid[2026]

  #move result in corret coords
  realResult=sumTupleValueByValue(myResult, (-movement[0], -movement[1]))

  return ",".join([str(x) for x in realResult])


print(solve(1))
print(solve(2))
# print(solve(3))
# I WANTED tto triangulate the result, but i used naive manhattan traingulation... 
# I implemented a eucledian triangulation and it works (with float tolerance) and wanted to save it on solve 3
# It's faster aswel