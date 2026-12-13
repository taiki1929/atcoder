N = int(input())

x = 0  # 合計点を表す変数
i = 0  # カウンタ変数

while i < N:
    a, b = input().split()
    x = int(a) + int(b)
    print(x)
    i += 1