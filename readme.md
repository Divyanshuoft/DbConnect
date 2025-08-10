<div align="center">

# 🗄️ DB Connect

**A comprehensive learning project to explore six different databases in one unified environment**

*Experience the power of multiple database paradigms with Docker, Flask, and HTMX*

---

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Docker](https://img.shields.io/badge/Docker-Required-blue.svg)](https://docker.com)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-green.svg)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

</div>

## 🎯 Overview

DB Connect is an interactive learning platform that demonstrates **six different database paradigms** in action. Whether you're a student, developer, or database enthusiast, this project provides hands-on experience with diverse data storage solutions through both a web interface and command-line tools.

---

## 🗃️ Supported Databases & Connection Details

This project connects to the following databases, each with a dedicated demo script in `scripts/`:

| Database   | Type           | Script                | Usage Example                |
|------------|----------------|----------------------|------------------------------|
| PostgreSQL | Relational     | `pg_demo.py`         | User management              |
| MongoDB    | Document Store | `mongo_demo.py`      | Message system               |
| Cassandra  | Wide-Column    | `cassandra_demo.py`  | Log storage                  |
| Redis      | Key-Value      | `redis_demo.py`      | In-memory caching            |
| InfluxDB   | Time-Series    | `influx_demo.py`     | CPU metrics                  |
| Neo4j      | Graph          | `neo4j_demo.py`      | Social network (friendships) |

All database containers are orchestrated via Docker Compose. Each script in `scripts/` demonstrates how to connect, perform CRUD operations, and interact with the respective database using Python.

---

## 🚀 Quick Start

### Prerequisites
- **Docker** and **Docker Compose**
- **Python 3.8+**
- **Git**

### Installation

#### 1️⃣ Clone the Repository
```bash
git clone <repository-url>
cd DbConnect
```

#### 2️⃣ Start All Databases
```bash
docker compose up -d
```
*This will start all 6 databases in the background as defined in `docker-compose.yml`*

#### 3️⃣ Setup Python Environment
```bash
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
# .venv\Scripts\activate         # Windows
pip install -r requirements.txt
```

#### 4️⃣ Launch the Web Application
```bash
python app.py
```

#### 5️⃣ Access the Application
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## ✨ Features

- 🖱️ **Interactive Web UI**: Use Flask and HTMX for a modern, dynamic interface.
- 💻 **CLI Interface**: Run database operations directly from the terminal using `main.py`.
- 🐳 **Dockerized Setup**: All databases run in isolated containers for easy setup and teardown.
- 🔌 **Real Database Connections**: Each script in `scripts/` connects to a real database instance.
- 📚 **Educational Examples**: Each database demonstrates a real-world use case (see below).
- 🔄 **Live Data Updates**: HTMX enables real-time data refresh in the web UI.

---

## 📁 Project Structure

```
DbConnect/
├── docker-compose.yml     # Database orchestration (all 6 DBs)
├── app.py                 # Flask web application (web UI)
├── main.py                # CLI interface for DB operations
├── requirements.txt       # Python dependencies
├── scripts/               # Database operation scripts
│   ├── pg_demo.py         # PostgreSQL: user management
│   ├── mongo_demo.py      # MongoDB: message system
│   ├── cassandra_demo.py  # Cassandra: log storage
│   ├── redis_demo.py      # Redis: caching
│   ├── influx_demo.py     # InfluxDB: time-series metrics
│   └── neo4j_demo.py      # Neo4j: social graph
├── static/                # Frontend assets (JS, CSS)
│   ├── script.js
│   └── styles.css
└── templates/
    └── index.html         # Web UI template
```

---

## 🔌 Database Connection Details

Each script in `scripts/` contains connection logic and example operations. Below are the connection details and sample usage for each database:

### 🐘 PostgreSQL (`pg_demo.py`)
- **Connection**: Uses `psycopg2` to connect to the PostgreSQL container.
- **Example**: Add, list, and manage users.
- **Default credentials**: See `docker-compose.yml` for user/password.

### 🍃 MongoDB (`mongo_demo.py`)
- **Connection**: Uses `pymongo` to connect to MongoDB.
- **Example**: Send and retrieve messages from a collection.

### 🏛️ Cassandra (`cassandra_demo.py`)
- **Connection**: Uses `cassandra-driver` to connect to Cassandra.
- **Example**: Add and view timestamped log entries.

### 🔴 Redis (`redis_demo.py`)
- **Connection**: Uses `redis-py` to connect to Redis.
- **Example**: Cache and retrieve user data in-memory.

### 📈 InfluxDB (`influx_demo.py`)
- **Connection**: Uses `influxdb-client` to connect to InfluxDB.
- **Example**: Add and view CPU metrics as time-series data.

### 🌐 Neo4j (`neo4j_demo.py`)
- **Connection**: Uses `neo4j` Python driver to connect to Neo4j.
- **Example**: Create friendships and view the social network graph.

---

## 🔄 Example Workflows

### 🐘 PostgreSQL - User Management
- Add User → Store user information
- View Users → Display all users in JSON format

### 🍃 MongoDB - Message System
- Send Message → Store message in collection
- View Messages → Display all messages

### 🏛️ Cassandra - Log Management
- Add Log Entry → Store timestamped logs
- View Logs → Display recent log entries

### 🔴 Redis - Caching
- Cache User → Store user in memory
- Retrieve User → Get cached user data

### 📈 InfluxDB - Metrics
- Add CPU Metric → Store time-series data
- View Metrics → Display recent CPU usage

### 🌐 Neo4j - Social Graph
- Create Friendship → Add relationship
- View Network → Display friendship graph

---

## 🛠️ Technology Stack

- **Backend**: Python 3.8+, Flask
- **Frontend**: HTML5, HTMX, CSS
- **Databases**: PostgreSQL, MongoDB, Cassandra, Redis, InfluxDB, Neo4j
- **Infrastructure**: Docker, Docker Compose

---

## 🎓 Learning Outcomes

By completing this project, you will:
- Understand the fundamentals and differences between six major database paradigms.
- Learn how to connect and interact with each database using Python.
- Gain experience with Docker-based orchestration for multi-database environments.
- Build both web and CLI interfaces for database operations.
- Explore real-world use cases for each database type.

---

## 📈 Database Comparison

| Database   | Best For                        | Performance      | Scalability   | Complexity |
|------------|----------------------------------|------------------|---------------|------------|
| PostgreSQL | Complex queries, ACID compliance | High             | Vertical      | Medium     |
| MongoDB    | Document storage, flexible schema| High             | Horizontal    | Low        |
| Cassandra  | High availability, write-heavy   | Very High        | Horizontal    | High       |
| Redis      | Caching, session storage         | Extremely High   | Limited       | Low        |
| InfluxDB   | Time-series data, IoT metrics    | High             | Horizontal    | Medium     |
| Neo4j      | Graph relationships, recommendations | Medium      | Limited       | High       |

---

## 🤝 Contributing

Contributions are welcome! Please submit a Pull Request or open an issue to discuss changes.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Happy Database Learning! 🚀**

*Made with ❤️ for the developer community*

</div>