from rbac import check_permission, ROLES, USERS                  # 판정 함수와 역할 · 사용자 정보를 불러온다
from access_log import LOG                                       # access_log.py 의 기록 리스트를 불러온다

allowed = 0                                                      # 허용 건수
denied = 0                                                       # 거부 건수
counts = {}                                                      # "사용자 허용" · "사용자 거부" → 건수
used = {}                                                        # 역할 → 실제로 쓴 권한 리스트

# 단계 1 재판정: 기록을 하나씩 다시 판정하며 건수와 쓴 권한 모으기
for log_id, time, user, resource, action in LOG:                 # 기록을 하나씩 꺼낸다
    is_allowed, reason = check_permission(user, resource, action)  # 판정한다
    if is_allowed:                                               # 허용이면
        allowed += 1                                             # 전체 허용 1 늘림
        count_key = user + " 허용"                              # "seoyeon 허용"
        old_count = counts.get(count_key, 0)                     # 지금까지 센 수
        counts[count_key] = old_count + 1                        # 1 늘려 다시 적음
        role = USERS[user]["role"]                               # 이 사용자의 역할
        if role not in used:                                     # 역할이 처음이면
            used[role] = []                                      # 빈 리스트부터
        used[role].append(f"{resource}:{action}")                # 쓴 권한을 추가
    else:                                                        # 거부면
        denied += 1                                              # 전체 거부 1 늘림
        print("[거부]", log_id, time, user, resource, action, "-", reason)  # 거부 줄 출력
        count_key = user + " 거부"                               # "seoyeon 거부"
        old_count = counts.get(count_key, 0)                     # 지금까지 센 수
        counts[count_key] = old_count + 1                        # 1 늘려 다시 적음

print("허용", allowed, "거부", denied)                            # 전체 건수
print(counts)                                                     # 사용자별 건수

# 단계 2 미사용 점검: 쓰이지 않은 권한 출력하기
for role, role_permissions in ROLES.items():                      # 역할과 권한 리스트를 하나씩
    for permission in role_permissions:                           # 그 역할의 권한을 하나씩
        if permission not in used.get(role, []):                  # 실제로 쓰이지 않았으면
            print("쓰이지 않음", role, permission)                 # 출력