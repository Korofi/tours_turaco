#!/bin/bash

# Tourism Management System Startup Script
echo "🏖️ Starting Tourism Management System..."
echo ""

# Check if Django backend is running
if curl -s http://localhost:8001/api/destinations/ > /dev/null 2>&1; then
    echo "✅ Django backend already running on port 8001"
else
    echo "❌ Django backend not running. Please start it first:"
    echo "   cd ../tourism_backend"
    echo "   source tourism_env/bin/activate"
    echo "   python manage.py runserver 8001"
    echo ""
fi

echo "🚀 Starting React frontend on port 3007..."
echo ""
echo "Once both servers are running:"
echo "📱 Frontend: http://localhost:3007"
echo "🎯 Demo Page: http://localhost:3007/demo"
echo "⚙️  Admin Panel: http://localhost:8001/admin"
echo ""
echo "Press Ctrl+C to stop the React server"
echo "================================================"

# Start React app
npm start
