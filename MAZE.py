# for solving the maze we need to do this steps:
# first we need to track the states via the node datastructure
# so node's state will be the cordinates of the robot (A), the cordinate plane used here is third quadrant where cordinate is still positive
# and we will have four actions 1 step forward,bacckward, right or left.
# the visited node's state will be added in explored list so we can check what sattes and how mush states we have explored.
# finding the exact solution is backtracking the last node, and here the the size of node eincreases over time.
# bcoz the first node contains almost nothing but last one contains the parent node which conatins its parent and this continues
# for applying diffrent type of search algos we just need to switch betweeen the frontiers bcoa if we have a stack it will remove the oldest node added and the queue frontier removes the latest and this queue goes in depth while stack goes in breadth 
# bfs and dfs aree mostly luck based,but from greeedy based frontier we dont rely on luck anymore and A* is very perfect everytime but it needs more data about the board , and if we dont have we go bfs and dfs
#   
import time
import os
class Node:
    def __init__(node,state,action,parent):
        node.state = state
        node.action = action
        node.parent = parent
class StackFrontier:
    def __init__(self):
        self.Frontier = []
    def add(self,node):
        self.Frontier.append(node)
    def empty(self)->bool:
        return len(self.Frontier) == 0
    def remove(self,goal)->Node:
        if self.empty():
            raise Exception("Frontier empty.")
        else:
            node = self.Frontier[-1]
            self.Frontier = self.Frontier[:-1]
            return node
    def contains_state(self,state):
        return any(state == node.state for node in self.Frontier)
class QueueFrontier(StackFrontier):
    def remove(self,goal)->Node:
        if self.empty():
            raise Exception("Frontier empty.")
        else:
            node = self.Frontier[0]
            self.Frontier = self.Frontier[1:]
            return node
class GreedyBasedFrontier(StackFrontier):
    def heuristic(self,start_state,goal_state):
        return abs(start_state[0]-goal_state[0])+abs(start_state[1]-goal_state[1])
    def remove(self,goal_state):
        minState = min([self.heuristic(node.state,goal_state) for node in self.Frontier]) 
        for NodeIndex,node in enumerate(self.Frontier):
            if self.heuristic(node.state,goal_state) == minState:
                self.Frontier.pop(NodeIndex)
                return node
            

class Maze:
    def __init__(maze,filePath,start,goal,Show_Solution_Cli = False):
        maze.filePath = filePath
        maze.start = start
        maze.goal = goal
        maze.Show_Solution_Cli = Show_Solution_Cli
    def loadMap(maze):
        with open(maze.filePath,"r") as file:
            content = file.read().split("\n")
        maze.map = []
        for row in content:
            maze.map.append([cell for cell in row])
        maze.height = len(maze.map)
        maze.width = max([len(row) for row in maze.map])
        print(f"Map loaded succesfuly.")
        print(f"Maze height : {maze.height}, width : {maze.width}.")
    def find_start(maze):
        for i,row in enumerate(maze.map):
            for j,cell in enumerate(row):
                if cell == maze.start:
                    return j,i
    def find_goal(maze):
        for i,row in enumerate(maze.map):
            for j,cell in enumerate(row):
                if cell == maze.goal:
                    return j,i
    def neighbours(maze,state):
        x,y = state[0],state[1]
        candidates = [["up",(x,y-1)],
                      ["down",(x,y+1)],
                      ["right",(x+1,y)],
                      ["left",(x-1,y)]]
        result = []
        for candidate in candidates:
            if maze.is_free(candidate[1]):
                result.append(candidate)
        return result   
    def is_free(maze,state)-> bool:
        x,y = state[0],state[1]
        if maze.in_bounds((x,y)):
            if maze.map[y][x] in ["A","B"," "]:
                return True
            else:
                return False
        else:
            raise Exception("State not in the board.")
    def in_bounds(maze,state)->bool:
        x,y = state[0],state[1]
        if (x>=0 and x<=maze.width) and (y>=0 and y<=maze.height):
            return True
        else:
            return False
    def move(maze,state):
        cordinate = maze.find_start()
        valid_states = [candidate[1] for candidate in maze.neighbours(cordinate)]
        if state in valid_states:
            maze.map[cordinate[1]][cordinate[0]] = " "
            maze.map[state[1]][state[0]] = maze.start
        else:
            raise Exception("Given state is not valid.")

    def render(maze, explored, solution=None):
        """
        Prints the maze state in the terminal without mutating `maze.grid`.
        `explored` and `solution` should be sets of (row, col) tuples.
        """
        RESET = "\033[0m"
        BOLD  = "\033[1m"
        WALL  = "\033[90m"   # Dark Gray blocks
        START = "\033[92m"   # Bright Green
        GOAL  = "\033[91m"   # Bright Red
        PATH  = "\033[93m"   # Bright Yellow/Gold
        EXP   = "\033[36m"   # Cyan dots

        # Overwrite from top-left for smooth frame updates
        lines = ["\033[H"]
        lines.append(f"{BOLD}╔═══════════════════════════════════════════╗{RESET}")
        lines.append(f"{BOLD}║         A* MAZE SOLVER VISUALIZER         ║{RESET}")
        lines.append(f"{BOLD}╚═══════════════════════════════════════════╝{RESET}")

        for r, row in enumerate(maze.map):
            row_str = []
            for c, cell in enumerate(row):
                pos = (c,r)

                if cell == 'A':
                    row_str.append(f"{BOLD}{START}A {RESET}")
                elif cell == 'B':
                    row_str.append(f"{BOLD}{GOAL}B {RESET}")
                elif cell == '#':
                    row_str.append(f"{WALL}██{RESET}")
                elif solution is not None and pos in solution:
                    row_str.append(f"{BOLD}{PATH}● {RESET}")
                elif pos in explored:
                    row_str.append(f"{EXP}· {RESET}")
                else:
                    row_str.append("  ")

            lines.append("".join(row_str))

        sol_count = len(solution) if solution is not None else 0
        lines.append(
            f"\n {BOLD}{START}A{RESET}=Start  {BOLD}{GOAL}B{RESET}=Goal  "
            f"{WALL}██{RESET}=Wall  {EXP}·{RESET}=Explored ({len(explored)})  "
            f"{BOLD}{PATH}●{RESET}=Solution ({sol_count})"
        )

        print("\n".join(lines), flush=True)
    def solve(maze):
        start = Node(state = maze.find_start(),action = None,parent = None)
        frontier = QueueFrontier()
        frontier.add(start)
        maze.explored = set()
        maze.explored_count = 0
        while True:
            if frontier.empty():
                raise Exception("no solution")
            node = frontier.remove(maze.find_goal())
            maze.explored_count+=1
            print("node state",node.state)
            if node.state == maze.find_goal():
                actions = []
                states = []
                while node.parent is not None:
                    states.append(node.state)
                    actions.append(node.action)
                    node = node.parent
                maze.solution = [actions,states]
                maze.render(maze.explored,maze.solution[1])
                print("Maze solved succesfuly.")
                return
            maze.explored.add(node.state)
            if maze.Show_Solution_Cli == True:
                maze.render(maze.explored)
                time.sleep(1)
                os.system('clear')
            for (action,state) in maze.neighbours(node.state):
                if (state not in maze.explored) and (frontier.contains_state(state)==False):
                    child = Node(state = state,parent = node,action = action)
                    frontier.add(child) 
    
maze =Maze("/home/prajapatiharshit511/AI_ML_course/projects/Maze_Solver/maze.txt","A","B",True)
maze.loadMap()
print("Start : ",maze.find_start())
print("Goal: ",maze.find_goal())
maze.solve()