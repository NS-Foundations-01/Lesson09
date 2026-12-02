
from qosh import qoshish
from ayirish import ayirish

while True:
    print("""
========M E N U =======
1. qo'shish
2. ayirish
3. ko'paytirish
4. bo'lish
5. darajaga ko'tarish
6. qoldiqni aniqlash 
7. chiqish
""")


    menu = str(input("Menuni kiriting -> "))
    if menu == '1':
        qoshish()

    if menu == '2':
        ayirish()

