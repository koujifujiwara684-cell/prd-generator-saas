#!/bin/bash

# PRD Generator SaaS - Quick Start Script

echo "🦞 PRD Generator SaaS - Quick Start"
echo "===================================="
echo ""

# Check if .env exists
if [ ! -f backend/.env ]; then
    echo "📝 Creating backend/.env from template..."
    cp backend/.env.example backend/.env
    echo "⚠️  Please edit backend/.env and add your OPENAI_API_KEY"
    echo ""
fi

# Check if OPENAI_API_KEY is set
if grep -q "your_openai_api_key_here" backend/.env 2>/dev/null; then
    echo "❌ ERROR: Please set your OPENAI_API_KEY in backend/.env"
    echo ""
    exit 1
fi

echo "🚀 Starting services with docker-compose..."
docker-compose up --build

echo ""
echo "✅ Services started!"
echo ""
echo "📍 Access points:"
echo "   Frontend: http://localhost:3000"
echo "   Backend API: http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""
echo "🎯 Next steps:"
echo "   1. Open http://localhost:3000 in your browser"
echo "   2. Create a new PRD project"
echo "   3. Watch AI agents generate your PRD!"
echo ""
