import random
import sys
import time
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

# Delete 'value' from 'bst' if 'bst' contains 'value'.
def delete( bst : BinarySearchTree, value : Any ) -> BinarySearchTree:
    if is_empty(bst):
        return bst
    def delete_helper(bst : BinTree, value : Any):
        match bst:
            case None:
                return bst
            case Node( root_v, l, r ):
                if root_v == value:
                    return delete_root( bst )
                elif value < root_v:
                    return Node( root_v, 
                                    delete_helper( l, value ), 
                                    r )
                else:
                    return Node( root_v, 
                                    l, 
                                    delete_helper( r, value ) )
    return BinarySearchTree(bst.comes_before, delete_helper(bst.tree, value))

# Delete the root of 'bst'
def delete_root( bst : BinTree ) -> BinTree:
    match bst:
        case None:
            return None
        case Node( v, l, r ):
            if l is None:
                return r
            else:
                left_max : int = highest_value( l )
                new_left_subtree : BinTree = delete_highest_value( l )
                return Node( left_max, new_left_subtree, r )            

# Return the highest value in non-empty 'bst'.
def highest_value( bst : BinTree ) -> int:
    match bst:
        case None:
            raise ValueError( "Called on empty bst." )
        case Node( v, l, r ):
            if r is None:
                return v
            else:
                return highest_value( r )

# Delete the highest value from non-empty 'bst'.
def delete_highest_value( bst : BinTree ) -> BinTree:
    match bst:
        case None:
            raise ValueError( "Called on empty bst." )
        case Node( v, l, r ):
            if r is None:
                return l
            else:
                return Node( v, l, delete_highest_value( r ) )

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

# generate a tree with 'N' random floats 
def random_tree(N : int) -> BinarySearchTree:
    bst = BinarySearchTree(comp_floats, None)
    for i in range(N):
        bst = insert(bst, random.random())
    return bst

def height(bst : BinarySearchTree) -> int:
    if is_empty(bst):
        return 0
    
    def height_helper(bst : BinTree) -> int:
        match bst:
            case None:
                return 0
            case Node(v,l,r):
                return 1 + max(height_helper(l),height_helper(r))
            
    return height_helper(bst.tree)

class TestBinTree(unittest.TestCase):
    def test_insert_and_lookup_numeric(self):
        bst = BinarySearchTree(num_comes_before, None)
        bst = insert(bst, 5)
        bst = insert(bst, 3)
        bst = insert(bst, 7)
        self.assertTrue(lookup(bst, 3))
        self.assertFalse(lookup(bst, 8))
    
    def test_delete(self):
        bst = BinarySearchTree(num_comes_before, None)
        for n in [5, 3, 7, 2, 4]:
            bst = insert(bst, n)
        bst = delete(bst, 3)
        self.assertFalse(lookup(bst, 3))
    
    def test_strings(self):
        bst = BinarySearchTree(str_comes_before, None)
        for w in ["dog", "cat", "apple"]:
            bst = insert(bst, w)
        self.assertTrue(lookup(bst, "cat"))
        bst = delete(bst, "cat")
        self.assertFalse(lookup(bst, "cat"))
    
    def test_points(self):
        p1, p2, p3 = Point2(1, 1), Point2(3, 4), Point2(0, 2)
        bst = BinarySearchTree(dist_comes_before, None)
        bst = insert(bst, p1)
        bst = insert(bst, p2)
        bst = insert(bst, p3)
        self.assertTrue(lookup(bst, p3))


def average_tree_height(N : int):
    TREES_PER_RUN = 10_000
    height_total = 0
    for i in range(TREES_PER_RUN):
        tree = random_tree(N)
        height_total += height(tree)
    return height_total / TREES_PER_RUN

def average_time(N : int):
    TREES_PER_RUN = 10_000
    start = time.perf_counter()
    for i in range(TREES_PER_RUN):
        tree = random_tree(N)
        insert(tree, 0.5)
    end = time.perf_counter()
    time_total = end - start
    return time_total / TREES_PER_RUN

if __name__ == '__main__':
    pass
    # unittest.main()