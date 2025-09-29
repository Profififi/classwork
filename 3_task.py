def print_pack_report(int:int):
    if int%5==0 and int%3==0:
        print(f'{int} расфасуем по 3 или по 5')
    elif int%5==0 and int%3!=0:
        print(f'{int} расфасуем по 5')
    elif int%5!=0 and int%3==0:
        print(f'{int} расфасуем по 3')
    else:
        print(f'{int} не заказываем')
a = int(input('Введите количество пирожных: '))
print_pack_report(a)