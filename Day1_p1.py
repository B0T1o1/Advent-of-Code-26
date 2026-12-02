nums = list(map(int, input().split("\n")))

dnums = {}
for num in nums:
  dnums[num] = dnums.get(num,0) + 1
  des = [k for k, v in sorted(dnums.items(), key=lambda item: item[1],reverse =True )]
print(des[0]*des[1]*des[2])