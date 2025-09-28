dbfilename = 'test3_2.dat'

def readScoreDB():
    try:
        fH = open(dbfilename)
    except FileNotFoundError as e:
        print("New DB: ", dbfilename)
        return []
    else:
        print("Open DB: ", dbfilename)

    scdb = [] # 빈 리스트를 지정
    for line in fH: # 파일안의 줄 개수 만큼 반복
        dat = line.strip() #문자열에 있는 공백 제거
        person = dat.split(",") # ","을 기준으로 분리하여 person리스트에 문자열로 저장
        record = {} # 빈 딕셔너리 지정
        for attr in person: #person리스트 안에 들어있는 값 개수만큼 반복
            kv = attr.split(":") # ":"을 기준으로 분리하여 kv 리스트에 문자열로 저장
            record[kv[0]] = kv[1] # record 딕셔너리에 키와 값 지정
        scdb += [record] #비어있는 scdb리스트에 record 키와값을 저장
    fH.close() #파일을 닫음
    return scdb #scdb를 리턴


# write the data into person db
def writeScoreDB(scdb): # writeScoreDB 함수 지정, 파일로 저장하기 위해서
    fH = open(dbfilename, 'w') #dbfilename 을 쓰기모드로 오픈
    for p in scdb: #scdb에 들어있는 값 개수 만큼 반복
        pinfo = [] # 비어있는 pinfo리스트 지정
        for attr in p: # p에 들어있는 값 개수 많큼 반복
            pinfo += [attr + ":" + p[attr]] # pinfo 리스트에 attr키와 p[attr]값을 pinfo에 리스트형식으로 추가
        line = ','.join(pinfo) # ',' 을 기준으로
        fH.write(line + '\n') # line을 입력하고 개행을 함
    fH.close() #파일을 닫음

def doScoreDB(scdb): # doScoreDB 함수 지정, 스크롤 DB에서 할 수 있는거
    while(True): # 참 일때 반복적으로 실행
        inputstr = (input("Score DB > ")) # Score DB를 입력받을 공간
        if inputstr == "": continue # inputstr 에 아무것도 없을때 루프문으로 다시 올라감
        parse = inputstr.split(" ")  # 공백을 기준으로 inputstr을 분리해서 parse리스트에 저장
        if parse[0] == 'add': # parse 리스트 첫번째 값이 'add'일 경우 실행
            record = {'Name':parse[1], 'Age':parse[2], 'Score':parse[3]} # record 딕셔너리에 키와값을 저장
            scdb += [record] # 저장한 record 딕셔너리를 리스트 형식으로 scdb에 추가
        elif parse[0] == 'del': # parse 리스트의 첫번째 값이 'del'일 경우 실행
            for p in scdb: # scdb리스트의 값 개수 만큼 반복
                if p["Name"] == parse[1]: #p['name']에 해당하는 값이 parse 리스트의 두번째 값과 같을 경우 실행
                    scdb.remove(p) # scdb 리스트에 p 딕셔너리를 삭제
                    # 해당 조건문을 실행하면 for 반복문을 멈춤
        elif parse[0] == 'show': # parse 리스트의 첫번째 값이 'show'일 경우 실행
            sortKey ='Name' if len(parse) == 1 else parse[1] # 만약 parse 리스트안의 값 개수가 1개 라면 sortKey가 'Name' 2개 이상이라면 parse리스트에 두번째 값을 가져옴
            showScoreDB(scdb, sortKey) # scdb와 sortKey 파라미터를 showScoreDB 함수에 대입하여 실행시킴
        elif parse[0] == 'quit': # parse 리스트의 첫번째 값이 'quit'일 경우 실행
            break # while 반복문을 멈춤
        elif parse[0] == 'inc':
            sum_ = 0
            for i in range(len(scdb)): #scdb안의 사전 개수만큼 반복
                if scdb[i]['Name'] == parse[1]: #Name이 parse[1]일 경우
                    sum_ = sum_ + int(scdb[i]['Score']) #sum_ 변수에 해당하는 사람의 점수를 더함, string을 integer로 바꿔줘야함
            print(sum_)
        else: # 위의 모든 조건이 아닐 경우 실행
            print("Invalid command: " + parse[0]) # Invalid command: parse[0]값을 출력함

def showScoreDB(scdb, keyname): # 매개변수가 2개인 showScoreDB 함수 지정
    for p in sorted(scdb, key=lambda person: person[keyname]): # 사람이름의 값을 기준으로 정렬한 scdb의 값 개수만큼 반복
        for attr in sorted(p): # 정렬된 p의 값 개수만큼 반복
            print(attr + "=" + p[attr], end=' ') # attr키 와 p[attr]값을 출력, 개행하지 않고 이어서 출력함
        print() # 한줄을 띄워서 출력함


scoredb = readScoreDB() #readScoreDB함수를 실행함
doScoreDB(scoredb) # scoredb 파라미터를 doScoreDB함수에 대입하여 실행함
writeScoreDB(scoredb) # scoredb 파라미터를 writeScoreDB 함수에 대입하여 실행함
