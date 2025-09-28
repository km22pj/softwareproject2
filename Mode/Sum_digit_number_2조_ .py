num = input() #입력된 숫자를 문자열로 받음
sum_ = 0
for i in range(len(num)): #문자열의 길이만큼 반복
    sum_ += int(num[i]) #문자열의 각 자리를 정수로 바꿔서 더해줌
print(sum_)