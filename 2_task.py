#функция
def check_winners(scores,student_score):
    top = []
    all = scores
    for i in range(3):
        top.append(max(all))
        all.remove(max(all))
    if student_score in top:
        return('Вы в тройке победителей!')
    else:
        return('Вы не попали в тройку победителей')
#ввод переменных
scores = [12,34,23,54,76,43,27,71,97,22,11,33]
student_score = int(input('Введите ваш результат: '))

#выполнение кода
print(check_winners(scores,student_score))