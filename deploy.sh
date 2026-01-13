#!/bin/bash

# Tourism Management System Deployment Script
# This script sets up the entire application with database

echo "🚀 Starting Tourism Management System Deployment..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    print_error "Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    print_error "Node.js is not installed. Please install Node.js 14+ first."
    exit 1
fi

# Check if PostgreSQL is installed
if ! command -v psql &> /dev/null; then
    print_error "PostgreSQL is not installed. Please install PostgreSQL first."
    exit 1
fi

print_status "All prerequisites are installed ✓"

# Backend Setup
print_status "Setting up Django Backend..."

cd backend || exit 1

# Create virtual environment
print_status "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
print_status "Activating virtual environment..."
source venv/bin/activate

# Install Python dependencies
print_status "Installing Python dependencies..."
pip install -r requirements.txt

# Create database (assuming PostgreSQL is set up)
print_status "Setting up database..."
createdb tourism_db 2>/dev/null || print_warning "Database might already exist"

# Run migrations
print_status "Running database migrations..."
python manage.py migrate

# Load initial data
print_status "Loading initial data..."
python manage.py loaddata fixtures/initial_data.json || print_warning "Could not load initial data - continuing anyway"

# Create superuser (optional)
print_status "To create a superuser, run: python manage.py createsuperuser"

# Start backend server in background
print_status "Starting Django backend server..."
nohup python manage.py runserver 0.0.0.0:8001 > ../backend.log 2>&1 &
BACKEND_PID=$!

cd ..

# Frontend Setup
print_status "Setting up React Frontend..."

cd tourm || exit 1

# Install Node.js dependencies
print_status "Installing Node.js dependencies..."
npm install

# Start frontend server
print_status "Starting React frontend server..."
nohup npm start > ../frontend.log 2>&1 &
FRONTEND_PID=$!

cd ..

# Final status
print_status "🎉 Deployment completed successfully!"
print_status "📋 Service Status:"
echo "   - Backend: http://localhost:8001 (PID: $BACKEND_PID)"
echo "   - Frontend: http://localhost:3008 (PID: $FRONTEND_PID)"
echo "   - Admin Panel: http://localhost:8001/admin/"
print_status "📝 Logs:"
echo "   - Backend logs: backend.log"
echo "   - Frontend logs: frontend.log"
print_warning "To stop services, kill processes: $BACKEND_PID $FRONTEND_PID"

print_status "🎯 Next Steps:"
echo "   1. Create superuser: cd backend && source venv/bin/activate && python manage.py createsuperuser"
echo "   2. Access admin panel at http://localhost:8001/admin/"
echo "   3. Visit the application at http://localhost:3008"
