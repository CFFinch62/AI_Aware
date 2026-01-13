# Setup Guide - AI_Aware

This guide provides detailed instructions for setting up and configuring AI_Aware.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Account Data Format](#account-data-format)
- [Troubleshooting](#troubleshooting)

## Prerequisites

### System Requirements

- **Operating System**: Linux, macOS, or Windows
- **Python**: Version 3.8 or higher
- **Display**: GUI environment (X11, Wayland, or Windows Desktop)

### Required Software

1. **Python 3.8+**
   ```bash
   # Check your Python version
   python --version
   ```

2. **pip** (usually comes with Python)
   ```bash
   # Check pip version
   pip --version
   ```

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/AI_Aware.git
cd AI_Aware
```

### Step 2: Create Virtual Environment

Creating a virtual environment keeps dependencies isolated:

```bash
# Create virtual environment
python -m venv .venv

# Activate it
# On Linux/macOS:
source .venv/bin/activate

# On Windows:
.venv\Scripts\activate
```

You should see `(.venv)` in your terminal prompt when activated.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- PyQt6 - GUI framework
- Other required packages

### Step 4: Configure Accounts

```bash
# Copy the example file
cp data/accounts.json.example data/accounts.json

# Edit with your preferred text editor
nano data/accounts.json
# or
vim data/accounts.json
# or
code data/accounts.json
```

## Configuration

### Account Data Format

The `data/accounts.json` file stores your AI service accounts. Here's the structure:

```json
{
    "accounts": [
        {
            "id": "unique-uuid-here",
            "service_name": "Name of AI Service",
            "username": "your-email@example.com",
            "password": "your-password",
            "plan": "Free/Pro/Enterprise",
            "price": "$20 Monthly",
            "usage_logs": [],
            "created_at": "2025-01-01T12:00:00.000000"
        }
    ]
}
```

### Field Descriptions

| Field          | Type              | Required | Description                                        |
| -------------- | ----------------- | -------- | -------------------------------------------------- |
| `id`           | string (UUID)     | Yes      | Unique identifier for the account                  |
| `service_name` | string            | Yes      | Name of the AI service (e.g., "ChatGPT", "Claude") |
| `username`     | string            | Yes      | Your username or email for the service             |
| `password`     | string            | Yes      | Your password (stored in plaintext)                |
| `plan`         | string            | No       | Subscription plan name                             |
| `price`        | string            | No       | Cost (e.g., "$20 Monthly", "Free")                 |
| `usage_logs`   | array             | Yes      | Array of usage log entries (can be empty)          |
| `created_at`   | string (ISO 8601) | Yes      | Account creation timestamp                         |

### Generating UUIDs

Each account needs a unique UUID. You can generate them using:

**Python:**
```python
import uuid
print(uuid.uuid4())
```

**Online:** Visit [uuidgenerator.net](https://www.uuidgenerator.net/)

**Command Line (Linux/macOS):**
```bash
uuidgen
```

### Example Configuration

Here's an example with multiple accounts:

```json
{
    "accounts": [
        {
            "id": "550e8400-e29b-41d4-a716-446655440000",
            "service_name": "ChatGPT",
            "username": "user@example.com",
            "password": "secure_password_123",
            "plan": "Plus",
            "price": "$20 Monthly",
            "usage_logs": [],
            "created_at": "2025-01-01T12:00:00.000000"
        },
        {
            "id": "550e8400-e29b-41d4-a716-446655440001",
            "service_name": "Claude",
            "username": "user@example.com",
            "password": "another_password",
            "plan": "Pro",
            "price": "$20 Monthly",
            "usage_logs": [],
            "created_at": "2025-01-02T14:30:00.000000"
        },
        {
            "id": "550e8400-e29b-41d4-a716-446655440002",
            "service_name": "GitHub Copilot",
            "username": "github_username",
            "password": "github_token",
            "plan": "Individual",
            "price": "$10 Monthly",
            "usage_logs": [],
            "created_at": "2025-01-03T09:15:00.000000"
        }
    ]
}
```

## Running the Application

### Using the Run Script

```bash
chmod +x run.sh  # Make executable (first time only)
./run.sh
```

### Direct Python Execution

```bash
python main.py
```

### Keeping Virtual Environment Active

Remember to activate your virtual environment each time you open a new terminal:

```bash
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows
```

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'PyQt6'"

**Solution:** Make sure your virtual environment is activated and dependencies are installed:
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### Issue: "FileNotFoundError: data/accounts.json"

**Solution:** Create the accounts file from the example:
```bash
cp data/accounts.json.example data/accounts.json
```

### Issue: "JSON Decode Error"

**Solution:** Your `accounts.json` file has invalid JSON syntax. Common issues:
- Missing commas between objects
- Trailing commas after the last item
- Unescaped quotes in strings
- Missing closing brackets

Validate your JSON using:
```bash
python -m json.tool data/accounts.json
```

### Issue: Application won't start on Linux

**Solution:** You may need to install Qt platform dependencies:

**Ubuntu/Debian:**
```bash
sudo apt-get install libxcb-xinerama0 libxcb-cursor0
```

**Fedora:**
```bash
sudo dnf install qt6-qtbase-gui
```

### Issue: Permission denied when running run.sh

**Solution:** Make the script executable:
```bash
chmod +x run.sh
```

## Security Recommendations

⚠️ **Important Security Notes:**

1. **Plaintext Storage**: This application stores passwords in plaintext JSON. This is **not secure** for production use.

2. **File Permissions**: Restrict access to your accounts file:
   ```bash
   chmod 600 data/accounts.json
   ```

3. **Backup**: Keep a secure backup of your accounts file:
   ```bash
   cp data/accounts.json ~/secure-backup/accounts.json.backup
   ```

4. **Never Commit**: The `.gitignore` file prevents committing `accounts.json`, but always verify:
   ```bash
   git status --ignored
   ```

5. **Consider Encryption**: For better security, consider:
   - Using environment variables for sensitive data
   - Implementing password encryption
   - Using a proper secrets management system

## Advanced Configuration

### Custom Data Directory

You can modify `src/data_manager.py` to use a different data directory:

```python
# Change the default path
DATA_DIR = Path.home() / ".ai_aware" / "data"
```

### Database Migration

If you need to migrate from an older data format, use the migration utility:

```bash
python -m src.migration
```

## Getting Help

If you encounter issues not covered here:

1. Check the [README.md](README.md) for general information
2. Search existing [GitHub Issues](https://github.com/yourusername/AI_Aware/issues)
3. Create a new issue with:
   - Your OS and Python version
   - Error messages (remove sensitive data!)
   - Steps to reproduce the problem

## Next Steps

Once setup is complete:

1. Launch the application: `./run.sh` or `python main.py`
2. Explore the interface
3. Add your AI service accounts
4. Start tracking your subscriptions!
