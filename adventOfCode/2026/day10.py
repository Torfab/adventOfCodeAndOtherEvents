from utility import *
import heapq
import functools

directions=fromDistanceBuildSetOfDirections(1)

def parseRows(rows):
  grids=[]

  subRows=[]
  for row in rows:
    if not row:
      grids.append(buildGrid(subRows)[0])
      subRows=[]
    else:
      subRows.append(row)
  grids.append(buildGrid(subRows)[0])
  return grids

def setupBfs(grid):
  robots=[x for x,y in grid.items() if y=="@"]
  endPoints=[x for x,y in grid.items() if y=="S"]
  walls=set([x for x,y in grid.items() if y=="#"])

  resultSteps=0
  for robot in robots:
    subResult=standardBFS([robot], endPoints, walls)
    resultSteps=resultSteps+subResult
  return resultSteps


def setupBfsBroadcast(grid):
  robots=[x for x,y in grid.items() if y=="@"]
  endPoints=set([x for x,y in grid.items() if y=="S"])
  walls=set([x for x,y in grid.items() if y=="#"])

  #Very similar to stsandard BFS but i cache the result
  @functools.cache
  def fakeBSF(start):

    border=[start]
    visited=set()
    visited.add(start)
    step=-1
    while(border):
      newBorder=[]
      step=step+1
      while(border):
        element=border.pop()
        for d in directions:
          tentative=sumTupleValueByValue(element, d)
          if tentative in visited or tentative in walls:
            continue
          if tentative in endPoints:
            return step+1
          else:
            newBorder.append(tentative)
            visited.add(tentative)
      border=newBorder
    return -1

  #Not really important in the end but avoid sum of tuple over and over if i already did this movement
  @functools.cache
  def move(pos, dir):
    tentative=sumTupleValueByValue(pos, dir)
    if tentative in walls:
      return pos
    else:
      return tentative

  # A* IMPLEMENTATION
  # Finally i got a real grasp of it not only theorically. Using my knowledge as reference point
  # is similar to Djakstra but you add the estimate of numer of next steps to reach the goal. This is optimal
  # as long as you don't overshoot the estimate, consider Djakstra an A* with h function at 0 so it only use the step.
  # The higher and differentiate the h function (you can't sum same number on all the paths or you have djakstra again with exstra steps
  # the "greedier" it becomes, as long as you don't overestimate it is optimal solution
  # In this case the broaded number of steps is AT LEAST the number of the furthest robot, futhest computed as standard bfs if he was alone
  # This SUPER speed up the result since with A* you first explore the most promising paths while staying optimal
  # Ths function is called h as convention, f=g+h with f as total estimated cost, g as cost of already walked path and h as estimate of cost of remaining path
  # warning: it's important to not shortcut end exactly like in djakstra.
  # warning: visited can't be just a set of coords, but need to save the score aswel so i used a dict
  def h(robots):
    return max(fakeBSF(robot) for robot in robots )
    
  robots=tuple(robots)

  border=[]

  step=0
  score=h(robots)+step
  heapq.heappush(border, (score, robots, step))

  visited={}
  visited[robots]=step

  while(border):
    # print(border,step)
    score, robots, step=heapq.heappop(border)

    if all(r in endPoints for r in robots):
      return step

    if robots in visited:
      if(visited[robots]<step):
        continue
      
    # print("robots", robots)
    nextStep=step+1
    for d in directions:
      newStatus=tuple(move(robot, d) for robot in robots)
      if newStatus in visited:
        if(visited[newStatus]<=nextStep):
          continue
        else:
          visited[newStatus]=nextStep
      else:
        visited[newStatus]=nextStep
      score=h(newStatus)+nextStep
      heapq.heappush(border, (score, newStatus, nextStep))
  return -1

def solve(part):
  rows=openFile("raw.txt")
  grids=parseRows(rows)
  finalResult=1

  if part==1:
    bfsFunc=setupBfs
  else:
    bfsFunc=setupBfsBroadcast

  for grid in grids:
    finalResult=finalResult*bfsFunc(grid)
  return finalResult


print(solve(1))
print(solve(2))
