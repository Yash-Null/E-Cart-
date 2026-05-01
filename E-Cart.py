cart = []

while True:
    print('**********Welcome to E-Cafe************\n')
    print('1. Add menu ')
    print('2. View cart ')
    print('3. Remove Items ')
    print('4. Exit')
    print('\n************************************')
    u = int(input('enter the choose ::'))
    if u == 1:
        items = input('Enter the Choose:')
        cart.append(items)
    if u == 2:
        for i in cart:
            print(i)
    elif u == 3:
        rev = input('Do want to remove ::')
        cart.remove(rev)
        print('Item Removed')
    elif u == 4:
            print("GoodBye!!")
            break
    else:
        print("Wrong Choice")
