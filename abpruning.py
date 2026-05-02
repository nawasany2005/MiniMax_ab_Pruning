import json
import sys
import math


def convert_value(value):
    if value == "inf":
        return math.inf
    elif value == "-inf":
        return -math.inf
    else:
        return value


def format_value(value):
    if value == math.inf:
        return "inf"
    elif value == -math.inf:
        return "-inf"
    else:
        return str(value)


def collect_removed_subtree(node_name, is_max_node, nodes, removed_nodes):
    node = nodes[node_name]#Nestakhdem dih lama aplha-beta ye skip a branch to print all removed nodes

    if "value" in node:#base case lama el yeb2a el node leaf, nebda2 ne pop back
        value = convert_value(node["value"])
        removed_nodes[node_name] = value
        return value

    child_values = []#list only for this function call

    for child_name in node["children"]:#recursively collect all children of removed subtree
        child_value = collect_removed_subtree(
            child_name,
            not is_max_node,
            nodes,
            removed_nodes
        )
        child_values.append(child_value)#7ot el child_value el ehna 3amaleen negeebo bbel recursive call fel list
    #make choice:
    if is_max_node:
        result = max(child_values)
    else:
        result = min(child_values)

    removed_nodes[node_name] = result#store the removed internal node
    return result


def alpha_beta(node_name, is_max_node, alpha, beta, nodes, removed_nodes):
    node = nodes[node_name]#current node

    if "value" in node:#base case
        return convert_value(node["value"])

    children = node["children"]#take the list of child nodes from this node
    #Note: we dont use child values = [] because in minimax we used to collect all
    #children then decide but now we update immediatly

    if is_max_node:
        best_value = -math.inf#- inf because it wants biggest

        for index, child_name in enumerate(children):#enumerate so that we can have index
            child_value = alpha_beta(#solve this child subtree using alpha beta and give back value
                child_name,
                not is_max_node,
                alpha,
                beta,
                nodes,
                removed_nodes
            )

            best_value = max(best_value, child_value)#after each child Max updates its best value
            alpha = max(alpha, best_value)

            if alpha >= beta:#cndition to prune
                #if prune, collect pruned nodes for tracking
                for remaining_child in children[index + 1:]:
                    collect_removed_subtree(
                        remaining_child,
                        not is_max_node,
                        nodes,
                        removed_nodes
                    )
                break

        return best_value

    else:#exact same logic but for a minimum level
        best_value = math.inf

        for index, child_name in enumerate(children):
            child_value = alpha_beta(
                child_name,
                not is_max_node,
                alpha,
                beta,
                nodes,
                removed_nodes
            )

            best_value = min(best_value, child_value)
            beta = min(beta, best_value)

            if beta <= alpha:
                for remaining_child in children[index + 1:]:
                    collect_removed_subtree(
                        remaining_child,
                        not is_max_node,
                        nodes,
                        removed_nodes
                    )
                break

        return best_value


def main():
    if len(sys.argv) != 2:
        print("Usage: python abpruning.py test_cases/test_case_1.json")
        return

    file_path = sys.argv[1]

    with open(file_path, "r") as file:
        data = json.load(file)

    root = data["root"]
    nodes = data["nodes"]
    maximizing_player = data["maximizing_player"]

    removed_nodes = {}

    root_value = alpha_beta(
        root,
        maximizing_player,
        -math.inf,
        math.inf,
        nodes,
        removed_nodes
    )

    print(f"root value: {format_value(root_value)}")
    print("removed nodes:")

    for node_name in sorted(removed_nodes):
        print(f"{node_name}: {format_value(removed_nodes[node_name])}")


if __name__ == "__main__":
    main()