#!/bin/bash

# Backend Deployment Script
# This script runs comprehensive checks before pushing to ensure Render deployment succeeds

set -e  # Exit on any error

echo "🚀 Starting Backend Deployment Checks..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Change to backend directory
cd "$(dirname "$0")/backend"

echo -e "${BLUE}📁 Working directory: $(pwd)${NC}"

# Function to print step headers
print_step() {
    echo -e "\n${BLUE}=== $1 ===${NC}"
}

# Function to print success
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

# Function to print warning
print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

# Function to print error
print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Step 1: Check if we're in a git repository
print_step "Checking Git Repository"
if ! git rev-parse --git-dir > /dev/null 2>&1; then
    print_error "Not in a git repository!"
    exit 1
fi
print_success "Git repository detected"

# Step 2: Check for uncommitted changes
print_step "Checking for Uncommitted Changes"
if [[ -n $(git status --porcelain) ]]; then
    print_warning "You have uncommitted changes:"
    git status --short
    read -p "Do you want to continue anyway? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        print_error "Deployment cancelled"
        exit 1
    fi
else
    print_success "Working directory clean"
fi

# Step 3: Install dependencies
print_step "Installing Dependencies"
if npm ci; then
    print_success "Dependencies installed successfully"
else
    print_error "Failed to install dependencies"
    exit 1
fi

# Step 4: Run linting (if eslint is available)
print_step "Running Code Quality Checks"
if npm list eslint --depth=0 > /dev/null 2>&1; then
    if npm run lint; then
        print_success "Linting passed"
    else
        print_error "Linting failed"
        exit 1
    fi
else
    print_warning "ESLint not found, skipping linting"
fi

# Step 5: Run tests
print_step "Running Tests"
if npm test 2>/dev/null; then
    print_success "All tests passed"
else
    print_warning "Tests failed or not configured"
    read -p "Continue despite test failures? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        print_error "Deployment cancelled due to test failures"
        exit 1
    fi
fi

# Step 6: Check migration files syntax
print_step "Validating Migration Files"
for migration in migrations/*.js; do
    if [ -f "$migration" ]; then
        if node -c "$migration"; then
            print_success "Migration $(basename "$migration") syntax valid"
        else
            print_error "Migration $(basename "$migration") has syntax errors"
            exit 1
        fi
    fi
done

# Step 7: Check for required environment variables in production
print_step "Checking Environment Configuration"
REQUIRED_ENV_VARS=(
    "DATABASE_URL"
    "JWT_SECRET"
    "JWT_REFRESH_SECRET"
    "OPENEXCHANGERATES_APP_ID"
)

echo "Required environment variables for production:"
for var in "${REQUIRED_ENV_VARS[@]}"; do
    echo "  - $var"
done
print_warning "Ensure these are set in your Render environment variables"

# Step 8: Check Docker configuration
print_step "Validating Docker Configuration"
if [ -f "Dockerfile" ]; then
    if docker --version > /dev/null 2>&1; then
        if docker build --no-cache -t backend-test .; then
            print_success "Docker build successful"
            # Clean up test image
            docker rmi backend-test > /dev/null 2>&1 || true
        else
            print_error "Docker build failed"
            exit 1
        fi
    else
        print_warning "Docker not available, skipping Docker build test"
    fi
else
    print_warning "No Dockerfile found"
fi

# Step 9: Dry run migration check
print_step "Migration Dry Run Check"
echo "Checking if migrations can be parsed without errors..."
if node -e "
    const knex = require('knex');
    const config = require('./knexfile.js');
    const db = knex(config.development);
    console.log('Migration configuration is valid');
    db.destroy();
"; then
    print_success "Migration configuration is valid"
else
    print_error "Migration configuration has issues"
    exit 1
fi

# Step 10: Check package.json for start script
print_step "Checking Package Configuration"
if node -e "
    const pkg = require('./package.json');
    if (!pkg.scripts || !pkg.scripts.start) {
        console.error('Missing start script in package.json');
        process.exit(1);
    }
    console.log('Start script found:', pkg.scripts.start);
"; then
    print_success "Package.json configuration is valid"
else
    print_error "Package.json missing required scripts"
    exit 1
fi

# Step 11: Final deployment confirmation
print_step "Ready for Deployment"
echo -e "${GREEN}🎉 All checks passed! Ready to deploy.${NC}"
echo ""
echo "Next steps:"
echo "1. git add ."
echo "2. git commit -m \"Deploy: $(date '+%Y-%m-%d %H:%M:%S')\""
echo "3. git push origin main"
echo ""
read -p "Do you want to automatically commit and push? (y/N): " -n 1 -r
echo

if [[ $REPLY =~ ^[Yy]$ ]]; then
    print_step "Committing and Pushing Changes"
    
    git add .
    git commit -m "Deploy: $(date '+%Y-%m-%d %H:%M:%S') - Automated deployment"
    
    if git push origin main; then
        print_success "Successfully pushed to main branch"
        echo ""
        echo -e "${GREEN}🚀 Deployment initiated! Check Render dashboard for progress.${NC}"
        echo -e "${BLUE}Render URL: https://dashboard.render.com${NC}"
    else
        print_error "Failed to push to remote repository"
        exit 1
    fi
else
    echo -e "${BLUE}Manual deployment: Run 'git add . && git commit -m \"your message\" && git push origin main'${NC}"
fi

echo ""
echo -e "${GREEN}✨ Deployment script completed successfully!${NC}"
