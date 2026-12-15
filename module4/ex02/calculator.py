#!/usr/bin/env python3


def fmt(n):
    return int(n) if n.is_integer() else n


a = float(input("Give me the first number: "))
b = float(input("Give me the second number: "))

print("Thank you!")
print(f"{fmt(a)} + {fmt(b)} = {fmt(a + b)}")
print(f"{fmt(a)} - {fmt(b)} = {fmt(a - b)}")
if b != 0:
    print(f"{fmt(a)} / {fmt(b)} = {fmt(a / b)}")
else:
    print(f"{fmt(a)} / {fmt(b)} = undefined")
print(f"{fmt(a)} * {fmt(b)} = {fmt(a * b)}")
