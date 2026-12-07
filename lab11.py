# Задание 1
numbers1=[1,-2,3,-4,5,-6]
numbers2=[-1,2,-3,4,-5,6]

count1=len(list(filter(lambda x:x<0,numbers1)))
count2=len(list(filter(lambda x:x<0,numbers2)))

print("Количество отрицательных элементов в первом списке:",count1)
print("Количество отрицательных элементов во втором списке:",count2)


# Задание 2
square=lambda r:3.14*r**2

radius=5

print("Площадь круга:",square(radius))


# Задание 3
words=[" Иван "," Петр "," Александр "," Мария "]

new_words=list(map(lambda x:x.strip(),words))

print(new_words)


# Задание 4
words=["дом","машина","кот","компьютер","стол","окно"]

even_words=list(filter(lambda x:len(x)%2==0,words))

print(even_words)


# Задание 5
people=[("Иван",25),("Петр",20),("Александр",30)]

sorted_people=sorted(people,key=lambda x:x[1])

print(sorted_people)


# Задание 6
words=["арбуз","кот","машина","дом","компьютер"]

sorted_words=sorted(words,key=lambda x:len(x))

print(sorted_words)


# Задание 7
data=[(3,"Борис"),(1,"Анна"),(2,"Виктор"),(1,"Иван")]

sorted_data=sorted(data,key=lambda x:(x[0],x[1]))

print(sorted_data)


# Задание 8
numbers=[1.23456,2.34567,3.45678,4.56789,5.67891]

rounded_numbers=list(map(lambda x:round(x,3),numbers))

print(rounded_numbers)


# Задание 9
students=[
 {"name":"Иван","score":85},
 {"name":"Петр","score":92},
 {"name":"Александр","score":78},
 {"name":"Мария","score":95}
]

scores=list(map(lambda x:x["score"],students))

print(scores)


# Задание 10
measurements=[
 (3,15.7),
 (1,12.5),
 (4,18.2),
 (2,14.3),
 (5,11.8)
]

sorted_by_time=sorted(measurements,key=lambda x:x[0])
sorted_by_value=sorted(measurements,key=lambda x:x[1])

print("Сортировка по времени:",sorted_by_time)
print("Сортировка по значению:",sorted_by_value)


# Задание 11
numbers=[10,15,20,30,45,50,60,75,90,100]

result=list(filter(lambda x:x%3==0 and x%5==0,numbers))

print(result)


# Задание 12
words=["банан","кот","арбуз","дом","собака","лес","море"]

sorted_words=sorted(words,key=lambda x:(len(x),x))

print(sorted_words)


# Задание 13
celsius=[0,10,20,30,40,50]

fahrenheit=list(map(lambda c:(c*9/5)+32,celsius))

print("Температура в градусах Цельсия:",celsius)
print("Температура в градусах Фаренгейта:",fahrenheit)
