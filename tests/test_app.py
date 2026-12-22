import sys
from pathlib import Path
from unittest.mock import MagicMock, patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import app
from pymongo.errors import ServerSelectionTimeoutError

def test_api():
    r = app.test_client().get('/api')
    assert r.status_code == 200 and isinstance(r.json, list) and len(r.json) == 2

def test_validation():
    r = app.test_client().post('/', data={})
    assert r.status_code == 400 and b'All fields are required' in r.data

def test_success(monkeypatch):
    monkeypatch.setenv('MONGODB_URI', 'mongodb://localhost')
    with patch('app.MongoClient') as client:
        r = app.test_client().post('/', data=dict(name='Test', email='test@example.com', message='Hello'))
        assert r.status_code == 303 and r.location == '/success'
        client.return_value.__enter__.return_value.__getitem__.return_value.submissions.insert_one.assert_called_once()
    assert b'Data submitted successfully' in app.test_client().get('/success').data

def test_database_error(monkeypatch):
    monkeypatch.setenv('MONGODB_URI', 'mongodb://localhost')
    with patch('app.MongoClient', side_effect=ServerSelectionTimeoutError('private detail')):
        r = app.test_client().post('/', data=dict(name='Test', email='test@example.com', message='Hello'))
        assert r.status_code == 503 and b'Unable to save' in r.data
        assert b'private detail' not in r.data and b'Test' in r.data and 'Location' not in r.headers
