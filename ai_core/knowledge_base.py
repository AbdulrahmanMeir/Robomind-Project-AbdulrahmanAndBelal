"""
Knowledge Base - Logic Reasoning Module
SE444 - Artificial Intelligence Course Project

TODO: Implement propositional logic knowledge base with inference
Phase 2 (Week 3-4)
"""

from typing import Set, List


class KnowledgeBase:
    """
    A simple knowledge base for propositional logic.
    
    Stores facts and rules, performs forward chaining inference.
    """
    
    def __init__(self):
        """Initialize empty knowledge base."""
        self.facts = set()   # Known facts: "Safe(2,3)", "Obstacle(4,5)"
        self.rules = []      # Rules: ("A", "B", "C") means "A AND B → C"
    
    def tell(self, fact: str):
        """
        Add a fact to the knowledge base.
        
        Args:
            fact: A proposition like "Safe(2,3)" or "Explored(5,6)"
        
        Example:
            >>> kb = KnowledgeBase()
            >>> kb.tell("Safe(2,3)")
            >>> kb.tell("Free(2,3)")
        """
        # TODO: Implement
        self.facts.add(fact) # This is used to add a fact to the knowledge base
        print(f"Added fact: {fact}") # confirmation message
    
    def add_rule(self, premises: List[str], conclusion: str): # premises is a list of strings
        """
        Add an inference rule.
        
        Args:
            premises: List of propositions that must all be true
            conclusion: Proposition that follows from premises
        
        Example:
            >>> kb.add_rule(["Safe(X)", "Free(X)"], "CanMove(X)")
            This means: If Safe(X) AND Free(X) then CanMove(X)
        """
        # TODO: Implement
        self.rules.append((premises, conclusion)) # This is used to add a rule to the knowledge base(append)
        print(f"Added rule: {' AND '.join(premises)} → {conclusion}") # confirmation message
    
    def ask(self, query: str) -> bool: # Used to ask if a fact is in the knowledge base 
        """
        Check if a query can be inferred from the knowledge base.
        
        Args:
            query: A proposition to check
        
        Returns:
            True if query is known or can be inferred, False otherwise
        
        Example:
            >>> kb.ask("Safe(2,3)")
            True
        """
        self.infer() # To ensure all possible inferences are made before asking
        return query in self.facts
    
    def infer(self): # This is used to infer new facts from existing facts and rules
        """
        Apply forward chaining to derive new facts from rules.
        
        Forward chaining:
            1. For each rule: check if all premises are satisfied
            2. If yes, add conclusion to facts
            3. Repeat until no new facts can be derived
        
        Example:
            >>> kb.tell("Safe(2,3)")
            >>> kb.tell("Free(2,3)")
            >>> kb.add_rule(["Safe(2,3)", "Free(2,3)"], "CanMove(2,3)")
            >>> kb.infer()
            >>> kb.ask("CanMove(2,3)")
            True
        """
        newlyADded = True # We are using a flag to check if new facts are added
        while newlyADded: # While new facts are being added
            newlyADded = False # Set to false at the start of each iteration to check if new facts are added
            for premises, conclusion in self.rules: # For each rule in the knowledge base we check if all premises are satisfied
                if all(premise in self.facts for premise in premises): # If all premises are satisfied then we add the conclusion to the facts
                    if conclusion not in self.facts: # We use this to check if the conclusion is already in the facts
                        self.facts.add(conclusion) # conclusion is added to the facts here
                        print(f"Inferred new fact: {conclusion}") # confirmation message
                        newlyADded = True # Set the flag to true to indicate that a new fact has been added
    def __str__(self) -> str: # This method is used to print the knowledge base facts and rules
        """String representation of KB."""
        return f"KB with {len(self.facts)} facts and {len(self.rules)} rules"


# ============================================================================
# Testing Code
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  Testing Knowledge Base")
    print("=" * 60 + "\n")
    
    # Create KB
    kb = KnowledgeBase()
    
    # Add some facts
    print("Adding facts...")
    kb.tell("Safe(2,3)")
    kb.tell("Free(2,3)")
    kb.tell("Adjacent(2,3,2,4)")
    
    # Add some rules
    print("\nAdding rules...")
    kb.add_rule(["Safe(2,3)", "Free(2,3)"], "CanMove(2,3)")
    kb.add_rule(["Safe(2,3)", "Adjacent(2,3,2,4)", "Free(2,4)"], "SafePath(2,3,2,4)")
    
    # Query
    print("\nQuerying...")
    print(f"Is Safe(2,3) known? {kb.ask('Safe(2,3)')}")
    print(f"Is Obstacle(2,3) known? {kb.ask('Obstacle(2,3)')}")
    
    # Try inference
    print("\nTrying inference...")
    try:
        kb.infer()
        print(f"After inference, is CanMove(2,3) known? {kb.ask('CanMove(2,3)')}")
    except NotImplementedError:
        print("⚠️  Forward chaining not implemented yet!")
    
    print(f"\n{kb}")
    print("\n💡 Tip: Implement forward chaining to automatically derive new facts!")

