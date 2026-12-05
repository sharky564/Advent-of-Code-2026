from utils import run_solver, dprint

TEST_INPUT1 = r'''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???'''
TEST_INPUT2 = r'''rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r'''
TEST_OUTPUT1 = 16
TEST_OUTPUT2 = 16

def process_data(d: list[str]):
    return d

@run_solver("Part 1", submit_result=True, benchmark=True, tests=[(TEST_INPUT1, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    data = process_data(d)
    t = 0
    for b in data:
        n = len(b)
        for k in range(1, n + 1):
            for i in range(k, n):
                c = b[i]
                if c == '?':
                    continue
                j = i - k
                while j >= 0 and b[j] == '?':
                    j -= k
                if j >= 0 and b[j] != c:
                    break
            else:
                t += k
                break
    return t



@run_solver("Part 2", submit_result=True, benchmark=True, tests=[(TEST_INPUT2, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    data = process_data(d)
    total = 0
    b = ''.join(data)
    n = len(b)
    for k in range(1, n + 1):
        for i in range(k, n):
            c = b[i]
            if c == '?':
                continue
            j = i - k
            while j >= 0 and b[j] == '?':
                j -= k
            if j >= 0 and b[j] != c:
                break
        else:
            return k

if __name__ == '__main__':
    part1()
    part2()