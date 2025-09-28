list_ = input().split(",") #입력받은 값을 list_리스트안에 저장함

lst = [] #빈도수를 저장하기 위해 빈 리스트 생성
mod = [] #최빈값을 저장하기 위해 빈 리스트 생성
a = [] #인덱스 값을 저장하기 위해 빈 리스트 생성
for j in range(len(list_)): #비교할 값의 개수만큼 반복
    cnt = 0 #빈도수 변수 생성
    for k in range(len(list_)): #비교할 값과 비교할 대상들의 개수만큼 반복
        if list_[j] == list_[k]: #비교할 값과 비교 대상이 같을때 실행
            cnt += 1 #빈도수 1을 더함
    lst.append(cnt) #빈도수를 lst리스트에 저장함
    mod.append(list_[j]) #최빈값을 mod리스트에 저장함
    print(lst) #[2,2,2,2,1]
max_ = lst[0] #빈도수가 높은 값을 max로 설정
lst_ = [] #출력할 최빈값을 저장
lst__ = []
for a, b in enumerate(lst):
    if b > max_:
        max_ = b
        lst_.clear()
        lst_.append(list_[a])
    elif b < max_:
        lst_.append(list_[a])
    else:
        lst_.append(list_[a])
for i in range(len(lst_)):
    lst__.append(lst_[i])
    if lst_[i] in lst__:
        lst__.remove(lst_[i])
print(lst__)
