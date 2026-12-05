from aima.search import *

# Created in by Jeremy Pham, Dustin Demetria, and Michael Sainz


class MissCannibalsVariant(Problem):
    """The problem of Missionaries and Cannibals.
    N1 and N2 are the total number of missionaries and cannibals starting from the left bank.
    A state is represented as a 3-tuple, two numbers and a boolean:
    state[0] is the number of missionaries on the left bank (note: the number of missionaries on the right bank is N1-m)
    state[1] is the number of cannibals on the left bank (note: the number of cannibals on the right bank is N2-c)
    state[2] is true if boat is at the left bank, false if at the right bank"""

    def __init__(self, N1=4, N2=4, goal=(0, 0, False)):
        """Define goal state and initialize a problem"""
        initial = (N1, N2, True)
        self.N1 = N1
        self.N2 = N2
        self.boat_capacity = 3
        super().__init__(initial, goal)

    def result(self, state: tuple[int, int, bool], action: str):
        # First, define states
        m = state[0]
        c = state[1]
        boat = state[2]

        # Figure out how many of each missionary and cannibal from the action
        m_action = action.count("M")
        c_action = action.count("C")

        # Next, we need to do the operation
        if boat == True:
            boat = False
            m -= m_action
            c -= c_action
        else:
            boat = True
            m += m_action
            c += c_action

        return (m, c, boat)

    def actions(self, state: tuple[int, int, bool]):
        m = state[0]
        c = state[1]
        boat = state[2]

        # Need to figure solve for left/right side amount
        available_m = m if boat else self.N1 - m
        available_c = c if boat else self.N2 - c

        # First make list of whats available, which is done with a powerset
        calculate_max_set = [
            "M" * m_calc + "C" * c_calc
            for m_calc in range(min(available_m, self.boat_capacity) + 1)
            for c_calc in range(min(available_c, self.boat_capacity) + 1)
        ]

        # Next, we need to remove any option from the powerset that is empty, more than 3, or has more C than M
        # Also worry about if there is NO M, than dont care for how many C
        # Needed to add a check for if the side is safe after a move
        # This is done by checking with result to see if sides are safe
        # Don't add to action list if side or boat is unsafe
        potential_actions = []
        for option in calculate_max_set:
            if (
                len(option) > 0
                and len(option) <= self.boat_capacity
                and self.check_boat_safety(option)
            ):
                quick_test = self.result(state, option)
                test_m = quick_test[0]
                test_c = quick_test[1]
                if self.check_side_safety(test_m, test_c):
                    potential_actions.append(option)

        return potential_actions

    def check_side_safety(self, m, c):
        # First check the left side
        if (m == 0 or m >= c) and (self.N1 - m == 0 or self.N1 - m >= self.N2 - c):
            return True
        else:
            return False

    def check_boat_safety(self, action_str: str):
        m = action_str.count("M")
        c = action_str.count("C")

        allowed = True if m == 0 or m >= c else False
        return allowed


if __name__ == "__main__":
    mc = MissCannibalsVariant(4, 4)
    print(
        mc.actions((3, 3, True))
    )  # Test your code as you develop! This should return  ['MC', 'MMM']

    path = depth_first_graph_search(mc).solution()
    print(path)
    path = breadth_first_graph_search(mc).solution()
    print(path)
