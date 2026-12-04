from utility import *

def checkSequence(sequence, row):
  cursor=0
  for char in row:
    if(sequence[cursor]!=char):
      return False
    cursor=(cursor+1)%len(cursor)
  return True

def checkPossibleSequences(length, row):
  row=list(row)
  resultRow=list(row)
  for idx, char in enumerate(row):
    if char=="?":
      continue
    cursor=idx%length
    while cursor<len(resultRow):
      if(resultRow[cursor]=="?" or resultRow[cursor]==char):
        resultRow[cursor]=char
        cursor=cursor+length
      else:
        return False
  return True

def evaluateRow(row):
  countElements={}
  for char in row:
    countElements[char]=countElements.get(char,0)+1
  if (len(countElements)==1):
    return 1
  if(len(countElements)<=2 and "?" in countElements.keys()):
    return 1
  row=row.rstrip("?")
  for length in range(1,len(row)):
    if(checkPossibleSequences(length, row)):
      return length
  return len(row)


def solve(part):
  rows=openFile("raw.txt") 
  count=0
  if part==1:
    for row in rows:
      value=evaluateRow(row)
      if(value==-1):
        return
      count=count+value
    return count

  return evaluateRow("".join(rows))

print(solve(1))
print(solve(2))
