# Deployment Guide

## Environment Management

### Frontend Environment Switching

You have three ways to switch between local and production environments:

#### Method 1: Use the switcher script (Recommended)
```bash
./switch-env.sh
```

#### Method 2: Manual environment files
- **Local development**: `cp frontend/.env.development frontend/.env`
- **Production testing**: `cp frontend/.env.production frontend/.env`

#### Method 3: Direct editing
Edit `frontend/.env` and change:
- Development: `VITE_API_URL=http://localhost:3000/api`
- Production: `VITE_API_URL=https://summer-project-backend-jl8i.onrender.com/api`

### Frontend Scripts
- `npm run dev:dev` - Development with local backend
- `npm run dev` - Development with production backend
- `npm run build:dev` - Build with local backend
- `npm run build` - Build with production backend

## Backend Deployment

### Comprehensive Deployment (Recommended)
```bash
./deploy-backend.sh
```

This script performs:
- ✅ Git repository validation
- ✅ Dependency installation
- ✅ Code linting (if available)
- ✅ Test execution
- ✅ Migration syntax validation
- ✅ Environment variable checks
- ✅ Docker build test (if Docker available)
- ✅ Package.json validation
- ✅ Automated git commit and push

### Quick Deployment
```bash
./quick-deploy.sh
```

For rapid deployments with minimal checks:
- ✅ Migration syntax check
- ✅ Package.json validation
- ✅ Git commit and push

### Manual Deployment
```bash
cd backend
git add .
git commit -m "Your commit message"
git push origin main
```

## Environment Variables

### Backend (Render Dashboard)
Ensure these are set in your Render service environment variables:
- `DATABASE_URL` - PostgreSQL connection string
- `JWT_SECRET` - JWT signing secret
- `JWT_REFRESH_SECRET` - JWT refresh token secret
- `OPENEXCHANGERATES_APP_ID` - Exchange rates API key
- `NODE_ENV=production`
- `PORT=10000` (Render default)

### Frontend Development
Environment files are automatically managed by the switcher script.

## Deployment URLs

- **Backend**: https://summer-project-backend-jl8i.onrender.com
- **API Base**: https://summer-project-backend-jl8i.onrender.com/api
- **Frontend**: (Deploy to Vercel/Netlify)

## Mobile App Deployment (Capacitor)

### Building for Mobile with Production Backend

1. **Ensure production backend configuration**:
   ```bash
   # Check current environment
   cat frontend/.env
   # Should show: VITE_API_URL=https://summer-project-backend-jl8i.onrender.com/api
   
   # If not, switch to production
   ./switch-env.sh  # Select option 2 for production
   ```

2. **Build the app with production backend**:
   ```bash
   cd frontend
   npm run build  # Builds with production backend
   ```

3. **Sync with Capacitor**:
   ```bash
   npx cap sync  # Updates iOS and Android projects
   ```

4. **Open in native IDEs**:
   ```bash
   # For iOS (requires macOS and Xcode)
   npx cap open ios
   
   # For Android (requires Android Studio)
   npx cap open android
   ```

### Verifying Mobile Build Configuration

To ensure your mobile app is using the production backend:

1. Check the built files contain the correct API URL:
   ```bash
   grep -r "summer-project-backend-jl8i.onrender.com" frontend/dist/
   ```

2. The output should show your API URL in the bundled JavaScript files.

### Mobile Development vs Production

- **Development**: Use `./switch-env.sh` → Select 1 → `npm run build:dev` → `npx cap sync`
- **Production**: Use `./switch-env.sh` → Select 2 → `npm run build` → `npx cap sync`

## Troubleshooting

### Common Issues

1. **Migration Errors**
   - Run `./deploy-backend.sh` to catch syntax errors before deployment
   - Check migration files for duplicate columns

2. **Environment Variable Missing**
   - Verify all required env vars are set in Render dashboard
   - Use the deployment script to see required variables

3. **Build Failures**
   - Check Docker build locally: `docker build -t test .`
   - Verify package.json has start script

4. **API Connection Issues**
   - Verify VITE_API_URL in frontend/.env
   - Check CORS settings in backend
   - Ensure backend is running and accessible

### Logs and Monitoring
- **Render Logs**: https://dashboard.render.com → Your Service → Logs
- **Local Backend**: Check console output
- **Frontend**: Browser developer tools console

## Git Workflow

1. Make changes to backend
2. Run `./deploy-backend.sh` for comprehensive testing
3. Or run `./quick-deploy.sh` for rapid deployment
4. Monitor deployment in Render dashboard
5. Switch frontend environment as needed with `./switch-env.sh`
