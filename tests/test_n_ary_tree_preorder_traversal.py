import unittest
import algorithms.n_ary_tree_preorder_traversal as n_ary_tree_preorder_traversal


class N_aryTreePreorderTraversalTestCase(unittest.TestCase):
    def test_preorder_traversal(self):
        root = [1, None, 3, 2, 4, None, 5, 6]
        expected = [1, 3, 5, 6, 2, 4]
        result = n_ary_tree_preorder_traversal.preorder(root)
        self.assertEqual(expected, result)
