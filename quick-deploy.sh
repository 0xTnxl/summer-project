#!/bin/bash

# Quick Backend Deploy Script - Minimal checks for rapid deployment

set -e

echo "🚀 Quick Backend Deploy..."

cd "$(dirname "$0")/backend"

# Basic checks
echo "📋 Running basic checks..."

# Check syntax of migration files
echo "  ✓ Checking migration syntax..."
for migration in migrations/*.js; do
    if [ -f "$migration" ]; then
        node -c "$migration" || exit 1
    fi
done

# Check package.json
echo "  ✓ Checking package.json..."
node -e "require('./package.json')" || exit 1

# Quick commit and push
echo "📤 Pushing to main..."
git add .
git commit -m "Quick deploy: $(date '+%Y-%m-%d %H:%M:%S')" || echo "Nothing to commit"
git push origin main

echo "✅ Deploy triggered! Check Render dashboard."
