import matplotlib.pyplot as plt
import numpy as np

def draw_pythagoras_tree(ax, x, y, length, angle, level):
    """
    Рекурсивна функція для малювання дерева Піфагора.
    """
    if level == 0:
        return

    # Розрахунок координат кінця гілки
    x_end = x + length * np.cos(angle)
    y_end = y + length * np.sin(angle)

    # Малювання лінії (гілки)
    # Товщина лінії залежить від рівня рекурсії для кращої візуалізації
    ax.plot([x, x_end], [y, y_end], color='green', lw=max(1, level * 0.5))

    # Довжина нових гілок зменшується на sqrt(2)/2
    new_length = length * np.sqrt(2) / 2

    # Рекурсивний виклик для лівої гілки (поворот на 45 градусів вліво)
    draw_pythagoras_tree(ax, x_end, y_end, new_length, angle + np.pi / 4, level - 1)

    # Рекурсивний виклик для правої гілки (поворот на 45 градусів вправо)
    draw_pythagoras_tree(ax, x_end, y_end, new_length, angle - np.pi / 4, level - 1)

def main():
    try:
        # Отримуємо рівень рекурсії від користувача
        level_input = input("Введіть рівень рекурсії (наприклад, 8): ")
        if not level_input:
            level = 8 # Значення за замовчуванням
        else:
            level = int(level_input)
    except ValueError:
        print("Будь ласка, введіть ціле число.")
        return

    # Налаштування графічного вікна
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_aspect('equal')
    ax.axis('off') # Прибираємо осі
    ax.set_title(f"Дерево Піфагора (Рівень {level})")

    # Початковий виклик функції малювання
    # Починаємо з точки (0, 0), довжина стовбура 100, кут 90 градусів (вгору)
    draw_pythagoras_tree(ax, 0, 0, 100, np.pi / 2, level)

    print("Відображення графіка...")
    plt.show()
    print("Графік побудовано")

if __name__ == "__main__":
    main()
