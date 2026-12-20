for num in range(2, 101):
    is_prime_num = True

    for i in range(2, num):
        if num % i == 0:
            is_prime_num = False
            break

    if is_prime_num:
        print(num)
