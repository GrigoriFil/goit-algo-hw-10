import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi

def f(x):
    return x ** 2

a = 0
b = 2

# --- Метод Монте-Карло ---
N = 10000

x_rand = np.random.uniform(a, b, N)
y_rand = np.random.uniform(0, f(b), N)

under_curve = y_rand < f(x_rand)

rectangle_area = (b - a) * f(b)
monte_carlo_integral = rectangle_area * np.sum(under_curve) / N

print(f"Інтеграл (Монте-Карло): {monte_carlo_integral}")

# --- Перевірка аналітичним методом ---
result_quad, error = spi.quad(f, a, b)
print(f"Інтеграл (quad): {result_quad}")
print(f"Абсолютна помилка: {abs(monte_carlo_integral - result_quad)}")

# --- Візуалізація ---
x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()

ax.plot(x, y, 'r', linewidth=2, label='f(x)=x^2')

ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3, label='Area (Integral)')

# Відображення випадкових точок
# Зелені - під кривою, Сині - над кривою
ax.scatter(x_rand[under_curve], y_rand[under_curve], color='green', s=1, alpha=0.5, label='Points under curve')
ax.scatter(x_rand[~under_curve], y_rand[~under_curve], color='blue', s=1, alpha=0.5, label='Points above curve')

# Налаштування графіка
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title(f'Метод Монте-Карло: N={N}')
ax.legend()
plt.grid()
plt.show()