import copy
import json
from typing import Any
import sys


def merge_js_objects(input_1: Any, input_2: Any) -> Any:
    """
    Merges two objects composed of nested dictionaries and lists into a new
    object containing the information of both.  For leaves
    defined in both input_1 and input_2, the value of input_2 is used. 

    THis function deligates to the appropriate sub-function base on data type.

    A copy of the data is returned (so that input objects won't
    be afffected by down-stream modification.
    """
    if not isinstance(input_2, input_1.__class__):
        raise SyntaxError("Cannot merge arguments of different_type.")
    if isinstance(input_2, dict):
        return _merge_dicts(input_1, input_2)
    elif isinstance(input_2, list):
        return _merge_lists(input_1, input_2)
    return input_2  # Leaf node


def _merge_dicts(dict_1: dict, dict_2: dict) -> dict:
    """
    Merges keys from dict_1 and dict_2 into a new dictionary
    handling nesting through merge_js_object.
    """
    dict_out = {}
    dict_1_keys = set(dict_1.keys())
    dict_2_keys = set(dict_2.keys())
    uniq_1_keys = list(dict_1_keys - dict_2_keys)
    uniq_2_keys = list(dict_2_keys - dict_1_keys)
    common_keys = list(dict_1_keys & dict_2_keys)
    for key in uniq_1_keys:
        dict_out[key] = copy.deepcopy(dict_1[key])
    for key in uniq_2_keys:
        dict_out[key] = copy.deepcopy(dict_2[key])
    for key in common_keys:
        dict_out[key] = merge_js_objects(dict_1[key], dict_2[key])
    return dict_out


def _merge_lists(list_1: list, list_2) -> list:
    """
    Merges itesms from list_1 and list_2 into a new list
    handling nesting through merge_js_objects.
    """
    list_out = []
    if len(list_1) >= len(list_2):
        common_len = len(list_2)
        max_len = len(list_1)
        longer_list = list_1
    else:
        common_len = len(list_1)
        max_len = len(list_2)
        longer_list = list_2
    for i in range(common_len):
        list_out.append(merge_js_objects(list_1[i], list_2[i]))
    if common_len == max_len:
        return list_out
    for i in range(common_len, max_len):
        list_out.append(copy.deepcopy(longer_list[i]))
    return list_out


def main(json_file_1, json_file_2):
    """
    Merge and dump two json files.
    """
    with open(json_file_1, "r") as fh:
        obj_1 = json.load(fh)
    with open(json_file_2, "r") as fh:
        obj_2 = json.load(fh)
    print(json.dumps(merge_js_objects(obj_1, obj_2), indent=2))


if __name__=="__main__":
    main(*sys.argv[1:])

