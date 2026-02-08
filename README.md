# 🛡️ Sentinela AI - Secure Code & HPC Auditor

A containerized intelligent agent designed to perform static code analysis, specifically engineered to detect **Cybersecurity Vulnerabilities** and suggest **High-Performance Computing (HPC)** optimizations.

## 🚀 Overview

**Sentinela AI** leverages the reasoning capabilities of **Google's Gemini 2.5 (Pro/Flash)** models to audit complex codebases (C++, CUDA, Python) within an isolated sandbox environment. Unlike standard linters, it understands context, identifying logic-based flaws like race conditions in parallel execution and memory safety violations.

## ✨ Key Features

* **🔐 Security Auditing:** Proactively detects critical flaws such as Buffer Overflows, Race Conditions, Memory Leaks, and Improper Input Validation.
* **⚡ HPC Optimization:** Analyzes loops and memory access patterns to suggest parallelization strategies using **OpenMP, MPI, and CUDA**.
* **🐳 Dockerized Sandbox:** Executes code analysis in an isolated container, protecting the host machine from potentially malicious code or unstable scripts.
* **🔄 Auto-Healing Connection:** Features a robust Python-based negotiation layer that automatically detects and connects to the latest available Gemini model version, preventing API depreciation errors.

## 🛠️ Tech Stack

| Component | Technology | Role |
| :--- | :--- | :--- |
| **Core Logic** | **Python 3.9** | Application controller and API interfacing. |
| **Infrastructure** | **Docker** | Containerization and environment isolation (Debian-slim). |
| **AI Engine** | **Google Gemini 2.5** | LLM for semantic code analysis and optimization logic. |
| **HPC Focus** | **C++ / CUDA / OpenMP** | Target languages for specialized auditing. |

## 💡 Motivation & Challenges

As an engineer specializing in **High-Performance Computing (HPC)**, I realized that manual debugging of parallel code (e.g., finding a race condition in OpenMP) is notoriously difficult and time-consuming.

I built **Sentinela AI** to solve this by creating a "second pair of eyes" that understands both security and parallelism.
* **The Challenge:** Ensuring the agent could distinguish between a deliberate unsafe pointer operation (common in low-level C) and an actual vulnerability.
* **The Solution:** Implementing prompt engineering techniques that force the model to cite the specific line and reasoning before flagging an error.

## 📦 Installation & Usage
### Prerequisites
* Docker installed on your machine.
* A Google Gemini API Key.

### 1. **Build the Container:**
```bash
docker build -t sentinela-ai .
```

### 2. **Run the Agent:**
Replace `YOUR_API_KEY` with your actual Google AI Studio Key.
```bash
docker run -it -e GEMINI_API_KEY="YOUR_API_KEY" sentinela-ai
```

### 3. **Usage Example:**
Once the agent is running, paste your code block (e.g., C++ with OpenMP) and type `FIN` to trigger the audit.
* **Input:**
```c++
void vulnerability(char* input) {
    char buffer[10];
    strcpy(buffer, input); // Buffer Overflow risk
}
```
* **Output:**
```markdown
⚠️ Critical Vulnerability Detected: Buffer Overflow in strcpy. Recommendation: Use strncpy or std::string to prevent memory corruption.
```

---------------------------------------------------------------------------------------------------------------------------------------------
*Developed by Augusto Alarcón - 2026*
