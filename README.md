# Python MongoDB Docker

A Python script that connects to MongoDB running in a Docker container and demonstrates basic CRUD operations.

## Prerequisites

Make sure the following are installed on your machine:

- [Python 3.8+](https://www.python.org/downloads/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [VS Code](https://code.visualstudio.com/)
- [VS Code Python Extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python)

---

## Project Structure

```
Python-MongoDB/
├── docker-compose.yml   # Defines the MongoDB Docker service
├── mongo_client.py      # Python script with CRUD operations
├── requirements.txt     # Python dependencies
└── README.md
```

---

## Setup & Run

### 1. Clone the repository

```bash
git clone https://github.com/sushant144/Python-MongoDB.git
cd Python-MongoDB
```

### 2. Open in VS Code

```bash
code .
```

### 3. Create a virtual environment

Open the VS Code terminal (`Ctrl+`` ` or **Terminal → New Terminal**) and run:

```bash
python -m venv venv
```

Activate it:

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **macOS / Linux:**
  ```bash
  source venv/bin/activate
  ```

VS Code will prompt you to select the new virtual environment as the Python interpreter — click **Yes**.  
Or manually select it: `Ctrl+Shift+P` → **Python: Select Interpreter** → choose `./venv`.

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start MongoDB in Docker

Make sure Docker Desktop is running, then:

```bash
docker-compose up -d
```

Verify the container is running:

```bash
docker ps
```

You should see a `mongodb` container on port `27017`.

### 6. Run the script

```bash
python mongo_client.py
```

Expected output:

```
Connected to MongoDB successfully.
Inserted 3 documents: [...]

All users:
  {'name': 'Alice', 'email': 'alice@example.com', 'age': 30}
  {'name': 'Bob',   'email': 'bob@example.com',   'age': 25}
  {'name': 'Carol', 'email': 'carol@example.com', 'age': 35}

Updating Bob's age to 26:
Matched: 1, Modified: 1

Users older than 28:
  {'name': 'Alice', 'email': 'alice@example.com', 'age': 30}
  {'name': 'Carol', 'email': 'carol@example.com', 'age': 35}

Deleting Carol:
Deleted: 1 document(s)

Final user list:
  {'name': 'Alice', 'email': 'alice@example.com', 'age': 30}
  {'name': 'Bob',   'email': 'bob@example.com',   'age': 26}

Collection dropped. Done.
```

---

## Configuration

Connection settings can be overridden with environment variables — no code changes needed:

| Variable | Default | Description |
|---|---|---|
| `MONGO_HOST` | `localhost` | MongoDB host |
| `MONGO_PORT` | `27017` | MongoDB port |
| `MONGO_USER` | `admin` | Username |
| `MONGO_PASSWORD` | `password` | Password |
| `MONGO_DB` | `testdb` | Database name |

Example:

```bash
MONGO_HOST=localhost MONGO_PASSWORD=mypassword python mongo_client.py
```

---

## Stop MongoDB

When finished, stop and remove the container:

```bash
docker-compose down
```

To also delete the stored data volume:

```bash
docker-compose down -v
```

---

## Troubleshooting

**`Could not connect to MongoDB`**  
- Confirm Docker Desktop is running.  
- Run `docker ps` and check the `mongodb` container is listed.  
- Make sure nothing else is using port `27017`.

**`ModuleNotFoundError: No module named 'pymongo'`**  
- Ensure your virtual environment is activated (you should see `(venv)` in the terminal prompt).  
- Re-run `pip install -r requirements.txt`.

**VS Code does not detect the virtual environment**  
- Press `Ctrl+Shift+P` → **Python: Select Interpreter** → select the one inside `./venv`.
