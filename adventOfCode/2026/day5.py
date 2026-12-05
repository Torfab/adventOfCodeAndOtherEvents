from utility import *

# Another problem that LOOKS like a problem, but in reality is another kind of problem

def parseRows(rows):
  return rows[0].split(" ")

def evaluateCommand(command, result):
  command=command[1:-1]
  if(len(command)==1):
    result=result + command
  elif command[0]=="*":
    result=str(int(result)*int(command[1:]))
  elif command[0]=="/":
    result=str(int(result)//int(command[1:]))
  elif command[1]=="-":
    commandSplit=command.split("->")
    newResult=""
    for char in result:
      if char==commandSplit[0]:
        newResult=newResult+commandSplit[1]
      else:
        newResult=newResult+char
      result=newResult
  elif command=="oct":
    result=str(oct(int(result)))[2:]
  elif command=="bksp":
    result=result[:-1]
    if result=="":
      result="0"
  return str(int(result))

def pressButton(commands, result, alreadyFound):
  addToBorder=[]
  for command in commands:
    tempResult=evaluateCommand(command, result)
    if len(tempResult)>4:
      continue
    if (tempResult not in alreadyFound):
      alreadyFound.add(tempResult)
      addToBorder.append(tempResult)
  return addToBorder

def solve(part):
  rows=openFile("raw.txt") 
  commands=parseRows(rows)

  alreadyFound=set()
  alreadyFound.add('0')

  border=['0']

  if part==1:
    maxStep=3
  else:
    maxStep=float('inf')

  step=0
  while(border):
    step=step+1
    newBorder=[]
    while(border):
      if(step>maxStep):
        break
      element=border.pop()
      newBorder=newBorder+pressButton(commands, element, alreadyFound)
    border=newBorder

  return sum(int(x) for x in alreadyFound)

print(solve(1))
print(solve(2))