class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        
        # Create a default dictionary to represent the graph where each
        # key is a departure airport and values are lists of arrival airports
        graph = defaultdict(list)

        # Sort tickets in reverse order, since we will later pop destinations from the end of the list
        # which is more efficient than pop(0), and we need the smallest lexical order for equal paths.
        for departure, arrival in sorted(tickets, reverse=True):
            graph[departure].append(arrival)

        # Initialize a list to keep track of the itinerary
        itinerary = []

        # Recursive Depth First Search function
        def dfs(airport):
            # While there are destinations to visit from current airport
            while graph[airport]:
                # Visit the destination by doing DFS on the last airport in the list
                # (since it's reversed sorted, smallest lexical goes last)
                dfs(graph[airport].pop())
            # Append the airport to itinerary after visiting all destinations
            itinerary.append(airport)

        # Begin DFS from 'JFK' which is the starting airport
        dfs("JFK")

        # The itinerary is in reverse order due to the nature of DFS, so reverse it before returning
        return itinerary[::-1]

# Note: List needs to be imported from typing to use List type annotations.
from typing import List
