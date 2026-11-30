import json                                                      # 사용자 파일을 읽는 데 쓴다
from datetime import datetime                                    # 지금 시각을 만드는 데 쓴다
# 판정 함수 · 예외 리스트 · 시각 형식을 불러온다
from exception_policy import find_exception, EXCEPTIONS, TIME_FORMAT

NOW = datetime.strptime("2026-10-22 14:00", TIME_FORMAT)         # 오늘 실습의 지금 시각(고정)

CHECKS = [                                                       # 단계 1 에서 판정할 (사용자, "자원:행위") 리스트
    ("seoyeon", "SETTLE:QUERY"),                                 # 오늘 18시까지 예외
    ("junho", "SALES:CHANGE"),                                   # 10/20 에 끝난 예외
    ("dami", "SALES:QUERY"),                                     # 퇴사자에게 남은 예외
    ("batch-night", "SALES:QUERY"),                              # 다음 날 아침까지 예외
    ("gaeun", "SETTLE:QUERY"),                                   # 오늘 12시에 끝난 예외
    ("seoyeon", "ACCOUNT:CHANGE"),                               # 예외가 없는 권한
]

print("--- 단계 1: 판정 - 지금 유효한 예외가 있나")                 # 단계 1 시작을 알리는 줄
for user, permission in CHECKS:                                  # 하나씩 꺼낸다
    # 사용자 권한 -> (결과, 번호) 를 출력한다
    print(user, permission, "->", find_exception(user, permission, NOW))

with open("config/users.json", encoding="utf-8") as users_file:           # 실습 1-1에서 만든 사용자 파일을 연다
    USERS = json.load(users_file)                                         # 사용자 → 정보 딕셔너리로 읽는다

print("--- 단계 2: 점검 - 예외 리스트에서 회수할 것")                 # 단계 2 시작을 알리는 줄
for exception in EXCEPTIONS:                                           # 예외를 하나씩 꺼낸다
    user_info = USERS[exception["user"]]                               # 그 예외를 받은 사용자의 정보 딕셔너리를 꺼낸다
    expires = datetime.strptime(exception["expires"], TIME_FORMAT)     # 만료 시각을 시각으로 바꾼다
    if NOW >= expires:                                           # 이미 만료됐으면
        # 만료된 예외를 출력한다
        print(
            "[회수] 만료됨",
            exception["id"],
            exception["user"],
            exception["permission"],
            exception["expires"]
        )
    # 만료 전인데 재직 중이 아니면(`not` 은 참 · 거짓을 뒤집음)
    elif not user_info["employed"]:
        # 퇴사자의 예외를 출력한다
        print(
            "[회수] 퇴사자",
            exception["id"],
            exception["user"],
            exception["permission"],
            exception["expires"]
        )
    else:                                                        # 둘 다 아니면
        # 유지할 예외를 출력한다
        print(
            "[유지]",
            exception["id"],
            exception["user"],
            exception["permission"],
            exception["expires"]
        )