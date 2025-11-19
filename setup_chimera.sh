#!/bin/bash
# Project Chimera Setup Script for Termux

echo "Setting up Project Chimera..."

# Update and install basic dependencies
pkg update -y && pkg upgrade -y
pkg install -y python git wget curl ffmpeg libjpeg-turbo libcrypt ndk-sysroot clang

# Install Python dependencies
pip install --upgrade pip
pip install openai requests pillow numpy transformers torch torchvision \
    beautifulsoup4 schedule python-dotenv youtube-dl

# Install additional tools for video processing
pkg install -y termux-api
pip install --pre torch torchvision torchaudio --index-url https://download.pytorch.org/whl/nightly/cpu

# Create necessary directories
mkdir -p ~/storage/shared/Chimera/Exports
mkdir -p ~/storage/shared/Chimera/Backups

# Set up project structure
cd ~/termux-content-studio

# Create virtual environment
python -m venv chimera-env
source chimera-env/bin/activate

# Install project-specific requirements
pip install -r requirements.txt

# Set up configuration
cp config/config.example.json config/config.json
cp config/api_keys.example.json config/api_keys.json

echo "Please edit config/config.json and config/api_keys.json with your settings"
echo "Setup complete! Activate with: source chimera-env/bin/activate"
echo "Run: python scripts/orchestrator.py"
