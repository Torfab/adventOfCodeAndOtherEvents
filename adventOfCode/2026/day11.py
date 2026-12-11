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

def doReverseInstruction(instruction, acc):
  if(instruction["op"]=="sum"):
    return acc-instruction["value"]
  else:
    return instruction["value"]-acc

def checkReverseInstruction(instruction, acc):
  solutions=set()
  if instruction.get("condition"):
    tentative=doReverseInstruction(instruction, acc)
    if instruction.get("gt"):
      if acc<=instruction["comparisonValue"]:
        solutions.add(acc)
      if tentative>instruction["comparisonValue"]:
        solutions.add(tentative)
    else:
      if acc>=instruction["comparisonValue"]:
        solutions.add(acc)
      if tentative<instruction["comparisonValue"]:
        # print("PROBLEMA", tentative, instruction["comparisonValue"])
        solutions.add(tentative)
  else:
    solutions.add(doReverseInstruction(instruction, acc))
  return solutions

def unionIntervals(interval1, interval2):
  if(interval1[0]<=interval2[0]):
    intervalLeft, intervalRight= interval1, interval2
  else:
    intervalLeft, intervalRight=interval2, interval1

  if intervalLeft[1]<intervalRight[0]:
    return[intervalLeft, intervalRight]
  else:
    return [(intervalLeft[0], max(intervalLeft[1], intervalRight[1]))]
  

def solve1(part):
  rows=openFile("raw.txt")
  instructions=parseRows(rows)

  #reversePath
  intervals=[(2026,2026)]
  for instruction in reversed(instructions):
    newBorder=set()
    print(instruction)
    for interval in intervals:
      solutions=checkReverseInstruction(instruction, interval)
      newBorder=newBorder.union(solutions)
    border=newBorder
    print(border)
  return border

result=solve1(2)
print(len(result))

for i in result:
  # print("provo", i)
  print(solve2(i))


