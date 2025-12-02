
#1-misol
roy = [12, 34, 56, 67, 22]
print(roy)

natija = list(map(lambda x: x * x, roy))
print(natija)

#2-misol
roy = ['tom', 'bob', 'alex']

natija = list(map(lambda x: x.upper(), roy))
print(natija)

#3-misol
roy = [12, 4, 5, 7, 89, 10]
print(roy)

natija = list(map(lambda x: x * 2, roy))
print(natija)

#4-misol
roy = ['Aziza', 'Shirin', 'Shohruza']
print(roy)

natija = list(map(lambda x: len(x), roy))
print(natija)

#5-misol
roy1 = [12, 34, 56, 78, 45]
roy2 = [23, 76, 98, 32, 90]
print(roy1)
print(roy2)

natija = list(map(lambda x, y: x + y, roy1, roy2))
print(natija)
