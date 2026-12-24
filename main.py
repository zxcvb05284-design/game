from charic.charic import * #전부 가져옴 #010
#import 부분에서 클래스나 함수를 가져올 수 있음
#charic.py에서 DemonAvenger, Lete, ini_read를 가져옴

from charic.input_log import log_input #011

from account import load_db, save_db, make_password, check_password


#000

db = load_db()

def register(): #015
    user_id = input("가입할 아이디 : ").strip() 
    if not user_id or user_id in db:
        print("비어 있거나 이미 사용 중인 아이디입니다.")
        return
    password = input("가입할 비밀번호 : ")
    if not password:
        print("비밀번호를 입력해주세요")
        return
    db[user_id] = make_password(password)
    save_db(db)
    print("회원가입 성공")

def account_menu(): #015
    while True:
        i = input("1.  로그인     2.  회원가입      0.  종료:  ")
        if i == '1':
            if login():
                return True
        elif i == '2':
            register()
        elif i == '0':
            return False
        else:
            print("다시 입력하세요.")
            


def login(): #004
    if not db:
        print("먼저 회원가입을 해주세요.")
        return False
    
    while True:
        user_id = input("아이디: (엔터 : 이전 메뉴):").strip()
        if not user_id:
            return False
        log_input("아이디", user_id) #011
        password = input("비밀번호: ")

        if user_id in db and check_password(password, db[user_id]):
            print("로그인 성공")
            log_input("로그인 결과", "성공")
            return True
        else:
            print("아이디 또는 비밀번호가 틀렸습니다.")
            log_input("로그인 결과", "실패")
            print("다시 입력해주세요.")



def choice():
    while True:   #006
        i = input("캐릭터를 선택해주세요")
        log_input("캐릭터 선택", i)   #011     
        if i == '데몬어벤져':
            return DemonAvenger()
        elif i == '레테':
            return Lete()
        elif i == '렌': #010
            return Len()
        elif i == '아크':
            return Ark() #013
        else:
            print("없는 캐릭터입니다.")
            print("다시 입력해주세요.")
        

def main(charic): #002

    print('입력을 해주세요') #001
    i = input()
    log_input("게임 명령", i)

    
    if i == '1':
        print("전진")
    elif i == '2':
        print("후진")
    elif i == '3':
        print("점프")
    elif i == '4':
        print('하단 점프')
    elif i == '5':
        print('공격')
    elif i == 'q': #005
        charic._1st_skill()
    elif i == 'w':
        charic._2nd_skill()
    elif i == 'e': #009
        charic._3rd_skill()
    elif i == 'r': #014
        charic._4th_skill()
    elif i == '0': #003
        return 0



if __name__ == '__main__': #002 실행 구문

    if not account_menu(): #004
        raise SystemExit 
    charic = choice()

    flag = True
    while flag:
        main_ = main(charic) #실행구문에 함수를 물려서 처음보는 코드를 함수를 추적하며 파악함 #005
        #다른 입력이면 main_ = None
        if main_ == 0:
            flag = False    
    print("게임을 종료합니다.") #003
