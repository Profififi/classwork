#импорт библиотек
import string
import types

#ввод переменных
eng_let = string.ascii_lowercase
ru_let = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'

#функция шифровки
def chesar(input:str,int:int):
    a = [i for i in input]
    for i in range(len(a)):
        #шифровка если символ русский
         if ru_let.find(a[i])!= -1:
             for j in range(len(ru_let)):
                 if a[i]==ru_let[j]:
                     if j+int<=len(ru_let)-1:
                         a[i] = ru_let[j+int]
                         print(a)
                         break
                     else:
                         a[i] = ru_let[j+int-len(ru_let)]
                         print(a)
                         break
                     
        #шифровка если символ английский             
         elif eng_let.find(a[i])!= -1:
             for j in range(len(eng_let)):
                 if a[i]==eng_let[j]:
                     if j+int<=len(eng_let)-1:
                         a[i] = eng_let[j+int]
                         print(a)
                         break
                     else:
                         a[i] = eng_let[j+int-len(eng_let)]
                         print(a)
                         break
        #если символ и не русский и не английский он заменяется на пробел
         else: a[i] = ' '
         
    #возврат ответа    
    return ''.join(i for i in a)

#функция дешифровки
def chesar_de(input:str,int:int):
    a = [i for i in input]
    for i in range(len(a)):
        #дешифровка если символ русский
         if ru_let.find(a[i])!= -1:
             for j in range(len(ru_let)):
                 if a[i]==ru_let[j]:
                     if j-int<=0:
                         a[i] = ru_let[j-int]
                         break
                     else:
                         a[i] = ru_let[j-int+len(ru_let)]
                         break
                     
        #дешифровка если символ анлийский
         elif eng_let.find(a[i])!= -1:
             for j in range(len(eng_let)):
                 if a[i]==eng_let[j]:
                     if j-int>=0:
                         a[i] = eng_let[j-int]
                         break
                     else:
                         a[i] = eng_let[j-int+len(eng_let)]
                         break
        #если символ и не русский и не английский он заменяется на пробел
         else: a[i] = ' '
    #возврат ответа
    return ''.join(i for i in a)

#ввод от пользователя
inp_main = str(input('Вы хотите зашифровать текст или расшифровать?: ').lower())
inp_str = str(input('Введите строку: ')).lower()
inp_int = int(input('Введите сдвиг: '))

#вывод ответа
if inp_main == 'зашифровать':
    print(f'Шифровка текста: {chesar(inp_str,inp_int)}')
elif inp_main == 'расшифровать':
    print(f'Расщифровка текста:{chesar_de(inp_str,inp_int)}')

