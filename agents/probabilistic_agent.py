"""
Probabilistic Agent - RoboMind Project
SE444 - Artificial Intelligence Course Project

TODO: Implement probabilistic reasoning with Bayes' rule
Phase 3 of the project (Week 5-6)
"""

from environment import GridWorld
from ai_core.bayes_reasoning import (bayes_update, compute_evidence, update_belief_map, sensor_model)


class ProbabilisticAgent:
    """
    An agent that uses Bayesian reasoning to handle uncertainty.
    """
    
    def __init__(self, environment: GridWorld):
        """Initialize the probabilistic agent."""
        self.env = environment # this to store the environment to interact with the gridworld
        self.beliefs = {}  # Belief map: position -> probability
        initialBelief = 0.35 # to set initial belief for each cell
        for rows in range(self.env.height): # to loop through all rows
            for columns in range(self.env.width): # to loop through all columns
                self.beliefs[(rows, columns)] = initialBelief # setting initial belief for each cell
        self.previous_pos = None # this to store the previous position of the agent
        
    def update_beliefs(self, sensor_reading, position): 
        """Update beliefs using Bayes' rule."""
        readingFlag = bool(sensor_reading) # this line is to convert sensor reading to boolean
        local_cells = [position] + self.env.get_neighbors(position) # this line is to get the current position and its neighbors
        local_map = {cell: self.beliefs[cell] for cell in local_cells} # we use this to create a local belief map for the current position and its neighbors
        updated_local = update_belief_map(local_map, readingFlag) # to update the local belief map using the sensor reading
        for cell, prob in updated_local.items(): # to loop through the updated local belief map
            self.beliefs[cell] = prob # this line is to update the global belief map with the updated local beliefs
    
    def act(self):
        """Decide action based on probabilistic beliefs."""
        currentPosition = self.env.agent_pos # using this to get the current position of the agent
        neighbors = self.env.get_neighbors(currentPosition) # to get the neighboring cells of the current position
        if not neighbors: 
            return currentPosition # if there are no neighbors, stay in place
        visited = getattr(self.env, 'visited', set()) # to get the set of visited cells from the environment
        unvisited_neighbors = [cell for cell in neighbors if cell not in visited] # to filter unvisited neighboring cells by checking against visited set
        if unvisited_neighbors:
            base_candidates = unvisited_neighbors # prefer unvisited neighbors
        else:
            base_candidates = neighbors # otherwise consider all neighbors
        candidates = [cell for cell in base_candidates if cell != self.previous_pos] # avoid backtracking to previous position by filtering candidates
        if not candidates: 
            candidates = base_candidates # if all candidates are previous position, allow backtracking
        goal_row, goal_col = self.env.goal # to get the goal position from the environment

        def score(cell):
            belief = self.beliefs.get(cell, 0.35) # to get the belief of the cell from the belief map
            dist = abs(cell[0] - goal_row) + abs(cell[1] - goal_col) # to calculate the Manhattan distance to the goal
            return dist + belief * 5.0 # risk penalty based on belief of obstacle
        
        nextPosition = min(candidates, key=score) # we use this to select the candidate with the lowest score
        self.previous_pos = currentPosition # to update the previous position
        return nextPosition 