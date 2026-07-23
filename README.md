# Minimax & Alpha-Beta Pruning

A Python implementation of the **Minimax algorithm** and **Alpha-Beta Pruning** for adversarial search and game-tree decision making.

The project demonstrates how an intelligent agent can evaluate possible future states, alternate between maximizing and minimizing players, determine the optimal root value, and improve search efficiency by pruning branches that cannot affect the final decision.

## Key Features

- Recursive Minimax game-tree search
- Alpha-Beta Pruning optimization
- Alternating MAX and MIN decision levels
- Tracking and reporting of pruned nodes
- Support for positive and negative infinity values
- JSON-based game-tree input
- Command-line execution

## How It Works

Minimax recursively evaluates a game tree assuming both players make optimal decisions:

- **MAX nodes** select the highest available value.
- **MIN nodes** select the lowest available value.

Alpha-Beta Pruning improves the search by maintaining two bounds:

- **Alpha:** the best value currently available to the maximizing player
- **Beta:** the best value currently available to the minimizing player

When `alpha >= beta`, the remaining branches can no longer affect the final decision and are pruned.

The implementation also uses `collect_removed_subtree()` to track and report the nodes skipped during pruning.

## Technologies & Concepts

- Python
- Artificial Intelligence
- Minimax
- Alpha-Beta Pruning
- Adversarial Search
- Recursive Algorithms
- JSON Data Processing
- Algorithm Design

## Running the Program

The program accepts a JSON file representing a game tree.

Example command:

`python abpruning.py test_cases/test_case_1.json`

The program outputs:

- The calculated optimal value at the root node
- The nodes removed from active evaluation through Alpha-Beta Pruning

## What I Learned

This project strengthened my understanding of:

- Recursive game-tree search
- Adversarial AI decision making
- Minimax implementation
- Alpha-Beta search optimization
- Managing alpha and beta bounds
- Identifying branches that can safely be pruned
- Processing configurable tree structures using JSON

It demonstrated how an optimized search algorithm can produce the same optimal decision as a full Minimax search while avoiding unnecessary computation.

## Author

**Ahmed Al-Nawasany**  
Bachelor of Computer Science  
Specialisation in Artificial Intelligence  
University of Adelaide
