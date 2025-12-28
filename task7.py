import random
import matplotlib.pyplot as plt

def simulate_dice_rolls(num_rolls):
    """
    Симулює кидання двох кубиків num_rolls разів.
    Повертає словник з кількістю появ кожної суми.
    """
    sums_count = {i: 0 for i in range(2, 13)}

    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        sums_count[total] += 1

    return sums_count

def calculate_probabilities(sums_count, num_rolls):
    """
    Обчислює ймовірності для кожної суми.
    """
    probabilities = {k: v / num_rolls for k, v in sums_count.items()}
    return probabilities

def get_analytical_probabilities():
    """
    Повертає аналітичні ймовірності для сум двох кубиків.
    """
    # Загальна кількість комбінацій 6 * 6 = 36
    total_combinations = 36
    # Кількість способів отримати кожну суму
    ways = {
        2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6,
        8: 5, 9: 4, 10: 3, 11: 2, 12: 1
    }

    return {k: v / total_combinations for k, v in ways.items()}

def main():
    num_rolls = 1000000
    print(f"Симуляція {num_rolls} кидків кубиків...")

    sums_count = simulate_dice_rolls(num_rolls)
    mc_probs = calculate_probabilities(sums_count, num_rolls)
    analytical_probs = get_analytical_probabilities()

    print(f"{'Сума':<5} | {'Monte Carlo':<15} | {'Analytical':<15} | {'Різниця':<15}")
    print("-" * 55)

    for s in range(2, 13):
        mc = mc_probs[s]
        an = analytical_probs[s]
        diff = abs(mc - an)
        print(f"{s:<5} | {mc:<15.4%} | {an:<15.4%} | {diff:<15.4%}")

    # Візуалізація
    sums = list(range(2, 13))
    mc_values = [mc_probs[s] for s in sums]
    an_values = [analytical_probs[s] for s in sums]

    plt.figure(figsize=(10, 6))
    plt.bar([x - 0.2 for x in sums], mc_values, width=0.4, label='Monte Carlo', align='center')
    plt.bar([x + 0.2 for x in sums], an_values, width=0.4, label='Analytical', align='center')
    plt.xlabel('Сума')
    plt.ylabel('Ймовірність')
    plt.title('Ймовірності сум при киданні двох кубиків')
    plt.xticks(sums)
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()
    print("Графік побудовано")

if __name__ == "__main__":
    main()
