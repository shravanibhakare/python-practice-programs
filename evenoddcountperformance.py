import time

def CountOddEven_3(l):
    oddcount = evenCount = 0
    for n in l:
        if n & 1:
            oddcount += 1
        else:
            evenCount += 1
    return [oddcount, evenCount]

def countOddEven_1(l):
    even = odd = 0
    for n in l:
        if n % 2 == 0:
            even += 1
        else:
            odd += 1
    return [odd, even]

def countOddEven_2(l):
    even_count = odd_count = 0
    for n in l:
        even_count += n % 2 == 0
        odd_count += n % 2 == 1
    return [odd_count, even_count]

li = [23, 34, 45, 54, 77, 66]

n = 100000

start_time1 = time.time()
for i in range(n):
    result = countOddEven_1(li)
print(result)
end_time1 = time.time()

start_time2 = time.time()
for i in range(n):
    result = countOddEven_2(li)
print(result)
end_time2 = time.time()

start_time3 = time.time()
for i in range(n):
    result = CountOddEven_3(li)
print(result)
end_time3 = time.time()

diffn1 = end_time1 - start_time1
diffn2 = end_time2 - start_time2
diffn3 = end_time3 - start_time3

if diffn1 > diffn2 and diffn1 > diffn3:
    print("Approach 1 takes more time")
elif diffn2 > diffn1 and diffn2 > diffn3:
    print("Approach 2 takes more time")
else:
    print("Approach 3 takes more time")

