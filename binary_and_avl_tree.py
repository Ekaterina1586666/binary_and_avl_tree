from collections import deque


# Узел бинарного дерева (с поддержкой высоты для AVL-дерева)
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


# 01. Класс BinaryTree (бинарное дерево поиска: вставка и поиск)
class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, key) -> None:
        """Вставка нового элемента в бинарное дерево поиска."""
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    def search(self, key) -> bool:
        """Поиск элемента в дереве. Возвращает True, если найден, иначе False."""
        return self._search(self.root, key) is not None

    def _search(self, node, key):
        if node is None or node.key == key:
            return node
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)


# 02. Обход бинарного дерева в ширину (Breadth-First Search, BFS)
def bfs(tree: BinaryTree) -> list:
    if tree.root is None:
        return []

    result = []
    queue = deque([tree.root])

    while queue:
        current = queue.popleft()
        result.append(current.key)
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)

    return result


# 03. Три функции для обхода бинарного дерева в глубину (Depth-First Search, DFS)
def preorder(node) -> list:
    """Прямой обход: Корень -> Левое поддерево -> Правое поддерево."""
    if node is None:
        return []
    return [node.key] + preorder(node.left) + preorder(node.right)


def inorder(node) -> list:
    """Симметричный обход: Левое поддерево -> Корень -> Правое поддерево."""
    if node is None:
        return []
    return inorder(node.left) + [node.key] + inorder(node.right)


def postorder(node) -> list:
    """Обратный обход: Левое поддерево -> Правое поддерево -> Корень."""
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.key]


# 04. Класс AVLTree, наследующий BinaryTree с балансировкой при вставке
class AVLTree(BinaryTree):
    def _get_height(self, node) -> int:
        return node.height if node else 0

    def _get_balance(self, node) -> int:
        if not node:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)

    def left_rotate(self, z):
        """Малый левый поворот вокруг узла z."""
        y = z.right
        T2 = y.left

        y.left = z
        z.right = T2

        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))

        return y

    def right_rotate(self, z):
        """Малый правый поворот вокруг узла z."""
        y = z.left
        T3 = y.right

        y.right = z
        z.left = T3

        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))

        return y

    def rebalance(self, node, key):
        """Проверка баланс-фактора и выполнение нужных поворотов."""
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        balance = self._get_balance(node)

        # Left Left (LL)
        if balance > 1 and key < node.left.key:
            return self.right_rotate(node)

        # Right Right (RR)
        if balance < -1 and key > node.right.key:
            return self.left_rotate(node)

        # Left Right (LR)
        if balance > 1 and key > node.left.key:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # Right Left (RL)
        if balance < -1 and key < node.right.key:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node

        return self.rebalance(node, key)


if __name__ == "__main__":
    print("=== 01. Тестирование BinaryTree (вставка и поиск) ===")
    bt = BinaryTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    for v in values:
        bt.insert(v)

    print("Вставленные элементы:", values)
    print("Поиск 40:", bt.search(40))
    print("Поиск 99:", bt.search(99), "\n")

    print("=== 02 и 03. Обходы дерева (BFS и DFS) ===")
    print("BFS (в ширину):           ", bfs(bt))
    print("DFS Preorder (прямой):    ", preorder(bt.root))
    print("DFS Inorder (симметричный):", inorder(bt.root))
    print("DFS Postorder (обратный): ", postorder(bt.root), "\n")

    print("=== 04. Тестирование AVLTree (балансировка при вставке) ===")
    avl = AVLTree()
    # Вставляем элементы по возрастанию: обычное дерево выродилось бы в линию,
    # но AVL-дерево автоматически сбалансируется с помощью поворотов
    sorted_values = [10, 20, 30, 40, 50, 25]
    for v in sorted_values:
        avl.insert(v)

    print("Вставлены элементы:", sorted_values)
    print("Новый корень AVL-дерева после балансировки:", avl.root.key)
    print("Высота сбалансированного дерева:", avl.root.height)
    print("Обход BFS по уровням AVL-дерева:", bfs(avl))
    print("Симметричный обход (Inorder):", inorder(avl.root))
