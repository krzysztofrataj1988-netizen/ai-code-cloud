def silnia(n):
    if n < 0:
        raise ValueError("Silnia nie jest zdefiniowana dla liczb ujemnych.")
    wynik = 1
    for i in range(2, n + 1):
        wynik *= i
    return wynik