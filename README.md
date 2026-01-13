# AI_Aware

A PyQt6-based desktop application for managing and tracking your AI service accounts and subscriptions.

## Features

- 📊 **Account Management**: Store and organize credentials for multiple AI services
- 💰 **Cost Tracking**: Monitor subscription costs across different AI platforms
- 🔐 **Secure Storage**: Keep all your AI service credentials in one place
- 🎨 **Modern UI**: Clean, dark-themed interface built with PyQt6
- 📝 **Usage Logging**: Track when and how you use different AI services

## Screenshots

[Add screenshots of your application here]

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/AI_Aware.git
   cd AI_Aware
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your accounts**
   ```bash
   cp data/accounts.json.example data/accounts.json
   ```
   
   Edit `data/accounts.json` with your actual AI service credentials. See [SETUP.md](SETUP.md) for detailed configuration instructions.

## Usage

### Running the Application

```bash
# Using the run script
./run.sh

# Or directly with Python
python main.py
```

### Quick Start

1. Launch the application
2. Your accounts will be loaded from `data/accounts.json`
3. Add, edit, or remove AI service accounts as needed
4. Track your subscription costs and usage

## Configuration

The application uses a JSON file (`data/accounts.json`) to store account information. Each account entry includes:

- Service name
- Username/email
- Password
- Subscription plan
- Monthly cost
- Usage logs

See [SETUP.md](SETUP.md) for detailed configuration options and the expected JSON format.

## Project Structure

```
AI_Aware/
├── data/
│   └── accounts.json.example    # Example configuration file
├── dev-docs/                    # Development documentation
├── src/
│   ├── data_manager.py         # Data persistence layer
│   ├── integrations.py         # External service integrations
│   ├── migration.py            # Data migration utilities
│   ├── models.py               # Data models
│   ├── ui/                     # PyQt6 UI components
│   └── utils/                  # Utility functions
├── tests/                      # Test suite
├── main.py                     # Application entry point
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Development

### Running Tests

```bash
python -m pytest tests/
```

### Setup Development Environment

```bash
./setup.sh
```

## Security Notes

⚠️ **Important**: 
- Never commit your actual `data/accounts.json` file to version control
- The `.gitignore` file is configured to exclude this file
- Consider using additional encryption for sensitive credentials
- This application stores credentials in plaintext JSON - use at your own risk

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

[Add your license here - e.g., MIT, GPL, etc.]

## Acknowledgments

- Built with [PyQt6](https://www.riverbankcomputing.com/software/pyqt/)
- Inspired by the need to manage multiple AI service subscriptions

## Support

If you encounter any issues or have questions, please [open an issue](https://github.com/yourusername/AI_Aware/issues) on GitHub.
