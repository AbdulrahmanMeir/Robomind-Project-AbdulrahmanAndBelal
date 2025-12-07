"""
Logic Agent - RoboMind Project
SE444 - Artificial Intelligence Course Project

TODO: Implement logic-based reasoning agent
Phase 2 of the project (Week 3-4)
"""

from environment import GridWorld
from ai_core.knowledge_base import KnowledgeBase


class LogicAgent:
    """
    An agent that uses propositional logic to reason about the world.
    """
    
    def __init__(self, environment: GridWorld): # We are initializing the logic agent here
        """Initialize the logic agent."""
        self.env = environment # The environment is passed as a parameter to the agent
        self.kb = KnowledgeBase() # The knowledge base is initialized here to store facts and rules
        self.previous_pos = None

    def perceive(self): # This method  is needed to perceive the environment and update the knowledge base
        """Perceive the environment and update knowledge base."""
        row, column = self.env.agent_pos # Here we are getting the current position of the agent
        self.kb.tell(f"At({row},{column})") # We are telling the knowledge base the current position of the agent to update its facts
        self.kb.tell(f"Visited({row},{column})") # We are telling the knowledge base that the agent has visited this position to update its facts
        self.kb.tell(f"Free({row},{column})") # We are telling the knowledge base that the current position is free to update its facts
        for nextrow, nextcolumn in self.env.get_neighbors((row, column)): # Using a loop to get the neighboring cells of the current position
            self.kb.tell(f"Adjacent({row},{column},{nextrow},{nextcolumn})") # We are telling the knowledge base that these cells are adjacent to each other
            self.kb.tell(f"Free({nextrow},{nextcolumn})") # We are telling the knowledge base that these neighboring cells are free 
            
    
    def reason(self): 
        """Use logic inference to make decisions."""
        self.kb.infer() # We are calling the infer method of the knowledge base to infer new facts based on existing facts and rules
    
    def act(self):
        """Decide and
          execute next action."""
        row, column = self.env.agent_pos
        neighbors = self.env.get_neighbors((row, column))
        unvisited = []
        for nextrow, nextcolumn in neighbors:
            if not self.kb.ask(f"Visited({nextrow},{nextcolumn})"):
                unvisited.append((nextrow, nextcolumn))
        if unvisited:
            goal_row, goal_col = self.env.goal
            best_neighbor = min(
                unvisited,
                key=lambda cell: abs(cell[0] - goal_row) + abs(cell[1] - goal_col)
            )
            self.previous_pos = (row, column)
            self.env.agent_pos = best_neighbor
            return
        if neighbors:
            goal_row, goal_col = self.env.goal
            candidates = [cell for cell in neighbors if cell != self.previous_pos]
            if not candidates:
                candidates = neighbors

            best_neighbor = min(
                candidates,
                key=lambda cell: abs(cell[0] - goal_row) + abs(cell[1] - goal_col)
            )
            self.previous_pos = (row, column)
            self.env.agent_pos = best_neighbor

