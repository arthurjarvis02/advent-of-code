A = [int(a) for a in open("resources/day01.txt").readlines()]
B = sorted(set(A), key=A.count)
print(f"part 1 = {B[-1] * B[-2] * B[-3]}, part 2 = {B[0] * B[1] * B[2]}")