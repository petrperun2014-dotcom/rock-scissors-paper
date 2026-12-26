import random
count = 0
for number in range(10):

    player = int(input("Сделайте ход 1 - камень,2 - ножницы,3 - бумага: ")) 
    if player == 1:
        print("ваш ход:камень")
    elif player == 2:
        print("ваш ход:ножницы")
    elif player == 3:
        print("ваш ход:бумага")
    comp = random.randint(1,3)
    if comp == 1:
        print("ход компа:камень")
    elif comp == 2:
        print("ход компа:ножницы")
    elif comp == 3:
        print("ход компа:бумага")

    if player == 1 and comp == 3:
        print("поражение")
    elif player == 2 and comp == 1:
        print("поражение")
    elif player == 3 and comp == 2:
        print("поражение")
    elif player == 1 and comp == 2:
        print("победа")
        count+= 1
    elif player == 2 and comp == 3:
        print("победа")
        count+= 1
    elif player == 3 and comp == 1:
        print("победа")
        count+= 1
    elif player == comp:
        print("ничья")
    print(count)
    if count == 3:
        print("вы победили 3 раза!")
        break
    
