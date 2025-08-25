import pytest
from utils import helper

def setup_function():
    # Clear the tracker before each test
    helper.current_item_tracker.clear()

def test_add_process_adds_item():
    helper.add_process('a', 1)
    assert helper.current_item_tracker['a'] == 1

def test_add_process_eviction():
    helper.add_process('a', 1)
    helper.add_process('b', 2)
    helper.add_process('c', 3)  # Should evict 'a' (capacity 2)
    assert 'a' not in helper.current_item_tracker
    assert 'b' in helper.current_item_tracker
    assert 'c' in helper.current_item_tracker

def test_add_process_moves_existing_to_end():
    helper.add_process('a', 1)
    helper.add_process('b', 2)
    helper.add_process('a', 3)
    keys = list(helper.current_item_tracker.keys())
    assert keys[-1] == 'a'
    assert helper.current_item_tracker['a'] == 3

def test_update_process_success():
    helper.add_process('a', 1)
    helper.update_process('a', 5)
    assert helper.current_item_tracker['a'] == 5

def test_update_process_moves_to_end():
    helper.add_process('a', 1)
    helper.add_process('b', 2)
    helper.update_process('a', 3)
    keys = list(helper.current_item_tracker.keys())
    assert keys[-1] == 'a'

def test_update_process_keyerror():
    with pytest.raises(KeyError):
        helper.update_process('missing', 1)

def test_remove_process_success():
    helper.add_process('a', 1)
    helper.remove_process('a')
    assert 'a' not in helper.current_item_tracker

def test_remove_process_keyerror():
    with pytest.raises(KeyError):
        helper.remove_process('missing')

def test_get_process_returns_value_and_moves_to_end():
    helper.add_process('a', 1)
    helper.add_process('b', 2)
    val = helper.get_process('a')
    assert val == 1
    keys = list(helper.current_item_tracker.keys())
    assert keys[-1] == 'a'

def test_get_process_keyerror():
    with pytest.raises(KeyError):
        helper.get_process('missing')

def test_get_process_all_items():
    helper.add_process('a', 1)
    helper.add_process('b', 2)
    all_items = helper.get_process()
    assert all_items == dict(helper.current_item_tracker)