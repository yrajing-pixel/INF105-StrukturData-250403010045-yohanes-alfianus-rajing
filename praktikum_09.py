"""Implementasi Binary Tree kustom, traversal DFS/BFS, dan rekonstruksi pohon."""

from custom_queue import LinkedQueue


class TreeNode:
    """Representasi simpul tunggal pada Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree kustom dari nol."""

    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    def get_height(self, node):
        """Menghitung tinggi pohon berdasarkan jumlah edge terpanjang.

        Pohon kosong memiliki tinggi -1; pohon hanya root memiliki tinggi 0.
        """
        if node is None:
            return -1
        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)
        return 1 + max(left_height, right_height)

    def count_nodes(self, node):
        """Menghitung jumlah total simpul (node) dalam pohon."""
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def count_leaves(self, node):
        """Menghitung jumlah simpul daun (leaf node tanpa anak)."""
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaves(node.left) + self.count_leaves(node.right)

    def preorder_traversal(self, node, result=None):
        """Penelusuran NLR (Node -> Left -> Right)."""
        if result is None:
            result = []
        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)
        return result

    def inorder_traversal(self, node, result=None):
        """Penelusuran LNR (Left -> Node -> Right)."""
        if result is None:
            result = []
        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)
        return result

    def postorder_traversal(self, node, result=None):
        """Penelusuran LRN (Left -> Right -> Node)."""
        if result is None:
            result = []
        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)
        return result

    def level_order_traversal(self):
        """Penelusuran BFS (level demi level) menggunakan LinkedQueue kustom."""
        if self.root is None:
            return []
        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)
            if current.left is not None:
                queue.enqueue(current.left)
            if current.right is not None:
                queue.enqueue(current.right)

        return result


def calculate_total_size(node):
    """Menghitung total ukuran direktori (dalam KB) dengan Post-Order (LRN).

    Setiap simpul direpresentasikan sebagai tuple (nama_item, ukuran_kb).
    """
    if node is None:
        return 0
    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)
    _, current_size = node.data
    return left_size + right_size + current_size


def build_tree_from_traversal(preorder_list, inorder_list):
    """Merekonstruksi Binary Tree dari urutan Pre-Order dan In-Order."""
    if not preorder_list or not inorder_list:
        return None

    root_val = preorder_list[0]
    root = TreeNode(root_val)

    mid_idx = inorder_list.index(root_val)

    root.left = build_tree_from_traversal(
        preorder_list[1 : mid_idx + 1],
        inorder_list[:mid_idx],
    )
    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1 :],
        inorder_list[mid_idx + 1 :],
    )

    return root


if __name__ == "__main__":
    # Tugas 1: Membangun pohon struktur utama
    #       [A]
    #      /   \
    #    [B]   [C]
    #   /  \     \
    # [D]  [E]   [F]
    tree = BinaryTree("A")
    tree.root.left = TreeNode("B")
    tree.root.right = TreeNode("C")
    tree.root.left.left = TreeNode("D")
    tree.root.left.right = TreeNode("E")
    tree.root.right.right = TreeNode("F")

    print("=== Properti Struktural Pohon ===")
    print("Tinggi pohon (height):", tree.get_height(tree.root))
    print("Jumlah simpul (nodes):", tree.count_nodes(tree.root))
    print("Jumlah daun (leaves):", tree.count_leaves(tree.root))

    print("\n=== Traversal DFS & BFS ===")
    print("Pre-Order (NLR):", tree.preorder_traversal(tree.root))
    print("In-Order (LNR):", tree.inorder_traversal(tree.root))
    print("Post-Order (LRN):", tree.postorder_traversal(tree.root))
    print("Level-Order (BFS):", tree.level_order_traversal())

    # Tugas 2: Studi Kasus Kalkulasi Ukuran Direktori
    # Root (0 KB) -> left: Dokumen (0 KB) [Skripsi.pdf 2400 KB, Laporan.docx 600 KB]
    #             -> right: Media (0 KB) [Video_Demo.mp4 15000 KB]
    dir_tree = BinaryTree(("Root", 0))
    dokumen_node = TreeNode(("Dokumen", 0))
    media_node = TreeNode(("Media", 0))

    dokumen_node.left = TreeNode(("Skripsi.pdf", 2400))
    dokumen_node.right = TreeNode(("Laporan.docx", 600))
    media_node.right = TreeNode(("Video_Demo.mp4", 15000))

    dir_tree.root.left = dokumen_node
    dir_tree.root.right = media_node

    print("\n=== Studi Kasus Direktori ===")
    print("Total ukuran Root (KB):", calculate_total_size(dir_tree.root))

    # Tugas 3: Rekonstruksi Pohon
    pre_seq = ["A", "B", "D", "E", "C", "F"]
    in_seq = ["D", "B", "E", "A", "C", "F"]
    reconstructed_root = build_tree_from_traversal(pre_seq, in_seq)
    reconstructed_tree = BinaryTree()
    reconstructed_tree.root = reconstructed_root

    post_result = reconstructed_tree.postorder_traversal(reconstructed_tree.root)
    print("\n=== Rekonstruksi Pohon ===")
    print("Post-Order hasil rekonstruksi:", post_result)
    print("Sesuai ['D', 'E', 'B', 'F', 'C', 'A']?:", post_result == ["D", "E", "B", "F", "C", "A"])