# # 산술연산자
num1 = 100
num2 = 3
print(f'{num1} + {num2} = {num1 + num2}')
print(f'{num1} - {num2} = {num1 - num2}')
print(f'{num1} * {num2} = {num1 * num2}')
print(f'{num1} / {num2} = {num1 / num2}') # 나누기(실수형)
print(f'{num1} // {num2} = {num1 // num2}') # 몫
print(f'{num1} % {num2} = {num1 % num2}') # 나머지
print(f'{num1} ** {num2} = {num1 ** num2}') # power

# # 복합 대입연산자
num3 = 77
num4 = 23
num5 = num3 + num4
print(f'num3 : {num3}, num4 : {num4}, num5 : {num5}')
num3 += num4 # num3 = num3 + num4
print(f'num3 : {num3}, num4 : {num4}, num5 : {num5}')
num5 -= num3 # num5 = num5 - num3
print(f'num3 : {num3}, num4 : {num4}, num5 : {num5}')
num3 //= num4 # num3 = num3 // num4
print(f'num3 : {num3}, num4 : {num4}, num5 : {num5}')
num3 *= num4 # num3 = num3* num4
print(f'num3 : {num3}, num4 : {num4}, num5 : {num5}')

# # 비교 연산자
a = 70
b = 60
# # 대입연산자가 맨 마지막 처리
a_is_bigger = a > b
a_is_smaller = a < b
is_equal = a == b
is_not_equal = a != b
print(a_is_bigger) # True
print(a_is_smaller) # False
print(is_equal) # False
print(is_not_equal) # True
print(f'a는 b이상인가?: {a >= b}') # True
print(f'a는 b이하인가?: {a <= b}') # False

print(int(is_equal)) # 연습해봄

# # 논리 연산자
is_snowing = True # 눈 오나? 응
is_cold = True # 춥나? 응
is_winter = is_snowing and is_cold # 춥고, 눈 오나? # and일 땐 둘 다 True 여야 True
print(is_winter) # True

is_snowing2 = False
is_spring = is_snowing2 or is_cold # 춥거나, 눈 오나? # or일 땐 둘 중 하나만 True여도 True
print(is_spring) # True


is_false = False
print(not is_false) # True (거짓의 반대)
is_true = True
print(not is_true) # False (참의 반대)

# # 멤버쉽 연산자(in 연산자)
# # in --> 포함되어 있나?
print('안녕' in '안녕하세요') # True
print('메롱' in '안녕하세요') # False
# # not in --> 포함되어 있지 않다
print('안녕' not in '안녕하세요') # False
print('메롱' not in '안녕하세요') # True

# # 조건 연산자
# # <형식>
# # 결과를 담을 변수 = 참일 경우 if 조건식 else 거짓일 경우
x = 21
y = 20
# # 조건식 --> x가 y보다 큰 가?
# # 큰 값을 결과에 담을거다!
max = x if x > y else y
print(max)

# # 제어문 --> 조건문, 반복문
# # 조건문 --> if (참)
# # <형식>
# # if 조건식:
# # 참일 경우 실행코드
# # '만약에 나이가 20살이라면, "20살 이상입니다!"가 나오게'
age = 21
if age >= 20:
    print('20살 이상입니다!')
# # '만약에 과일이 바나나라면 "저는 바나나를 좋아합니다."라고 나오게'
fruit = '바나나'
if fruit == '바나나':
    print('저는 바나나를 좋아합니다.')

# # else --> 그렇지 않다면
# # '만약에 과일이 바나나라면 "저는 바나나를 좋아합니다."라고 나오게
# # 아니라면 "저는 바나나를 싫어합니다."라고 나오게'
fruit = '망고'
if fruit == '바나나':
    print('저는 바나나를 좋아합니다.') # 참
else:
    print('저는 바나나를 싫어합니다.') # 거짓

# # 퀴즈!
# # 나이를 입력하세요 :
# # 나이가 30살이상이면 '30살이상입니다.'
# # 아니면 '30살미만입니다.'
age = int(input('나이를 입력하세요: '))
if age >= 30:
    print('30살 이상입니다')
else: 
    print('30살 미만입니다')

# # 정수를 입력받아 짝수이면 짝수, 홀수이면 홀수
integer = int(input('정수를 입력해주세요: '))
if integer % 2 == 0:
    print(f'{integer}는 짝수입니다')
else: 
    print(f'{integer}는 홀수입니다')   


# # elif --> 그렇지 않고 다른 경우라면~
# # 점수에 따라 90점 이상이면 A학점, 80점 이상이면 B학점, 70점 이상이면 C학점,
# # 60점 이상이면 D학점, 그 밑 F

score = int(input('성적을 입력하세요: '))
if score >= 90:
    print(f'A학점')
elif score >= 80:
    print(f'B학점')
elif score >= 70:
    print(f'C학점')
elif score >= 60:
    print(f'D학점')
else:
    print(f'F학점')


