import random


# 생성한 로또 번호와 업앤다운 기록을 저장합니다.
lotto_history = []
ranking = []


def lotto_sort(lotto):
    """로또 번호를 오름차순으로 정렬하고 출력합니다."""
    lotto.sort()
    print(lotto)


def update_ranking(nickname, attempt):
    """기존 닉네임은 최고 기록으로 갱신하고, 새 닉네임은 추가합니다."""
    for player in ranking:
        if player[0] == nickname:
            if attempt < player[1]:
                player[1] = attempt
            return

    ranking.append([nickname, attempt])


def difficulty_select_message(number):
    """난이도 번호에 맞는 이름, 안내 문구, 제한 횟수를 반환합니다."""
    if number == 1:
        return "쉬움", "시도 횟수 제한이 없습니다.", 0
    elif number == 2:
        return "중간", "최대 10회까지 시도할 수 있습니다.", 10
    elif number == 3:
        return "어려움", "최대 5회까지 시도할 수 있습니다.", 5

    return None


def difficulty_select():
    """난이도를 입력받아 안내하고 최대 시도 횟수를 반환합니다."""
    print("난이도를 선택해주세요!")
    print("1. 쉬움 - 횟수 제한 없음")
    print("2. 중간 - 10회 제한")
    print("3. 어려움 - 5회 제한")

    difficulty = int(input())
    result = difficulty_select_message(difficulty)

    if result is None:
        print("올바르지 않은 난이도입니다!")
        return None

    difficulty_name, message, max_attempt = result
    print(f"{difficulty_name} 난이도를 선택하셨습니다!")
    print(message)
    return max_attempt


def play_up_down():
    """업앤다운 게임을 진행하고 성공한 기록을 저장합니다."""
    print("****** 숫자 UP & DOWN 게임에 오신걸 환영합니다! ******")
    print()

    # 난이도에 따라 최대 시도 횟수를 정합니다. 0은 무제한입니다.
    max_attempt = difficulty_select()
    if max_attempt is None:
        return

    print()
    nickname = input("닉네임을 입력해주세요! ")
    answer = random.randint(1, 100)
    attempt = 0

    print()
    print("1부터 100 사이의 숫자를 입력해주세요!")

    while True:
        # 제한 횟수를 모두 사용했는지 먼저 확인합니다.
        if max_attempt != 0 and attempt >= max_attempt:
            print("시도 횟수를 모두 사용하셨습니다!")
            print(f"정답은 {answer} 이었습니다!")
            break

        guess = int(input())
        attempt += 1

        if guess > answer:
            print("더 작은 수를 입력하세요!")
        elif guess < answer:
            print("더 큰 수를 입력하세요!")
        else:
            print("정답입니다! ", end="")
            print(f"{attempt}번 만에 맞추셨습니다!")
            update_ranking(nickname, attempt)
            break


def show_up_down_ranking():
    """랭킹을 시도 횟수와 이름 순서로 정렬하여 출력합니다."""
    if len(ranking) == 0:
        print("랭킹 기록이 존재하지 않습니다!")
        print()
        return

    # 시도 횟수가 적은 순서, 같은 횟수면 이름 순서로 정렬합니다.
    ranking.sort(key=lambda player: (player[1], player[0]))

    print("****** UP & DOWN 랭킹 ******")
    print()
    for rank, player in enumerate(ranking, start=1):
        print(f"{rank}위 : {player[0]} - {player[1]}회")
    print()


def up_down_menu():
    """업앤다운 게임과 랭킹 메뉴를 실행합니다."""
    while True:
        print("1. UP & DOWN 게임하기 / 2. UP & DOWN 랭킹보기 / 3. 메인 메뉴로")
        menu_number = int(input())
        print()

        if menu_number == 1:
            play_up_down()
        elif menu_number == 2:
            show_up_down_ranking()
        elif menu_number == 3:
            print("메인 메뉴로 이동합니다!")
            print()
            break
        else:
            print("올바르지 않은 번호입니다! 다시 입력하세요.")
            print()


def lotto_freemode():
    """중복되지 않는 로또 번호 6개를 자동으로 생성합니다."""
    lotto = []

    while len(lotto) < 6:
        number = random.randint(1, 45)
        if number not in lotto:
            lotto.append(number)

    lotto_sort(lotto)

    print("추천 번호는 ", end="")
    for number in lotto:
        print(number, end=" ")
    print("입니다!")
    print()

    lotto_history.append(lotto)


def lotto_selectmode():
    """직접 번호를 입력하고 0을 입력하면 나머지를 자동으로 채웁니다."""
    lotto = []

    while len(lotto) < 6:
        print()
        print("원하시는 번호를 입력해주세요!")
        print("(모두 자동으로 입력하고 싶으시면 0을 눌러주세요!)")
        want_number = int(input())

        if want_number == 0:
            # 사용자가 입력한 번호를 제외하고 나머지를 자동으로 채웁니다.
            while len(lotto) < 6:
                number = random.randint(1, 45)
                if number not in lotto:
                    lotto.append(number)
            break

        if 1 <= want_number <= 45:
            if want_number in lotto:
                print("이미 입력한 숫자입니다! 다른 숫자를 입력해주세요!")
            else:
                lotto.append(want_number)
                print(f"지금까지 {len(lotto)}개 입력하셨습니다!")
        else:
            print("올바르지 않은 숫자입니다! 다시 입력하세요!")

    lotto_sort(lotto)
    lotto_history.append(lotto)


def lotto_extraction():
    """로또 자동 추출, 수동 추출, 메뉴 이동을 처리합니다."""
    print("****** 로또 번호 추출기에 오신걸 환영합니다! ******")

    while True:
        print("1. 자동 추출 / 2. 수동 추출 (반자동 가능) / 3. 메뉴로 돌아가기")
        menu_number = int(input())
        print()

        if menu_number == 1:
            lotto_freemode()
        elif menu_number == 2:
            lotto_selectmode()
        elif menu_number == 3:
            print("메인 메뉴로 이동합니다!")
            print()
            break
        else:
            print("올바르지 않은 번호입니다! 다시 입력하세요.")
            print()


def lotto_record():
    """생성한 로또 번호 이력을 출력합니다."""
    if len(lotto_history) == 0:
        print("로또 번호 이력이 존재하지 않습니다!")
        print()
        return

    print("****** 로또 번호 이력 ******")
    print()
    for round_number, lotto in enumerate(lotto_history, start=1):
        print(f"{round_number}회차 번호 : ", end="")
        for number in lotto:
            print(number, end=" ")
        print()
    print()


def lotto_menu():
    """로또 번호 추출과 로또 이력 메뉴를 실행합니다."""
    while True:
        print("1. 로또 번호 추출 / 2. 로또 이력 보기 / 3. 메인 메뉴")
        menu_number = int(input())
        print()

        if menu_number == 1:
            lotto_extraction()
        elif menu_number == 2:
            lotto_record()
        elif menu_number == 3:
            print("메인 메뉴로 이동합니다!")
            print()
            break
        else:
            print("올바르지 않은 번호입니다! 다시 입력하세요.")
            print()


def main():
    """프로그램의 메인 메뉴를 반복 실행합니다."""
    print("메뉴를 선택해주세요!")

    while True:
        print("1. UP & DOWN / 2. 로또 / 3. 게임종료")
        menu_number = int(input())
        print()

        if menu_number == 1:
            up_down_menu()
        elif menu_number == 2:
            lotto_menu()
        elif menu_number == 3:
            print("게임을 종료합니다.")
            break
        else:
            print("올바르지 않은 번호입니다!")


# 이 파일을 직접 실행할 때만 게임을 시작합니다.
if __name__ == "__main__":
    main()
