a, b = map(int, input().split())
c, d = map(int, input().split())

print(
    "Either"
    if (a + c - b - d) == 0
    else "Hanyang Univ."
    if (a + c - b - d) < 0
    else "Yongdap"
)
