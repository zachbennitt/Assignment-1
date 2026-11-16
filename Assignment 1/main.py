# Assignment 1
# Assignment 1 folder
# external files N/A
# external files your program creates N/A
# Zachary Bennitt, Pavan Boda
# emails
# CPSC_60500_Sec1
# 11/15/26
# program checks for near misses from power n and k value input from user
# Google and Youtube for theorem explanations

# get user input
print("enter power n from 3 through 11: ")
n = int(input())
print("enter the maximum value k greater than 10: ")
k = int(input())

# input validation
while n <= 2 or n >= 12:
    print("invalid n, enter power 3 through 11: ")
    n = int(input())

while k <= 10:
    print("invalid k, enter power 3 through 11: ")
    k = int(input())

# initialize smallest relative miss
smallest_rel_miss = float("inf")

# for loop to find all possible x and y combinations
for x in range(10, k + 1):
    for y in range(10, k + 1):

        total = x**n + y**n

        z = int(total ** (1 / n))

        # lower and upper possible misses
        lower_miss = total - z**n
        upper_miss = (z + 1)**n - total

        # smaller miss of the two
        if lower_miss <= upper_miss:
            miss = lower_miss
        else:
            miss = upper_miss

        rel_miss = miss / total

        # current smallest miss check
        if rel_miss < smallest_rel_miss:
            smallest_rel_miss = rel_miss

            print("current smallest miss is:")
            print("x =", x)
            print("y =", y)
            print("z =", z if lower_miss <= upper_miss else z + 1)
            print("actual miss =", miss)
            print("relative miss =", rel_miss)
            print("relative miss percent =", rel_miss * 100)

print("final smallest miss is:")
print("smallest relative miss =", smallest_rel_miss)
print("smallest relative miss percent =", smallest_rel_miss * 100)

input("press enter to pause")