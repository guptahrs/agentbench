# 🚀 AgentBench

> A lightweight Python framework for building and evaluating AI agent tasks through isolated runtime environments.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-In%20Development-orange.svg)

---

## 📖 Overview

AgentBench is an extensible framework inspired by modern AI agent evaluation platforms such as Terminal Bench.

It provides a structured way to define tasks, prepare isolated runtime environments, execute tasks, and verify results.

The framework is designed with modularity and clean architecture in mind, making it easy to extend with custom task types, verifiers, and execution environments.

---

## ✨ Features

- 📦 Task-based architecture
- 📄 YAML-driven task definitions
- 🏃 Isolated runtime snapshot generation
- 🧩 Pluggable task loader
- ⚙️ Modular runner
- 💻 Command Line Interface (CLI)
- 🧪 Integration tested
- 🔒 Immutable task models using Pydantic
- 📁 Snapshot-based execution model

---

## 🏗️ Project Architecture

```
                CLI
                 │
                 ▼
              Runner
        ┌────────┴────────┐
        ▼                 ▼
  TaskLoader       RuntimeManager
        │                 │
        ▼                 ▼
      Task         Runtime Snapshot
                           │
                           ▼
                      Verifier (WIP)
```

---

## 📂 Project Structure

```
agentbench/
│
├── app/
│   ├── cli/
│   ├── runner/
│   ├── runtime/
│   ├── task_loader/
│   ├── verifier/
│   ├── models/
│   ├── enums/
│   ├── exceptions/
│   └── utils/
│
├── tasks/
├── runs/
├── tests/
├── docs/
│
├── pyproject.toml
└── README.md
```

---

## 🧩 How It Works

```
User

↓

agentbench run hello-world

↓

CLI

↓

Runner

↓

TaskLoader

↓

RuntimeManager

↓

Runtime Snapshot

↓

Instruction Display

↓

(Upcoming)
Verifier
```

---

## 📄 Task Structure

Each task follows a predefined structure.

```
tasks/

hello-world/

├── task.yaml
├── instruction.md
├── workspace/
└── verifier/
```

---

## 🚀 Getting Started

Clone the repository

```bash
git clone https://github.com/<your-username>/agentbench.git

cd agentbench
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run a Task

```bash
python -m app.cli.main run hello-world
```

Example Output

```
Instruction for task 'hello-world'

# Hello World Task

Open the message.txt file.

Replace its content with:

Hello, AgentBench!

Press Enter when completed...
```

---

## 🧪 Run Tests

```bash
pytest -v
```

---

## 🛣️ Roadmap

### ✅ v0.1 Foundation

- Task Loader
- Runtime Manager
- Snapshot Generation
- Integration Tests

### ✅ v0.2 CLI

- Runner
- Command Line Interface

### 🚧 v0.3

- Verification Engine
- Dynamic Verifier Loading

### 🚧 v0.4

- AI Agent Integration

### 🚧 v1.0

- Plugin System
- Docker Sandbox
- Multiple Task Types
- Parallel Execution
- Result Dashboard

---

## 🏛️ Design Principles

The project follows a clean and modular architecture based on the following principles:

- Single Responsibility Principle (SRP)
- Dependency Injection
- Immutable Domain Models
- Runtime Snapshot Isolation
- Separation of Concerns
- Extensibility over Modification

---

## 🛠️ Tech Stack

- Python 3.11+
- Pydantic v2
- PyYAML
- argparse
- pytest

---

## 🤝 Contributing

Contributions, ideas, and discussions are welcome.

Feel free to open an issue or submit a pull request.

---

## 📜 License

MIT License

---

## ⭐ Author

**Harsh Gupta**

Senior Python Backend Developer

If you found this project useful, consider giving it a ⭐.