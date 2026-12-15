import copy
import id3
from data_processing import remove_records_class
from metrics import measure


def pruning(id3_model, validation_records):
    pruned_model = copy.deepcopy(id3_model)
    non_class_records = remove_records_class(validation_records)

    while True:
        current_accuracy = evaluate_model_accuracy(pruned_model, non_class_records, validation_records)
        best_node_path, best_accuracy = find_best_node_to_prune(
            pruned_model,
            non_class_records,
            validation_records,
        )

        if best_node_path is None or best_accuracy < current_accuracy:
            break

        pruned_model = create_pruned_model_copy(pruned_model, best_node_path)

    return pruned_model


def evaluate_model_accuracy(id3_model, non_class_records, validation_records):
    predicted_records = id3.predict(non_class_records, id3_model)
    scores = measure(predicted_records, validation_records)
    return scores["accuracy"]


def find_best_node_to_prune(id3_model, non_class_records, validation_records):
    node_paths = find_all_internal_node_paths(id3_model["tree"], [])

    best_node_path = None
    best_accuracy = -1.0

    for node_path in node_paths:
        candidate_model = create_pruned_model_copy(id3_model, node_path)
        accuracy = evaluate_model_accuracy(candidate_model, non_class_records, validation_records)
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            best_node_path = node_path

    return best_node_path, best_accuracy


def find_all_internal_node_paths(node, current_path):
    if node["is_leaf"]:
        return []

    paths = []
    for branch_value, child_node in node["branches"].items():
        child_path = current_path + [branch_value]
        child_paths = find_all_internal_node_paths(child_node, child_path)
        paths.extend(child_paths)

    paths.append(current_path)
    return paths


def create_pruned_model_copy(id3_model, node_path):
    copied_model = copy.deepcopy(id3_model)
    copied_tree = copied_model["tree"]

    if len(node_path) == 0:
        copied_model["tree"] = convert_node_to_leaf(copied_tree)
        return copied_model

    parent_node = copied_tree
    for branch_value in node_path[:-1]:
        parent_node = parent_node["branches"][branch_value]

    last_branch = node_path[-1]
    target_node = parent_node["branches"][last_branch]
    parent_node["branches"][last_branch] = convert_node_to_leaf(target_node)

    return copied_model


def convert_node_to_leaf(node):
    return {
        "is_leaf": True,
        "class_label": node["majority_class"],
    }
