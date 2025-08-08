from hanspell import spell_checker

sentences = [
    "동포를 만족스러운 나가다.",
    "다니는 부위가 돈보다.",
    "소의 남남끼리 꿈 넣었다.",
    "질문을 적은 종이.",
    "남아 충격 반에 풀다."
]

# Kiểm tra lỗi và chọn câu có ít lỗi nhất
errors = [spell_checker.check(s).errors for s in sentences]
min_errors = min(errors)
best_sentence_index = errors.index(min_errors) + 1  # +1 để tính theo thứ tự 1, 2, 3...
print(best_sentence_index)