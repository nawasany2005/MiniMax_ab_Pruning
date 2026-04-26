import json #test case file is .json
import sys#command line
import math#for infinity handling


def convert_value(value):#to convert the infinity from string to value
    if value == "inf":
        return math.inf
    elif value == "-inf":
        return -math.inf
    else:
        return value#ay 7aga tanya stays the same


def format_value(value):#when printing, we want to convert from value back to str
    if value == math.inf:
        return "inf"
    elif value == -math.inf:
        return "-inf"
    else:
        return str(value)# w law rakam, 7awelo string bardo because print needs a text representation


def minimax(node_name, is_max_node, nodes, node_values):
    node = nodes[node_name]#current node

    if "value" in node:#law leaf, return value w khalas
        return convert_value(node["value"])

    child_values = []#put the children here to choose from later

    #visit each child of the current node, one by one
    for child_name in node["children"]:#loop and recursively call children
        child_value = minimax(child_name, not is_max_node, nodes, node_values)#matensash en ehna benerga3 hena ba3d akher return ne7ot el value fi child_value
        child_values.append(child_value)#put children in list

    if is_max_node:#make the choice
        result = max(child_values)
    else:
        result = min(child_values)

    node_values[node_name] = result
    return result#stack


def main():
    if len(sys.argv) != 2:
        print("Usage: python minimax.py test_cases/test_case_1.json")
        return

    file_path = sys.argv[1]

    with open(file_path, "r") as file:
        data = json.load(file)

    root = data["root"]
    nodes = data["nodes"]
    maximizing_player = data["maximizing_player"]

    node_values = {}

    minimax(root, maximizing_player, nodes, node_values)

    print("node values:")
    for node_name, value in node_values.items():
        print(f"{node_name}: {format_value(value)}")


if __name__ == "__main__":
    main()