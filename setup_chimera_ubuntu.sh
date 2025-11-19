#!/bin/bash
# Project Chimera - Ubuntu/Linux Setup Script
set -e

echo "Setting up Project Chimera on Ubuntu/Linux..."

# Check if running as root
if [ "$EUID" -eq 0 ]; then
    echo "Please do not run as root. Creating a dedicated user..."
    adduser --system --group chimera
    su - chimera -c "cd $(pwd) && bash setup_chimera_ubuntu.sh"
    exit 0
fi

# Update system packages
sudo apt update && sudo apt upgrade -y

# Install system dependencies
sudo apt install -y \
    python3.10 \
    python3.10-venv \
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

# Create virtual environment
echo "Creating Python virtual environment..."
python3.10 -m venv chimera-env
source chimera-env/bin/activate

# Install Python dependencies within virtual environment
pip install --upgrade pip
pip install --no-cache-dir \
    openai \
    requests \
    pillow \
    numpy \
    transformers \
    torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu \
    beautifulsoup4 \
    schedule \
    python-dotenv \
    youtube-dl \
    fastapi \
    uvicorn \
    celery \
    redis \
    asyncpg

# Create necessary directories
mkdir -p ~/Chimera/Exports
mkdir -p ~/Chimera/Backups
mkdir -p ~/Chimera/Media
mkdir -p logs

# Set up project structure
cd ~/termux-content-studio

# Create default config files if they don't exist
if [ ! -f config/config.json ]; then
    cp config/config.example.json config/config.json
    echo "Created config/config.json - please edit with your settings"
fi

if [ ! -f config/api_keys.json ]; then
    cp config/api_keys.example.json config/api_keys.json
    echo "Created config/api_keys.json - please add your API keys"
fi

# Make scripts executable
chmod +x scripts/*.py
chmod +x utils/*.py

echo "================================================"
echo "Project Chimera setup complete!"
echo "================================================"
echo "Next steps:"
echo "1. Edit config/config.json with your preferences"
echo "2. Add API keys to config/api_keys.json"
echo "3. Activate virtual environment: source chimera-env/bin/activate"
echo "4. Run: python scripts/orchestrator.py"
echo "================================================"
