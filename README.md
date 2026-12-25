# Smart Route Planner

Finds the shortest path between two cities with Dijkstra's algorithm, using a priority queue (`heapq`).

## Run it
```bash
python main.py
```
```
Enter start city: A
Enter destination city: D

Shortest Path: A → C → D
Total Distance: 5
```

## Files
- `dijkstra.py`: the algorithm, and rebuilding the path from it
- `main.py`: the example map and the input. Edit `graph` to use your own cities and distances.
