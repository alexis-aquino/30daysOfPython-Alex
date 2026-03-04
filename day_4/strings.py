challenge = ['Thirdy','Days','Of','Python']
concatenated_challenge = ' '.join(challenge)
print(concatenated_challenge)

coding = ['Coding','For','All']
concatenated_coding = ' '.join(coding)
print(concatenated_coding)

company = 'Coding For All'
print(company)
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize().title().swapcase())
print(company[0:6])
print(company.find('Coding'))
print(company.replace('Coding','Ice cream'))

python = 'Python for everyone'
print(python.replace('for everyone','for all'))
print(company.split())

big_7 = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(big_7.split(', '))

print(company[0])
print(len(company) - 1)
print(company[10])

python_everyone = 'Python For Everyone'
print(''.join([word[0] for word in python_everyone.split()]))
print(''.join([word[0] for word in company.split()]))

print(company.index('C'))
print(company.index('F'))
print('Coding For All People'.rfind('l'))

sentence = 'You cannot end a sentence with because because because is a conjunction'
print(sentence.find('because'))
print(sentence.rindex('because'))
print(sentence[31:52])

print(company.startswith('Coding'))
print(company.endswith('coding'))

spaced_string = '   Coding For All      '
print(spaced_string.strip())

print('30DaysOfPython'.isidentifier())
print('thirty_days_of_python'.isidentifier())

libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print('# '.join(libraries))

print("I am enjoying this challenge.\nI just wonder what is next.")
print("Name\tAge\tCountry\tCity\nAsabeneh\t250\tFinland\tHelsinki")

radius = 10
area = 3.14 * radius ** 2
print(f"The area of a circle with radius {radius} is {int(area)} meters square.")

a, b = 8, 6
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} % {b} = {a % b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} ** {b} = {a ** b}")