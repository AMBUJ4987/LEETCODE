class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        l = [0]
        id = 0
        visit = []

        while id < len(l):
            s = rooms[l[id]]
            for i in s:
                if i in visit or i in l:
                    continue
                l.append(i)
            visit.append(l[id])
            id += 1
        return len(visit) == len(rooms)