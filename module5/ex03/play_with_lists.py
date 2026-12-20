#!/usr/bin/env python3
numbers = [2, 8, 9, 48, 8, 22, -12, 2]
new_numbers = []
for num in numbers:
    if num > 5:
        new_numbers.append(num + 2)

result = set(new_numbers)
print(numbers)
print(result)