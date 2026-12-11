from datetime import date
import math


#rotations in 3d, 3,4,5 means -x,-y,-z
rotations=[(0,1,2), (3,4,2), (1,3,2), (4,0,2), (3,1,5), (0,4,5), (1,0,5), (4,3,5),(0,5,1), (3,2,1), (5,3,1), (2,0,1), (3,5,4), (0,2,4), (5,0,4), (2,3,4), (2,1,3), (5,4,3), (1,5,3), (4,2,3), (5,1,0), (2,4,0), (1,2,0), (4,5,0)]

blockChar="█"

simplifiedSin={0:0, 90:-1, 180:0, 270:1}
simplifiedCos={0:1, 90:0, 180:-1, 270:0}

def simpleRotation(x,y,degree):
  return x*simplifiedCos[degree]-y*simplifiedSin[degree], x*simplifiedSin[degree]+y*simplifiedCos[degree]


def openFile(path):
  file = open(path, "r")
  rows = []
  for line in file:
    rows.append(line.rstrip("\r\n"))
  return rows

def sumTupleValueByValue(a,b):
  return a[0]+b[0], a[1]+b[1]

def sumTupleValueByValueWithLoop(a, b, maxX, maxY):
  return (a[0]+b[0])%(maxX+1), (a[1]+b[1])%(maxY+1)

def sumTriplettesValueByValue(a,b):
  return a[0]+b[0], a[1]+b[1], a[2]+b[2]

def multiplyTupleByValue(a,value):
  return value*a[0], value*a[1],

def mergeDicts(a,b):
  return {key: a.get(key, 0) + b.get(key, 0) for key in a}

def fromDistanceBuildSetOfDirections(distance):
  x=0
  y=distance

  resultSet=set()
  while(x<distance+1):
    resultSet.add((x,y))
    resultSet.add((x,-y))
    resultSet.add((-x,y))
    resultSet.add((-x,-y))
    x=x+1
    y=y-1
  return resultSet

def fromDistanceBuildListOfDirections(distance):
  return list(fromDistanceBuildSetOfDirections(distance))

def fromDistanceBuildSetOfRadialDirections(distance):
  resultSet=set()
  for x in range(-distance, distance+1):
    for y in range(-distance, distance+1):
      resultSet.add((x,y))
  resultSet.remove((0,0))
  return resultSet

def fromDistanceBuildSetOfRadialDirections3D(distance):
  resultSet=set()
  for x in range(-distance, distance+1):
    for y in range(-distance, distance+1):
      for z in range(-distance, distance+1):
        resultSet.add((x,y,z))
  resultSet.remove((0,0,0))
  return resultSet

#Manhattan
def distanceBetweenTwoTuples(a,b):
  return abs(a[0]-b[0])+abs(a[1]-b[1])

def distanceBetweenTwoTriplettes(a,b):
  return abs(a[0]-b[0])+abs(a[1]-b[1])+abs(a[2]-b[2])

def eucledianDistance(a,b,size=2):
  sumz=0
  for idx in range(size):
    sumz=sumz+(a[idx]-b[idx])**2
  return math.sqrt(sumz)



def sumArrayValueByValue(a, b):
  return list(map(sum, zip(a, b)))

def multiplyArrayByValue(array, value):
  return [value*a for a in array]

def thingInCommonArray(a,b):
  for elementA in a:
    if elementA in b:
      return True
  return False

def thingInCommonArrayWithValue(a,b, ignore=None):
  for elementA in [x for x in a if a!=ignore]:
    if elementA in b:
      return True, elementA
  return False, None

def getAocInput(day, year=date.today().year):
  import aocd
  if(day==-1):
    return openFile("test.txt")
  return aocd.get_data(day=day, year=year).split("\n")

def submitToday(answer):
  import aocd
  return aocd.submit(answer)

def fromBinaryToInteger(binary):
  return int(str(binary),2)

def fromIntegerToBinary(integer):
  return bin(integer)[2:]

def fromHexToInteger(num):
  return int(num, 16)

def arrayDividends(M, itself=True):
  if(M==2):
    return []
  if(M==3):
    return []
  i=1
  temporaryM=M
  collection=[]
  maxFactor= math.floor(math.sqrt(M))
  while(temporaryM%2==0):
    collection.append(2)
    temporaryM=temporaryM//2
  while(temporaryM!=1):
    i+=2
    if(temporaryM%i==0):
      collection.append(i)
      temporaryM=temporaryM//i
      i=1
    if(i>maxFactor):
      if(M!=temporaryM):
        collection.append(temporaryM)
      break
  if(temporaryM==M and itself):
    collection.append(M)
  return collection

def gcd(a, b):
    if a == 0:
        return abs(b)
    if b == 0:
        return abs(a)
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a,b):
  return abs(a*b)//gcd(a,b)

def cycleDetection(arrayToCheck, subSequenceMin):

  def findLastIndex(arr, element):
    idx=-1
    for i in range(len(arr)):
      if(arr[i]==element):
        idx=i
    return idx
  
  subSequence=[]
  arrayResults=[]
  startSubSequence=None
  for element in arrayToCheck:
    if(startSubSequence==None):
      idx=findLastIndex(arrayResults, element)
      if(idx!=-1):
        startSubSequence=idx
        subSequence.append(element)
    else:
      if(element==arrayResults[startSubSequence] and len(subSequence)>subSequenceMin):
        #idx start, and sequenece
        return startSubSequence, subSequence
      

      if(element==arrayResults[idx+1]):
        subSequence.append(element)
        idx=idx+1

      else:
        subSequence=[]
        idx=findLastIndex(arrayResults, element)
        if(idx!=-1):
          startSubSequence=idx
          subSequence.append(element)

    arrayResults.append(element)
  print(arrayResults)
  return None, None

def maxGrid(grid):
  return max(a[0] for a in grid), max(a[1] for a in grid)

def minGrid(grid):
  return min(a[0] for a in grid), min(a[1] for a in grid)

def buildGrid(rows, neutralElement="."):
  grid={}
  for y in range(len(rows)):
    for x in range(len(rows[y])):
      if(rows[y][x]!=neutralElement):
        grid[(x,y)]=rows[y][x]
  limits=maxGrid(grid)
  return grid, limits[0], limits[1]

# mi ritorna un set di coordinate invalide per gli spostamenti che circonda una griglia
def cageGridWithWalls(maxLimits, minLimits=(0,0)):
  solution=set()
  for x in range(minLimits[0]-1, maxLimits[0]+2):
    solution.add((x,minLimits[1]-1))
    solution.add((x,maxLimits[1]+1))
  for y in range(minLimits[1], maxLimits[1]+1):
    solution.add((minLimits[0]-1, y))
    solution.add((maxLimits[0]+1, y))
  return solution

def stampaGrid(data, minBound=None, maxBound=None, void="."):
  if not data:
    print("empty grid")
    return
  if isinstance(data, dict):  
      def getValue(x, y):
          return data.get((x, y), void)  
  elif isinstance(data, (set, list)):  
      points=set(data)  
      def getValue(x, y):
          return "#" if (x, y) in points else void
  if(minBound==None):
    minBound=minGrid(data)
  if(maxBound==None):
    maxBound=maxGrid(data)
  for y in range(minBound[1], maxBound[1]+1):
    for x in range(minBound[0], maxBound[0]+1):
      print(getValue(x,y), end="")
    print()

def stampaGridNormalized(data, minBound=None, maxBound=None, void="."):
  if isinstance(data, dict):  
      def getValue(x, y):
          return data.get((x, y), void)  
  elif isinstance(data, (set, list)):  
      points=set(data)  
      def getValue(x, y):
          return "#" if (x, y) in points else void
  if(minBound==None):
    minBound=minGrid(data)
  if(maxBound==None):
    maxBound=maxGrid(data)
  for y in range(minBound[1], maxBound[1]+1):
    for x in range(minBound[0], maxBound[0]+1):
      print(getValue(x,y)*2, end="")
    print()


def rotateGrid90(grid, boundaries=None):
  if boundaries==None:
    boundaries=maxGrid(grid)
  rotatedGrid={}
  for k, v in grid.items():
    newX=boundaries[1]-k[1]
    newY=k[0]
    rotatedGrid[(newX, newY)]=v

  return rotatedGrid

def flipGrid(grid, boundaries=None):
  if boundaries==None:
    boundaries=maxGrid(grid)
  return {(boundaries[0]-k[0], k[1]):v for k,v in grid.items()}

def filterGrid(grid, value):
  return [k for k, v in grid.items() if v == value]

def stampaGridFile(grid, maxX=None, maxY=None, void=".", toss=False):
  if toss:
    open("output.txt", "w").close()
  f=open("output.txt", "a")
  if(maxX==None or maxY==None):
    maxX, maxY= maxGrid(grid)
  for y in range(maxY+1):
    for x in range(maxX+1):
      f.write(grid.get((x,y), void))
    f.write("\n")
  f.write("\n")

def removeRowsAndColumnsFromGrid(grid, rowsToRemove=[], columnsToRemove=[]):
  rowsToRemove=sorted(rowsToRemove)
  columnsToRemove=sorted(columnsToRemove)

  rowsShift={}
  columnShift={}
  maxCol, maxRow=maxGrid(grid)
  shift=0
  for rowIdx in range(maxRow+1):
    if rowIdx in rowsToRemove:
      shift=shift+1
    rowsShift[rowIdx]=rowIdx-shift

  shift=0
  for colIdx in range(maxCol+1):
    if colIdx in columnsToRemove:
      shift=shift+1
    columnShift[colIdx]=colIdx-shift

  newGrid={}
  for k,value in grid.items():
    if k[0] in columnsToRemove or k[1] in rowsToRemove:
      continue
    
    newGrid[(columnShift[k[0]], rowsShift[k[1]])]= value

  return newGrid


#Standard BFS that works from a list of startingPoints, to a collection of endPoints, avoiding a collection of walls, it returns how many steps it needs to reach it
def standardBFS(startPoints, endPoints, walls):
  if any(s in endPoints for s in startPoints):
    return 0
  directions=fromDistanceBuildSetOfDirections(1)
  border=list(startPoints)
  visited=set(border)
  step=0
  while(border):
    newBorder=[]
    step=step+1
    while(border):
      # print(border,step)
      element=border.pop()
      for d in directions:
        tentative=sumTupleValueByValue(element, d)
        if tentative in visited or tentative in walls:
          continue
        if tentative in endPoints:
          return step
        else:
          newBorder.append(tentative)
          visited.add(tentative)
    border=newBorder
  return -1


def homeMadePermutationsDeprecated(elements, subPermutation, totalLength, result):
  """
  Build all permutations and put them in parameter result

  Parameters
  __________
  elements: dict
    elements are in the form {"a":3, "b":5}
  subPermutation: str
    subPermutation is in the form of empty string at start
  totalLength: int
    length of the permutations
  result: list
    list of all permutations it found
  """
  if(totalLength==len(subPermutation)):
    result.append(subPermutation)
    return
  
  for element in elements:
    if elements[element]>0:
      elements[element]=elements[element]-1
      homeMadePermutationsDeprecated(elements, subPermutation+element, totalLength, result)
      elements[element]=elements[element]+1

def homeMadeDispositions(elements, slots):
    """
    BEFORE GOING FOR DISPOSITION CONSIDER DISPOSITION PORBLEM LIKE GRAPH TRASVERSAL PROBLEM

    elements: dict
        e.g. {"a": 3, "b": 2}
        meaning we can use 'a' up to 3 times, 'b' up to 2 times
    slots: int
        the length of the arrangement
    
    Returns:
        list of lists with all dispositions (ordered sequences)
    """
    results = []
    items = list(elements.items())

    def backtrack(path, remaining):
        if len(path) == slots:
            results.append(path[:])
            return
        if remaining == 0:
            return

        for i, (elem, count) in enumerate(items):
            if count > 0:
                items[i] = (elem, count - 1)
                path.append(elem)
                backtrack(path, remaining - 1)
                path.pop()
                items[i] = (elem, count)

    backtrack([], slots)
    return results

def homeMadeCombinations(elements, slots):
  """
  elements: dict
    elements are in the form {"a":3, "b":5}
  slots: int
    slots are the length of the word of the combination
  """
  results = []
  items = list(elements.items()) 

  def backtrack(start, path, remaining):
      if len(path) == slots:
          results.append(path[:])
          return
      if remaining == 0:
          return
      
      for i in range(start, len(items)):
          elem, count = items[i]
          if count > 0:
              items[i] = (elem, count - 1)
              path.append(elem)
              backtrack(i, path, remaining - 1)
              path.pop()
              items[i] = (elem, count)

  backtrack(0, [], slots)
  return results

def mergeRanges(ranges):
  sortedRanges= sorted(ranges, key=lambda x: x[0])
  finalList=[]
  for current in sortedRanges:
    if not finalList or finalList[-1][1]<current[0]:
      finalList.append(current)
    else:
      finalList[-1] = (finalList[-1][0], max(finalList[-1][1], current[1]))
  
  return finalList

def numDigit(a):
  return math.floor(math.log10(a)) + 1

def concatenateIntegers(a,b):
  return a * (10 ** numDigit(b)) + b

def modInverse(a,modH):
  return pow(a,-1,modH)

#Cricca Graph Subgraph 
#BronKerbosh trova la cricca massimale più grande, quindi il sottografo completamente connesso piu grande
def bronKerbosh(cricca, tentatives, excludes, graph, maxCricca):
  if len(tentatives)==0 and len(excludes)==0:
    if len(cricca)> len(maxCricca[0]):
      maxCricca[0]=cricca
    return  
  
  #the pivot improve by far, in my problems about one magnitude
  thingsToCheck=[]
  if len(tentatives)>0:
    pivotVertex=next(iter(tentatives))
    thingsToCheck=tentatives.difference(graph[pivotVertex])

  for t in thingsToCheck:
    bronKerbosh(cricca.union({t}), tentatives.intersection(graph[t]), excludes.intersection(graph[t]), graph, maxCricca)
    tentatives.remove(t)
    excludes.add(t)


def evaluateTime(function_to_measure, *arguments, repetitions=5, **keyword_arguments):
  import time
  durations = []
  result = None
  for _ in range(repetitions):
      start_time = time.perf_counter()
      result = function_to_measure(*arguments, **keyword_arguments)
      end_time = time.perf_counter()
      durations.append(end_time - start_time)
      print(f"{result} - {(end_time - start_time)*1000:.3f}ms")

  best_duration = min(durations)
  average_duration = sum(durations) / len(durations)
  worst_duration = max(durations)

  print(f"best {best_duration * 1000:.3f} ms | "
        f"average {average_duration * 1000:.3f} ms | "
        f"worst {worst_duration * 1000:.3f} ms  ({repetitions} runs)")
  return

def extended_gcd(a, b): #useful for diophantine linear equation and Chinese reminder theorem
  if b == 0:
    return (a, 1, 0)  # base case: gcd(a, 0) = a
  else:
    g, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return (g, x, y)
  
def combine_congruences(a1, n1, a2, n2):  # Congruence with CRT
  # Combine two congruences: t ≡ a1 mod n1 and t ≡ a2 mod n2
  # It is achievable even just counting if numbers are not too high
  # So you reach the first cycle, and cycle until you get next one
  # so as long as cycle are not on the 10^6 it is easily achievable
  g, m1, m2 = extended_gcd(n1, n2)
  if (a2 - a1) % g != 0:
    return None, None  # No solution
  lcm = (n1 * n2) // g
  t = (a1 + (a2 - a1) // g * m1 * n1) % lcm
  return t, lcm

# Entropy
def marginal_Shannon_Entropy(coords):
  # It is resilient to stray nodes

  n = len(coords)
  if n == 0:
    return 0.0

  x_counts = {}
  y_counts = {}

  for x, y in coords:
    x_counts[x] = x_counts.get(x, 0) + 1
    y_counts[y] = y_counts.get(y, 0) + 1

  entropy_y = 0.0
  for count in y_counts.values():
    p = count / n
    entropy_y = entropy_y - p * math.log2(p)

  entropy_x = 0.0
  for count in x_counts.values():
    p = count / n
    entropy_x = entropy_x - p * math.log2(p)

  # Pure alignment score (no bounding box penalty)
  return  entropy_y + entropy_x



def hartley_Entropy(coords):
  #not resilient to stray nodes
  n = len(coords)
  if n == 0:
    return 0

  min_x = float('inf')
  max_x = float('-inf')
  min_y = float('inf')
  max_y = float('-inf')

  for x, y in coords:
    if x < min_x:
      min_x = x
    if x > max_x:
      max_x = x
    if y < min_y:
      min_y = y
    if y > max_y:
      max_y = y

  # Add 1 to include both boundary edges (so a 1x1 box has area 1, not 0)
  width = max_x - min_x + 1
  height = max_y - min_y + 1

  entropy_x = math.log2(width)
  entropy_y = math.log2(height)

  # Total bounding-box entropy (log2(width * height))
  return entropy_y + entropy_x

#Useful for triangulateManhattan
def buildManhattanCoordinatesFromDistance(coordinate, distance):
  circle=set()
  for i in range(0, distance+1):
    circle.add(sumTupleValueByValue(coordinate, (i, distance-i)))
    circle.add(sumTupleValueByValue(coordinate, (i, -(distance-i))))
    circle.add(sumTupleValueByValue(coordinate, (-i, distance-i)))
    circle.add(sumTupleValueByValue(coordinate, (-i, -(distance-i))))
  return circle

#triangulate a cell in a grid with manhattan distance, need argument as tuple (coord, distance)
def triangulateManhattan(coordDistance1, coordDistance2, coordDistance3):
  circle1=buildManhattanCoordinatesFromDistance(coordDistance1[0], coordDistance1[1])
  circle2=buildManhattanCoordinatesFromDistance(coordDistance2[0], coordDistance2[1])
  circle3=buildManhattanCoordinatesFromDistance(coordDistance3[0], coordDistance3[1])
  result=circle1&circle2&circle3

  if len(result)!=1:
    print("error, found", len(result), "possible solutions")
  return result.pop()

#for floating point coords
def isClose(a,b, tolerance=1e-6):
  return abs(a[0]-b[0]) <= tolerance and abs(a[1]-b[1]) <= tolerance

# real triangulation, need argument coordsAndDistance is a tuple (coord, distance)
def triangulate(coordsAndDistance1, coordsAndDistance2, coordsAndDistance3):
  intersections1=circleIntersections(coordsAndDistance1, coordsAndDistance2)
  intersections2=circleIntersections(coordsAndDistance2, coordsAndDistance3)
  intersections3=circleIntersections(coordsAndDistance1, coordsAndDistance3)

  for a in intersections1:
    if (any(isClose(a, b) for b in intersections2) and any(isClose(a, b) for b in intersections3)):
      return (round(a[0]), round(a[1]))
  return None 

#triangulate a cell in a grid, need argument as tuple (coord, distance)
def circleIntersections(coordsAndDistance1, coordsAndDistance2, eps=1e-9):
  coords1=coordsAndDistance1[0]
  radius1=coordsAndDistance1[1]
  
  coords2=coordsAndDistance2[0]
  radius2=coordsAndDistance2[1]

  x0, y0 = coords1
  x1, y1 = coords2
  dx, dy = x1 - x0, y1 - y0
  distance = (dx*dx + dy*dy)**(1/2)

  # no solution: same center, circles too far apart, one inside the other, 
  if distance < eps or distance > radius1 + radius2 + eps or distance < abs(radius1 - radius2) - eps:
    return []

  # a = distance from p0 to the midpoint of the chord joining the two intersections
  a = ((radius1**2) - (radius2**2) + distance**2) / (2*distance)
  h2 = radius1**2 - a*a
  h = (max(h2, 0))**(1/2)  # max() guards against tiny negative values from float error

  # midpoint of the chord
  mx = x0 + a * dx / distance
  my = y0 + a * dy / distance

  # offset perpendicular to the line between the centers
  ox = h * dy / distance
  oy = h * dx / distance

  if h < eps:  # tangent: a single point
    return [(mx, my)]
  return [(mx + ox, my - oy), (mx - ox, my + oy)]


# Need Matrix with linear eqution in form of num cols 0 numVariables+1, all the elements are factor of variable and last element is the offset
# It rewrite the matrix with all solvable variables in form of everything 0, and only variable and offset valued.
# needs gaussianFindValue(matrix, target_col) to work out a specific column
def gaussianElimination(matrix):
  total_rows = len(matrix)
  if total_rows == 0:
    return matrix

  total_columns = len(matrix[0])
  num_variables = total_columns - 1
  current_pivot_row = 0

  for target_col in range(num_variables):
    if current_pivot_row >= total_rows:
      break

    # Find a row at or below current_pivot_row with a non-zero coefficient in target_col.
    pivot_candidate_row = None
    for row_idx in range(current_pivot_row, total_rows):
      if abs(matrix[row_idx][target_col]) > 1e-9:
        pivot_candidate_row = row_idx
        break

    # No equation constrains this variable at or below current_pivot_row; move on.
    if pivot_candidate_row is None:
      continue

    # Move the chosen row into the current pivot position.
    matrix[current_pivot_row], matrix[pivot_candidate_row] = matrix[pivot_candidate_row],matrix[current_pivot_row]

    # Normalize the pivot row so its coefficient at target_col becomes 1.
    pivot_value = matrix[current_pivot_row][target_col]
    for col_idx in range(target_col, total_columns):
      matrix[current_pivot_row][col_idx] = matrix[current_pivot_row][col_idx]/pivot_value

    # Eliminate target_col from all other rows so only current_pivot_row keeps it.
    for row_idx in range(total_rows):
      if row_idx == current_pivot_row:
        continue

      factor = matrix[row_idx][target_col]
      if abs(factor) <= 1e-9:
        continue

      for col_idx in range(target_col, total_columns):
        matrix[row_idx][col_idx] = matrix[row_idx][col_idx] - factor * matrix[current_pivot_row][col_idx]

    current_pivot_row += 1

  return matrix

# After matrix is reduced from gaussianElimination(matrix) you can workout a specific column.
# Ideally you know which column is of the variable we are trying to find
def gaussianFindValue(matrix, target_col):
  num_variables = len(matrix[0]) - 1
  for row in matrix:
    if abs(row[target_col] - 1.0) > 1e-9:
      continue

    has_other_variables = False
    for col_idx in range(num_variables):
      if col_idx != target_col and abs(row[col_idx]) > 1e-9:
        has_other_variables = True
        break

    if not has_other_variables:
      return row[-1]

  return None

# Having a nodeToIndex dict that save key:value as nameofvariable:columns it find result looked for
# matrix have to ba an n+1 x m with n num of variables and m num of equations
# element is name how you saved the column in nodetoindex cit
def gaussianFindValueFromName(matrix, nodeToIndex, element):
  solvedMatrix=gaussianElimination(matrix)
  return gaussianFindValue(solvedMatrix, nodeToIndex[element])


# This utility function merge intervals in a list.
# We need the list of all the possible intervals to merge as list of tuples(int int)
# It yeld result in O(n logn) the logn used to sort it
def merge_intervals(intervals):
  if not intervals:
    return []

  # Keep only non-empty ranges and sort by start, then end
  valid = [(lo, hi) for lo, hi in intervals if lo <= hi]
  if not valid:
    return []

  valid.sort()
  merged = [valid[0]]

  for lo, hi in valid[1:]:
    prev_lo, prev_hi = merged[-1]
    # Merge overlapping or adjacent integer intervals (e.g. (1, 3) and (4, 6) -> (1, 6))
    if lo <= prev_hi + 1:
      if hi > prev_hi:
        merged[-1] = (prev_lo, hi)
    else:
      merged.append((lo, hi))

  return merged