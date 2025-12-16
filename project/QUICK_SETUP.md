# Quick Setup Guide - Rasa Installation

## ✅ Status: Python 3.10 Virtual Environment Created

The virtual environment `rasa-env` has been successfully created with Python 3.10.

## Next Steps (Run These Commands)

### Step 1: Activate the Virtual Environment

```powershell
cd e:\rasa-framework-core\project
.\rasa-env\Scripts\Activate.ps1
```

You should see `(rasa-env)` appear in your terminal prompt.

### Step 2: Verify Python Version

```powershell
python --version
```

**Expected output**: `Python 3.10.x` (NOT 3.12)

### Step 3: Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### Step 4: Install Rasa

```powershell
pip install rasa
```

**Note**: This will take 5-10 minutes. Let it complete fully. Do NOT cancel it.

### Step 5: Verify Rasa Installation

```powershell
rasa --version
```

**Expected output**: `Rasa Version: 3.x.x`

### Step 6: Validate the Project

```powershell
rasa data validate
```

**Expected output**: Validation should pass with no errors.

### Step 7: Train the Model

```powershell
rasa train
```

**Expected output**: Model trained successfully, saved in `models/` directory.

### Step 8: Test the Chatbot

**Option A: Test without custom actions (greet/goodbye only)**
```powershell
rasa shell
```

**Option B: Test with custom actions (all intents including ask_capabilities)**

Terminal 1:
```powershell
rasa run actions
```

Terminal 2:
```powershell
rasa shell
```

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
     ...

You: bye
Bot: Goodbye! Feel free to return anytime.
```

## Troubleshooting

### If `rasa --version` says "command not found"
- Make sure the virtual environment is activated (you should see `(rasa-env)` in your prompt)
- Try: `python -m rasa --version`

### If installation fails
- Make sure you're using Python 3.10 (run `python --version`)
- Try installing with: `pip install rasa --no-cache-dir`

### If you see Python 3.12 instead of 3.10
- Deactivate the current environment
- Delete the `rasa-env` folder
- Recreate with: `py -3.10 -m venv rasa-env`
- Activate and try again

## Current Status

✅ Project files created  
✅ Python 3.10 virtual environment created  
⏳ Rasa installation pending (run Step 4 above)  
⏳ Model training pending (run Step 7 above)  
⏳ Testing pending (run Step 8 above)
