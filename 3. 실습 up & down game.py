# 1.메뉴

#
# 1번누르면 업앤다운 게임 시작됩니다.
# 1번 누를때 모드 선택 1.1 - 로또번호추출기 1.2 - 업앤다운
# 2번누르면 랭킹보기 / 1번 과거이력, 2번 랭킹보기 분할
# 3번누르면 게임종료
# 업앤다운 게임 시도횟수, 난이도 (쉬움, 중간, 어려움)
# 기준? 쉬움의 정도는 어떻게 바라볼 것인가?
# 난이도 스스로 기획

import random

eryuk = []
ranking = []

print("메뉴를 선택해주세요!")

while True:
    print("1. 게임 모드 선택 / 2. 랭킹 or 이력 보기 / 3. 게임종료")
    menunum = int(input())
    print()

    # 게임 모드
    if menunum == 1:

        print("게임 모드를 선택해주세요! 1. 로또 번호 추출기 / 2. 숫자 up down 게임하기 / 3. 메인 메뉴로")
        modeselect = int(input())

        # 로또 번호 추출기
        if modeselect == 1:
            print()
            print("****** 로또 번호 추출기에 오신걸 환영합니다! ******")

            while True:
                print()
                print("모드를 선택해주세요!")
                print(">> 1. 자동 추출 / 2. 수동 추출 (반자동 가능) / 3. 메뉴로 돌아가기")

                lottonum = int(input())

                # 자동 추출
                if lottonum == 1:
                    lotto = []

                    while len(lotto) < 6:
                        x = random.randint(1, 45)

                        if x not in lotto:
                            lotto.append(x)

                    lotto.sort()

                    print("추천 번호는 ", end="")

                    for i in range(6):
                        print(lotto[i], end=" ")

                    print("입니다!")
                    print()

                    eryuk.append(lotto)

                    continue

                # 수동 / 반자동 추출
                elif lottonum == 2:
                    lotto = []

                    while len(lotto) < 6:
                        print()
                        print("원하시는 번호를 입력해주세요!")
                        print("(모두 자동으로 입력하고 싶으시면 0을 눌러주세요!)")
                        wantnum = int(input())

                        if wantnum >= 1 and wantnum <= 45:

                            if wantnum not in lotto:
                                lotto.append(wantnum)

                                print(f"지금까지 {len(lotto)}개 입력하셨습니다! 다음 번호를 입력해주세요!")
                                print("(나머지는 자동으로 입력하고 싶으시면 0을 눌러주세요!)")
                                print()

                            elif wantnum in lotto:
                                print("이미 입력한 숫자입니다! 다른 숫자를 입력해주세요!")

                            lotto.sort()
                            print(lotto)

                        elif wantnum == 0:

                            while len(lotto) < 6:
                                x = random.randint(1, 45)

                                if x not in lotto:
                                    lotto.append(x)

                            lotto.sort()
                            print(lotto)

                        else:
                            print("올바르지 않은 숫자입니다! 다시 입력하세요!")
                            continue

                        if len(lotto) == 6:
                            eryuk.append(lotto)

                # 로또 메뉴에서 나가기
                elif lottonum == 3:
                    break

                else:
                    print("올바르지 않은 메뉴입니다!")
                    print()

        # UP & DOWN 게임
        if modeselect == 2:
            print()
            print("****** 숫자 up down 게임에 오신걸 환영합니다! ******")

            print("닉네임을 입력해주세요!")
            nickname = input()

            randomnum = random.randint(1, 100)

            attempt = 0
            print(randomnum)
            print("숫자를 입력해주세요!")

            while True:

                guessnum = int(input())

                if guessnum < randomnum:
                    print("더 큰 수를 입력하세요!")
                    attempt += 1

                elif guessnum > randomnum:
                    print("더 작은 수를 입력하세요!")
                    attempt += 1

                elif guessnum == randomnum:
                    attempt += 1
                    print("정답입니다!")

                    # 랭킹에 아무도 없을 경우
                    if len(ranking) == 0:
                        ranking.append([nickname, attempt])

                    else:
                        found = False

                        # 기존 닉네임 검색
                        for i in range(len(ranking)):

                            if ranking[i][0] == nickname:
                                found = True

                                # 기존 기록보다 좋은 기록이면 갱신
                                if attempt < ranking[i][1]:
                                    ranking[i][1] = attempt

                        # 기존 닉네임이 없으면 새로 추가
                        if found == False:
                            ranking.append([nickname, attempt])

                    print(f"{attempt}번 만에 정답을 맞췄습니다!")
                    break

        # 메인 메뉴로
        if modeselect == 3:
            print("메인 메뉴로 이동합니다")
            print()
            continue

    # 랭킹 / 이력 보기
    elif menunum == 2:

        print("원하시는 번호를 입력하세요!")
        print("1. up & down 랭킹 확인 / 2. 로또 번호 이력 확인")

        ranknum = int(input())

        # UP & DOWN 랭킹
        if ranknum == 1:

            if len(ranking) == 0:
                print("랭킹 기록이 존재하지 않아 메인 메뉴로 돌아갑니다!")
                print()
                continue

            # 시도 횟수 → 이름 순으로 정렬
            for i in range(len(ranking)):

                for j in range(i + 1, len(ranking)):

                    # 시도 횟수가 더 많으면 자리 교체
                    if ranking[i][1] > ranking[j][1]:
                        ranking[i], ranking[j] = ranking[j], ranking[i]

                    # 시도 횟수가 같으면 이름순으로 정렬
                    elif ranking[i][1] == ranking[j][1]:

                        if ranking[i][0] > ranking[j][0]:
                            ranking[i], ranking[j] = ranking[j], ranking[i]

            print()
            print("****** UP & DOWN 랭킹 ******")

            for i in range(len(ranking)):
                print(f"{i + 1}위 : {ranking[i][0]} - {ranking[i][1]}회")

            print()
            print("메뉴 화면으로 돌아갑니다!")
            print()

        # 로또 번호 이력
        elif ranknum == 2:

            print()

            if len(eryuk) == 0:
                print("이력이 존재하지 않아 메인 메뉴로 돌아갑니다!")
                print()
                continue

            print("로또 번호 이력에 오신걸 환영합니다")

            for i, v in enumerate(eryuk):

                print(f"{i + 1}회차 당첨번호 : ", end="")

                for j in range(6):
                    print(eryuk[i][j], end=" ")

                print()

            print()
            print("메뉴 화면으로 돌아갑니다!")
            print()

        else:
            print("올바르지 않은 번호입니다! 다시 입력하세요.")
            print()

    # 프로그램 종료
    elif menunum == 3:
        print("로그아웃 합니다.")
        break

    # 잘못된 메인 메뉴 입력
    else:
        print("오류입니다! 다시 입력하세요!")
        print()
        continue
