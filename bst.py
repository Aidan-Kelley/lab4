import random
import sys
import unittest
from typing import *
from dataclasses import dataclass
sys.setrecursionlimit(10**6)

BinTree : TypeAlias = Optional["Node"]

@dataclass(frozen=True)
class Node:
    value : Any
    left : BinTree
    right : BinTree


@dataclass(frozen=True)
class BinarySearchTree:    
    comes_before : Callable[[Any,Any],bool]
    tree : BinTree

# return true if 'bst' is empty, false otherwise
def is_empty(bst : BinarySearchTree):
    return bst.tree is None

def insert(bst : BinarySearchTree, value : Any) -> BinarySearchTree:
    if(is_empty(bst)):
        return BinarySearchTree( bst.comes_before, Node( value, None, None) )
    
    def helper(bst : BinTree, value : Any, comes_before : Callable[[Any,Any],bool]) -> Node:
        match bst:
            case None:
                return Node( value, None, None )
            case Node(v, l, r):
                if(comes_before( value, v )):
                    return Node(v, helper( l, value, comes_before ), r)
                return Node(v, l, helper( r, value, comes_before ))

    return BinarySearchTree(bst.comes_before, helper(bst.tree, value, bst.comes_before))
            
def lookup(bst : BinarySearchTree, value) -> bool:
    if(is_empty(bst)):
        return False
    
    def lookup_helper(bst : BinTree, value, compare : Callable[[Any,Any],bool]) -> bool:
        match bst:
            case None:
                return False
            case Node(v,l,r):
                if (equal(value, v, compare)):
                    return True
                return lookup_helper(l,value,compare) or lookup_helper(r,value,compare)

    return lookup_helper(bst.tree, value, bst.comes_before)

def equal(value1 : Any, value2 : Any, compare : Callable[[Any,Any],bool]) -> bool:
    return (not compare(value1,value2)) and (not compare(value2,value1))

# def delete()

def random_tree(N : int):
    bst = BinarySearchTree(comp_floats, None)
    for i in range(N):
        bst = insert(bst, random.random())
    return bst

def comp_floats(a : float, b : float):
    return a < b




# Basic numeric comparison
def num_comes_before(a: int, b: int) -> bool:
    return a < b

# Alphabetical comparison
def str_comes_before(a: str, b: str) -> bool:
    return a < b

# Custom for distance from origin
@dataclass(frozen=True)
class Point2:
    x: float
    y: float

def dist_comes_before(a: Point2, b: Point2) -> bool:
    return (a.x**2 + a.y**2) < (b.x**2 + b.y**2)

class TestBST(unittest.TestCase):
    def test_insert_and_lookup_numeric(self):
        bst = BinarySearchTree(num_comes_before, None)
        bst = insert(bst, 5)
        bst = insert(bst, 3)
        bst = insert(bst, 7)
        self.assertTrue(lookup(bst, 3))
        self.assertFalse(lookup(bst, 8))
    
    # def test_delete(self):
    #     bst = BinarySearchTree(num_comes_before, None)
    #     for n in [5, 3, 7, 2, 4]:
    #         bst = insert(bst, n)
    #     bst = delete(bst, 3)
    #     self.assertFalse(lookup(bst, 3))
    
    # def test_strings(self):
    #     bst = BinarySearchTree(str_comes_before, None)
    #     for w in ["dog", "cat", "apple"]:
    #         bst = insert(bst, w)
    #     self.assertTrue(lookup(bst, "cat"))
    #     bst = delete(bst, "cat")
    #     self.assertFalse(lookup(bst, "cat"))
    
    def test_points(self):
        p1, p2, p3 = Point2(1, 1), Point2(3, 4), Point2(0, 2)
        bst = BinarySearchTree(dist_comes_before, None)
        bst = insert(bst, p1)
        bst = insert(bst, p2)
        bst = insert(bst, p3)
        self.assertTrue(lookup(bst, p3))


if __name__ == '__main__':
    print(random_tree(5))
    # unittest.main()