
total = 0
basic = 10
deluxe = 17
premium = 25
while True:
    user_input = input("Enter: ")

    if user_input == 'done':
        break

    elif user_input == 'basic':
        total += 10
        print(f'Price {basic}')
        print(f'Current price: {total}')
    elif user_input == 'deluxe':
        total += 17
        print(f'Price: {deluxe}')
        print(f'Current price: {total}')
    elif user_input == 'premium':
        total += 25
        print(f'Price: {premium}')
        print(f'Current price: {total}')
if total >= 45:
    total -= 6
print(f'Total price: {total}')