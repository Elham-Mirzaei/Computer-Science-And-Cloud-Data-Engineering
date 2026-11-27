memo = {
    0: 1,
    1: 1
}
def climbing_stairs(n, memo):
    if n in memo:
        return memo[n]
    else:
        memo[n] = climbing_stairs(n-1, memo) + climbing_stairs(n-2, memo)
        return memo[n]

def climbing_stairs_bottom_up(n):
    a=1     #way(0)
    b=1     #way(1)
    for i in range(n):
        a,b=b,a+b
    return a


climbing_stairs(30, memo)
print(memo)

climbing_stairs(40, memo)
print(len(memo))

print(climbing_stairs_bottom_up(0))
print(climbing_stairs_bottom_up(1))
print(climbing_stairs_bottom_up(2))
print(climbing_stairs_bottom_up(5))
print(climbing_stairs_bottom_up(40))