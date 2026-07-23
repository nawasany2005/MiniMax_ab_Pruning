# Minimax & Alpha-Beta Pruning

A Python implementation of the **Minimax algorithm** and **Alpha-Beta Pruning** for adversarial search and decision-making in game-tree environments.

The project demonstrates how an intelligent agent can evaluate a tree of possible future states, alternate between maximizing and minimizing players, determine the optimal root value, and improve search efficiency by pruning branches that cannot influence the final decision.

---

## Project Overview

Minimax is a classical Artificial Intelligence algorithm used for decision-making in competitive environments such as two-player games.

The algorithm assumes that:

- One player attempts to **maximize** the final score.
- The opposing player attempts to **minimize** the final score.
- Both players act optimally.

The Minimax algorithm recursively explores the game tree and propagates values from terminal leaf nodes back toward the root.

Alpha-Beta Pruning improves this process by avoiding the evaluation of branches that cannot affect the final Minimax decision.

The project implements this logic using recursive Python functions and JSON-based game-tree inputs.

---

## Key Features

- Recursive implementation of adversarial game-tree search
- Support for alternating MAX and MIN levels
- Minimax decision-making logic
- Alpha-Beta Pruning optimization
- Tracking of pruned branches and removed nodes
- Recursive evaluation of pruned subtrees for reporting purposes
- Support for positive and negative infinity values
- JSON-based game-tree input
- Command-line execution
- Flexible support for different tree structures

---

## Minimax Algorithm

The Minimax algorithm evaluates a game tree recursively.

At each level:

- A **MAX node** selects the highest value among its children.
- A **MIN node** selects the lowest value among its children.

The process continues until terminal leaf nodes are reached.

Their values are then propagated upward through the tree until the optimal value at the root node is determined.

The general decision process is:

1. Start at the root node.
2. Recursively explore each child.
3. Alternate between maximizing and minimizing levels.
4. Evaluate terminal leaf nodes.
5. Propagate values upward.
6. Select the optimal result assuming both players behave optimally.

This provides the optimal decision but may require evaluating every node in the tree.

---

## Alpha-Beta Pruning

Alpha-Beta Pruning improves Minimax by eliminating branches that cannot influence the final result.

Two values are maintained throughout the search:

- **Alpha** — the best value currently available to the maximizing player.
- **Beta** — the best value currently available to the minimizing player.

When the algorithm determines that continuing to explore a branch cannot improve the current decision, the remaining branch is pruned.

For a MAX node, pruning occurs when:

```text
alpha >= beta
