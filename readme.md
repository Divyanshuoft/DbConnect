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

## � Supported Databases

<table>
<tr>
<td align="center"><strong>🐘 PostgreSQL</strong><br/>Relational SQL<br/><em>Users Management</em></td>
<td align="center"><strong>🍃 MongoDB</strong><br/>Document Store<br/><em>Message System</em></td>
<td align="center"><strong>🏛️ Cassandra</strong><br/>Wide-Column<br/><em>Log Storage</em></td>
</tr>
<tr>
<td align="center"><strong>🔴 Redis</strong><br/>Key-Value Cache<br/><em>In-Memory Store</em></td>
<td align="center"><strong>📈 InfluxDB</strong><br/>Time-Series<br/><em>CPU Metrics</em></td>
<td align="center"><strong>🌐 Neo4j</strong><br/>Graph Database<br/><em>Social Networks</em></td>
</tr>
</table>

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
*This will start all 6 databases in the background*

#### 3️⃣ Setup Python Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
source .venv/bin/activate        # macOS/Linux
# .venv\Scripts\activate         # Windows

# Install dependencies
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

## ✨ Features

<div align="center">

| Feature | Description |
|---------|-------------|
| 🖱️ **Interactive Web UI** | Point-and-click interface for all databases |
| ⚡ **Live Updates** | Real-time data refresh using HTMX |
| 💻 **CLI Interface** | Terminal-based database operations |
| 🐳 **Dockerized** | Zero-config database setup |
| � **Multi-Paradigm** | Experience 6 different database types |

</div>

## 📁 Project Structure

```
DbConnect/
├── 🐳 docker-compose.yml     # Database orchestration
├── 🌐 app.py                 # Flask web application
├── 🖥️  main.py               # CLI interface
├── 📋 requirements.txt       # Python dependencies
├── 📁 scripts/               # Database operations
│   ├── pg_demo.py           # PostgreSQL functions
│   ├── mongo_demo.py        # MongoDB functions
│   ├── cassandra_demo.py    # Cassandra functions
│   ├── redis_demo.py        # Redis functions
│   ├── influx_demo.py       # InfluxDB functions
│   └── neo4j_demo.py        # Neo4j functions
└── 📁 templates/
    └── index.html           # Web UI template
```

## 🔄 Example Workflows

<details>
<summary><strong>🐘 PostgreSQL - User Management</strong></summary>

```
1. Add User → Store user information
2. View Users → Display all users in JSON format
```
</details>

<details>
<summary><strong>🍃 MongoDB - Message System</strong></summary>

```
1. Send Message → Store message in collection
2. View Messages → Display all messages
```
</details>

<details>
<summary><strong>🏛️ Cassandra - Log Management</strong></summary>

```
1. Add Log Entry → Store timestamped logs
2. View Logs → Display recent log entries
```
</details>

<details>
<summary><strong>🔴 Redis - Caching</strong></summary>

```
1. Cache User → Store user in memory
2. Retrieve User → Get cached user data
```
</details>

<details>
<summary><strong>📈 InfluxDB - Metrics</strong></summary>

```
1. Add CPU Metric → Store time-series data
2. View Metrics → Display recent CPU usage
```
</details>

<details>
<summary><strong>🌐 Neo4j - Social Graph</strong></summary>

```
1. Create Friendship → Add relationship
2. View Network → Display friendship graph
```
</details>

## �️ Technology Stack

<div align="center">

### Backend
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)

### Frontend
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![HTMX](https://img.shields.io/badge/HTMX-36C?style=for-the-badge&logo=htmx&logoColor=white)

### Infrastructure
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

</div>

## 🎓 Learning Outcomes

After completing this project, you will have gained hands-on experience with:

- ✅ **Database Fundamentals** - Understanding different database paradigms
- ✅ **Docker Orchestration** - Managing multi-container applications
- ✅ **Web Development** - Building interactive web applications with Flask
- ✅ **API Integration** - Connecting to various database APIs
- ✅ **Data Modeling** - Designing data structures for different use cases
- ✅ **Performance Concepts** - Understanding when to use each database type

## 📈 Database Comparison

| Database | Best For | Performance | Scalability | Complexity |
|----------|----------|-------------|-------------|------------|
| PostgreSQL | Complex queries, ACID compliance | High | Vertical | Medium |
| MongoDB | Document storage, flexible schema | High | Horizontal | Low |
| Cassandra | High availability, write-heavy | Very High | Horizontal | High |
| Redis | Caching, session storage | Extremely High | Limited | Low |
| InfluxDB | Time-series data, IoT metrics | High | Horizontal | Medium |
| Neo4j | Graph relationships, recommendations | Medium | Limited | High |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Happy Database Learning! 🚀**

*Made with ❤️ for the developer community*

</div>