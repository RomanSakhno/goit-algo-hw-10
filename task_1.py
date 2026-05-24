import time

# Набір доступних монет
COINS = [50, 25, 10, 5, 2, 1]


# Жадібний алгоритм
def find_coins_greedy(amount):
    result = {}

    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count

    return result


# Динамічне програмування
def find_min_coins(amount):
    # Масив для збереження мінімальної кількості монет
    dp = [float('inf')] * (amount + 1)

    # Для відновлення монет
    coin_used = [0] * (amount + 1)

    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in COINS:
            if coin <= i:
                if dp[i - coin] + 1 < dp[i]:
                    dp[i] = dp[i - coin] + 1
                    coin_used[i] = coin

    # Відновлення результату
    result = {}
    current_amount = amount

    while current_amount > 0:
        coin = coin_used[current_amount]

        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1

        current_amount -= coin

    return result


# Тестування
amount = 333333333

print("Жадібний алгоритм:")
print(find_coins_greedy(amount))

print("\nДинамічне програмування:")
print(find_min_coins(amount))


# Порівняння швидкості
large_amount = 333333333

start = time.time()
find_coins_greedy(large_amount)
greedy_time = time.time() - start

start = time.time()
find_min_coins(large_amount)
dp_time = time.time() - start

print(f"\nЧас жадібного алгоритму: {greedy_time:.6f} сек")
print(f"Час динамічного програмування: {dp_time:.6f} сек")

# Жадібний алгоритм:
# {50: 6666666, 25: 1, 5: 1, 2: 1, 1: 1}

# Динамічне програмування:
# {50: 6666666, 25: 1, 5: 1, 2: 1, 1: 1}

# Час жадібного алгоритму: 0.000000 сек
# Час динамічного програмування: 97.461579 сек
