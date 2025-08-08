a = int(input('Yoshingizni kiriting: '))
n = int(input('Odam sonini kiriting: '))

# 12 yoshli boladan 3 ta yoki undan kam kelsa ularga tekin
# undan kop kelsa kishi boshida 10 mingdan
# O'smirlar 3 ta yoki undan kop kelsa skidka atmen

if a < 12:
    if n <= 3:
        print('Sizga tekin')
    else:
        print('mulajirni chiqar')
elif a >= 12 and a < 18:
    print('Sizga 20% skidkada')
elif a >= 18 and a < 37:
    print('Sizdan 20 ming so\'m boladi')
else:
    print('bore!')
