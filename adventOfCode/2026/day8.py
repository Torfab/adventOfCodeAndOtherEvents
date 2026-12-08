from utility import *

def parseRows(rows):
  seed=rows[0].split(": ")[1]
  start=int(rows[1].split(": ")[1])
  end=int(rows[2].split(": ")[1])
  return seed, start, end

def doStep(text, step):
  start=step-1
  end=(2*step)-1

  textValid=text[start:end]
  return text+textValid[::-1]


def solve():
  rows=openFile("raw.txt") 
  text, start, end=parseRows(rows)

  lenText=start+end

  step=1
  while(len(text)<lenText):
    text=doStep(text, step)
    # print(text)
    step=step+1
  return text[start-1:lenText-1]


print(solve())
