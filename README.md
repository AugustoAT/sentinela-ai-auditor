\# 🛡️ Sentinela AI - Secure Code \& HPC Auditor



\*\*Sentinela AI\*\* is a containerized intelligent agent designed to perform static code analysis, focusing on \*\*Cybersecurity Vulnerabilities\*\* and \*\*High-Performance Computing (HPC) Optimizations\*\*.



Built with \*\*Python\*\* and \*\*Docker\*\*, it leverages the reasoning capabilities of \*\*Google's Gemini 2.5 Pro/Flash models\*\* to audit C++, CUDA, and Python code in an isolated sandbox environment.



\## 🚀 Key Features



\* \*\*Security Auditing:\*\* Detects critical flaws like Buffer Overflows, Race Conditions, and Memory Leaks.

\* \*\*HPC Optimization:\*\* Suggests parallelization strategies using \*\*OpenMP, MPI, and CUDA\*\*.

\* \*\*Dockerized Sandbox:\*\* Executes safely in an isolated container, protecting the host machine from potentially malicious code analysis.

\* \*\*Auto-Healing Connection:\*\* Automatically detects and connects to the available Gemini model versions in the API.



\## 🛠️ Tech Stack



\* \*\*Core:\*\* Python 3.9

\* \*\*Infrastructure:\*\* Docker (Containerization)

\* \*\*AI Engine:\*\* Google Generative AI (Gemini 2.5 Flash)

\* \*\*Environment:\*\* Linux (Debian-based slim image)



\## 📦 Installation \& Usage



\### Prerequisites

\* Docker installed

\* Google Gemini API Key



\### 1. Build the Container



Bash

docker build -t sentinela-ai .



\### 2. Run the Agent

Replace YOUR\_API\_KEY with your actual Google AI Studio key.



Bash

docker run -it -e GEMINI\_API\_KEY="YOUR\_API\_KEY" sentinela-ai



\### 3. Usage Example

Once the agent is running, paste your code block (e.g., C++ with OpenMP) and type FIN to trigger the audit.



Input:

void vulnerability(char\* input) {

&nbsp;   char buffer\[10];

&nbsp;   strcpy(buffer, input); // Buffer Overflow risk

}



Output:

⚠️ Critical Vulnerability Detected: Buffer Overflow in strcpy. Recommendation: Use strncpy or std::string to prevent memory corruption.



-----------------------------------------------------------------------------------------------------------------------------------------



Developed by Augusto. Engineer in training specializing in HPC \& AI Security.

