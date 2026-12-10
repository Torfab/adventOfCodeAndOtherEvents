from utility import *

directions=[(1,0), (0,1), (-1,0), (0,-1)]
countAsTube={(1,0):set(["-", "7", "J"]), (0,1): set(["|", "J", "L"]), (-1,0): set(["-", "F", "L"]), (0,-1): set(["|", "F", "7"])}
removeIfFoundTube={(1,0):set(["|", "7", "J"]), (0,1):set(["-", "L", "J"]), (-1,0): set(["|", "L", "F"]), (0,-1): set(["-", "F", "7"])}


directionSymbol={ (1,0):{"-": (1,0), "7": (0,1), "J": (0,-1)},
                  (0,1):{"|": (0,1), "L": (1,0), "J": (-1,0)},
                  (-1,0):{"-": (-1,0), "L": (0,-1), "F": (0,1)},
                  (0,-1):{"|": (0,-1), "F": (1,0), "7": (-1,0)},
                  }

directionMap=   { (1,0):{ (-1,0):"-", (0,1):"F", (0,-1):"L" },
                  (0,1):{ (0,-1):"|", (1,0):"F", (-1,0):"7" },
                  (-1,0):{ (1,0):"-", (0,1):"7", (0,-1):"J" },
                  (0,-1):{ (0,1):"|", (-1,0):"J", (1,0):"L" },
                  }


def parseRows(rows):
  return rows

def evaluate(grid):
  values={"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
  count=0
  for coord, trace in grid.items():
    if trace not in ["#", "."]:
      singleElement=values[trace]*((coord[1]+1)+(coord[0]*1000))
      count=count+singleElement
  return count

def fillGrid(grid):
  tainted=True
  while(tainted):
    tainted=False
    tentatives=[x for x,y in grid.items() if y=="."]
    for tentative in tentatives:
      possibleReplacement=set(["|", "-", "F", "7", "J", "L"])
      freeMovement=0
      forcedMovement=0
      for d in directions:
        checkDirection=sumTupleValueByValue(tentative, d)
        symbolEncountered=grid[checkDirection]

        if symbolEncountered==".":
          freeMovement=freeMovement+1
        if(symbolEncountered in countAsTube[d]):
          possibleReplacement.difference_update(removeIfFoundTube[d])
          forcedMovement=forcedMovement+1
      if forcedMovement==2:
        grid[tentative]=next(iter(possibleReplacement))
        tainted=True
      totalMovement=freeMovement+forcedMovement
      # print("valuto", tentative, freeMovement, forcedMovement)
      if totalMovement==2:
        for d in directions:
          checkDirection=sumTupleValueByValue(tentative, d)
          symbolEncountered=grid[checkDirection]
          if symbolEncountered==".":
            possibleReplacement.difference_update(removeIfFoundTube[d])
        grid[tentative]=next(iter(possibleReplacement))
        tainted=True

def followTube(grid, current, direction):
  while(grid[current]!="."):
    direction=directionSymbol[direction][grid[current]]
    current=sumTupleValueByValue(current, direction)
  return current
    

def solve(part):
  rows=openFile("raw.txt")
  grid, maxX, maxY=buildGrid(rows, "K")
  
  for element in cageGridWithWalls((maxX, maxY)):
    grid[element]="#"

  fillGrid(grid)
  if part==1:
    return evaluate(grid)

  stampaGrid(grid)
  
  dots=[k for k,v in grid.items() if v=="."]

  while(len(dots)>0):
    candidates=[]
    for dot in dots:
      count=0
      for d in directions:
        tentative=sumTupleValueByValue(dot, d)
        if tentative in dots:
          count=count+1
      if(count==2):
        candidates.append(dot)

    for candidate in candidates:
      neighbors=set()
      for d in directions:
        tentative =sumTupleValueByValue(candidate, d)
        if(grid[tentative]=="."):
          neighbors.add(tentative)
        elif(grid[tentative] in countAsTube[d]):
          startingPoint=tentative
          startingDirection=d
        else:
          pass
      endPoint=followTube(grid, startingPoint, startingDirection) 
      if(len(neighbors)==1):
        lastNeighbor=next(iter(neighbors))
        endDirection=sumTupleValueByValue(multiplyTupleByValue(candidate, -1), lastNeighbor)
        continue
      if(endPoint in neighbors):
        neighbors.discard(endPoint)
        lastNeighbor=next(iter(neighbors))
        endDirection=sumTupleValueByValue(multiplyTupleByValue(candidate, -1), lastNeighbor)
        grid[candidate]=directionMap[startingDirection][endDirection]

    fillGrid(grid)
    dots=[k for k,v in grid.items() if v=="."]

  return evaluate(grid)


print(solve(1))
print(solve(2))
