import sys


input = open(sys.argv[1], "r", encoding="utf-8").read().strip()
lines = iter(input.split("\n"))
seed = next(lines).lstrip("Seed: ")
start = int(next(lines).lstrip("Password start: "))
length = int(next(lines).lstrip("Password length: "))
print(seed, start, length)


def extend(seed, string, step):
    to_add = string[step-1:step*2-1]
    return string + to_add[::-1]

step = 0
string = seed
while len(string) < start+length-1:
    string = extend(seed, string, step)
    step += 1

password = string[start-1:start-1+length]
print(f"Password part 1: {password}")


letters = dict(zip(map(str, range(0, 5)), "abcde"))
def letter_at(seed, n):
    l = len(seed)
    if n not in letters:
        if n < l:
            letters[n] = seed[n]

        else:
            step = 0
            pos = n-l
            while pos >= 0:
                step += 1
                pos -= step
            letters[n] = letter_at(seed, step-pos-2)

    return letters[n]

start_bis = 100000000000000+start
password_bis = "".join([letter_at(seed, i) for i in range(start_bis-1, start_bis+length-1)])
print(f"Password part 2: {password_bis}")
