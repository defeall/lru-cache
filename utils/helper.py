from collections import OrderedDict
current_item_tracker = OrderedDict()

def add_process(k, v):
    if k in current_item_tracker:
        current_item_tracker.move_to_end(k)
    elif len(current_item_tracker) >= 2:
        current_item_tracker.popitem(last=False)
    current_item_tracker[k] = v

def update_process(k, v):
    if k not in current_item_tracker:
        raise KeyError("Key not found")
    current_item_tracker[k] = v
    current_item_tracker.move_to_end(k)

def remove_process(k):
    if k not in current_item_tracker:
        raise KeyError("Key not found")
    del current_item_tracker[k]

def get_process(k=None):
    if k is None:
        return dict(current_item_tracker)  # Return all items
    if k not in current_item_tracker:
        raise KeyError("Key not found")
    current_item_tracker.move_to_end(k)
    return current_item_tracker[k]
