from dijkstra import dijkstra, get_path

graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 5), ('D', 10)],
    'C': [('A', 2), ('B', 5), ('D', 3)],
    'D': [('B', 10), ('C', 3)]
}

start = input("Enter start city: ")
end = input("Enter destination city: ")

distances, previous = dijkstra(graph, start)
path = get_path(previous, start, end)

print("\nShortest Path:", " → ".join(path))
print("Total Distance:", distances[end])