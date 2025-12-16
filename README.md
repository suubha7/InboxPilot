# 📬 Autonomous Email AI Agent

A fully autonomous AI-powered email assistant built using **Python**, **LangGraph**, and **RAG**.  
This agent reads emails, classifies intent, retrieves knowledge-base answers, generates responses, and sends replies — all without human intervention.

---

## 🚀 Features

### 🔹 Email Automation
- IMAP-based email fetching  
- SMTP-based email sending  
- Spam detection and auto-deletion  
- Graceful shutdown with KeyboardInterrupt handling  

### 🔹 AI Workflow (LangGraph)
- Intent classification  
- Routing logic (spam / question / feedback / complaint)  
- RAG-based knowledge retrieval  
- LLM-powered response generation  
- Modular node-based architecture  

### 🔹 RAG Integration
- PDF knowledge base ingestion  
- Chunking, embedding, and vector search  
- Accurate retrieval for candidate queries  

### 🔹 Clean Architecture
- `EmailClient` class for all email operations  
- Workflow nodes separated for readability  
- Easy to extend (HITL, async, MCP tools)

---

## System Architecture

```
EmailClient.receive
         ↓
   Classifier Node
         ↓
    Spam Check → Delete Node
         ↓
    Router Node
         ↓
Technical Query → RAG Node → Response Node
Normal Query → Response Node
         ↓
  EmailClient.send
```

---

## Project Structure

```
/src
├── email/
│   ├── email_client.py
│   └── templates.py
├── workflow/
│   ├── agent_workflow.py
│   ├── nodes/
│   │   ├── classifier.py
│   │   ├── rag_node.py
│   │   ├── spam_node.py
│   │   └── response_node.py
├── rag/
│   ├── rag.py
├── models/
│   └── models.py
├── utils/
│   └── aws.py
├── data/
│   └── Recruitment Portal Knowledge Base.pdf
├── main.py
├── pyproject.toml
└── README.md
```

---

## Installation

### Prerequisites
- Python 3.9+
- Gmail account with App Password enabled
- Anthropic API key (for Claude LLM)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/email-ai-agent.git
cd email-ai-agent
```

### Step 2: Install Dependencies
```bash
pip install .
```

### Step 3: Setup Environment Variables
```bash
# Gmail Credentials
GMAIL_ADDRESS=your_email@gmail.com
GMAIL_APP_PASSWORD=your_16_char_app_password

# AWS Configuration (for LLM)
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
AWS_REGION=us-east-1

```

### Step 4: Enable Gmail App Password
1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Enable **2-Step Verification**
3. Generate an **App Password** for "Mail"
4. Copy the 16-character password (no spaces)

---

## ▶ Running the Agent

### Basic Usage
```python
from email_client import EmailClient
from workflow import workflow

# Initialize email client
client = EmailClient()

# Run the agent
run_agent(client, workflow)
```

### Command Line
```bash
python main.py
```

### What Happens Next?
The agent will:
1. Poll for new(UNSEEN) emails
2. Process them through LangGraph
3. Generate and send responses
4. Sleep and repeat

Press **Ctrl + C** to stop safely.

---

## Knowledge Base Setup

### Add Your PDF Knowledge Base
```bash
mkdir -p data
cp your_knowledge_base.pdf data/
```

### Example Knowledge Base
This project includes a sample **Recruitment Portal Knowledge Base PDF** used for RAG testing.

### Supported Formats
- PDF documents
- Plain text files (coming soon)
- Markdown files (coming soon)

---

## Use Cases

### Customer Support
- Automatically respond to common queries
- Route technical questions to knowledge base
- Escalate complex issues to humans

### Recruitment
- Answer candidate questions about job openings
- Provide company information
- Schedule interviews

### Sales
- Qualify leads automatically
- Send product information
- Schedule demos

---

### Test Email Processing
```python
from email_client import EmailClient

client = EmailClient()
emails = client.receive()
print(f"Found {len(emails)} unread emails")
```

---

## Configuration

### Email Polling Interval
Edit `main.py`:
```python
POLL_INTERVAL = 60  # seconds
```
---

## Security Best Practices

- Never commit `.env` files to Git
- Use App Passwords instead of main Gmail password
- Rotate API keys regularly
- Review sent emails before enabling full automation
- Implement rate limiting for email sending
- Add email validation and sanitization

---

## Future Enhancements

- [ ] **Human-in-the-loop approval** - Review before sending
- [ ] **Async concurrency** - Handle multiple emails simultaneously
- [ ] **MCP tool integration** - Extend with external tools
- [ ] **Dashboard for monitoring** - Web UI for tracking

---

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## Acknowledgments

- [LangChain](https://langchain.com/) for the agent framework
- [LangGraph](https://langchain-ai.github.io/langgraph/) for workflow orchestration
- [Anthropic](https://anthropic.com/) for Claude LLM
- [ChromaDB](https://www.trychroma.com/) for vector storage

---

## Star History

If you find this project helpful, please give it a star! 

---

**Made with ❤️ by SUBHAM MAHARANA**