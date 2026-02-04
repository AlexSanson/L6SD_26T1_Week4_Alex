"""Week 4 Day 1 exercises."""
# Linear search
from random import randint

def linear_search(lst, target):
    for i in range(len(lst)):
        if lst[i] == target:
            return "Found item at: " + str(i)
    return "Not found in list."

sorted_values = [12, 24, 30, 42, 55, 63, 75, 82, 91, 99]
string_list = ["apple", "banana", "orange", "grape", "kiwi", "melon",
                "peach", "strawberry", "blueberry", "raspberry", "cherry",
                "pineapple", "mango", "watermelon", "pomegranate", "pear",
                "plum", "apricot", "fig", "lemon", "lime", "coconut",
                "avocado", "blackberry", "cranberry", "guava", "passionfruit",
                "dragonfruit", "kiwifruit", "papaya" ]
random_list = sorted([randint(1, 100) for i in range(30)])

print(linear_search(sorted_values, 30), "\n")
print(linear_search(string_list, "pomegranate"))
print(linear_search(string_list, "blueberry"))
print(linear_search(string_list, "lime"))
print(linear_search(string_list, "boat"), "\n")
print(linear_search(random_list, 50), "\n\n")

def binary_search(lst, target):
    low = 0
    high = len(lst) - 1

    while low <= high:
        mid = (low + high) // 2
        if lst[mid] == target:
            return "Found item at: " + str(mid)
        elif lst[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return "Not found in list."

print(binary_search(sorted_values, 91), "\n")
print(binary_search(string_list, "pomegranate"))
print(binary_search(string_list, "blueberry"))
print(binary_search(string_list, "lime"))
print(binary_search(string_list, "boat"), "\n")
print(binary_search(random_list, 70), "\n\n")

def breadth_first_search(graph, start, target):
    """Search graph level-by-level using a queue (FIFO)."""
    visited = set()  # Track visited vertices to avoid cycles
    queue = [start]  # Initialize queue with start vertex

    while queue:
        vertex = queue.pop(0)  # Remove first vertex from queue
        if vertex == target:
            return "Found: " + str(vertex)
        if vertex not in visited:
            visited.add(vertex)  # Mark as visited
            queue.extend(graph[vertex])  # Add neighbors to end of queue

        return "Not found in graph."
    
    # Test graph for BFS and DFS
    test_graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    
    print(breadth_first_search(test_graph, 'A', 'F'))
    print(depth_first_search(test_graph, 'A', 'F'))

def depth_first_search(graph, start, target, visited=None):
    """Search graph depth-first using recursion (DFS)."""
    if visited is None:
        visited = set()  # Initialize visited set on first call
    visited.add(start)  # Mark current vertex as visited

    if start == target:
        return "Found: " + str(start)

    # Recursively search each unvisited neighbor
    for neighbor in graph[start]:
        if neighbor not in visited:
            result = depth_first_search(graph, neighbor, target, visited)
            if result != "Not found in graph.":
                return result  # Return result if target found

    return "Not found in graph."