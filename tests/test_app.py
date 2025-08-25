import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_add_item_success(client, mocker):
    mocker.patch('utils.helper.add_process')
    response = client.post('/lru', data={'key': 'foo', 'value': 'bar'})
    assert response.status_code == 201
    assert response.get_json()['message'] == 'Successfully added'

def test_add_item_missing_key(client):
    response = client.post('/lru', data={'value': 'bar'})
    assert response.status_code == 400
    assert 'error' in response.get_json()

def test_add_item_missing_value(client):
    response = client.post('/lru', data={'key': 'foo'})
    assert response.status_code == 400
    assert 'error' in response.get_json()

def test_get_item_success(client, mocker):
    mocker.patch('utils.helper.get_process', return_value='bar')
    response = client.get('/lru?key=foo')
    assert response.status_code == 200
    assert response.get_json()['result'] == 'bar'

def test_get_item_not_found(client, mocker):
    mocker.patch('utils.helper.get_process', side_effect=KeyError)
    response = client.get('/lru?key=food')
    assert response.status_code == 404
    assert 'error' in response.get_json()

def test_update_item_success(client, mocker):
    mocker.patch('utils.helper.update_process')
    response = client.put('/lru', data={'key': 'foo', 'value': 'baz'})
    assert response.status_code == 200
    assert response.get_json()['message'] == 'Successfully updated'

def test_update_item_missing_key(client):
    response = client.put('/lru', data={'value': 'baz'})
    assert response.status_code == 400
    assert 'error' in response.get_json()

def test_update_item_missing_value(client):
    response = client.put('/lru', data={'key': 'foo'})
    assert response.status_code == 400
    assert 'error' in response.get_json()

def test_update_item_not_found(client, mocker):
    mocker.patch('utils.helper.update_process', side_effect=KeyError)
    response = client.put('/lru', data={'key': 'food', 'value': 'baz'})
    assert response.status_code == 404
    assert 'error' in response.get_json()

def test_delete_item_success(client, mocker):
    mocker.patch('utils.helper.remove_process')
    response = client.delete('/lru', data={'key': 'foo'})
    assert response.status_code == 200
    assert response.get_json()['message'] == 'Successfully deleted'

def test_delete_item_missing_key(client):
    response = client.delete('/lru')
    assert response.status_code == 400
    assert 'error' in response.get_json()

def test_delete_item_not_found(client, mocker):
    mocker.patch('utils.helper.remove_process', side_effect=KeyError)
    response = client.delete('/lru', data={'key': 'foo'})
    assert response.status_code == 404
    assert 'error' in response.get_json()