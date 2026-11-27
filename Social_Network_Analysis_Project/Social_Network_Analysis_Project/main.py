from collections import deque

# Social Network Connection and Recommendation Analysis
# Users are vertices and friendships are undirected edges.

class SocialNetwork:
    def __init__(self):
        self.graph = {}

    def add_user(self, user):
        user = user.strip()
        if user:
            self.graph.setdefault(user, set())

    def add_friendship(self, user1, user2):
        self.add_user(user1)
        self.add_user(user2)
        if user1 != user2:
            self.graph[user1].add(user2)
            self.graph[user2].add(user1)

    def show_users(self):
        if not self.graph:
            print("No users in the network.")
            return
        print("\nUsers and their friends:")
        for user in sorted(self.graph):
            friends = ", ".join(sorted(self.graph[user])) or "No friends yet"
            print(f"{user}: {friends}")

    def bfs(self, start):
        if start not in self.graph:
            return []
        visited = {start}
        queue = deque([start])
        order = []
        while queue:
            current = queue.popleft()
            order.append(current)
            for neighbour in sorted(self.graph[current]):
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
        return order

    def dfs(self, start):
        if start not in self.graph:
            return []
        visited = set()
        order = []

        def visit(user):
            visited.add(user)
            order.append(user)
            for neighbour in sorted(self.graph[user]):
                if neighbour not in visited:
                    visit(neighbour)

        visit(start)
        return order

    def shortest_path(self, start, end):
        if start not in self.graph or end not in self.graph:
            return None
        queue = deque([(start, [start])])
        visited = {start}
        while queue:
            current, path = queue.popleft()
            if current == end:
                return path
            for neighbour in sorted(self.graph[current]):
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append((neighbour, path + [neighbour]))
        return None

    def mutual_friends(self, user1, user2):
        if user1 not in self.graph or user2 not in self.graph:
            return []
        return sorted(self.graph[user1] & self.graph[user2])

    def recommend_friends(self, user):
        if user not in self.graph:
            return []
        direct_friends = self.graph[user]
        scores = {}
        for friend in direct_friends:
            for candidate in self.graph[friend]:
                if candidate != user and candidate not in direct_friends:
                    scores[candidate] = scores.get(candidate, 0) + 1
        return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


def load_sample_network():
    network = SocialNetwork()
    friendships = [
        ("Aman", "Rohit"),
        ("Aman", "Priya"),
        ("Rohit", "Neha"),
        ("Priya", "Neha"),
        ("Neha", "Karan"),
        ("Karan", "Simran"),
        ("Priya", "Simran"),
    ]
    for a, b in friendships:
        network.add_friendship(a, b)
    return network


def main():
    network = load_sample_network()
    print("=" * 55)
    print("       SOCIAL NETWORK CONNECTION ANALYSIS")
    print("=" * 55)

    while True:
        print("""
1. Display all users and friendships
2. Add a user
3. Add a friendship
4. Explore connections using BFS
5. Explore connections using DFS
6. Find shortest connection path
7. Find mutual friends
8. Recommend friends
0. Exit
""")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            network.show_users()
        elif choice == "2":
            user = input("Enter user name: ").strip()
            network.add_user(user)
            print("User added.")
        elif choice == "3":
            a = input("Enter first user: ").strip()
            b = input("Enter second user: ").strip()
            network.add_friendship(a, b)
            print(f"Friendship added between {a} and {b}.")
        elif choice == "4":
            user = input("Start BFS from: ").strip()
            result = network.bfs(user)
            print("BFS order:", " -> ".join(result) if result else "User not found.")
        elif choice == "5":
            user = input("Start DFS from: ").strip()
            result = network.dfs(user)
            print("DFS order:", " -> ".join(result) if result else "User not found.")
        elif choice == "6":
            a = input("Starting user: ").strip()
            b = input("Destination user: ").strip()
            path = network.shortest_path(a, b)
            if path:
                print("Shortest path:", " -> ".join(path))
                print("Number of connections:", len(path) - 1)
            else:
                print("No path found. Check the user names or network connections.")
        elif choice == "7":
            a = input("First user: ").strip()
            b = input("Second user: ").strip()
            mutual = network.mutual_friends(a, b)
            print("Mutual friends:", ", ".join(mutual) if mutual else "None")
        elif choice == "8":
            user = input("Recommend friends for: ").strip()
            recommendations = network.recommend_friends(user)
            if recommendations:
                print("Suggested friends (based on mutual connections):")
                for name, count in recommendations:
                    print(f"- {name} ({count} mutual friend(s))")
            else:
                print("No recommendations available.")
        elif choice == "0":
            print("Thank you for using the project!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
