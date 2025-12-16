# Rasa Installation Guide

## Issue: Python 3.12 Compatibility

Rasa currently has compatibility issues with Python 3.12. Rasa officially supports **Python 3.8, 3.9, or 3.10**.

## Solution Options

### Option 1: Use a Virtual Environment with Python 3.10 (Recommended)

If you have Python 3.10 installed, create a virtual environment:

```powershell
# Install Python 3.10 if you don't have it
# Download from: https://www.python.org/downloads/

# Create a virtual environment with Python 3.10
py -3.10 -m venv rasa-env

# Activate the virtual environment
.\rasa-env\Scripts\Activate.ps1

# Install Rasa
pip install rasa

# Verify installation
rasa --version
```

### Option 2: Use Conda (Alternative)

```powershell
# Create conda environment with Python 3.10
conda create -n rasa-env python=3.10

# Activate environment
conda activate rasa-env

# Install Rasa
pip install rasa

# Verify installation
rasa --version
```

### Option 3: Manual File Validation (No Rasa Installation Required)

If you cannot install Rasa right now, you can manually verify the project structure:

#### ✅ Checklist for Manual Verification

**Project Structure**:
- [ ] `data/nlu.yml` exists with 3 intents (greet, goodbye, ask_capabilities)
- [ ] `data/rules.yml` exists with rules for greet and goodbye
- [ ] `data/stories.yml` exists with story for ask_capabilities
- [ ] `domain.yml` exists with intents, actions, and responses
- [ ] `config.yml` exists with NLU pipeline and policies
- [ ] `endpoints.yml` exists with action server configuration
- [ ] `actions/actions.py` exists with ActionShowCapabilities class
- [ ] `actions/__init__.py` exists
- [ ] `README.md` exists

**Content Verification**:
- [ ] `domain.yml` has NO `utter_capabilities` response (only utter_greet and utter_goodbye)
- [ ] `domain.yml` registers `action_show_capabilities` in actions list
- [ ] `rules.yml` only handles greet and goodbye (deterministic)
- [ ] `stories.yml` routes ask_capabilities to action_show_capabilities
- [ ] `actions.py` has a class named `ActionShowCapabilities` with `name()` and `run()` methods

All files are already created and ready. The project structure is correct.

## Once Rasa is Installed

After successfully installing Rasa in a compatible Python environment, run:

```powershell
# Navigate to project
cd e:\rasa-framework-core\project

# Validate data
rasa data validate

# Train model
rasa train

# Test without custom actions (greet/goodbye only)
rasa shell

# Test with custom actions (all intents)
# Terminal 1:
rasa run actions

# Terminal 2:
rasa shell
```

## Expected Behavior

### Without Action Server (`rasa shell` only)
- ✅ "hello" → Bot responds with greeting
- ✅ "bye" → Bot responds with goodbye
- ❌ "what can you do" → Error (action server not running)

### With Action Server (`rasa run actions` + `rasa shell`)
- ✅ "hello" → Bot responds with greeting
- ✅ "bye" → Bot responds with goodbye
- ✅ "what can you do" → Bot executes custom action and shows capabilities

## Current Status

✅ **All project files are created and ready**  
⚠️ **Rasa installation blocked by Python 3.12 compatibility**  
📋 **Next step**: Install Python 3.10 and create virtual environment

The Rasa chatbot MVI implementation is complete. Only the runtime environment needs to be set up.
