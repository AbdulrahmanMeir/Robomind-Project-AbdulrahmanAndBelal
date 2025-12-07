"""
Hybrid Agent - RoboMind Project
SE444 - Artificial Intelligence Course Project

TODO: Integrate search + logic + probability
Phase 4 of the project (Week 7-8) - Final Integration
"""

from environment import GridWorld
from agents.search_agent import SearchAgent
from ai_core.knowledge_base import KnowledgeBase
from ai_core.bayes_reasoning import bayes_update, update_belief_map


class HybridAgent:
    """
    A rational agent that integrates search, logic, and probabilistic reasoning.
    """
    
    def __init__(self, environment: GridWorld):
        """Initialize the hybrid agent."""
        self.env = environment # Store the environment in self.env
        self.search_agent = SearchAgent(environment) # here is to initialize the search agent
        self.kb = KnowledgeBase() # we initialize the knowledge base for logic reasoning
        self.beliefs = {} # Belief map for probabilistic reasoning
        initial_belief = 0.35 # this line is to set the initial belief for each cell
        for r in range(self.env.height):
            for c in range(self.env.width):
                self.beliefs[(r, c)] = initial_belief # these for loops are to populate the belief map with initial beliefs
        self.search_path = [] # to store the planned search path
        self.search_index = 0 # here we did this to track the current index in the search path
        self.previous_pos = None # to store the previous position of the agent
        self.last_sensor_reading = None # to store the last sensor reading
        
    def perceive(self):
        """
        Get sensor readings from environment.
        May be noisy - need probability!
        """
        # TODO: Implement
        row, col = self.env.agent_pos # to get the current position of the agent
        self.kb.tell(f"At({row},{col})") # here we tell the knowledge base the current position of the agent
        self.kb.tell(f"Visited({row},{col})") # we tell the knowledge base that the agent has visited this position
        self.kb.tell(f"Free({row},{col})") # i tell the knowledge base that the current position is free
        obstacle_seen = False # here false because we assume no obstacle seen initially
        for nextrow, nextcol in self.env.get_neighbors((row, col)):
            self.kb.tell(f"Adjacent({row},{col},{nextrow},{nextcol})")
            if self.env.grid[nextrow, nextcol] == 1:
                self.kb.tell(f"Obstacle({nextrow},{nextcol})")
                obstacle_seen = True
            else:
                self.kb.tell(f"Free({nextrow},{nextcol})") # here the for loop and the ifs and the elses are to update the knowledge base with information about neighboring cells
        self.last_sensor_reading = obstacle_seen # finally we store the sensor reading indicating if an obstacle was seen or not
    
    def plan(self):
        """
        Use search algorithms to plan path to goal.
        """
        # TODO: Implement
        try:
            path, cost, expanded = self.search_agent.search("astar")
            if path is None:
                self.search_path = []
                self.search_index = 0
            else:
                self.search_path = path
                self.search_index = 0
        except NotImplementedError:
            self.search_path = []
            self.search_index = 0 # the whole point of this try and except blocks is to plan a path to the goal using the search agent and store it in self.search_path
    
    def reason(self):
        """
        Use logic to infer safe moves and update knowledge base.
        """
        # TODO: Implement
        self.kb.infer() # we call the infer method of the knowledge base to infer new facts based on existing facts and rules
       
    
    def update_beliefs(self):
        """
        Use Bayesian inference to handle uncertain sensor readings.
        """
        # TODO: Implement
        if self.last_sensor_reading is None:
            return # nothing to update if no sensor reading
        reading_flag = bool(self.last_sensor_reading) # convert sensor reading to boolean
        current_pos = self.env.agent_pos # get the current position of the agent
        local_cells = [current_pos] + self.env.get_neighbors(current_pos) # get current position and its neighbors
        local_map = {cell: self.beliefs[cell] for cell in local_cells} # this to create a local belief map for the current position and its neighbors
        updated_local = update_belief_map(local_map, reading_flag, sensor_accuracy=0.9) # for updating the local belief map using the sensor reading
        for cell, prob in updated_local.items():
            self.beliefs[cell] = prob # for for loop here is to update the global belief map with the updated local beliefs

    
    def act(self):
        """
        we integrate all reasonining techniques to decide next action.
        
        Strategy:
            1. If goal is visible and path is clear → use search
            2. If uncertain about obstacles → use probability
            3. If need to infer hidden info → use logic
        """
        row, col = self.env.agent_pos # for this we put row and column to get the current position of the agent
        if not self.search_path or self.search_index >= len(self.search_path):
            self.plan() # if here is to check if there is no planned search path or if we have reached the end of the path, then we call the plan method to create a new path
        neighbors = self.env.get_neighbors((row, col)) # neighbors variable is to get the neighboring cells of the current position
        if not neighbors:
            return  # just return because nowhere to go 
        planned_next = None # to store the next planned position
        while self.search_index < len(self.search_path):
            step = self.search_path[self.search_index]
            if step in neighbors:
                planned_next = step
                break
            else:
                self.search_index += 1 # this while block is to find the next step in the planned search path that is a neighbor of the current position
        if planned_next is not None:
            p_obstacle = self.beliefs.get(planned_next, 0.35)
            if p_obstacle < 0.7:
                self.previous_pos = (row, col)
                self.env.agent_pos = planned_next
                self.search_index += 1
                return # these if statements are to check the belief of obstacle in the planned next position and move there if the belief is low enough 
        goal_row, goal_col = self.env.goal # to get the goal position from the environment

        def score(cell):
            r, c = cell # row and column
            distance = abs(r - goal_row) + abs(c - goal_col) # Manhattan distance to goal
            p_obstacle = self.beliefs.get(cell, 0.35) # var intialization to get the belief of obstacle in the cell
            risk_penalty = 5.0 * p_obstacle # risk penalty based on belief of obstacle
            backtrack_penalty = 0.5 if self.previous_pos and cell == self.previous_pos else 0.0 # penalty for backtracking
            return distance + risk_penalty + backtrack_penalty # return the total score for the cell

        best_neighbor = min(neighbors, key=score) # to select the neighbor with the lowest score
        self.previous_pos = (row, col) # update the previous position
        self.env.agent_pos = best_neighbor # move to the best neighbor


        # Example usage
if __name__ == "__main__":
    print("Hybrid Agent - combines Search + Logic + Probability")
    print("This is the final phase - integrate everything!")

