# cwiczenie7_8_generatory.py
def licz_do_trzech():
    yield 1
    yield 2
    yield 3

def fibonacci(limit):
    a, b = 0, 1
    for _ in range(limit):
        yield a
        a, b = b, a + b

print("--- Licz do trzech ---")
gen = licz_do_trzech()
for liczba in gen:
    print(liczba)

print("--- Fibonacci ---")
for liczba in fibonacci(10):
    print(liczba)