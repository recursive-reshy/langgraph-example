# LangGraph Example: Intelligent Chatbot with Message Classification

This project demonstrates how to build an intelligent chatbot using LangGraph that can automatically classify user messages and route them to appropriate specialized agents for optimal responses.

## 🚀 Features

- **Message Classification**: Automatically categorizes user messages as either "emotional" or "logical"
- **Intelligent Routing**: Routes messages to specialized agents based on classification
- **Dual Agent System**: 
  - **Therapist Agent**: Provides empathetic, emotional support and guidance
  - **Logical Agent**: Delivers factual, analytical responses
- **Interactive Chat Interface**: Simple command-line interface for testing

## 🏗️ Architecture

The application uses a LangGraph workflow with the following components:

1. **Message Classifier**: Analyzes incoming messages to determine if they require emotional or logical responses
2. **Router**: Directs messages to the appropriate agent based on classification
3. **Specialized Agents**: 
   - Therapist agent for emotional support
   - Logical agent for factual information

## 📋 Prerequisites

- Python 3.13 or higher
- Anthropic API key (Claude 3.5 Sonnet)

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd langgraph-example
   ```

2. **Install dependencies**:
   ```bash
   pip install -e .
   ```
   Or if using uv:
   ```bash
   uv sync
   ```

3. **Set up environment variables**:
   Create a `.env` file in the project root and add your Anthropic API key:
   ```env
   ANTHROPIC_API_KEY=your_api_key_here
   ```

## 🚀 Usage

Run the chatbot:
```bash
python main.py
```

### Example Interactions

**Emotional message** (routes to therapist agent):
```
Message: I'm feeling really stressed about my job interview tomorrow
Assistant: I can hear how anxious you're feeling about this interview. It's completely normal to feel stressed about such an important moment...
```

**Logical message** (routes to logical agent):
```
Message: What are the benefits of using Python for data analysis?
Assistant: Python offers several key advantages for data analysis: extensive libraries like pandas and numpy, strong community support, excellent visualization tools...
```

**Exit the application**:
```
Message: exit
Exiting...
```

## 🔧 How It Works

1. **Message Input**: User enters a message
2. **Classification**: The system analyzes the message content to determine if it's emotional or logical
3. **Routing**: Based on classification, the message is routed to either:
   - Therapist agent (emotional support)
   - Logical agent (factual information)
4. **Response**: The appropriate agent generates a specialized response
5. **Output**: The response is displayed to the user

## 📁 Project Structure

```
langgraph-example/
├── main.py          # Main application with LangGraph workflow
├── pyproject.toml   # Project dependencies and metadata
├── README.md        # This file
└── uv.lock          # Dependency lock file
```

## 🛠️ Dependencies

- **langchain[anthropic]**: LangChain framework with Anthropic integration
- **langgraph**: Graph-based workflow orchestration
- **python-dotenv**: Environment variable management
- **pydantic**: Data validation and settings management

## 🔮 Future Enhancements

- Add more specialized agents (e.g., creative, technical, educational)
- Implement conversation memory and context
- Add web interface
- Support for multiple languages
- Integration with external APIs and databases

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph)
- Powered by [Anthropic Claude](https://www.anthropic.com/)
- Inspired by the LangChain community
