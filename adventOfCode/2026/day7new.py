from utility import *

def checkAndAdd(grid, variables, node):
  if node not in grid:
    grid[node]=len(variables)
    variables.append(None)

def parseRows(rows):
  grid={}
  variables=[]

  for row in rows:
    rowSplitted=row.split(" ")
    element=rowSplitted[0]
    checkAndAdd(grid, variables, element)
    if rowSplitted[2]=="at":
      pass
    elif rowSplitted[2]=="between":
      firstElement=rowSplitted[3]
      checkAndAdd(grid, variables, firstElement)
      secondElement=rowSplitted[5]
      checkAndAdd(grid, variables, secondElement)
    else:
      lastElement=rowSplitted[4]
      checkAndAdd(grid, variables, lastElement)
    
  return grid, variables

def parseRules(rows, nodeToIndex, variables):

  equationsX=[]
  equationsY=[]
  for row in rows:
    rowSplitted=row.split(" ")
    element=rowSplitted[0]
    equationX=[0]*(len(variables)+1)
    equationY=[0]*(len(variables)+1)
    if rowSplitted[2]=="at":
      equationX[nodeToIndex[element]]=1
      equationX[-1]=[int(x) for x in rowSplitted[3].split(",")][0]
      equationY[nodeToIndex[element]]=1
      equationY[-1]=[int(x) for x in rowSplitted[3].split(",")][1]
    elif rowSplitted[2]=="between":
      firstElement=rowSplitted[3]
      secondElement=rowSplitted[5]
      equationX[nodeToIndex[element]]=2
      equationX[nodeToIndex[firstElement]]=-1
      equationX[nodeToIndex[secondElement]]=-1
      equationY[nodeToIndex[element]]=2
      equationY[nodeToIndex[firstElement]]=-1
      equationY[nodeToIndex[secondElement]]=-1
    else:
      lastElement=rowSplitted[4]
      dx, dy=[int(x) for x in rowSplitted[2].split(",")]
      equationX[nodeToIndex[element]]=1
      equationX[nodeToIndex[lastElement]]=-1
      equationX[-1]=dx
      equationY[nodeToIndex[element]]=1
      equationY[nodeToIndex[lastElement]]=-1
      equationY[-1]=dy
    equationsX.append(equationX)
    equationsY.append(equationY)

  return equationsX, equationsY

def solve():
  rows=openFile("raw.txt") 
  nodeToIndex, variables=parseRows(rows)
  equationsX, equationsY=parseRules(rows, nodeToIndex, variables)

  return 

print(solve())
