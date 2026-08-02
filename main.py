import array as arr

li = arr.array("i", [4, 2, 0, 3, 2, 5])
li2 = []

for i in range(0, len(li)):
    rightmax = max(li[i:])
    leftmax = max(li[:i + 1])
    waterlevel = min(leftmax, rightmax)
    watertrap = waterlevel - li[i]
    li2.append(watertrap)

print(li2)
print(sum(li2))