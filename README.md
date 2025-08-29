# CrossBridge - Cross-Border Transfer Prototype

CrossBridge is a fintech prototype for cross-border transfers, focusing on Nigeria-UK/US transfers with phone number abstraction. This project is a 3-4 week sprint prototype developed as part of a fellowship program.

## Project Overview

CrossBridge demonstrates a modern approach to cross-border transfers with the following key features:

- **Phone Number Abstraction**: Users can send money using just phone numbers
- **Multi-currency Support**: NGN, GBP, USD, and CBUSD stablecoin
- **Dynamic Pricing Engine**: Rule-based fee calculation with real-time rates
- **Rapid Transfers**: App-to-App transfers in 5-20 seconds
- **Mock Banking Integration**: Simulated bank account linking and verification
- **Real-time Updates**: WebSocket-based transaction status notifications
- **Predictive Analytics**: ML-inspired demand forecasting and fee optimization
- **Autonomous Rate Updates**: Periodic exchange rate refreshes

## Tech Stack

- **Backend**: Node.js with Express.js
- **Database**: PostgreSQL (primary) + Redis (caching/sessions)
- **Authentication**: JWT with refresh tokens
- **Real-time**: WebSockets for live updates
- **ML-inspired Analytics**: Time-based demand prediction
- **Environment**: Docker-ready with environment variables

## Getting Started

### Prerequisites

- Node.js (v16+)
- Docker and Docker Compose (for containerized setup)
- PostgreSQL (if running locally)
- Redis (if running locally)

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/yourusername/crossbridge.git
   cd crossbridge
   ```

2. Set up the backend
   ```bash
   cd backend
   cp .env.example .env
   npm install
   ```

3. Start the services with Docker
   ```bash
   docker-compose up
   ```

   Or run locally:
   ```bash
   npm run migrate
   npm run seed
   npm run dev
   ```

4. The API will be available at `http://localhost:3000`

## Demo Scenarios

1. **App-to-App Transfer**: Transfer money from Nigerian user to UK user
   - Login as Nigerian user (+2348012345678 / Password123)
   - Lookup UK recipient (+447123456789)
   - Get quote for NGN → GBP
   - Send money

2. **Rate Quote**: Get dynamic pricing with realistic rates
   - Request quote for different currency pairs
   - See dynamic fee calculation based on amount, time, corridor

3. **Multi-currency Wallets**: Manage NGN, GBP, USD, CBUSD balances
   - View wallet balances
   - Deposit/withdraw mock fiat
   - Mint/burn CBUSD stablecoin
   
4. **Real-time Features**: Experience live updates
   - WebSocket transaction notifications
   - Automatic rate refreshes
   - Demand-based fee optimization

## Demo Users

The system is seeded with the following demo users:

1. **Nigerian User**
   - Phone: +2348012345678
   - Email: nigerian.user@example.com
   - Password: Password123

2. **UK User**
   - Phone: +447123456789
   - Email: uk.user@example.com
   - Password: Password123

3. **US User**
   - Phone: +12025550179
   - Email: us.user@example.com
   - Password: Password123

## API Documentation

A Postman collection is included in the `backend` directory for testing the API endpoints.

## Project Structure

```
backend/
├── src/
│   ├── controllers/   # Request handlers
│   ├── models/        # Database models
│   ├── routes/        # API routes
│   ├── middleware/    # Express middleware
│   ├── services/      # Business logic
│   ├── utils/         # Helper functions
│   └── app.js         # Express app
├── migrations/        # Database migrations
├── seeds/             # Seed data
├── tests/             # Test files
├── Dockerfile         # Docker configuration
├── docker-compose.yml # Docker services
└── README.md          # Backend documentation
```

## License

This project is licensed under the MIT License. 