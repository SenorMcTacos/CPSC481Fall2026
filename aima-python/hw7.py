from aima.search import *

initial = (1, 2, 3, 5, 7, 4, 8, 6, 0)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
eight_puzzle = EightPuzzle(initial, goal)
print(breadth_first_graph_search(eight_puzzle).solution())

print("astar search:")
print(astar_search(eight_puzzle, h=None, display=True))
print("breadth first search")
print(breadth_first_graph_search(eight_puzzle))
# best_first_graph_search(eight_puzzle, )
print("depth first search")
# print(depth_first_graph_search(eight_puzzle))
