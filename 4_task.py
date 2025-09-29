import string
import random
def gen_pass(upper,lower,spec_symb,numbers):
    alph = ''
    passw = ''
    p = 0
    print('Здравствуйте, это генератор случайных паролей, чтобы мы сгенерировали вам пароль ответьте на несколько вопросов:')
    upp = str(input('Нужны ли вам буквы верхнего регистра в пароле? '))
    if upp == 'да':
        passw += random.choice(upper)
        alph += upper
    low = str(input('Отлично! Нужны ли вам буквы нижнего регистра в пароле? '))
    if low == 'да':
        passw+=random.choice(lower)
        alph+=lower
    spec = str(input('Отлично! Нужны ли вам специальные символы в пароле? '))
    if spec == 'да':
        passw+=random.choice(spec_symb)
        alph +=spec_symb
    num = str(input('Отлично! Нужны ли вам цифры в пароле? '))
    if num == 'да':
        passw+=random.choice(numbers)
        alph+=numbers
    while p!=1:
        try:
            e = int(input('Сколько символов в пароле вы хотите? '))
            p = 1
        except ValueError:
            print('Пароль не может быть такой длинны')
    passw+=''.join(random.choice(alph) for _ in range(e-len(passw)))
    return str(passw)
upper = string.ascii_uppercase
lower = string.ascii_lowercase
spec_symb = '!@#$%^&*'
numbers = '1234567890'
print(gen_pass(upper,lower,spec_symb,numbers))
