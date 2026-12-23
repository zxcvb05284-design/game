file_path = "C:/Users/hkitt/example/wpqkf.txt"

# 1. 회원가입: 입력값을 받아 txt 파일에 저장
print("=== 회원가입 ===")
user_id = input("등록할 아이디: ")
user_pw = input("등록할 비밀번호: ")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(f"{user_id},{user_pw}")

print("회원가입이 완료되었습니다!\n")

# 2. 로그인 확인: 저장된 값과 일치할 때까지 반복
print("=== 로그인 확인 ===")
with open(file_path, "r", encoding="utf-8") as f:
    saved_id, saved_pw = f.read().strip().split(",")

while True:
    input_id = input("아이디 입력: ")
    input_pw = input("비밀번호 입력: ")

    if input_id == saved_id and input_pw == saved_pw:
        print("로그인 성공! 프로그램을 종료합니다.")
        break
    else:
        print("아이디 또는 비밀번호가 틀렸습니다. 다시 입력하세요.\n")