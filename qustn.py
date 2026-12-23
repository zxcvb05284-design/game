class Parents():
    def __init__(self): #파이썬은 생성자만 있음->가비지 컬렉터 때문에
        self.a = 0
        self.b = 1
    def add(self):
        return self.a + self.b

a = Parents()

print(a.a)
print(a.b)
print(a.add())

class Child(Parents):
    pass

b = Child()
print(b.add())
print(b.a)
print(b.b)

class Child1(Parents):
    def __init__(self):
        super().__init__() #부모의 생성자를 전부 가져옴
        self.c = 2 #자식 변수가 추가됨

c = Child1()
print(c.a)
print(c.b)
print(c.c)

#클래스가 상속 받을 때 변수 함수 상속 -> 변수나 함수를 바꿀 수 있음
#함수를 바꾸는 것 - 오버라이딩(똑같은 함수 이름을 재정의 해버림)
#super()는 오버라이딩 할 때 변수를 그대로 들고 옴

class Parent():
    def __init__(self, name): #생성자 초기화 함수 변수에 클래스가 들어갈 때 변수에 값을 세팅함
        self.name = name
    def print_(self):
        print(self.name)

a = Parent("박승휘") #안에 들어가는 파라미터는 __init__에 들어가는 파라미터
#name = '박승휘' self.name = name = '박승휘'
print(a.name)
print(a.print_())

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name) #부모의 생성자 name을 가져와 씀
        self.age = age
        #self.name

    def print_(self):
        print(self.name, self.age)

b = Child('백지헌', '24')
#self.name = '박지헌'
#self.age = '24'
print(b.print_())

type('ㅁㄴㅇㄹ1245ㅁㄴㅇ')

def fun1(a):
    result = 0 #숫자 더한거를 저장하는 변수
    if type(a) != str:
        print('문자형이 아닙니다.') #예외 처리 - 문자형 아닌것에 대해서

    for i in a:
        try:
            result += int(i)
        except ValueError: #에러 상황을 지정해서 예외처리 가능
            pass
    return result

print(fun1('1234'))
print(fun1('ㅁㄴㅇㄹ1245ㅁㄴㅇ'))

try:   
    print('나누기 전')
    4 / 0
    print('나누기 후')
except ZeroDivisionError:
    print('0으로 나눌 수 없습니다.')
finally:  #에러가 나는 안나든 실행하는 구문
    print("마참ㄴㅐ!!")


try:
    age = int(input("나이를입력하세요"))
    #여기서 나올 수 있는 에러는 int로 변환하면서 생기는 에러
except: #에러시 여기를 탐
    print("숫자를입력하세요")
else: #에러가 없을시 여기를 탐
    if age < 30:
        print("영크크")
    else:
        print("늙크크")  