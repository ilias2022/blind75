import heapq, bisect

people = [("a",1),("b",2),("c",3)]
print(people)
print("sorted",end=" ")
print(sorted(people, key=lambda p: (-p[1], p[0])))


