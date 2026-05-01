# 정수형 (int)
num1 = 100
num2 = 200
print(type(num1))
print(type(num1+num2))

# 실수형 (float)
## 소수점이 떠다닌다(floating)의 의미
width = 30.5
height = 25.3
print(width)
print(height)
print(type(width))
print(type(height))

# 불형 (bool)
## Boolean은 “조건 판단 결과(참/거짓)”를 표현하기 위한 값
x = 100
y = 99
result = x>y
print(result)
print(type(result))

# 형 변환
## bool() --> 불 자료형으로 형 변환
## 0과 공백을 제외한 모든 데이터는 참
print(bool(0))
print(bool(1))
print(bool(45))
print(bool(''))
print(bool([]))
print(bool('a'))

## float() --> 실수형으로 형 변환
print(float(True))
print(float(False))
#print(float('a')) #--> error

## int() --> 정수형으로 형 변환
print(int(True))
print(int(False)) 
print(int(3.14)) # 3 --> 소수점이 날아간다.

# 문자열 (str)
## str() --> 문자열 형태로 형 변환
name = 'happy badger'
print(name)
print(type(name))

# 이해를 위한 활용
a = '100' #str
print(a) # result is 100
print(type(a)) # result is str

c = 10
d = str(c)
print(type(d)) # result is str

# 문자열의 연산
## + 는 문자열 합치기
first_name = 'happy'
last_name = 'badger'
full_name = first_name + last_name
print(full_name)
full_name2 = full_name + ' 귀엽다!'
print(full_name2)

## 문자열 반복하기
full_name_times5 = full_name*5
print(full_name_times5)

## 문자열 인덱싱
# # <형식>
# # 문자열을 담은 변수명[인덱스번호] 또는 문자열[인덱스번호]
# # [0] --> 문자열의 맨 처음


s1 = 'hello'
print(s1[1])
print(s1[-1]) # 가장 마지막 글자
#print(s1[15]) # error (out of range)

## 문자열 슬라이싱
# # --> 문자열의 구간을 표시 (어디서부터 어디까지)
# # <형식>
# # 문자열을 담은 변수명[시작 인덱스 번호:끝 인덱스번호+1]
# # [:] --> 처음부터 끝까지, 단어 전체(모두)
# # [::-1] --> 반대로(반전)
text = 'I love this life'
print(text)

print(text[2:6]) #love
print(text[:]) # I love this life
print(text[::-1]) # efil siht evol I
print(text[-4:-1]) # -4,-3,-2 # lif

###text[start:end:step]
print(text[7:11:2]) # this 에서 2칸씩 건너띄기

# 인덱식/슬라이싱은 원본에 영향을 주지 않는다