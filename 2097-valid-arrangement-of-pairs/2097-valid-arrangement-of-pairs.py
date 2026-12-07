
class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        from collections import defaultdict
        adj=defaultdict(list)
        degree=defaultdict(int)
        for u,v in pairs:
            adj[u].append(v)
            degree[u]+=1
            degree[v]-=1
        start=pairs[0][0]
        for node in degree:
            if degree[node]==1:
                start=node
                break
        stack=[start]
        path=[]
        while stack:
            node=stack[-1]
            if adj[node]:
                stack.append(adj[node].pop())
            else:
                path.append(stack.pop())
        path.reverse()
        ans=[]
        for i in range(len(path)-1):
            ans.append([path[i],path[i+1]])
        return ans
