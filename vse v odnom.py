import math

# Основной цикл выбора заданий
while True:
    z = input("Выберите задание: ")

    if z == "1":
        try:
            n = int(input("Введите количество городов (от 2 до 100): "))
            if not (2 <= n <= 100):
                raise ValueError("Количество городов должно быть от 2 до 100.")
            prices_input = input("Введите цены (через пробел): ").split()
            prices = list(map(int, prices_input))
        
            if len(prices) != n or any(price < 0 or price > 10**9 for price in prices):
                raise ValueError("Некорректные значения цен.")
        
            result = [-1] * n
            for i in range(n):
                for j in range(i+1, n):
                    if prices[j] < prices[i]:
                        result[i] = j
                        break
            print(' '.join(map(str, result)))
        except Exception as e:
            print(e)

    elif z == "2":
        a = []
        c = []
        while True:
            n = str(input())
            c.append(n)
            for i in n:
                if i ==" ":
                    d = n[len(i)+3::]
                    d = int(d)
                    a.append(d)
                    print("ok")
                else:
                    pass
            if n =="pop":
                if len(a) != 0:
                    a.pop(0)
                else:
                    print("У тебя в галаве пуста error")
            if n == "front":
                if len(a) != 0:
                    print(a[0])
                else:
                    print("У тебя в галаве пуста error")
            if n == "size":
                print(len(a))
            if n == "clear":
                print("Вы уверены?")
                s = str(input("Да или Нет"))
                if s == "Да":
                    a.clear()
                else:
                    continue
            if n == "exit":
                print("Пака")
                break
            else:
                continue
        print(f"Список символов:{a}")
        print("Список команд:")
        for i in c:
            print(i)
    elif z == "3":
        try:
            s = input("Введите коэффициенты уравнения: ").strip()
            a = list(map(float, s.split()))
        
            if len(a) == 1:
                r = [] if a[0] != 0 else [0]
            elif len(a) == 2:
                b, c = a
                r = [] if b == 0 and c != 0 else [-c / b] if b != 0 else [0]
            else:
                p, q, w = a
                d = q ** 2 - 4 * p * w
                if d > 0:
                    x1 = (-q + math.sqrt(d)) / (2 * p)
                    x2 = (-q - math.sqrt(d)) / (2 * p)
                    r = sorted([x1, x2])
                elif d == 0:
                    r = [-q / (2 * p)]
                else:
                    print("Реальных корней нет")
                    r = []
            print(r)
        except Exception as e:
            print(f"Ошибка: {e}")

    elif z == "4":
        try:
            n_deck = list(map(int, input("Введите карты первого игрока: ").split()))
            a_deck = list(map(int, input("Введите карты второго игрока: ").split()))
        
            if len(n_deck) != len(a_deck):
                raise ValueError("Количества карт игроков должны совпадать.")
        
            hod = 0
            max_hod = 100
            while len(n_deck) > 0 and len(a_deck) > 0 and hod < max_hod:
                n_card = n_deck.pop(0)
                a_card = a_deck.pop(0)
                if n_card > a_card:
                    n_deck.extend([n_card, a_card])
                else:
                    a_deck.extend([a_card, n_card])
                hod += 1
        
            if len(n_deck) == 0:
                print("second", hod)
            elif len(a_deck) == 0:
                print("first", hod)
            else:
                print("unknown", hod)
        except Exception as e:
            print(e)

    elif z == "5":  # Выход из программы
        print("Программа завершена.")
        break

    else:
        print("Такого задания нет.")