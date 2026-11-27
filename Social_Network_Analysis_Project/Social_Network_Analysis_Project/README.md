# Social Network Connection and Recommendation Analysis

## Project selected
**Project 4: Social Network Connection and Recommendation Analysis** from the supplied capstone topic list.

## Objective
Represent users as vertices and friendships as undirected edges. Use graph traversal to explore connections, find mutual friends, and calculate the shortest connection path between two users.

## Features
1. Display users and their friendships.
2. Add a new user.
3. Add a friendship between two users.
4. Explore the network using Breadth-First Search (BFS).
5. Explore the network using Depth-First Search (DFS).
6. Find the shortest connection path using BFS.
7. Find mutual friends between two users.
8. Recommend friends based on the number of mutual friends.

## Requirements
- Python 3.8 or later
- No external libraries required.

## How to run in VS Code
1. Extract the ZIP file.
2. Open the extracted `Social_Network_Analysis_Project` folder in VS Code.
3. Open the terminal: **Terminal > New Terminal**.
4. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py`.

## Sample network
The program starts with these friendships:
- Aman — Rohit
- Aman — Priya
- Rohit — Neha
- Priya — Neha
- Neha — Karan
- Karan — Simran
- Priya — Simran

You can add more users and friendships while the program is running.

## Algorithms
### BFS (Breadth-First Search)
Uses a queue and visits nearby users level by level. It can find the shortest path in an unweighted graph.

### DFS (Depth-First Search)
Uses recursion to explore one path as far as possible before backtracking.

### Complexity
Let `V` be the number of users and `E` be the number of friendships.
- BFS: `O(V + E)` time.
- DFS: `O(V + E)` time.
- Shortest path using BFS: `O(V + E)` time.
- Mutual friends: proportional to the sizes of the two users' friend sets.
- Friend recommendation: depends on the friends-of-friends explored.

## Suggested repository name
`social-network-connection-analysis`

## Files
- `main.py` — complete runnable Python source code.
- `README.md` — project explanation, algorithms, complexity, and run instructions.
