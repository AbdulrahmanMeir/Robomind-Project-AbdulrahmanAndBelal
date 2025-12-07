"""
RoboMind - Main Entry Point
SE444 - Artificial Intelligence Course Project

Run different modes of the simulation:
    python main.py --demo              # Run environment demo
    python main.py --test-search       # Test search algorithms
    python main.py --test-logic        # Test logic agent
    python main.py --test-probability  # Test probabilistic agent
    python main.py --test-hybrid       # Test hybrid agent
    python main.py --experiment all    # Run all experiments
"""

import argparse
import sys
import pygame
from environment import GridWorld, demo as env_demo

# Import agent modules (students will implement these)
try:
    from agents.search_agent import SearchAgent
except ImportError:
    SearchAgent = None
    
try:
    from agents.logic_agent import LogicAgent
except ImportError:
    LogicAgent = None
    
try:
    from agents.probabilistic_agent import ProbabilisticAgent
except ImportError:
    ProbabilisticAgent = None
    
try:
    from agents.hybrid_agent import HybridAgent
except ImportError:
    HybridAgent = None


def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60 + "\n")


def run_demo():
    """Run environment demonstration."""
    print_header("RoboMind Environment Demo")
    print("This demo shows the grid world environment.")
    print("Use arrow keys to move the agent manually.")
    print("Press 'R' to reset to start position.\n")
    env_demo()


def test_search():
    """Test search algorithms."""
    print_header("Testing Search Algorithms")
    
    if SearchAgent is None:
        print("❌ SearchAgent not implemented yet!")
        print("Please implement agents/search_agent.py")
        return
    
    # Create environment
    env = GridWorld(width=10, height=10, cell_size=50)
    env.add_random_obstacles(20)
    env.start = (0, 0)
    env.goal = (9, 9)
    
    print(f"Grid Size: {env.width}x{env.height}")
    print(f"Start: {env.start}")
    print(f"Goal: {env.goal}")
    print(f"Obstacles: {(env.grid == 1).sum()}\n")
    
    # Create agent
    agent = SearchAgent(env)
    
    # Test each algorithm
    algorithms = ['bfs', 'ucs', 'astar']
    results = {}
    
    for algo in algorithms:
        print(f"Running {algo.upper()}...")
        try:
            path, cost, expanded = agent.search(algo)
            results[algo] = {
                'path_length': len(path),
                'cost': cost,
                'expanded': expanded,
                'success': path is not None
            }
            print(f"  ✓ Path found! Length: {len(path)}, Cost: {cost}, Expanded: {expanded}")
        except NotImplementedError:
            print(f"  ⚠️  {algo.upper()} not implemented yet")
            results[algo] = {'success': False}
        except Exception as e:
            print(f"  ❌ Error: {str(e)}")
            results[algo] = {'success': False}
    
    # Summary
    print("\n" + "-" * 60)
    print("SUMMARY:")
    print("-" * 60)
    print(f"{'Algorithm':<12} {'Success':<10} {'Path Length':<12} {'Nodes Expanded':<15}")
    print("-" * 60)
    for algo, result in results.items():
        if result['success']:
            print(f"{algo.upper():<12} {'✓':<10} {result['path_length']:<12} {result['expanded']:<15}")
        else:
            print(f"{algo.upper():<12} {'✗':<10} {'-':<12} {'-':<15}")
    print("-" * 60)


def test_logic():
    """Test logic-based agent."""
    print_header("Testing Logic Agent")
    if LogicAgent is None:
        print("❌ LogicAgent not implemented yet!")
        print("Please implement agents/logic_agent.py")
        return
    environment = GridWorld(width=10, height=10, cell_size=60) # i picked 10x10 grid size with 60 ceell size
    environment.add_random_obstacles(20) # picked the same random obstacles as the doctor put for search testing
    environment.start = (0, 0) # circle starts here
    environment.goal = (environment.height - 1, environment.width - 1)# goal is bottom right corner
    environment.agent_pos = environment.start # here make sure agent starts at the start position
    print(f"Grid Size: {environment.width}x{environment.height}") # here we print the grid size
    print(f"Start: {environment.start}") # for this we print the start position
    print(f"Goal: {environment.goal}") # here we print the goal position
    print("\n For window controls only: close window to end test, logic agent will move without you needing to press anything.\n")
    agent = LogicAgent(environment) # here we initialize the logic agent with the environment
    environment.init_display() # 
    steps = 0 # i set steps to 0
    max_steps = 100 # for here to avoid infinite loops i set max steps to 100
    while environment.running and steps < max_steps and not environment.is_goal(environment.agent_pos):
        if not environment.handle_events():
            break # for these previous lines we handle the events and check if the environment is still running and if we reached max steps or goal
        environment.visited.add(environment.agent_pos) #i added the current position to visited set
        agent.perceive() # here the agent perceives the environment
        agent.reason() # here the agent reasons based on knowledge base
        agent.act() # here the agent acts based on reasoning
        environment.render() # render is used to update the display
        pygame.time.delay(100) # to make the demo viewable i added a delay of 100 ms
        steps += 1 # increment steps
    environment.close() # here we close the environment after the loop ends
    print("\ntesting finished:)") 
    print(f"Total step count  {steps}")
    print(f"reached goal? {'Yes' if environment.is_goal(environment.agent_pos) else 'No'}")


def test_probability():
    """Test probabilistic agent."""
    print_header("Testing Probabilistic Agent")
    
    if ProbabilisticAgent is None: 
        print("❌ ProbabilisticAgent not implemented yet!")
        print("Please implement agents/probabilistic_agent.py")
        return
    environment = GridWorld(width=10, height=10, cell_size=60) # i picked 10x10 grid size with 60 ceell size
    environment.add_random_obstacles(20) # we picked the same random obstacles as the doctor put for search testing
    environment.start = (0, 0) # the circle starts here
    environment.goal = (environment.height - 1, environment.width - 1) # we set the goal to bottom right corner
    environment.agent_pos = environment.start
    print(f"Grid Size: {environment.width}x{environment.height}") # we print the grid size
    print(f"Start: {environment.start}") # here we print the start position
    print(f"Goal: {environment.goal}") # here we print the goal position
    print("\n For window controls only: close window to end test, probabilistic agent will move without you needing to press anything.\n")
    agent = ProbabilisticAgent(environment) # this line to initialize the probabilistic agent with the environment
    environment.init_display() # this line to initialize the display
    steps = 0 # we set steps to 0
    max_steps = 100 # to avoid infinite loops we set max steps to 100
    while environment.running and steps < max_steps and not environment.is_goal(environment.agent_pos): 
        if not environment.handle_events():
            break # the while loop above is to handle events and check if environment is running and if we reached max steps or goal
        row, column = environment.agent_pos # to get the current position of the agent
        neighbor_coordinates = [(row -1, column), (row +1, column), (row, column -1), (row, column +1)] # to get the neighbor coordinates
        sensor_readings = False # we set sensor readings to false initially to assume no obstacle detected
        for r, c in neighbor_coordinates:
            if 0 <= r < environment.height and 0 <= c < environment.width:
                if environment.grid[r, c] == 1:
                    sensor_readings = True
                    break # the above lines are to check the neighboring cells for obstacles
        agent.update_beliefs(sensor_readings, environment.agent_pos) # here we update the beliefs based on sensor readings
        next_position = agent.act() # here the agent acts based on updated beliefs
        if next_position is not None:
            environment.agent_pos = next_position # the above lines are to move the agent to the next position          
        environment.visited.add(environment.agent_pos) # we add the current position to visited set to avoid backtracking
        environment.render() # render is used to update the display 
        pygame.time.delay(100) # to make the demo viewable we added a delay of 100 ms
        steps += 1 # counter
    environment.close() # here we close the environment after the loop ends
    print("\ntesting finished:)")
    print(f"Total step count  {steps}")
    print(f"reached goal? {'Yes' if environment.is_goal(environment.agent_pos) else 'No'}")

def test_hybrid():
    """Test hybrid agent."""
    print_header("Testing Hybrid Agent")
    
    if HybridAgent is None:
        print("❌ HybridAgent not implemented yet!")
        print("Please implement agents/hybrid_agent.py")
        return
    
    environment = GridWorld(width=10, height=10, cell_size=60) # i picked 10x10 grid size with 60 ceell size
    environment.add_random_obstacles(20) # we picked the same random obstacles as the doctor put for search testing
    environment.start = (0, 0) # the circle starts here
    environment.goal = (environment.height - 1, environment.width - 1) # to set the goal to bottom right corner
    environment.agent_pos = environment.start # to make sure agent starts at the start position
    print(f"Grid Size: {environment.width}x{environment.height}") # to print the grid size
    print(f"Start: {environment.start}") # to print the start position
    print(f"Goal: {environment.goal}") # to print the goal position
    print("\n For window controls only: close window to end test, hybrid agent will move without you needing to press anything.\n") # here we print some instructions
    agent = HybridAgent(environment) # to initialize the hybrid agent with the environment
    environment.init_display() # to initialize the display
    steps = 0 # to set steps to 0
    max_steps = 100 # to avoid infinite loops we set max steps to 100

    while environment.running and steps < max_steps and not environment.is_goal(environment.agent_pos):
        if not environment.handle_events():
            break # the while loop above is to handle events and check if environment is running and if we reached max steps or goal
        agent.perceive() # here the agent perceives the environment
        agent.reason() # here the agent reasons based on knowledge base
        agent.update_beliefs() # here we update the beliefs based on sensor readings
        agent.act() # here the agent acts based on reasoning and updated beliefs
        environment.render() # render is used to update the display
        pygame.time.delay(100) # to make the demo viewable we added a delay of 100 ms
        steps += 1 # counter
    environment.close() # here we close the environment after the loop ends
    print("\ntesting finished:)")
    print(f"Total step count  {steps}")
    print(f"reached goal? {'Yes' if environment.is_goal(environment.agent_pos) else 'No'}")



def run_experiments():
    """Run comprehensive experiments."""
    print_header("Running All Experiments")
    print("This will run comprehensive tests and generate performance reports.")
    print("Coming soon...")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="RoboMind - SE444 AI Course Project",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --demo              # Run environment demo
  python main.py --test-search       # Test search algorithms  
  python main.py --test-logic        # Test logic agent
  python main.py --test-probability  # Test probabilistic agent
  python main.py --test-hybrid       # Test hybrid agent
  python main.py --experiment all    # Run all experiments
        """
    )
    
    parser.add_argument('--demo', action='store_true',
                       help='Run environment demonstration')
    parser.add_argument('--test-search', action='store_true',
                       help='Test search algorithms')
    parser.add_argument('--test-logic', action='store_true',
                       help='Test logic-based agent')
    parser.add_argument('--test-probability', action='store_true',
                       help='Test probabilistic agent')
    parser.add_argument('--test-hybrid', action='store_true',
                       help='Test hybrid agent')
    parser.add_argument('--experiment', choices=['all', 'search', 'logic', 'probability'],
                       help='Run experiments')
    
    args = parser.parse_args()
    
    # If no arguments, show help
    if len(sys.argv) == 1:
        print_header("Welcome to RoboMind!")
        print("SE444 - Artificial Intelligence Course Project\n")
        print("To get started, run:")
        print("  python main.py --demo\n")
        print("For all options:")
        print("  python main.py --help\n")
        return
    
    # Run requested mode
    if args.demo:
        run_demo()
    elif args.test_search:
        test_search()
    elif args.test_logic:
        test_logic()
    elif args.test_probability:
        test_probability()
    elif args.test_hybrid:
        test_hybrid()
    elif args.experiment:
        run_experiments()


if __name__ == "__main__":
    main()

