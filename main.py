def count(phrase: str, letter: str) -> int:
    count = 0
    for char in phrase:
        if char.lower() == letter.lower():
            count += 1
    return count


print(count('hello world', letter='h'))
count('hello world', letter='l')
