# OmniAgent User Guide

Welcome to OmniAgent! This guide will help you get started.

## What is OmniAgent?

OmniAgent is a CLI tool that helps optimize your AI agents through intelligent observability and automated code evolution.

## Installation

```bash
# Using pip
pip install omniagent

# Or using uv (faster)
uv pip install omniagent
```

## First Time Setup

### Step 1: Create Account

```bash
omniagent auth signup
```

You'll be prompted for:
- **Email**: Your email address
- **Name**: Your name (optional)
- **Password**: Must contain:
  - At least 8 characters
  - One uppercase letter
  - One lowercase letter
  - One number
  - One special character

Example:
```
$ omniagent auth signup

==================================================================
CREATE OMNIAGENT ACCOUNT
==================================================================

Creating account for: you@example.com

Password requirements:
  • At least 8 characters
  • One uppercase letter
  • One lowercase letter
  • One number
  • One special character

Password: ********
Confirm password: ********

✅ Account created successfully!

⚠️  Please check your email for a verification code.
```

### Step 2: Verify Email

Check your email for a verification code, then:

```bash
omniagent auth verify
```

Enter your email and the verification code.

```
$ omniagent auth verify

==================================================================
VERIFY EMAIL
==================================================================

Email: you@example.com
Verification code: 123456

✅ Email verified successfully!
You can now log in with: omniagent auth login
```

### Step 3: Login

```bash
omniagent auth login
```

Enter your email and password.

```
$ omniagent auth login

==================================================================
OMNIAGENT - LOGIN
==================================================================

Logging in as: you@example.com
Password: ********

==================================================================
✅ LOGIN SUCCESSFUL
==================================================================

Logged in as: you@example.com
Name: Your Name

You can now use OmniAgent!
```

## Using OmniAgent

### Run the Agent

Once authenticated, just run:

```bash
omniagent
```

Or explicitly:

```bash
omniagent run
```

### Configure Settings

#### Set Observability Platform

```bash
omniagent config set platform langsmith
# or langfuse, mlflow
```

#### Set API Key

```bash
omniagent config set-key langsmith
# Will prompt for API key securely
```

#### View Current Config

```bash
omniagent config show
```

#### Set Model

```bash
omniagent config set model us.anthropic.claude-sonnet-4-20250514-v1:0
```

## Authentication Commands

### Check Login Status

```bash
omniagent auth status
```

### Logout

```bash
omniagent auth logout
```

### Login Again

```bash
omniagent auth login
```

## Configuration Management

### Set Configuration

```bash
# Set model
omniagent config set model <model-id>

# Set platform
omniagent config set platform <platform>  # langsmith, langfuse, mlflow

# Set temperature
omniagent config set temperature 0.7

# Set max tokens
omniagent config set max_tokens 1000
```

### Manage API Keys

```bash
# Store API key
omniagent config set-key <platform>

# List stored keys
omniagent config list-keys

# Delete API key
omniagent config delete-key <platform>
```

## Troubleshooting

### "Not authenticated" Error

**Solution**: Run `omniagent auth login`

### "Email not verified" Error

**Solution**:
1. Check your email for verification code
2. Run `omniagent auth verify`
3. Enter email and code

### Forgot Password

Currently, password reset must be done through AWS Cognito. Contact your admin.

### Can't Receive Verification Email

**Check**:
1. Spam folder
2. Email address is correct
3. Contact admin to resend code

### Configuration Not Saving

**Check**:
1. File permissions on `~/.omniagent/`
2. Disk space
3. Try running with elevated permissions (if on restricted system)

## File Locations

OmniAgent stores data in:

```
~/.omniagent/
├── auth.json          # Authentication tokens (DO NOT SHARE)
├── config.json        # Configuration settings
└── keyring/          # API keys (encrypted)
```

### Security Note

**NEVER** share or commit `~/.omniagent/auth.json` - it contains your authentication tokens!

## Common Workflows

### First Time User

```bash
# 1. Install
pip install omniagent

# 2. Create account
omniagent auth signup

# 3. Verify email
omniagent auth verify

# 4. Configure platform
omniagent config set platform langsmith
omniagent config set-key langsmith

# 5. Run!
omniagent
```

### Returning User

```bash
# Just run it
omniagent

# Or if session expired
omniagent auth login
omniagent
```

### Switching Platforms

```bash
# Change platform
omniagent config set platform langfuse

# Set new API key
omniagent config set-key langfuse

# Run with new platform
omniagent
```

## Command Reference

### Auth Commands

| Command | Description |
|---------|-------------|
| `omniagent auth signup` | Create new account |
| `omniagent auth login` | Login with email/password |
| `omniagent auth verify` | Verify email with code |
| `omniagent auth logout` | Logout |
| `omniagent auth status` | Show auth status |

### Config Commands

| Command | Description |
|---------|-------------|
| `omniagent config show` | Show current config |
| `omniagent config set <key> <value>` | Set config value |
| `omniagent config set-key <platform>` | Store API key |
| `omniagent config list-keys` | List stored API keys |
| `omniagent config delete-key <platform>` | Delete API key |

### Run Commands

| Command | Description |
|---------|-------------|
| `omniagent` | Run agent (default) |
| `omniagent run` | Run agent explicitly |
| `omniagent run --debug` | Run with debug logging |
| `omniagent version` | Show version |

## Getting Help

- Documentation: https://github.com/Rudra303/OmniAgent
- Issues: https://github.com/Rudra303/OmniAgent/issues

## Privacy & Security

- Authentication tokens stored locally in `~/.omniagent/auth.json`
- File permissions set to `0600` (user read/write only)
- API keys encrypted in keyring
- Never commit `.omniagent/` directory to version control
- Passwords must meet strength requirements
- Email verification required for all accounts

## What's Next?

After setup, OmniAgent will:
1. Monitor your AI agent's performance
2. Collect observability data
3. Suggest optimizations
4. Evolve your prompts automatically
5. Track improvements over time

Enjoy using OmniAgent!
