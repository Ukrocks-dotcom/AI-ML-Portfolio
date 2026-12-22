import unittest
from arrays_hashing import *
from two_pointers_windows import *
from stacks_search import *
from linked_trees_graphs import *
from dynamic_programming import *


class SolutionTests(unittest.TestCase):
    def test_two_sum(self):
        self.assertEqual(two_sum([2,7,11,15],9),[0,1])
        self.assertEqual(two_sum([3,3],6),[0,1])
    def test_duplicate(self):
        self.assertTrue(contains_duplicate([1,2,1]))
        self.assertFalse(contains_duplicate([]))
    def test_anagram(self):
        self.assertTrue(valid_anagram("eat","tea"))
        self.assertFalse(valid_anagram("ab","aa"))
    def test_groups(self):
        self.assertEqual({tuple(sorted(x)) for x in group_anagrams(["eat","tea","bat","ate"])},
                         {("ate","eat","tea"),("bat",)})
    def test_product(self):
        self.assertEqual(product_except_self([1,2,3,4]),[24,12,8,6])
        self.assertEqual(product_except_self([0,2,3]),[6,0,0])
    def test_stock(self):
        self.assertEqual(max_profit([7,1,5,3,6,4]),5)
        self.assertEqual(max_profit([7,6,4]),0)
    def test_palindrome(self):
        self.assertTrue(valid_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(valid_palindrome("race a car"))
    def test_sorted_sum(self):
        self.assertEqual(two_sum_sorted([2,7,11,15],9),[1,2])
        self.assertEqual(two_sum_sorted([-2,0,5],3),[1,3])
    def test_longest(self):
        self.assertEqual(longest_substring("abcabcbb"),3)
        self.assertEqual(longest_substring("abba"),2)
        self.assertEqual(longest_substring(""),0)
    def test_min_window(self):
        self.assertEqual(min_subarray_len(7,[2,3,1,2,4,3]),2)
        self.assertEqual(min_subarray_len(20,[1,2]),0)
    def test_parentheses(self):
        self.assertTrue(valid_parentheses("([])"))
        self.assertFalse(valid_parentheses("([)]"))
    def test_temperatures(self):
        self.assertEqual(daily_temperatures([73,74,75,71,69,72,76,73]),[1,1,4,2,1,1,0,0])
        self.assertEqual(daily_temperatures([30,30]),[0,0])
    def test_binary(self):
        self.assertEqual(binary_search([-1,0,3,5,9,12],9),4)
        self.assertEqual(binary_search([],1),-1)
    def test_insert(self):
        self.assertEqual(search_insert([1,3,5,6],2),1)
        self.assertEqual(search_insert([1,3,5,6],7),4)
    def test_rotated(self):
        self.assertEqual(search_rotated([4,5,6,7,0,1,2],0),4)
        self.assertEqual(search_rotated([1],0),-1)
    def test_reverse(self):
        head=reverse_list(ListNode(1,ListNode(2,ListNode(3))))
        self.assertEqual([head.val,head.next.val,head.next.next.val],[3,2,1])
        self.assertIsNone(reverse_list(None))
    def test_merge(self):
        head=merge_lists(ListNode(1,ListNode(3)),ListNode(2))
        self.assertEqual([head.val,head.next.val,head.next.next.val],[1,2,3])
    def test_cycle(self):
        a=ListNode(1); b=ListNode(1); a.next=b
        self.assertFalse(has_cycle(a))
        b.next=a
        self.assertTrue(has_cycle(a))
    def test_depth(self):
        self.assertEqual(max_depth(TreeNode(1,TreeNode(2))),2)
        self.assertEqual(max_depth(None),0)
    def test_invert(self):
        root=invert_tree(TreeNode(1,TreeNode(2),TreeNode(3)))
        self.assertEqual((root.left.val,root.right.val),(3,2))
    def test_level_order(self):
        self.assertEqual(level_order(TreeNode(1,TreeNode(2),TreeNode(3))),[[1],[2,3]])
        self.assertEqual(level_order(None),[])
    def test_islands(self):
        self.assertEqual(num_islands([list("110"),list("001")]),2)
        self.assertEqual(num_islands([]),0)
    def test_climb(self):
        self.assertEqual(climb_stairs(5),8)
        self.assertEqual(climb_stairs(1),1)
    def test_rob(self):
        self.assertEqual(house_robber([2,7,9,3,1]),12)
        self.assertEqual(house_robber([]),0)
    def test_max_subarray(self):
        self.assertEqual(max_subarray([-2,1,-3,4,-1,2,1,-5,4]),6)
        self.assertEqual(max_subarray([-3,-2]),-2)
    def test_coin(self):
        self.assertEqual(coin_change([1,2,5],11),3)
        self.assertEqual(coin_change([2],3),-1)
        self.assertEqual(coin_change([2],0),0)


if __name__ == "__main__":
    unittest.main()
