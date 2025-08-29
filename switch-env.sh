#!/bin/bash

# Frontend Environment Switcher

set -e

cd "$(dirname "$0")/frontend"

echo "🔧 Frontend Environment Switcher"
echo ""
echo "Available environments:"
echo "1. development (http://localhost:3000/api)"
echo "2. production (https://summer-project-backend-jl8i.onrender.com/api)"
echo ""

read -p "Select environment (1-2): " choice

case $choice in
    1)
        cp .env.development .env
        echo "✅ Switched to DEVELOPMENT environment"
        echo "   API URL: http://localhost:3000/api"
        echo "   Run: npm run dev:dev"
        ;;
    2)
        cp .env.production .env
        echo "✅ Switched to PRODUCTION environment"
        echo "   API URL: https://summer-project-backend-jl8i.onrender.com/api"
        echo "   Run: npm run dev"
        ;;
    *)
        echo "❌ Invalid choice"
        exit 1
        ;;
esac

echo ""
echo "Current .env content:"
cat .env
