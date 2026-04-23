# Social-to-Lead Agentic Workflow

## 🚀 Overview
This project implements a conversational AI agent for **AutoStream**, a SaaS platform offering automated video editing tools.

The agent is designed to:
- Understand user intent
- Answer product-related queries using a knowledge base (RAG)
- Detect high-intent users
- Capture leads via a mock tool execution

---

## 🧠 Features

### 1. Intent Detection
Classifies user input into:
- Greeting
- Pricing/Product Inquiry
- High-Intent Lead

### 2. RAG (Retrieval-Augmented Generation)
- Uses a local JSON knowledge base (`knowledge.json`)
- Ensures accurate and grounded responses

### 3. Lead Capture Tool
- Collects:
  - Name
  - Email
  - Platform
- Executes: