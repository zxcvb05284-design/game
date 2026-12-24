#캐릭터 관련된 것을 모아둠
from charic.input_log import log_record_error


def ini_read(name): #007
    try: #시도
        with open(f"charic/{name}.ini", 'r', encoding = 'utf-8') as f: #010
            damage = f.readlines() #리스트 
            damage = [int(i) for i in damage]
        return damage
    except FileNotFoundError as e: #예외 - ini 파일이 없어도 안정적으로 돌아가게 예외처리를 함 #012
        log_record_error(e)
        with open(f"charic/{name}.ini", 'w', encoding = 'utf-8') as f:
            for i in range(4):
                f.write('0\n')

        return [0, 0, 0, 0]


class Interface(): #인터페이스 밑에 함수 명을 똑같이 써서 함수 이름을 정의해서 상속시킴
    #008
    def __init__(self):
        self.damagelist = None
    def _1st_skill(self):
        pass
    def _2nd_skill(self):
        pass
    def _3rd_skill(self): #009
        pass
    def _4th_skill(self):
        pass


class DemonAvenger(Interface): #005 
    def __init__(self):
        self.damagelist = ini_read("DemonAvenger") 
    def _1st_skill(self):
        for i in range(2):
            print(f"데미지{self.damagelist[0]}") #007
    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지{self.damagelist[1]}") #007
    def _3rd_skill(self): #009
        for i in range(5):
            print(f"데미지{self.damagelist[2]}") #007
    def _4th_skill(self):
            for i in range(7):
                print(f"데미지{self.damagelist[3]}")

class Lete(Interface):
    def __init__(self):
        self.damagelist = ini_read("Lete")
    def _1st_skill(self):
        for i in range(2):
            print(f"데미지{self.damagelist[0]}") #007
    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지{self.damagelist[1]}") #007
    def _3rd_skill(self): #009
        for i in range(5):
            print(f"데미지{self.damagelist[2]}") #007
    def _4th_skill(self):
        for i in range(7):
            print(f"데미지{self.damagelist[3]}") #014

class Len(Interface): #010
    def __init__(self):
        self.damagelist = ini_read("Len")
    def _1st_skill(self):
        for i in range(2):
            print(f"데미지{self.damagelist[0]}") 
    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지{self.damagelist[1]}") 
    def _3rd_skill(self): #009
        for i in range(5):
            print(f"데미지{self.damagelist[2]}") 
    def _4th_skill(self):
        for i in range(7):
            print(f"데미지{self.damagelist[3]}") #014


class Ark(Interface): #013
    def __init__(self):
        self.damagelist = ini_read("Ark")
    def _1st_skill(self):
        for i in range(2):
            print(f"데미지{self.damagelist[0]}") 
    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지{self.damagelist[1]}") 
    def _3rd_skill(self): #009
        for i in range(5):
            print(f"데미지{self.damagelist[2]}") 
    def _4th_skill(self):
        for i in range(7):
            print(f"데미지{self.damagelist[3]}") #014
    