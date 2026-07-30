#!/bin/bash

ENV_NAME="vulcan-env"
PYTHON_VERSION="python3.10"
ENV_PATH="$HOME/.virtualenvs/$ENV_NAME"

echo "🔧 Creating virtual environment: $ENV_NAME"

# Check if Python 3.10 exists
if ! command -v $PYTHON_VERSION &> /dev/null
then
    echo "❌ Python 3.10 not found. Please install it first."
    exit 1
fi

# Create directory if not exists
mkdir -p "$HOME/.virtualenvs"

# Create virtual environment
$PYTHON_VERSION -m venv $ENV_PATH

echo "✅ Virtual environment created at $ENV_PATH"

# Add alias to .zshrc or .bashrc
SHELL_CONFIG="$HOME/.zshrc"
if [ -n "$BASH_VERSION" ]; then
    SHELL_CONFIG="$HOME/.bashrc"
fi

ALIAS_CMD="alias vulcan-env='source $ENV_PATH/bin/activate'"

if ! grep -Fxq "$ALIAS_CMD" $SHELL_CONFIG
then
    echo "$ALIAS_CMD" >> $SHELL_CONFIG
    echo "🔗 Alias 'vulcan-env' added to $SHELL_CONFIG"
fi

echo "⚡ Run 'vulcan-env' anywhere to activate your environment"