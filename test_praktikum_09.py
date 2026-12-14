"""Unit test untuk praktikum_09.py dan custom_queue.py."""

import unittest

from custom_queue import LinkedQueue
from praktikum_09 import (
BinaryTree,
 TreeNode,
build_tree_from_traversal,
calculate_total_size,
)


class TestBinaryTree(unittest.TestCase):
    """Kumpulan pengujian otomatis untuk BinaryTree dan fungsi terkait."""

    def setUp(self):
        """Menyiapkan pohon utama dan pohon direktori untuk setiap pengujian."""
        self.tree = BinaryTree("A")
        self.tree.root.left = TreeNode("B")
        self.tree.root.right = TreeNode("C")
        self.tree.root.left.left = TreeNode("D")
        self.tree.root.left.right = TreeNode("E")
        self.tree.root.right.right = TreeNode("F")

        self.dir_tree = BinaryTree(("Root", 0))
        self.dir_tree.root.left = TreeNode(("Dokumen", 0))
        self.dir_tree.root.right = TreeNode(("Media", 0))
        self.dir_tree.root.left.left = TreeNode(("Skripsi.pdf", 2400))
        self.dir_tree.root.left.right = TreeNode(("Laporan.docx", 600))
        self.dir_tree.root.right.right = TreeNode(("Video_Demo.mp4", 15000))

    def test_structural_properties(self):
        """Menguji tinggi pohon, jumlah simpul, dan jumlah daun."""
        self.assertEqual(self.tree.get_height(self.tree.root), 2)
        self.assertEqual(self.tree.count_nodes(self.tree.root), 6)
        self.assertEqual(self.tree.count_leaves(self.tree.root), 3)

    def test_empty_tree_properties(self):
        """Menguji properti pada pohon kosong."""
        empty_tree = BinaryTree()
        self.assertEqual(empty_tree.get_height(empty_tree.root), -1)
        self.assertEqual(empty_tree.count_nodes(empty_tree.root), 0)
        self.assertEqual(empty_tree.count_leaves(empty_tree.root), 0)
        self.assertEqual(empty_tree.level_order_traversal(), [])
        self.assertEqual(calculate_total_size(empty_tree.root), 0)

    def test_dfs_traversals(self):
        """Menguji urutan Pre-Order, In-Order, dan Post-Order."""
        self.assertEqual(
            self.tree.preorder_traversal(self.tree.root),
            ["A", "B", "D", "E", "C", "F"],
        )
        self.assertEqual(
            self.tree.inorder_traversal(self.tree.root),
            ["D", "B", "E", "A", "C", "F"],
        )
        self.assertEqual(
            self.tree.postorder_traversal(self.tree.root),
            ["D", "E", "B", "F", "C", "A"],
        )

    def test_bfs_traversal(self):
        """Menguji penelusuran Level-Order (BFS)."""
        self.assertEqual(
            self.tree.level_order_traversal(),
            ["A", "B", "C", "D", "E", "F"],
        )

    def test_directory_total_size(self):
        """Menguji perhitungan total ukuran direktori dengan Post-Order."""
        self.assertEqual(calculate_total_size(self.dir_tree.root), 18000)

    def test_tree_reconstruction(self):
        """Menguji rekonstruksi pohon dari Pre-Order dan In-Order."""
        reconstructed_root = build_tree_from_traversal(
            ["A", "B", "D", "E", "C", "F"],
            ["D", "B", "E", "A", "C", "F"],
        )
        temp_tree = BinaryTree()
        temp_tree.root = reconstructed_root
        self.assertEqual(
            temp_tree.postorder_traversal(temp_tree.root),
            ["D", "E", "B", "F", "C", "A"],
        )

    def test_linked_queue_operations(self):
        """Menguji operasi dasar dan error pada LinkedQueue."""
        queue = LinkedQueue()
        self.assertTrue(queue.is_empty())
        queue.enqueue("pertama")
        queue.enqueue("kedua")
        self.assertFalse(queue.is_empty())
        self.assertEqual(queue.dequeue(), "pertama")
        self.assertEqual(queue.dequeue(), "kedua")
        self.assertTrue(queue.is_empty())
        with self.assertRaises(IndexError):
            queue.dequeue()


if __name__ == "__main__":
    unittest.main()