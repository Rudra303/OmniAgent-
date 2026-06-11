# OmniAgent

Continuous optimization for AI agents through intelligent observability and automated code evolution.

## Installation

```bash
curl -fsSL https://raw.githubusercontent.com/Rudra303/OmniAgent/main/install.sh | bash
```

After installation, restart your terminal or run:
```bash
source ~/.bashrc  # or ~/.zshrc
```

## Quick Start

```bash
omniagent run
```

That's it! On first run, you'll be prompted to:
1. Authenticate with Google (opens browser)
2. Configure your settings
3. Start optimizing your agents

## What Happens on First Run

```
$ omniagent run

╔══════════════════════════════════════════════════════════════════╗
║                    WELCOME TO OMNIAGENT                           ║
╚══════════════════════════════════════════════════════════════════╝

OmniAgent helps optimize your AI agents through intelligent
observability and automated code evolution.

╔══════════════════════════════════════════════════════════════════╗
║            ✅ AUTHENTICATION SUCCESSFUL                          ║
╚══════════════════════════════════════════════════════════════════╝

Logged in as: John Doe (john@example.com)

You can now use OmniAgent!

✅ You're all set! Continuing to OmniAgent...
```

## Configuration

After authentication, configure OmniAgent:

```bash
# Set your model
omniagent config set model us.anthropic.claude-sonnet-4-20250514-v1:0

# Set observability platform  
omniagent config set platform langsmith

# Store API keys
omniagent config set-key langsmith
omniagent config set-key aws
```

## Usage

```bash
# Run OmniAgent
omniagent run

# Run the Visual Dashboard
pip install streamlit
streamlit run dashboard/app.py

# Run with debug logging
omniagent run --debug

# View configuration
omniagent config show

# Check auth status
omniagent auth status
```

## Features

- **Multi-Platform**: LangSmith, Langfuse, MLflow
- **AI-Powered**: Identifies patterns and optimization opportunities
- **Automated**: Evolves prompts and code based on real data
- **Interactive**: Chat about your agent's behavior
- **Safe**: Human-in-the-loop approval for all changes
- **Flexible**: Use any Amazon Bedrock model

## Prerequisites

- **Python 3.12+**
- **AWS Account** (for Bedrock models)
- **Observability Platform** (LangSmith, Langfuse, or MLflow)

### Environment Setup

Set up AWS credentials:
```bash
aws configure
```

Set up your observability platform:

**LangSmith:**
```bash
export LANGSMITH_API_KEY=lsv2_pt_...
export LANGSMITH_PROJECT=my-project
```

**Langfuse:**
```bash
export LANGFUSE_PUBLIC_KEY=pk-lf-...
export LANGFUSE_SECRET_KEY=sk-lf-...
```

## Commands

### Authentication
```bash
omniagent auth login      # Log in with Google
omniagent auth logout     # Log out
omniagent auth status     # Show auth status
```

### Configuration
```bash
omniagent config show                    # View config
omniagent config set KEY VALUE           # Set config
omniagent config set-key PLATFORM        # Store API key
omniagent config list-keys               # List API keys
omniagent config delete-key PLATFORM     # Delete API key
```

### Running
```bash
omniagent run                 # Run agent
omniagent run --debug         # Debug mode
omniagent version             # Show version
```

## Google OAuth Setup

To enable Google authentication, you need to set up OAuth credentials:

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project
3. Enable Google+ API
4. Create OAuth 2.0 credentials (Desktop app)
5. Update `src/omniagent/auth.py`:
   ```python
   GOOGLE_CLIENT_ID = "your-client-id.apps.googleusercontent.com"
   GOOGLE_CLIENT_SECRET = "your-client-secret"
   ```

## Configuration Files

- **Auth**: `~/.omniagent/auth.json` (created on first login)
- **Config**: `~/.omniagent/config.json` (API keys, settings)

Both files are automatically secured with user-only permissions.

## Troubleshooting

### Re-authenticate
```bash
omniagent auth logout
omniagent auth login
```

### Reset configuration
```bash
rm ~/.omniagent/config.json
omniagent config set model us.anthropic.claude-sonnet-4-20250514-v1:0
```

### Check installation
```bash
which omniagent
omniagent version
```

## Contributing

Contributions welcome! Please submit pull requests to:
https://github.com/Rudra303/OmniAgent

## License

MIT License

## Support

- Issues: https://github.com/Rudra303/OmniAgent/issues
- Discussions: https://github.com/Rudra303/OmniAgent/discussions
