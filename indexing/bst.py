class BSTNode:
    def __init__(self, key):
        self.key = key
        self.positions = []
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key, position):
        self.root = self._insert(self.root, key, position)

    def _insert(self, node, key, position):
        if node is None:
            node = BSTNode(key)
            node.positions.append(position)
            return node

        if key == node.key:
            node.positions.append(position)
        elif key < node.key:
            node.left = self._insert(node.left, key, position)
        else:
            node.right = self._insert(node.right, key, position)

        return node

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return []
        if key == node.key:
            return node.positions
        elif key < node.key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)

    def display(self):
        if self.root is None:
            print("(Empty Tree)")
            return
        
        print(f"ROOT: {self.root.key}")
        self._display(self.root, "")

    def _display(self, node, prefix):
        children = []
        if node.left:
            children.append((node.left, "L"))
        if node.right:
            children.append((node.right, "R"))

        for i, (child, side) in enumerate(children):
            is_last = (i == len(children) - 1)
            connector = "└── " if is_last else "├── "
            
            print(f"{prefix}{connector}[{side}] {child.key}")
            
            new_prefix = prefix + ("    " if is_last else "│   ")
            self._display(child, new_prefix)
