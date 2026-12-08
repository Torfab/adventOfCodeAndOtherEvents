from utility import *

def insertGridReverseGrid(myGrid, reverseGrid, element, myTuple):
  reverseGrid[element]=myTuple

def insertNotFindableYet(notFindableYet, el1, el2):
  notFindableYet.append({"element": el1, "need":[el2], "mode": "is", "value": None})
  notFindableYet.append({"element": el2, "need":[el1], "mode": "is", "value": None})

  toAdd=[]
  for element in notFindableYet:
    if(element["element"]==el1 and element["mode"]=="is" and element["need"][0]!=el2):
      toAdd.append({"element": el2, "need":element["need"], "mode": "is", "value": None})
    elif (element["element"]==el2 and element["mode"]=="is" and element["need"][0]!=el1):
      toAdd.append({"element": el1, "need": element["need"], "mode": "is", "value": None})

  for element in toAdd:
    notFindableYet.append(element)


def checkAndInsertBetween(myGrid, reverseGrid, element, firstElement, secondElement, notFindableYet):

  if(reverseGrid.get(firstElement)!=None and reverseGrid.get(secondElement)!=None and reverseGrid.get(element)!=None):
    print("non penso succeda")
    return
  #CANONICAL CASE
  if(reverseGrid.get(firstElement)!=None and reverseGrid.get(secondElement)!=None):
    tupleFirstElement=reverseGrid[firstElement]
    tupleSecondElement=reverseGrid[secondElement]
    insertGridReverseGrid(myGrid, reverseGrid, element, ((tupleFirstElement[0]+tupleSecondElement[0])//2, (tupleFirstElement[1]+tupleSecondElement[1])//2))

  #POTREI AVERE GIA ELEMENT E USARLO PER CALCOLARE UNO DEGLI ESTREMI
  elif(reverseGrid.get(element)!= None):
    tupleElement=reverseGrid[element]
    notFindableYet.append({"element": element, "need": [firstElement, secondElement], "mode":"found", "value":None})
    for findable in notFindableYet:
      if findable["mode"]=="between":
        if firstElement in findable["need"] and secondElement in findable["need"]:
          insertGridReverseGrid(myGrid, reverseGrid, findable["element"], reverseGrid[element])
    #POSSO TROVARE IL SECONDO ELEMENTO
    if(reverseGrid.get(firstElement)!=None):
      tupleFirstElement=reverseGrid[firstElement]
      movement=(tupleElement[0]-tupleFirstElement[0], tupleElement[1]-tupleFirstElement[1])
      insertGridReverseGrid(myGrid, reverseGrid, secondElement, sumTupleValueByValue(tupleElement, movement))
    #POSSO TROVARE IL PRIMO ELEMENTO
    elif(reverseGrid.get(secondElement)!=None):
      tupleSecondElement=reverseGrid[secondElement]
      movement=(tupleElement[0]-tupleSecondElement[0], tupleElement[1]-tupleSecondElement[1])
      insertGridReverseGrid(myGrid, reverseGrid, firstElement, sumTupleValueByValue(tupleElement, movement))
  else:
    # Mi manca sempre almeno un elemento
    # INSERISCO tutte e 3 le possibilità in notFindableYet
    fastBreak=False
    for temp in notFindableYet:
      #LO TROVO UGUALE
      if firstElement in temp["need"] and secondElement in temp["need"]:
        if temp["mode"]=="between":
          insertNotFindableYet(notFindableYet, element, temp["element"])
        if temp["mode"]=="found":
          insertGridReverseGrid(myGrid, reverseGrid, element, reverseGrid[temp["element"]])
          fastBreak=True

      #LO TROVO FREGATO
      elif element == temp["element"] and temp["mode"]=="between" and firstElement in temp["need"]:
        other=list(set(temp["need"]) - set([firstElement]))[0]
        insertNotFindableYet(notFindableYet, secondElement, other)
      #LO TROVO FREGATO L'ALTR
      elif element == temp["element"] and temp["mode"]=="between" and secondElement in temp["need"]:
        other=list(set(temp["need"]) - set([secondElement]))[0]
        insertNotFindableYet(notFindableYet, firstElement, other)
    if fastBreak:
      checkIfPossible(myGrid, reverseGrid, notFindableYet)

    notFindableYet.append({"element": element, "need":[firstElement, secondElement], "mode": "between", "value": None})
    notFindableYet.append({"element": firstElement, "need":[element, secondElement], "mode": "over", "value": None})
    notFindableYet.append({"element": secondElement, "need":[element, firstElement], "mode": "over", "value": None})
    #fastReturn non ha senso contrllare possible non avendo inserito niente
    return
  checkIfPossible(myGrid, reverseGrid, notFindableYet)

def checkAndInsertMovement(myGrid, reverseGrid, element, lastElement, myMovement, notFindableYet):
  if(reverseGrid.get(lastElement)!=None and reverseGrid.get(element)!=None):
    print("non penso succeda")
    return
  antiMovement=(-myMovement[0], -myMovement[1])
  #CANONICAL
  if (reverseGrid.get(lastElement)!=None):
    myTuple=sumTupleValueByValue(reverseGrid[lastElement], myMovement)
    insertGridReverseGrid(myGrid, reverseGrid, element, myTuple)
  #MAGARI AL CONTRARIO
  elif (reverseGrid.get(element)!=None):
    myTuple=sumTupleValueByValue(reverseGrid[element], antiMovement)
    insertGridReverseGrid(myGrid, reverseGrid, lastElement, myTuple)
  # NON PSSO DIRE NIENTE INSERISCO ENTRAMBI I CASI
  else:
    notFindableYet.append({"element":element, "need":[lastElement], "mode": "movement", "value": myMovement})
    notFindableYet.append({"element":lastElement, "need":[element], "mode": "movement", "value": antiMovement})
    #fastShortcut, no need to check notFindableYet
    return
  checkIfPossible(myGrid, reverseGrid, notFindableYet)

def checkIfPossible(myGrid, reverseGrid, notFindableYet):
  restart=False
  for e in reversed(range(len(notFindableYet))):
    element=notFindableYet[e]
    if element["mode"]=="found" and reverseGrid.get(element["element"])!=None:
      midName=element["element"]
      midCoord=reverseGrid[midName]
      a, b=element["need"][0], element["need"][1]
      if reverseGrid.get(a)!=None and reverseGrid.get(b)==None:
        diff=(midCoord[0]-reverseGrid[a][0], midCoord[1]-reverseGrid[a][1])
        insertGridReverseGrid(myGrid, reverseGrid, b, sumTupleValueByValue(midCoord, diff))
        restart=True
      elif reverseGrid.get(b)!=None and reverseGrid.get(a)==None:
        diff=(midCoord[0]-reverseGrid[b][0], midCoord[1]-reverseGrid[b][1])
        insertGridReverseGrid(myGrid, reverseGrid, a, sumTupleValueByValue(midCoord, diff))
        restart=True
    elif reverseGrid.get(element["element"])!=None and element["mode"]!="found":
      popped=notFindableYet.pop(e)
      if(popped["mode"]=="between"):
        print("successo", popped)
        notFindableYet.append({"element": popped["element"], "need": popped["need"], "mode":"found", "value":None})

  for e in range(len(notFindableYet)):
    element=notFindableYet[e]
    skip=False
    for need in element["need"]:
      if reverseGrid.get(need)==None:
        skip=True
    if(skip):
      continue
    if element["mode"]=="between":
      notFindableYet.pop(e)
      firstElement=element["need"][0]
      secondElement=element["need"][1]
      return checkAndInsertBetween(myGrid, reverseGrid, element["element"], firstElement, secondElement, notFindableYet)
    elif element["mode"]=="movement":
      notFindableYet.pop(e)
      myMovement=element["value"]
      return checkAndInsertMovement(myGrid, reverseGrid, element["element"], element["need"][0], myMovement, notFindableYet)
    elif element["mode"]=="over":
      notFindableYet.pop(e)
      startElement=reverseGrid[element["need"][1]]
      middleElementName=element["need"][0]
      middleElement=reverseGrid[middleElementName]
      movement=(middleElement[0]-startElement[0], middleElement[1]-startElement[1])
      return checkAndInsertMovement(myGrid, reverseGrid, element["element"], middleElementName, movement, notFindableYet)
    elif element["mode"]=="is":
      notFindableYet.pop(e)
      myTuple=reverseGrid[element["need"][0]]
      insertGridReverseGrid(myGrid, reverseGrid, element["element"], myTuple)
      restart=True
      break
  if restart:
    checkIfPossible(myGrid, reverseGrid, notFindableYet)



def parseRows(rows):
  #{"need":cosa needdo, "mode": between/sum, "value": se between il coso}
  notFindableYet=[]
  myGrid={}
  reverseGrid={}
  for row in rows:
    rowSplitted=row.split(" ")
    element=rowSplitted[0]
    if rowSplitted[2]=="at":
      insertGridReverseGrid(myGrid, reverseGrid, element, tuple([int(x) for x in rowSplitted[3].split(",")]))
      checkIfPossible(myGrid, reverseGrid, notFindableYet)
    elif rowSplitted[2]=="between":
      firstElement=rowSplitted[3]
      secondElement=rowSplitted[5]
      checkAndInsertBetween(myGrid, reverseGrid, element, firstElement, secondElement, notFindableYet)
    else:
      lastElement=rowSplitted[4]
      myMovement=tuple([int(x) for x in rowSplitted[2].split(",")])
      checkAndInsertMovement(myGrid, reverseGrid, element, lastElement, myMovement, notFindableYet)

  checkIfPossible(myGrid, reverseGrid, notFindableYet)
  return myGrid, reverseGrid, notFindableYet

def solve(part):

  rows=openFile("raw.txt") 
  myGrid, reverseGrid, notFindableYet=parseRows(rows)
  if part==1:
    return str(reverseGrid["SHOVEL"][0])+","+str(reverseGrid["SHOVEL"][1])

  print(notFindableYet)
  print("findable", list(reverseGrid.keys()))
  print("not findable", set([x["element"] for x in notFindableYet]))
  print(len(reverseGrid))
  print(len(notFindableYet))

  # print("not findable", set([x["element"] for x in notFindableYet]))

  print(reverseGrid["X"])



print(solve(1))
print(solve(2))