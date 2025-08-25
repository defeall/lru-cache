# LRU-Cache Flask API

A simple Flask-based REST API implementing an in-memory [Least Recently Used (LRU) cache] with basic CRUD operations.

---

## Features

- **Add** key-value pairs to the cache (`POST /lru`)
- **Get** a value by key or all items (`GET /lru?key=...`)
- **Update** a value by key (`PUT /lru`)
- **Delete** a key (`DELETE /lru`)
- LRU eviction policy: When the cache exceeds its capacity (2 items), the least recently used item is removed.

---

## Requirements

- Python 3.7+
- See `requirements.txt` for dependencies:
  - flask
  - pytest
  - pytest-mock
  - requests

Install dependencies:
```sh
pip install -r requirements.txt
```

---

## Usage

### Run the API

```sh
python app.py
```

The API will be available at `http://localhost:5000`.

---

## API Endpoints

### Add Item

- **POST** `/lru`
- **Form Data:** `key`, `value`
- **Response:**  
  - `201` on success  
  - `400` if missing key/value

### Get Item

- **GET** `/lru?key=yourkey`
- **Response:**  
  - `200` with value  
  - `404` if not found

- **GET** `/lru` (no key)  
  - Returns all items

### Update Item

- **PUT** `/lru`
- **Form Data:** `key`, `value`
- **Response:**  
  - `200` on success  
  - `400` if missing key/value  
  - `404` if key not found

### Delete Item

- **DELETE** `/lru`
- **Form Data:** `key`
- **Response:**  
  - `200` on success  
  - `400` if missing key  
  - `404` if key not found

---

## Testing

Run all tests with:

```sh
pytest
```

Test files:
- `test_app.py` — API endpoint tests
- `test_helper.py` — LRU logic unit tests

---

## Project Structure

```
LRU-Cache/
├── app.py
├── utils/
│   └── helper.py
├── requirements.txt
├── test_app.py
├── test_helper.py
└── README.md
```

---

## License

MIT License