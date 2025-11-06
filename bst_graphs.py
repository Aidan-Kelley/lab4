import sys
import unittest
from typing import *
from dataclasses import dataclass
import math 
import matplotlib.pyplot as plt
import numpy as np
import random
sys.setrecursionlimit(10**6)
from bst import *
def example_graph_creation() -> None:
    # Return log-base-2 of 'x' + 5.
    def f_to_graph( x : int ) -> float:
        return average_time(x)
    # here we're using "list comprehensions": more of Python's
    # syntax sugar. 
    x_coords : List[int] = [ i for i in range( 1, 50 ) ]
    y_coords : List[float] = [ f_to_graph( x ) for x in x_coords ]
    # Could have just used this type from the start, but I want
    # to emphasize that 'matplotlib' uses 'numpy''s specific array
    # type, which is different from the built-in Python array
    # type.
    x_numpy : np.ndarray = np.array( x_coords )
    y_numpy : np.ndarray = np.array( y_coords )
    plt.plot( x_numpy, y_numpy, label = 'average height' )
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title("time-required-to-insert-a-random-value-into-an-average-tree-of-size-N")
    plt.grid(True)
    plt.legend() # makes the 'label's show up
    plt.show()
if (__name__ == '__main__'):
 example_graph_creation()