items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

def greedy_algorithm(items, budget):
    """
    Жадібний алгоритм: вибирає страви з найбільшим співвідношенням калорій до вартості.
    """
    # Обчислюємо співвідношення калорій до вартості для кожної страви
    items_ratio = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        items_ratio.append((name, data["cost"], data["calories"], ratio))

    # Сортуємо за спаданням співвідношення
    items_ratio.sort(key=lambda x: x[3], reverse=True)

    total_calories = 0
    total_cost = 0
    chosen_items = []

    for item in items_ratio:
        if total_cost + item[1] <= budget:
            chosen_items.append(item[0])
            total_cost += item[1]
            total_calories += item[2]

    return chosen_items, total_calories, total_cost

def dynamic_programming(items, budget):
    """
    Динамічне програмування: знаходить оптимальний набір страв для максимізації калорійності (Задача про рюкзак).
    """
    item_names = list(items.keys())
    costs = [items[name]["cost"] for name in item_names]
    calories = [items[name]["calories"] for name in item_names]
    n = len(items)

    # Створюємо таблицю DP
    # dp[i][w] - максимальна калорійність для перших i предметів з бюджетом w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(budget + 1):
            if costs[i-1] <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w - costs[i-1]] + calories[i-1])
            else:
                dp[i][w] = dp[i-1][w]

    # Відновлення вибраних предметів
    chosen_items = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            chosen_items.append(item_names[i-1])
            w -= costs[i-1]

    return chosen_items, dp[n][budget]

if __name__ == "__main__":
    budget = 100

    print(f"Бюджет: {budget}")

    greedy_items, greedy_cal, greedy_cost = greedy_algorithm(items, budget)
    print(f"Жадібний алгоритм: {greedy_items}, Калорії: {greedy_cal}, Вартість: {greedy_cost}")

    dp_items, dp_cal = dynamic_programming(items, budget)
    # Вартість для DP можна порахувати окремо, але вона гарантовано <= budget
    dp_cost = sum(items[item]["cost"] for item in dp_items)
    print(f"Динамічне програмування: {dp_items}, Калорії: {dp_cal}, Вартість: {dp_cost}")
