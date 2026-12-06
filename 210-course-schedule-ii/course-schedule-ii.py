from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        # placeholder to store the result
        result = []

        # create adjacency list:
        # this way I will miss the nodes that do not have any pre_reqs
        adj_list = {}
        for i in range(len(prerequisites)):
            if prerequisites[i][1] in adj_list:
                adj_list[prerequisites[i][1]].append(prerequisites[i][0])
            else:
                adj_list[prerequisites[i][1]] = [prerequisites[i][0]]
        
        # add the nodes that did not have any pre_reqs
        for i in range(numCourses):
            if i not in adj_list:
                adj_list[i] = []
        print(adj_list)
        
        # in order to build the queue, you have to know the indegree of each of the nodes
        indegree = {node: 0 for node in adj_list}
        print(indegree)

        for node in adj_list:
            for neighbor in adj_list[node]:
                indegree[neighbor] += 1
        print(indegree)

        # now build the queue 

        #first add the nodes with indegree = 0
        queue = deque()
        for node in indegree:
            if indegree[node] == 0:
                queue.append(node)
        print("Queue at the start: ", queue)
        # perform BFS
        while (queue):
            # the node only makes it to the front of the queue if the node's indegree has been reduced to 0 meaning all pre_reqs are taken
            node = queue.popleft()
            result.append(node)

            for neighbor in adj_list[node]:
                # decrease the indegree b/c the pre_reqs been taken
                indegree[neighbor] -= 1
                # if a node's indegree has hit 0 meaning all pre_reqs are taken
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
        # cycle detected
        if (len(result) != len(adj_list)):
            return []
        return result



