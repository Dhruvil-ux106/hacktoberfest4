t = int(input())
for _ in range(t):
    n = int(input())
    A = list(map(int, input().split()))
    present = [False] * 102  
    for x in A:
        if 0 <= x <= 101:
            present[x] = True
    mex = 0
    while present[mex]:
        mex += 1
    print(mex)
