scores = [10, 20, 30, 40, 50]

#1 reverse
print("Reverse:", scores[::-1])

#reverse twic in 2 grps
k = 2
group_reverse = []
for i in range(0, len(scores), k):
    group_reverse += scores[i:i+k][::-1]
print("Group Reverse:", group_reverse)

# rotate by left once
print("Left Rotate by 1:", scores[1:] + scores[:1])

# roate by left n times
n = 2
print("Left Rotate by", n, ":", scores[n:] + scores[:n])

# leads in array
leaders = []
max_right = 0

for num in reversed(scores):
    if num > max_right:
        leaders.append(num)
        max_right = num

print("Leaders:", leaders[::-1])
