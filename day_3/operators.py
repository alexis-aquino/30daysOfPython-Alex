age = 24
height = 5.11
complex_number = 5 + 9j

base = float(input("Enter the base of the triangle: "))
height_tri = float(input("Enter the height of the triangle: "))

area = 0.5 * base * height_tri

print(f"The area of the tringle is {area}")


length = float(input("Enter length: "))
width = float(input("Enter width: "))
rect_area = length * width
rect_perimeter = 2 * (length + width)

radius = float(input("Enter radius: "))
pi = 3.14
circle_area = pi * radius**2
circumference = 2 * pi * radius

print(f"This is the area{area}")


slope_8 = 2
y_intercept_8 = -2
x_intercept_8 = 1


x1, y1, x2, y2 = 2, 2, 6, 10
slope_9 = (y2 - y1) / (x2 - x1)
distance = ((x2 - x1)**2 + (y2 - y1)**2)**0.5


print(slope_8 == slope_9)

x = -3
y = x**2 + 6*x + 9


len_python = len('python')
len_dragon = len('dragon')
print(len_python != len_dragon)
print('on' in 'python' and 'on' in 'dragon')
print('jargon' in "I hope this course is not full of jargon.")
print(not ('on' in 'python' and 'on' in 'dragon'))


py_val = str(float(len('python')))


num = int(input("Enter number: "))
is_even = num % 2 == 0

print(7 // 3 == int(2.7))
print(type('10') == type(10))
print(int(float('9.8')) == 10)


hours = float(input("Enter hours: "))
rate = float(input("Enter rate per hour: "))
print(f"Weekly earning is {hours * rate}")

max_year = 100
convert_to_seconds = 60 * 60 * 24 * 365
seconds_to_live = int(input("Enter your age: "))

if seconds_to_live < 0 or seconds_to_live > 100:
    print("Invalid input")
else:
    seconds_to_live *= convert_to_seconds
    print(f"This is how many seconds to live you have: {seconds_to_live}")

for i in range(1, 6):
    print(i, 1, i, i**2, i**3)

    