# ✨ a11fy-Accessify

An AI-powered multi-agent system for instant web accessibility remediation. This project was built as a 10-hour MVP to demonstrate the power of Google's AI tools, including the Agent Development Kit (ADK) and Gemini models.

## 🎯 About The Project

Web accessibility is critical for an inclusive internet, but achieving and maintaining compliance can be a complex, manual, and time-consuming process for developers and website owners.

**a11fy-Accessify** tackles this problem by providing a simple interface to a sophisticated backend. Users can enter any public URL, and a team of specialized AI agents works together to fetch, audit, remediate, and verify the page's accessibility, providing a cleaned-up, enhanced version in seconds.

### Core Features

*   **AI-Powered Remediation:** Automatically generates concise, factual ALT text for images, fixes heading structures, adds ARIA landmarks, and more.
*   **Multi-Agent Architecture:** Utilizes a team of specialized AI agents (Analyst, Remediator, Verifier) orchestrated by a master agent to solve problems methodically.
*   **On-Demand Accessibility:** Allows any user to get an accessible version of a public webpage with a single click.
*   **Client-Side Toolkit:** Provides a user-facing toolbar to control contrast, font size, and other visual accessibility features on the remediated page.

---

## 🏗️ Architecture Overview

The power of this project lies in its multi-agent system, built using the **Google Agent Development Kit (ADK)**. Instead of a single monolithic AI, we use a team of experts that collaborate to solve the problem.

1.  **User Input:** The user provides a URL to the main API endpoint.
2.  **Orchestrator Agent:** The "Project Manager" agent receives the request. It doesn't perform any direct work but instead calls other agents in the correct sequence.
3.  **Analyst Agent:** The "QA Auditor" is called first. It uses `fetch` and `audit` tools to get the raw HTML and a list of accessibility violations.
4.  **Remediator Agents:**
    *   **Content Remediator:** The "UX Writer" receives the HTML and uses a multimodal Gemini model to `generate_alt` text for images.
    *   **Structural Remediator:** The "Developer" agent receives the HTML and audit report, using a `fix` tool to correct code issues.
5.  **Verifier Agent:** The "Release Engineer" receives the original and modified HTML, runs a final audit, and confirms that the accessibility score has improved.
6.  **Final Output:** The Orchestrator synthesizes the results from all agents and returns a final summary and the remediated HTML to the user.

---

## 🛠️ Tech Stack

This project is built entirely on Google-native and open-source tools.

*   **Backend:**
    *   [Python 3.12](https://www.python.org/)
    *   [FastAPI](https://fastapi.tiangolo.com/)
    *   [Playwright](https://playwright.dev/) for browser automation
    *   [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) for HTML parsing

*   **Frontend:**
    *   [Vite](https://vitejs.dev/)
    *   [TypeScript](https://www.typescriptlang.org/)
    *   [TailwindCSS](https://tailwindcss.com/)

*   **AI & Cloud Infrastructure:**
    *   **Google Gemini 1.5 Pro & Flash:** For reasoning, summarization, and multimodal understanding.
    *   **Google Agent Development Kit (ADK):** To define and orchestrate our multi-agent system.
    *   **Google Cloud Run:** For scalable, serverless deployment of the backend.

---

## 🚀 Getting Started

Follow these instructions to get a local copy up and running for development and testing.

### Prerequisites

*   **Node.js:** v18 or later ([Download](https://nodejs.org/))
*   **Python:** v3.12 ([Download](https://www.python.org/))
*   **Google Cloud Account:** To get an API key for the Gemini models.

### Installation & Setup

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/your-username/a11fy-accessify.git
    cd a11fy-accessify
    ```

2.  **Backend Setup:**
    ```sh
    cd backend

    # Create a .env file for your API key. You can copy the example file first.
    # cp .env.example .env 
    # Now, edit the .env file and add your Google AI Studio API key.

    # Create and activate a Python virtual environment
    python3.12 -m venv .venv
    source .venv/bin/activate

    # Install all required packages
    pip install -r requirements.txt

    # Install the headless browser for Playwright
    playwright install --with-deps chromium
    ```

3.  **Frontend Setup:**
    ```sh
    cd ../frontend

    # Install NPM packages
    npm install
    ```

### Running the Application

1.  **Start the Backend Server:**
    *   Make sure you are in the `backend` directory with your virtual environment activated.
    *   Run the Uvicorn server:
    ```sh
    python -m uvicorn main:app --reload
    ```
    *   The API will be running on `http://12-7.0.0.1:8000`.

2.  **Start the Frontend Dev Server:**
    *   Open a **new terminal** and navigate to the `frontend` directory.
    *   Run the Vite dev server:
    ```sh
    npm run dev
    ```
    *   The web application will be available at `http://localhost:5173`.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.