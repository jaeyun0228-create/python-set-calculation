
total_students = set(range(1, 31))

both_menu = set(range(1, 4))

sushi_students = both_menu | set(range(4, 19))

katsu_students = both_menu | set(range(19, 31))

# 집합 연산
either_menu = sushi_students | katsu_students
sushi_only = sushi_students - katsu_students
katsu_only = katsu_students - sushi_students
neither_menu = total_students - either_menu

# 금액 계산
SUSHI_PRICE = 10000
KATSU_PRICE = 8000

sushi_revenue = len(sushi_students) * SUSHI_PRICE
katsu_revenue = len(katsu_students) * KATSU_PRICE
total_revenue = sushi_revenue + katsu_revenue

# 결과 출력
print(f"스시를 먹는 학생 수: {len(sushi_students)}명 (스시만: {len(sushi_only)}명)")
print(f"돈카츠를 먹는 학생 수: {len(katsu_students)}명 (돈카츠만: {len(katsu_only)}명)")
print(f"둘 다 먹는 학생 수 (교집합): {len(both_menu)}명")
print(f"적어도 하나를 먹는 학생 수 (합집합): {len(either_menu)}명")
print(f"아무것도 안 먹는 학생 수: {len(neither_menu)}명")

print("-" * 40)

print(f"스시 매출: {sushi_revenue:,}원")
print(f"돈카츠 매출: {katsu_revenue:,}원")
print(f"총 매출: {total_revenue:,}원")
