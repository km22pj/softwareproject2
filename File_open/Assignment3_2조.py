import pickle# 다양한 데이터 타입을 모두 문자열로 저장함

dbfilename = 'test3_4.dat'

def readScoreDB():
    try:
        fH = open(dbfilename, 'rb')
    except FileNotFoundError as e:
        print("New DB: ", dbfilename)
        return []

    scdb = []
    try:
        scdb = pickle.load(fH)
    except:
        print("Empty DB: ", dbfilename)
    else:
        print("Open DB: ", dbfilename)
    fH.close()
    return scdb


# write the data into person db
def writeScoreDB(scdb):
    fH = open(dbfilename, 'wb')
    pickle.dump(scdb, fH)
    fH.close()


def doScoreDB(scdb):
    while(True):
        inputstr = (input("Score DB > "))
        if inputstr == "":
            continue
        parse = inputstr.split(" ")
        if parse[0] == 'add':
            try:
                record = {'Name': parse[1], 'Age': parse[2], 'Score': parse[3]}
                scdb += [record]
            except IndexError as e:
                print(e)
            else:
                print("No Error")
        elif parse[0] == 'del':
            try:
                for i in range(len(scdb)):
                    for p in scdb:
                        if p['Name'] == parse[1]:
                            scdb.remove(p)
                        else:
                            continue
            except (TypeError, IndexError) as e:
                print(e)
            else:
                print("No Error")
        elif parse[0] == 'show':
            try: # show 뒤에 sortKey 값이 정상일 때 실행
                sortKey ='Name' if len(parse) == 1 else parse[1]
                showScoreDB(scdb, sortKey)
            except KeyError as e: # sortKey 값이 올바르지 않아서 KeyError가 발생한 경우 실행
                print("KeyError") # KeyError 발생했다는 표시
            else: # 에러가 발생하지 않았을 때 실행
                print("showScoreDB")

        elif parse[0] == 'find':
            try: # 정상적으로 실행할 코드
                for i in range(len(scdb)): #scdb안의 사전 개수만큼 반복
                    if scdb[i]['Name'] == parse[1]: #이름이 parse[1]일 경우
                        for j in sorted(scdb[i]): #scdb[i]사전의 키 값 개수만큼 반복
                            print(j + "=" + scdb[i][j], end=' ')
                        print()
                    else:
                        continue
            except IndexError as e: #인덱스에 해당하는 값이 올바르지 않아서 IndexError가 발생한 경우 실행
                print(e)
            else: #에러가 발생하지 않을 때 실행
                print("No Error")

        elif parse[0] == 'inc':
            try:
                score = 0

                for i in range(len(scdb)): #scdb안의 사전 개수만큼 반복
                    if scdb[i]['Name'] == parse[1]: #이름이 parse[1]일 경우
                        score += int(parse[2]) + int(scdb[i]['Score']) #sum_ 변수에 해당하는 사람의 점수를 더함,sting으로 입력된 값을integer로 바꿔줘야함
                print(score)
            except IndexError as e: #인덱스에 해당하는 값이 올바르지 않아서 IndexError가 발생한경우 실행
                print(e)
            else: #에러가 발생하지 않을 때 실행
                print("No Error")
        elif parse[0] == 'quit':
            break
        else:
            print("Invalid command: " + parse[0])


def showScoreDB(scdb, keyname):
    for p in sorted(scdb, key=lambda person: person[keyname]):
        for attr in sorted(p):
            print(attr + "=" + p[attr], end=' ')
        print()


scoredb = readScoreDB()
doScoreDB(scoredb)
writeScoreDB(scoredb)
