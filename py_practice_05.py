# # 월을 입력받아서 계절을 출력해보기
month = int(input('몇월입니까?? '))
# #if month >= 3 and month <= 5: # --> 다른 언어에서 주로 사용
if 3 <= month <= 5:
    print('봄!')
elif 6 <= month <= 8:
    print('여름!')
elif 9 <= month <= 11:
    print('가을!')
else:
    print('겨울!')


# 당신의 나이를 입력합니다. 정수로
# 7살 이하 --> 미취학, 13살 이하 --> 초등학생, 16살 이하 --> 중학생,
# 19살 이하 --> 고등학생, 그 이후~ 성인
age = int(input('당신의 나이를 입력하세요 : '))
if age <= 7:
    print('미취학')
elif age <= 13: # 8~13
    print('초등학생')
elif age <= 16: # 14~16
    print('중학생')
elif age <= 19: # 17~19
    print('고등학생')
else: # 20~
    print('성인')

# 반복문
# while
# --> 조건식이 참일 경우 계속 블록안의 부분을 반복
# --> 거짓이 되면 멈춘다
# <형식>
# while 조건식:
# 참일 경우 계속 실행

# <반복횟수가 정해진 경우의 형식>
# 시작값을 담을 변수 = 초기값
# while 조건식:
# 참일 경우 계속 실행
# 변수에 증감값을 설정

# # while - 반복횟수가 정해진 경우
count = 0 # 반복 횟수를 세어줄 변수(카운터 역할)
while count < 3:
    print(count) # 0 1 2
    count += 1 # count = count + 1 --> count를 1씩 증가

count1 = 10
while count1 > 5:
    print(count1) # 10 9 8 7 6
    count1 -= 1 # count = count1 - 1 --> count1를 1씩 감소    


# # 용돈이 떨어질때까지 아이스크림 사먹기!
# # 용돈 5000원, 아이스크림 1개 가격 1000원, 친구 선물 사야 한다.

money = 5000
while money >= 3000:
    print('아이스크림을 하나 사먹었습니다')
    money -= 1000

print(f'남은 용돈은 {money}입니다. 이제 친구 선물을 사러 갑니다')

 #while문을 이용해서 숫자로 데미지를 입혀 감소시킨 후 체력이 0이 되면 종료!
# # 기본 체력은 100으로 한다.
hp = 100 # 체력
while hp > 0: # hp가 0보다 크다면 계속 반복 --> 0이 되면 종료
    print(f'주인공의 체력은 {hp}입니다!')
    damage = int(input('얼마의 데미지를 입히시겠습니까??(100이하까지 입력가능) '))
    hp -= damage # hp = hp - damage

print('주인공의 체력이 0이 되어 게임을 종료합니다!') # while 끝난 후에 실행


# while True: # 무한 반복!
# print('ㅋ', end='') # 윈도 터미널에서는 ctrl + c 누르면 종료

# # break --> 강제로 멈추게 한다
count = 0
while count < 10:
    print(count) # 0 1 2 3 4
    count += 1 # count = count + 1
    if count == 5: # count에 담긴 값이 5가 되면 반복문 종료
        break


# # 정수 0부터 시작 ~ 100까지, 1씩 증가
# # 3의 배수일 경우에만 숫자가 출력
# # 3 6 9 ....99
count3 = 0
while count3 <= 100:
    count3 += 1 # count = count + 1
    if count3 % 3 == 0: # 3의 배수라면
        print(count3, end=' ')
    if count3 == 50: # count가 50이 되면
        break # 멈춘다


# # countinue --> 이번 차례만 건너뛰고 다음 단계에서 계속 진행
# # 정수 0 ~ 20, 3의 배수인 경우에는 '짝!', 그 외에는 숫자
# # 1 2 짝! 4 5 짝! 7 8 짝! 10 11 짝! 13 14 짝! 16 17 짝! 19 20
num = 0
while num < 20:
    num += 1
    if num % 3 == 0:
        print('짝!', end=' ')
        continue # 다음 단계로 넘어간다(계속한다, 코드 아래로는 내려갈 수 없다!)
    print(num, end=' ')

# while문의 중첩
# 총 5일 진행, 하루에 3교시까지 진행
# 1일 ~ 5일 --> 1,2,3,4,5 --> 5번 반복 --> 변수 이름 day
# 1교시 ~ 3교시 --> 1,2,3 --> 3번 반복 --> 변수 이름 hour
day = 1 # 1일부터 시작!
while day <= 5:
    hour = 1 # 1교시부터 시작!
    while hour <= 3:
        print(f'{day}일차 {hour}교시입니다!')
        hour += 1 # 교시를 1 증가
    day += 1 # 일차를 1 증가