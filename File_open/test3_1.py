import sys #시스템 모듈 임포트
fname = input("Enter data file name: ") #파일 이름을 문자열로 입력하는 구문

try: #파일 이름이 폴더안에 존재한다면 파일을 오픈
    fH = open(fname) #파일 오픈
except FileNotFoundError as e: #파일이 폴더 안에  존재하지 않을 때 에러 발생
    print("No such file: " + fname)
    sys.exit()# 시스템 모듈 종료를 통한 파이썬 파일 종료

wordcount = {} #파일 빈도수를 체크하기 위한 딕셔너리 생성 및 변수 초기화
for line in fH: #저장된 변수 안의 데이터를 라인별로 받아 들어가게 반복문
    words = line.split() # 파일안에 있는 단어들을 공백을 기준으로 나누어서 리스트에 저장

    for word in words: # words 리스트에 저장된 단어들의 개수만큼 반복
        if word in wordcount: # wordcount안에 word 단어가 들어 있을 경우
            wordcount[word] += 1 #출현빈도 증가
        else: #wordcount 안에 word 단어가 없을 경우
            wordcount[word] = 1 #출현빈도 그대로

fH.close()# 파일 종료

for word in wordcount:
    print(word, ":", wordcount[word])
