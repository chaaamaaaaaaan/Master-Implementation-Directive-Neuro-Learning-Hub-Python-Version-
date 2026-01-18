#!/bin/bash
# Simple launcher script for Neuro-Learning Hub

echo "🧠 Launching Neuro-Learning Hub..."
echo "=================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Check if dependencies are installed
if ! python -c "import PyQt6" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

echo ""
echo "✓ Environment ready!"
echo "🚀 Starting application..."
echo ""

# Launch the application
python main.py
