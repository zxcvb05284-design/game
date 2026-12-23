import logging #011
from pathlib import Path

# main.py와 같은 폴더에 로그 파일 생성
logging.basicConfig(
    filename=Path(__file__).with_name("input.log"),
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s | %(message)s", #정규 표현식으로 쓰는 문자열
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)

def log_input(category, value):
    # 한 줄에 입력값 하나씩 기록
    logging.info("%s: %r", category, value)

def log_record_error(i):
    with open(f"input.log", 'a', encoding = 'utf-8') as f:
        f.write(f"오류 발생: {i}\n")