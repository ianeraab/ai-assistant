# AI Assistant with External Tools Integration

A simple AI assistant that decides when to answer using its own knowledge or an external tool.

## 🎯 Project Overview

The assistant can:
- Answer general knowledge questions using an LLM
- Perform mathematical calculations with a calculator
- Convert numbers to Roman, Egyptian, or Chinese numerals

It automatically detects user intent and routes the request to the correct tool or LLM.

## 🚀 Features

1. **LLM Integration**
   - Hugging Face Inference API
   - Model: `meta-llama/Llama-3.3-70B-Instruct`
   - Handles open-ended questions

2. **Calculator Tool**
   - Performs arithmetic calculations
   - Supports natural language math like `2 plus 2`

3. **Numeral Converter**
   - Converts decimal numbers to:
     - Roman numerals (via public API)
     - Egyptian numerals (local)
     - Chinese numerals (local)

## 📋 Prerequisites

- Python 3.8+
- Hugging Face account (free)

## 🔧 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/ianeraab/ai-assistant.git
cd ai-assistant
```

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # macOS/Linux
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Hugging Face API Key

1. Go to [Hugging Face](https://huggingface.co/)
2. Create a token with "Read" permission
3. Add `.env` in project root:

```bash
HUGGINGFACE_API_KEY=your_huggingface_token_here
```

## 🏃 Running

```bash
python app.py
```

You'll see an interactive prompt where you can ask questions.

## 💡 Usage Examples

### General Knowledge Questions
```
You: Who was Albert Einstein?
[Decision] Using LLM
Assistant: Albert Einstein was a German-born theoretical physicist...
```

### Calculator
```
You: 128 times 46
[Decision] Using Calculator
🧮 Result: 5888

You: 2 plus 2
[Decision] Using Calculator
🧮 Result: 4
```

### Numeral Conversions
```
You: convert 2024 to Roman
[Decision] Using Number Converter
🔢 Conversion: MMXXIV

You: convert 888 into Chinese
[Decision] Using Number Converter
🔢 Conversion: 八百八十八

You: convert 1234 to Egyptian
[Decision] Using Number Converter
🔢 Conversion: 𓆼𓆼𓍢𓍢𓎆𓎆𓎆𓏺𓏺𓏺𓏺
```

## 🏗️ Project Structure

```
ai-assistant/
│
├── main.py                 # Main application file
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (not in repo)
├── .gitignore             # Git ignore file
└── README.md              # This file
```

## 💡 Implementation Logic

### Decision Flow

The decision process works as follows:

1. **User Input**
   - The user sends a natural language request via the CLI.

2. **Automatic Tool Detection**
   - The assistant checks if the input is:
     - A math expression → uses the Calculator
     - An explicit conversion command (`convert X to/into Y`) → uses the NumberSystemConverter
     - Otherwise → routed to the LLM

3. **Tool Execution**
   - If a tool is selected, the assistant executes the corresponding local function or calls an external API (Roman numerals).

### 🧮 Calculator

**Purpose**  
Perform arithmetic calculations.

**Input**
- `expression` (string)

**Examples**
- “What is 128 times 46?”
- “Calculate 15 + 27 * 3”

**Implementation Notes**
- Converts natural language math keywords (`plus`, `minus`, `times`, `divided by`) into operators
- `eval()` is used safely on sanitized input
- Errors are handled gracefully

### 🔢 NumberSystemConverter

**Purpose**  
Convert numbers between different numeral systems.

**Supported Conversions**

| From | To |
|----|----|
| Decimal | Roman |
| Decimal | Egyptian |
| Decimal | Chinese |

**Examples**
- “Convert 1234 to Roman”
- “Convert 888 to Chinese”
- “Convert 56 to Egyptian numerals”

### 🌐 External API Integration

Decimal → Roman conversion uses an **external REST API**.

- **Endpoint**  
  `https://romans.justyy.workers.dev/api/romans/`

- **Method**  
  `GET`

- **Query Parameter**  
  `n`: decimal number

**Example Response**
```json
{
  "input": "1234",
  "result": "MCCXXXIV",
}
```

## 📚 Dependencies

```
python-dotenv==1.0.0
huggingface-hub==0.20.0
requests==2.31.0
```

All dependencies are free and open-source.

## 🧠 Lessons Learned & Future Improvements

In my implementation, I focused on building a simple and clear decision flow that demonstrates how an AI assistant can decide when to rely on a language model and when to use an external tool. I chose explicit, rule-based logic because it makes the assistant’s behavior transparent and easy to reason about, clearly separating deterministic tasks such as mathematical calculations and numeral conversions from open-ended questions better handled by an LLM.

Through this project, I learned how important it is to control when the model is allowed to reason freely and when it should delegate work to a reliable external function. This separation prevents hallucinated answers for tasks that require exact results, like arithmetic. I also gained practical experience integrating an LLM through the Hugging Face Inference API, managing environment variables securely with a .env file, and structuring code so that each responsibility is isolated and easy to maintain.

With more time, I would evolve this assistant from rule-based routing to a more flexible tool orchestration approach using an agent framework such as LangChain, allowing the model to decide when and how to use tools and better support multi-step queries. I would also improve the calculator to provide step-by-step explanations, especially for educational use cases.

A modern, intuitive frontend could further enhance user engagement by offering a clean, chat-like interface where users can interact naturally, receive explanations, and review previous calculations.