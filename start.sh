#!/bin/bash

echo "🚀 Starting FinanceAI..."

# Backend
cd "/home/paulohenrique/Área de trabalho/Projeto de extensão/backend"
nohup ./venv/bin/python manage.py runserver 0.0.0.0:8000 > /tmp/backend.log 2>&1 &
BACKEND_PID=$!
echo "Backend started (PID: $BACKEND_PID)"

# Frontend
cd "/home/paulohenrique/Área de trabalho/Projeto de extensão/frontend"
nohup npm run dev > /tmp/frontend.log 2>&1 &
FRONTEND_PID=$!
echo "Frontend started (PID: $FRONTEND_PID)"

sleep 3

echo ""
echo "✅ FinanceAI está rodando!"
echo "   Backend:  http://localhost:8000"
echo "   Frontend: http://localhost:5173"
echo ""
echo "📋 Login: demo / demo123456"
echo ""
echo "Para parar: kill $BACKEND_PID $FRONTEND_PID"