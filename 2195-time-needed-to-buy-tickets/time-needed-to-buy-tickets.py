class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q = deque()
        for i in range(len(tickets)):
            q.append(i)
        t = 0
        while tickets[k]>0:
            tickets[q[0]]-=1
            t+=1
            x = q.popleft()
            if tickets[x]>0:
                q.append(x)
        return t


