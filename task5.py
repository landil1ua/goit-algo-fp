import uuid
import networkx as nx
import matplotlib.pyplot as plt
import collections

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root, title="Binary Tree"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()
    print(f"Графік '{title}' побудовано")

def generate_color(index, total):
    """
    Генерує колір від темного до світлого (#1296F0 до #FFFFFF).
    """
    base_color = (18, 150, 240) # RGB для #1296F0

    # Розраховуємо коефіцієнт освітлення
    if total > 1:
        factor = index / (total - 1)
    else:
        factor = 0

    r = int(base_color[0] + (255 - base_color[0]) * factor)
    g = int(base_color[1] + (255 - base_color[1]) * factor)
    b = int(base_color[2] + (255 - base_color[2]) * factor)

    return f"#{r:02x}{g:02x}{b:02x}"

def bfs_traversal(root):
    """
    Обхід в ширину (BFS) з використанням черги.
    Повертає список відвіданих вузлів.
    """
    if not root:
        return []

    queue = collections.deque([root])
    visited = []

    while queue:
        node = queue.popleft()
        visited.append(node)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return visited

def dfs_traversal(root):
    """
    Обхід в глибину (DFS) з використанням стеку.
    Повертає список відвіданих вузлів.
    """
    if not root:
        return []

    stack = [root]
    visited = []

    while stack:
        node = stack.pop()
        visited.append(node)

        # Додаємо правий вузол першим, щоб лівий оброблявся раніше (LIFO)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return visited

def update_colors(nodes):
    """
    Оновлює кольори вузлів на основі порядку їх відвідування.
    """
    total_nodes = len(nodes)
    for i, node in enumerate(nodes):
        node.color = generate_color(i, total_nodes)

def build_heap_tree(heap_array, index=0):
    if index >= len(heap_array):
        return None
    node = Node(heap_array[index])
    node.left = build_heap_tree(heap_array, 2 * index + 1)
    node.right = build_heap_tree(heap_array, 2 * index + 2)
    return node

if __name__ == "__main__":
    # Створення дерева (використовуємо купу для прикладу)
    heap_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
    root = build_heap_tree(heap_array)

    # Візуалізація BFS
    # Створюємо копію дерева або просто скидаємо кольори (тут просто оновлюємо)
    bfs_nodes = bfs_traversal(root)
    update_colors(bfs_nodes)
    draw_tree(root, "BFS Traversal")

    # Відновлюємо кольори для DFS (або створюємо нове дерево)
    root_dfs = build_heap_tree(heap_array)
    dfs_nodes = dfs_traversal(root_dfs)
    update_colors(dfs_nodes)
    draw_tree(root_dfs, "DFS Traversal")
