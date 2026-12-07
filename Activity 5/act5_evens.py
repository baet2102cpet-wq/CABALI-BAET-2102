# MYRON V. CABALI
# BAET 2102
# EVEN NUMBERS FILTER

numbers = [14, 5, 8, 17, 23, 30, 42, 19, 10, 13]
even_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print("Original list:", numbers)
print("Even numbers:", even_numbers)
