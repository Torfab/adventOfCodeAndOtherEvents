from utility import *

def parseRows(rows):
  instructions=[]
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
  if instruction.get("condition"):
    
    if instruction.get("gt"):
      if acc>instruction["comparisonValue"]:
        return doInstruction(instruction, acc)
    else:
      if acc<instruction["comparisonValue"]:
        return doInstruction(instruction, acc)
  else:
    return doInstruction(instruction, acc)
  return acc

def solve(part):
  rows=openFile("raw.txt")
  instructions=parseRows(rows)
  if part==1:
    acc=2026

    for instruction in instructions:
      acc=checkInstruction(instruction, acc)
    return acc
  if part==2:
    #reversePath
    intervals=[(2026,2026)]
    for instruction in reversed(instructions):
      if instruction.get("condition"):
        intervals=doReverseConditionInstruction(instruction, intervals)
      else:
        intervals=[doReverseInstruction(instruction, interval) for interval in intervals]

    return sum(interval[1]-interval[0]+1 for interval in intervals)
  
def doReverseInstruction(instruction, interval):
  if(instruction["op"]=="sum"):
    return (interval[0]-instruction["value"], interval[1]-instruction["value"])
  else:
    return (instruction["value"]-interval[1], instruction["value"]-interval[0])

def doReverseConditionInstruction(instruction, intervals):
  gt=instruction.get("gt")
  b=instruction.get("comparisonValue")
  candidates=[]
  if(gt):
    for interval in intervals:
      oldX=doReverseInstruction(instruction, interval)
      if(interval[1]<=b):
        candidates.append(interval)
      elif (interval[0]>b):
          pass
      else:
        candidates.append( (interval[0], min(b,interval[1])) )

      if oldX[1]>b:
        candidates.append((max(b+1, oldX[0]), oldX[1]))
  else:
    for interval in intervals:
      oldX=doReverseInstruction(instruction, interval)
      if(interval[0]>=b):
        candidates.append(interval)
      elif(interval[1]<b):
        pass
      else:
        candidates.append( (max(b,interval[0]), interval[1]))
      if oldX[0]<b:
        candidates.append( (oldX[0], min(b-1, oldX[1]) ))

  return merge_intervals(candidates)

print(solve(1))
print(solve(2))