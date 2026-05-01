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


