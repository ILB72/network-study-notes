from rbac import check_permission                                # 실습 1-2에서 만든 역할 판정 함수를 불러온다
from exception_policy import find_exception                      # 예외 판정 준비의 예외 판정 함수를 불러온다


def evaluate_access(user, resource, action, now):                # 사용자 · 자원 · 행위 · 지금 시각을 받는 함수
    """(허용 여부, 이유)를 리턴한다.
    역할 권한 → 유효한 예외 → 거부 순서로 보며, 임시 예외까지 포함해 요청을 판정할 때 쓴다.
    """
    # 1. 역할 판정을 먼저 하고 결과와 이유를 나눠 받는다
    is_allowed, reason = check_permission(user, resource, action)        # 역할 판정을 먼저 한다
    # 2. 역할로 허용되면 「역할 권한」으로 허용한다
    if is_allowed:                                                       # 역할로 허용되면
        return True, "역할 권한"                                   # 역할 권한으로 허용한다
    # 3. 사용자 자체가 거부 대상이면(없음 · 퇴사 · 역할이 없음) 예외를 보지 않고 그 이유로 거부한다
    if reason != "권한 없음":
        return False, reason

    # 4. 「권한 없음」일 때만 유효한 예외를 찾는다
    found, found_exception_id = find_exception(user, f"{resource}:{action}", now)   # 유효한 예외를 찾는다
    # 5. 예외가 있으면 예외 번호와 함께 허용한다
    if found:                                                    # 있으면
        return True, f"예외 {found_exception_id}번"                            # 예외 번호와 함께 허용한다
    # 6. 둘 다 없으면 거부한다
    return False, "권한 없음"                                      # 둘 다 없으면 거부한다