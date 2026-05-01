# method --> function; with . attached in front
## 문자열 관련 함수들
### len(문자열변수명)
text = 'Python'
print(text)
text_length = len(text)
print(text_length) # 6

### 문자열변수.upper() -> 대문자로 변환
upper_text = text.upper()
print(upper_text)

### 문자열변수.lower() -> 소문자로 변환
lower_text = text.lower()
print(lower_text)

### 문자열변수.strip() --> 양쪽 공백 제거
text2 = '          I love you         '
pure_text2 = text2.strip()
print(pure_text2)

text3 = '***I love you***'
pure_text3 = text3.strip('*')
print(pure_text3)

left_text3 = text3.lstrip('*') # 왼쪽 *를 삭제
print(left_text3) # I love you.***
right_text3 = text3.rstrip('*') # 오른쪽 *를 삭제
print(right_text3) # ***I love you

### 문자열변수.split() --> 공백을 기준으로 나눈다 --> 결과는 str
split_text3 = text3.split()
print(split_text3)

phone = '000-0000-0000'
split_phone = phone.split('-')
print(split_phone)

### 문자열변수.replace('옛날 글자', '새 글자')
re_phone = phone.replace('-', '')
print(re_phone)

re2_phone = phone.replace('0000', '1234')
print(re2_phone)

# ------------------------------------------------

# 문자열 formatting
## 문자열 표현을 쉽고 편리하게 해줌
## print 함수, input 함수, 문자열 값

## f-string 방식
## f'문자열 {변수명}'
name = 'badger'
age = 22
print(f'나의 이름은 {name}살입니다')
print(f'나의 나이는 {age}살입니다')
print(f'{name}의 나이는 {age}살입니다')
print(f'{name}는 내년이면 {age+1}살입니다')

## input() # --> 값들은 모두 문자열로 인식
name = input('put the name: ')
print(f'Input was {name}')

age = input('put the age: ')
print(f'Input was {age}')

number1 = input('Insert first number: ')
number2 = input('Insert second number: ')
print(f'First number: {number1}')
print(f'Second number: {number2}')
print(f'If we add both number: {number1 + number2}') # input은 무조건 str으로 받는다!!

 # 정수(int)로 값을 구하고 싶다면?
number3 = int(input('첫번째 숫자를 입력하세요 : '))
number4 = int(input('두번째 숫자를 입력하세요 : '))
print(f'첫번째 숫자 : {number3}') # 첫번째 숫자 : 10
print(f'두번째 숫자 : {number4}') # 두번째 숫자 : 20
print(f'두 숫자를 더하면?? : {number3 + number4}') # 30
print(type(number3), type(number4)) # <class 'int'> <class 'int'>

# float으로 받고 싶다? 그럼 float(input('첫번째 숫자를 입력하세요 : '))

