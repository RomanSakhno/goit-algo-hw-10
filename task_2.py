import random
import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi

# Функція
def f(x):
    return x ** 2


# Межі інтегрування
a = 0
b = 2

# Кількість випадкових точок
N = 100000

# Максимальне значення функції на проміжку
y_max = f(b)

# Лічильник точок під графіком
inside = 0

# Координати точок для візуалізації
x_inside = []
y_inside = []

x_outside = []
y_outside = []


# Метод Монте-Карло
for _ in range(N):

    # Випадкове x та y
    x = random.uniform(a, b)
    y = random.uniform(0, y_max)

    # Перевірка чи точка під графіком
    if y <= f(x):
        inside += 1
        x_inside.append(x)
        y_inside.append(y)
    else:
        x_outside.append(x)
        y_outside.append(y)


# Площа прямокутника
rectangle_area = (b - a) * y_max

# Оцінка інтеграла
monte_carlo_integral = (inside / N) * rectangle_area


# Перевірка через quad
quad_result, error = spi.quad(f, a, b)


# Виведення результатів
print(f"Метод Монте-Карло: {monte_carlo_integral}")
print(f"quad: {quad_result}")
print(f"Абсолютна помилка: {abs(monte_carlo_integral - quad_result)}")


# Побудова графіка
x = np.linspace(a, b, 400)
y = f(x)

fig, ax = plt.subplots(figsize=(8, 5))

# Графік функції
ax.plot(x, y, 'r', linewidth=2, label='f(x) = x^2')

# Точки
ax.scatter(x_inside, y_inside, s=1, alpha=0.5, label='Під графіком')
ax.scatter(x_outside, y_outside, s=1, alpha=0.5, label='Над графіком')

# Межі
ax.set_xlim([a, b])
ax.set_ylim([0, y_max])

ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.set_title('Метод Монте-Карло для інтеграла f(x)=x^2')

plt.legend()
plt.grid()
plt.show()