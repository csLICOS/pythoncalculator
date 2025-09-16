print("1) Сложение")
print("2) Вычитание")
print("3) Умножение")
print("4) Деление")
print("5) Целочисленное деление")
print("6) Остаток от деления")
print("7) Возведение в степень")
try:
    kl = int(input('Введите цифру действия: '))
    if kl == 1:
        i = int(input('Введите первое число: '))
        h = int(input('Введите второе число: '))
        answer = i + h
        print(answer)
    elif kl == 2:
        i = int(input('Введите первое число: '))
        h = int(input('Введите второе число: '))
        answer = i - h
        print(answer)
    elif kl == 3:
        i = int(input('Введите первое число: '))
        h = int(input('Введите второе число: '))
        answer = i * h
        print(answer)
    elif kl == 4:
        i = int(input('Введите первое число: '))
        h = int(input('Введите второе число: '))
        if h == 0:
            print('На 0 делить нельзя')
        else:
            answer = i / h
            print(answer)
    elif kl == 5:
        i = int(input('Введите первое число: '))
        h = int(input('Введите второе число: '))
        if h == 0:
            print('На 0 делить нельзя')
        else:
            answer = i // h
            print(answer)
    elif kl == 6:
        i = int(input('Введите первое число: '))
        h = int(input('Введите второе число: '))
        if h == 0:
            print('На 0 делить нельзя')
        else:
            answer = i % h
            print(answer)
    elif kl == 7:
        i = int(input('Введите первое число: '))
        h = int(input('Введите второе число: '))
        answer = i ** h
        print(answer)
except ValueError:
    print('произошла ошибка')