from typing import List

#  BANKER'S ALGORITHM IMPLEMENTATION
#  This algorithm checks whether a system is SAFE or UNSAFE by
#  determining if all processes can be executed in some order
#  without causing a deadlock.
#
#  The algorithm uses:
#     - Allocation Matrix
#     - Maximum Demand Matrix
#     - Available Resources
#     - Need Matrix (computed)

def bankers_algorithm():

    # -----------------------------------------------------------
    # CURRENT ALLOCATION MATRIX
    # currentalloc[i][j] = number of units of resource j
    #                      that Process i is CURRENTLY HOLDING.
    # -----------------------------------------------------------
    currentalloc: List[List[int]] = [
        [1, 0, 2, 1],   # Process 0
        [2, 1, 0, 0],   # Process 1
        [3, 1, 2, 1],   # Process 2
        [0, 2, 1, 1],   # Process 3
        [1, 1, 0, 2],   # Process 4
    ]

    # -----------------------------------------------------------
    # MAXIMUM DEMAND MATRIX
    # maxdemand[i][j] = maximum possible units of resource j
    #                   that Process i MAY REQUEST.
    # -----------------------------------------------------------
    maxdemand: List[List[int]] = [
        [3, 2, 2, 1],   # Process 0
        [4, 3, 1, 2],   # Process 1
        [3, 3, 3, 4],   # Process 2
        [1, 3, 2, 3],   # Process 3
        [2, 2, 1, 3],   # Process 4
    ]

    # -----------------------------------------------------------
    # AVAILABLE RESOURCES
    # availres[j] = number of units of resource j NOT YET allocated.
    # -----------------------------------------------------------
    availres: List[int] = [3, 2, 2, 1]   # Resources A, B, C, D

    # Count processes & resources
    n_processes = len(currentalloc)
    n_resources = len(availres)

    # -----------------------------------------------------------
    # NEED MATRIX: (Maximum Demand − Allocation)
    # need[i][j] = how many additional units process i still needs
    #              of resource j to complete execution.
    # -----------------------------------------------------------
    need: List[List[int]] = [
        [maxdemand[i][j] - currentalloc[i][j] for j in range(n_resources)]
        for i in range(n_processes)
    ]

    # -----------------------------------------------------------
    # DISPLAY MATRICES FOR REFERENCE
    # -----------------------------------------------------------
    print("\nBanker's Algorithm")
    print("No. of Processes:", n_processes)
    print("No. of Resources:", n_resources)

    print("\nCurrent Allocation Matrix:")
    for i in range(n_processes):
        print(f"P{i}:", currentalloc[i])

    print("\nMaximum Demand Matrix:")
    for i in range(n_processes):
        print(f"P{i}:", maxdemand[i])

    print("\nNeed Matrix:")
    for i in range(n_processes):
        print(f"P{i}:", need[i])

    print("\nAvailable Resources:", availres)

    # -----------------------------------------------------------
    # SAFETY ALGORITHM
    # Determine a possible safe execution order
    # -----------------------------------------------------------
    work = availres.copy()
    finish = [False] * n_processes
    safe_sequence: List[int] = []

    while True:
        found_process = False

        for i in range(n_processes):
            if not finish[i]:
                if all(need[i][j] <= work[j] for j in range(n_resources)):
                    for j in range(n_resources):
                        work[j] += currentalloc[i][j]

                    finish[i] = True
                    safe_sequence.append(i)
                    found_process = True
                    break

        if not found_process:
            break

    # -----------------------------------------------------------
    # FINAL CHECK
    # -----------------------------------------------------------
    if all(finish):
        print("\nSystem is in a SAFE STATE.")
        print("Safe sequence:", " -> ".join(f"P{p}" for p in safe_sequence))
    else:
        print("\nSystem is in an UNSAFE STATE.")
        print("No safe sequence exists.")


def main():
    bankers_algorithm()


if __name__ == "__main__":
    main()
