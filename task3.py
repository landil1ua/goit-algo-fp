import heapq

def dijkstra(graph, start):
    """
    Алгоритм Дейкстри для знаходження найкоротших шляхів у зваженому графі.
    Використовує бінарну купу (heapq) для оптимізації вибору вершин.
    """
    # Ініціалізація відстаней до всіх вершин як нескінченність
    distances = {node: float('infinity') for node in graph}
    # Відстань до початкової вершини дорівнює 0
    distances[start] = 0

    # Пріоритетна черга (min-heap) для зберігання пар (відстань, вершина)
    # Починаємо з початкової вершини
    priority_queue = [(0, start)]

    while priority_queue:
        # Витягуємо вершину з найменшою відстанню
        current_distance, current_node = heapq.heappop(priority_queue)

        # Якщо поточна відстань більша за вже знайдену найкоротшу, пропускаємо
        if current_distance > distances[current_node]:
            continue

        # Перевіряємо всіх сусідів поточної вершини
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            # Якщо знайдено коротший шлях до сусіда
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                # Додаємо сусіда в чергу з новою відстанню
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances

if __name__ == "__main__":
    # Приклад графа у вигляді словника суміжності
    graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'C': 2, 'D': 5},
        'C': {'A': 4, 'B': 2, 'D': 1},
        'D': {'B': 5, 'C': 1}
    }

    start_node = 'A'
    shortest_paths = dijkstra(graph, start_node)

    print(f"Найкоротші шляхи від вершини {start_node}:")
    for node, distance in shortest_paths.items():
        print(f"До вершини {node}: {distance}")
