def count_occurrences(phrase: str, letter: str) -> int:
    if len(phrase)==0 or len(letter)==0 or len(letter)>1:
        return 0
    return phrase.lower().count(letter.lower())



assert count_occurrences("letter","t")== 2


assert count_occurrences("abc","a")==1
assert count_occurrences("abc","d")== 0
assert count_occurrences("ABC","a")== 1
assert count_occurrences("","a")== 0
assert count_occurrences("abc","")== 0
assert count_occurrences("a!a?","!")== 1
assert count_occurrences("aaa","aa")== 0