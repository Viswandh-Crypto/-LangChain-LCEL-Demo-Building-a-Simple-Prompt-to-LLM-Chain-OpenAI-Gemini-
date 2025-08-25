# -LangChain-LCEL-Demo-Building-a-Simple-Prompt-to-LLM-Chain-OpenAI-Gemini-
Perfect timing ⚡—a solid **README** will make your repo look professional and easy to follow. Here’s a clean, structured draft tailored for this first project:

---

# LangChain Project : Simple Prompt-to-LLM Chain with LCEL

This project demonstrates how to build a **simple custom chain** using **LangChain Expression Language (LCEL)**.
It shows how to define a prompt, connect it to a Large Language Model (LLM), and invoke it to get responses.

---

## 🚀 Features

* Uses **LangChain Expression Language (LCEL)** for chaining.
* Demonstrates how to create a **prompt template**.
* Shows how to integrate with **OpenAI** (and optionally **Gemini**).
* Beginner-friendly example to kickstart your LangChain journey.

---

## 🛠️ Tech Stack

* **Python 3.10+**
* [LangChain](https://python.langchain.com/)
* [OpenAI API](https://platform.openai.com/) / [Google Generative AI](https://ai.google.dev/)
* [dotenv](https://pypi.org/project/python-dotenv/)

---

## 📂 Project Structure

```
📦 langchain-project-1
 ┣ 📜 .env.example      # Template for API keys
 ┣ 📜 main.py           # Main project code
 ┣ 📜 README.md         # Project documentation
 ┗ 📜 requirements.txt  # Dependencies
```

---

## ⚡ Quick Start

1. **Clone the repo**

   ```bash
   git clone https://github.com/your-username/langchain-project-1.git
   cd langchain-project-1
   ```

2. **Create a virtual environment & install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**

   * Create a `.env` file in the root directory.
   * Add your API keys:

     ```ini
     OPENAI_API_KEY=your_openai_api_key_here
     GOOGLE_API_KEY=your_google_api_key_here
     ```

4. **Run the project**

   ```bash
   python main.py
   ```

---

## 🖼️ Example Output

```bash
content='Albert Einstein was awarded the Nobel Prize in Physics...'
Albert Einstein was awarded the Nobel Prize in Physics...
```

---

## 📚 Learnings

* How to use **LangChain’s LCEL syntax** (`prompt | model`).
* How to integrate **multiple LLM providers** (OpenAI / Gemini).
* How to design a **prompt template** for dynamic inputs.

---

## 🔮 What’s Next?

This is just **Part 1** of my LangChain learning series.
Upcoming projects will include:

* Multi-step chains
* Tool integrations
* Agents
* Custom workflows

Stay tuned 🚀

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!
Feel free to fork this repo and submit pull requests.

---

## 📜 License

This project is licensed under the MIT License.

---

