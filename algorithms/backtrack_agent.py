# backtrack_agent.py - Backtracking (Quay lui) 
import time
from utils import DIRS

class BacktrackAgent:
    def __init__(self, game, time_limit=0.03):
        self.game = game; self.time_limit = time_limit

    def next_move(self):
        start = self.game.snake[0]; goal = self.game.food
        if goal is None: return (1,0)
        blocked = set(self.game.snake)
        tail = self.game.snake[-1]
        if tail in blocked: blocked.remove(tail)
        found = [None]; t0 = time.time(); visited = set()

        def dfs(cur, path):
            if found[0] is not None: return True
            if time.time() - t0 > self.time_limit: return False
            if cur == goal:
                found[0] = list(path); return True
            for d in DIRS:
                nb = (cur[0]+d[0], cur[1]+d[1])
                if nb[0]<0 or nb[1]<0 or nb[0]>=self.game.cols or nb[1]>=self.game.rows: continue
                if nb in blocked: continue
                if nb in visited: continue
                visited.add(nb); path.append(nb)
                ok = dfs(nb, path)
                if ok: return True
                path.pop(); visited.remove(nb)
            return False

        visited.add(start); dfs(start, [])
        if not found[0]:
            for d in DIRS:
                nb = (start[0]+d[0], start[1]+d[1])
                if 0<=nb[0]<self.game.cols and 0<=nb[1]<self.game.rows and nb not in set(list(self.game.snake)[:-1]):
                    return d
            return (1,0)
        first = found[0][0]; return (first[0]-start[0], first[1]-start[1])
