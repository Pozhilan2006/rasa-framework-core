# Rasa Conversational AI Framework

## Overview

This is a **Rasa Conversational AI Framework** - a Minimum Verifiable Implementation (MVI) that demonstrates the core architecture of Rasa's conversational AI system.

**Status**: ✅ Minimal Working Implementation

## What This Project Demonstrates

This project proves that the **NLU → Dialogue → Action** separation works correctly:

- **NLU Layer**: Intent classification using DIET (Dual Intent Entity Transformer)
- **Dialogue Management**: Conversation flow using Rules and Stories
- **Action Layer**: Custom business logic execution via action server

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Input                           │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  NLU Pipeline (WhitespaceTokenizer + DIET Classifier)   │
│  → Recognizes Intent: greet, goodbye, ask_capabilities  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  Dialogue Management (RulePolicy + TEDPolicy)           │
│  → Deterministic: greet/goodbye → responses             │
│  → Learned: ask_capabilities → custom action            │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  Action Layer (Custom Actions)                          │
│  → Executes business logic                              │
│  → Returns dynamic responses                            │
└─────────────────────────────────────────────────────────┘
```

## Current Capabilities

### Intents Implemented

1. **greet** - Handles user greetings (deterministic rule)
2. **goodbye** - Handles farewells (deterministic rule)
3. **ask_capabilities** - Routes to custom action (learned dialogue)

### Components

- **NLU Pipeline**: WhitespaceTokenizer → CountVectorsFeaturizer → DIETClassifier
- **Policies**: RulePolicy (deterministic) + TEDPolicy (learned)
- **Custom Actions**: `ActionShowCapabilities` (demonstrates action layer)

## Project Structure

```
project/
├── data/
│   ├── nlu.yml          # Training examples for intent classification
│   ├── stories.yml      # Learned dialogue flows
│   └── rules.yml        # Deterministic conversation rules
├── actions/
│   ├── __init__.py      # Python package marker
│   └── actions.py       # Custom action implementations
├── domain.yml           # Bot's domain (intents, actions, responses)
├── config.yml           # NLU pipeline and policy configuration
├── endpoints.yml        # Action server endpoint configuration
└── README.md            # This file
```

## How to Run

### Prerequisites

- Python 3.8+
- Rasa 3.x installed (`pip install rasa`)

### Step 1: Validate Data

```bash
cd e:\rasa-framework-core\project
rasa data validate
```

This checks for inconsistencies in your training data.

### Step 2: Train the Model

```bash
rasa train
```

This trains both the NLU model and dialogue policies. The trained model will be saved in the `models/` directory.

### Step 3: Test in Shell (Without Custom Actions)

```bash
rasa shell
```

This works for `greet` and `goodbye` intents. The `ask_capabilities` intent will fail because it requires the action server.

### Step 4: Run with Custom Actions

**Terminal 1** - Start the action server:
```bash
rasa run actions
```

**Terminal 2** - Start the shell:
```bash
rasa shell
```

Now all three intents will work correctly.

## Example Conversation

```
You: hello
Bot: Hello! I'm a Rasa conversational AI framework.

You: what can you do
Bot: I am a Rasa Conversational AI Framework (Minimal Working Implementation).

     Current capabilities:
     ✓ Natural Language Understanding (NLU)
     ✓ Dialogue Management
     ✓ Custom Action Execution

     This is a framework demonstration.
     Future extensions will include domain-specific features.

You: bye
Bot: Goodbye! Feel free to return anytime.
```

## What This Project Does NOT Include

❌ Blockchain integration  
❌ Finance/banking features  
❌ External API calls  
❌ Database integration  
❌ Production-ready deployment  
❌ Authentication/authorization  
❌ Multi-language support  

**This is intentional.** The goal is to demonstrate the Rasa framework architecture, not to build a production chatbot.

## Next Steps (Future Extensions)

Once this MVI is validated, the following can be added:

1. **Domain-Specific Intents**: Finance queries, blockchain operations, etc.
2. **Entity Extraction**: Extract account numbers, amounts, addresses, etc.
3. **Slot Filling**: Collect required information across multiple turns
4. **Forms**: Structured data collection flows
5. **External Integrations**: APIs, databases, blockchain nodes
6. **Advanced Policies**: Memoization, fallback, two-stage fallback
7. **Custom Components**: Domain-specific NLU components

## Technical Notes

### Why This Architecture?

- **Interpretable**: All components (WhitespaceTokenizer, CountVectorsFeaturizer, DIETClassifier) are explainable
- **Interview-Safe**: Can explain every design decision
- **Extensible**: Easy to add new intents, actions, and integrations
- **Testable**: Clear separation of concerns makes testing straightforward

### Rules vs Stories

- **Rules** (`rules.yml`): For deterministic, context-independent responses (greet, goodbye)
- **Stories** (`stories.yml`): For learned dialogue that requires context (ask_capabilities)

### Why Custom Action is Mandatory

Without a custom action, we only demonstrate:
- NLU → Response templates

With a custom action, we prove:
- NLU → Dialogue Management → Action Execution

This is the full Rasa architecture.

## License

This is a demonstration project for educational and interview purposes.

## Author

Built as a Rasa Conversational AI Framework demonstration following framework-first architecture principles.
