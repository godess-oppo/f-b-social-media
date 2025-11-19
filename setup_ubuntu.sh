#!/bin/bash
# Project Chimera - Ubuntu Setup Script
set -e

echo "Setting up Project Chimera on Ubuntu..."

# Check if running as root - if so, switch to a regular user
if [ "$EUID" -eq 0 ]; then
    echo "Running as root detected. Switching to user '$SUDO_USER'..."
    sudo -u $SUDO_USER bash -c "cd $(pwd) && bash setup_ubuntu.sh"
    exit 0
fi

echo "Installing system dependencies..."
sudo apt update
sudo apt install -y \
    python3 \
    python3-venv \
    python3-pip \
    python3-dev \
    git \
    wget \
    curl \
    ffmpeg \
    libjpeg-dev \
    libopenblas-dev \
    liblapack-dev \
    gfortran

echo "Creating Python virtual environment..."
python3 -m venv chimera-env
source chimera-env/bin/activate

echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "Creating necessary directories..."
mkdir -p logs
mkdir -p ~/Chimera/Exports
mkdir -p ~/Chimera/Backups
mkdir -p ~/Chimera/Media

# Create config files if they don't exist
if [ ! -f config/config.json ]; then
    cp config/config.example.json config/config.json
    echo "Created config/config.json - please edit with your settings"
fi

if [ ! -f config/api_keys.json ]; then
    cp config/api_keys.example.json config/api_keys.json
    echo "Created config/api_keys.json - please add your API keys"
fi

echo "Making scripts executable..."
chmod +x scripts/*.py 2>/dev/null || true
chmod +x utils/*.py 2>/dev/null || true

echo "================================================"
echo "Project Chimera setup complete!"
echo "================================================"
echo "Next steps:"
echo "1. Edit config/config.json with your preferences"
echo "2. Add API keys to config/api_keys.json"
echo "3. Activate virtual environment: source chimera-env/bin/activate"
echo "4. Run: python scripts/orchestrator.py"
echo "================================================"
