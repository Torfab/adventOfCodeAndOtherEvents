from utility import *

def parseRows(rows):
  instructions=[]
  #acc = acc + 655697731
  #acc = acc + -99940158243672 if acc > 3186081236334

  for row in rows:
    rowSplitted=row.split(" ")
    instruction={}
    if(rowSplitted[3]=="+"):
      instruction["op"]="sum"
      instruction["value"]=int(rowSplitted[4])
    else:
      instruction["op"]="sub"
      instruction["value"]=int(rowSplitted[2])
    if len(rowSplitted)==9:
      instruction["condition"]=True
      gt=False
      if(rowSplitted[7]==">"):
        gt=True
      instruction["gt"]=gt
      instruction["comparisonValue"]=int(rowSplitted[8])
    else:
      instruction["condition"]=False
    instructions.append(instruction)


  return instructions

def doInstruction(instruction, acc):
  if(instruction["op"]=="sum"):
    return acc+instruction["value"]
  else:
    return instruction["value"]-acc

def checkInstruction(instruction, acc):
  # print(instruction)
  if instruction.get("condition"):
    
    if instruction.get("gt"):
      if acc>instruction["comparisonValue"]:
        return doInstruction(instruction, acc)
    else:
      # print("b")
      if acc<instruction["comparisonValue"]:
        return doInstruction(instruction, acc)
  else:
    return doInstruction(instruction, acc)
  return acc

def solve(part):
  rows=openFile("raw.txt")
  instructions=parseRows(rows)
  if part==1:
    acc=415

  for instruction in instructions:
    acc=checkInstruction(instruction, acc)
    # print(acc)
  return acc

def solve2(val):
  rows=openFile("raw.txt")
  instructions=parseRows(rows)
  acc=val

  for instruction in instructions:
    acc=checkInstruction(instruction, acc)
    # print("a",acc)
  return acc

def doReverseInstruction(instruction, interval):
  # print(instruction, interval)
  if(instruction["op"]=="sum"):
    return (interval[0]-instruction["value"], interval[1]-instruction["value"])
  else:
    return (instruction["value"]-interval[1], instruction["value"]-interval[0])

def checkReverseInstruction(instruction, interval):
  solutions=set()
  if instruction.get("condition"):
    tentative=doReverseInstruction(instruction, interval)
    if instruction.get("gt"):
      if interval<=instruction["comparisonValue"]:
        solutions.add(interval)
      if tentative>instruction["comparisonValue"]:
        solutions.add(tentative)
    else:
      if interval>=instruction["comparisonValue"]:
        solutions.add(interval)
      if tentative<instruction["comparisonValue"]:
        # print("PROBLEMA", tentative, instruction["comparisonValue"])
        solutions.add(tentative)
  else:
    solutions.add(doReverseInstruction(instruction, interval))
  return solutions

def unionIntervals(interval1, interval2):
  if(interval1[0]<=interval2[0]):
    intervalLeft, intervalRight= interval1, interval2
  else:
    intervalLeft, intervalRight=interval2, interval1

  if intervalLeft[1]<(intervalRight[0]-1):
    return[intervalLeft, intervalRight]
  else:
    return [(intervalLeft[0], max(intervalLeft[1], intervalRight[1]))]

def insertInInterval(newIntervals, interval):
  # print("inserting interval", interval, "in", newIntervals)
  inserted=False
  toDelete=[]
  funIdx=-1
  for i in range(len(newIntervals)):
    tentative=unionIntervals(interval, newIntervals[i])
    if len(tentative)==2:
      continue
    if len(tentative)==1:
      tentative=tentative[0]
      if(inserted):
        newIntervals[funIdx]=tentative
        toDelete.append(i)
      else:
        funIdx=i
        inserted=True
      newIntervals[i]=tentative
      interval=tentative
  for idx in reversed(toDelete):
    newIntervals.pop(idx)
  if(inserted):
    return 
  else:
    newIntervals.append(interval)
    newIntervals.sort()

def doReverseConditionInstruction(instruction, intervals, gt, b):
  newIntervals=[]
  if(gt):
    for interval in intervals:
      oldX=doReverseInstruction(instruction, interval)
      if(interval[1]<=b):
        insertInInterval(newIntervals,interval)
      elif (interval[0]>b):
          pass
      else:
        insertInInterval(newIntervals, (interval[0], min(b,interval[1])))


      if oldX[1]>=b:
        insertInInterval(newIntervals, (max(b, oldX[0]), oldX[1]))
  else:
    for interval in intervals:
      oldX=doReverseInstruction(instruction, interval)
      if(interval[0]>=b):
        insertInInterval(newIntervals,interval)
      elif(interval[1]<b):
        pass
      else:
        insertInInterval(newIntervals, (max(b,interval[0]), interval[1]))
      if oldX[0]<=b:
        insertInInterval(newIntervals, (oldX[0], min(b, oldX[1]) ))

  return newIntervals

def solve1(part):
  rows=openFile("raw.txt")
  instructions=parseRows(rows)

  #reversePath
  intervals=[(2026,2026)]
  for instruction in reversed(instructions):
    if instruction.get("condition"):
      
      a=instruction.get("value")
      b=instruction.get("comparisonValue")
      intervals=doReverseConditionInstruction(instruction, intervals, instruction.get("gt"), b)
      # print(intervals)
    else:
      intervals=[doReverseInstruction(instruction, interval) for interval in intervals]
    print("ho fatto", instruction, "ora abbiamo", len(intervals))
    # print()
    # print()
      
  return intervals

result=solve1(2)
# print(result)

sacchetto=0
for interval in result:
  sacchetto=sacchetto+1+interval[1]-interval[0]
    
print(sacchetto)

# for j in range(2380, 2390):
  
#   print("valuto", j, solve2(j))
