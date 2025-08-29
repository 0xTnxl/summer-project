# 🧪 CrossBridge API Testing Guide - Complete CURL Commands

> **Updated: August 2025** - Accurate routes based on actual codebase analysis

This guide provides comprehensive CURL commands to test every single route in the CrossBridge API, including the new speed optimization features.

## 🔧 Environment Setup

```bash
# Local Development
export BASE_URL="http://localhost:3001"

# Production (if deployed)
export BASE_URL="https://your-production-domain.com"

# Test user credentials (create these first)
export TEST_EMAIL="test@crossbridge.com"
export TEST_PASSWORD="TestPassword123"
export TEST_PHONE="+2348123456789"
export TEST_COUNTRY_CODE="NG"
export TEST_PIN="1234"
```



## 🔐 1. Authentication & User Management

### Register New User
```bash
curl -X POST ${BASE_URL}/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Test",
    "last_name": "User",
    "email": "test@crossbridge.com",
    "password": "TestPassword123",
    "phone_number": "+2348123456789",
    "country_code": "NG"
  }'
```

### Verify Phone Number
```bash
curl -X POST ${BASE_URL}/api/auth/verify-phone \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+2348123456789",
    "country_code": "NG",
    "verification_code": "123456"
  }'

# Save the token from response
export TOKEN="your_jwt_token_here"
```

### Resend Verification Code
```bash
curl -X POST ${BASE_URL}/api/auth/resend-verification \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+2348123456789",
    "country_code": "NG"
  }'
```

### Check Verification Status
```bash
curl -X GET ${BASE_URL}/api/auth/verification-status/+2348123456789/NG
```

### Login User
```bash
curl -X POST ${BASE_URL}/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+2348123456789",
    "country_code": "NG",
    "password": "TestPassword123"
  }'

# Save the token from response
export TOKEN="your_jwt_token_here"
```

### Refresh Token
```bash
curl -X POST ${BASE_URL}/api/auth/refresh \
  -H "Content-Type: application/json" \
  -H "Cookie: refreshToken=your_refresh_token_here"
```

### Logout User
```bash
curl -X POST ${BASE_URL}/api/auth/logout \
  -H "Authorization: Bearer ${TOKEN}"
```

### Forgot Password
```bash
curl -X POST ${BASE_URL}/api/auth/forgot-password \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@crossbridge.com"
  }'
```

### Reset Password
```bash
curl -X POST ${BASE_URL}/api/auth/reset-password \
  -H "Content-Type: application/json" \
  -d '{
    "token": "reset_token_from_email",
    "password": "NewPassword123"
  }'
```

---

## 👤 2. User Profile Management

### Get User Profile
```bash
curl -X GET ${BASE_URL}/api/users/me \
  -H "Authorization: Bearer ${TOKEN}"
```

### Update User Profile
```bash
curl -X PUT ${BASE_URL}/api/users/update-profile \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Updated",
    "last_name": "Name",
    "email": "updated@crossbridge.com"
  }'
```

### Get User Wallet
```bash
curl -X GET ${BASE_URL}/api/users/wallet \
  -H "Authorization: Bearer ${TOKEN}"
```

### Setup Transaction PIN
```bash
curl -X POST ${BASE_URL}/api/users/pin/setup \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "pin": "1234",
    "confirm_pin": "1234"
  }'
```

### Verify Transaction PIN
```bash
curl -X POST ${BASE_URL}/api/users/pin/verify \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "pin": "1234"
  }'
```

### Change Transaction PIN
```bash
curl -X POST ${BASE_URL}/api/users/pin/change \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "current_pin": "1234",
    "new_pin": "5678",
    "confirm_pin": "5678"
  }'
```

### Get PIN Status
```bash
curl -X GET ${BASE_URL}/api/users/pin/change \
  -H "Authorization: Bearer ${TOKEN}"
```

### Lookup User by Phone
```bash
curl -X POST ${BASE_URL}/api/users/lookup \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+447123456789",
    "country_code": "GB"
  }'
```

### Validate Phone Number
```bash
curl -X POST ${BASE_URL}/api/users/validate-phone \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+447123456789",
    "country_code": "GB"
  }'
```

---

## 💸 3. Transaction Processing (Core Features)

### Get Quote
```bash
curl -X POST ${BASE_URL}/api/transactions/quote \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 100000,
    "currency_from": "NGN",
    "currency_to": "USD",
    "payment_method": "app_balance",
    "recipient_phone": "+14155552671",
    "recipient_country_code": "US"
  }'
```

### Lock Exchange Rate
```bash
curl -X POST ${BASE_URL}/api/transactions/lock-rate \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "quote_id": "your_quote_id_here",
    "duration": 300
  }'
```

### Verify Rate Lock
```bash
curl -X GET ${BASE_URL}/api/transactions/verify-lock/your_lock_id_here 
  -H "Authorization: Bearer ${TOKEN}"
```

### Send Money (P2P Transfer) - WITH SPEED OPTIMIZATION
```bash
curl -X POST ${BASE_URL}/api/transactions/send \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "recipient_phone": "+14155552671",
    "recipient_country_code": "US",
    "amount": 100,
    "currency_from": "CBUSD",
    "currency_to": "CBUSD",
    "narration": "Test transfer with speed optimization",
    "transaction_pin": "1234"
  }'
```

### Create Deposit Intent
```bash
curl -X POST ${BASE_URL}/api/transactions/deposit/create \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 500,
    "currency": "USD",
    "payment_method": "stripe"
  }'
```

### Create Withdrawal Intent
```bash
curl -X POST ${BASE_URL}/api/transactions/withdrawal/create \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 300,
    "currency": "USD",
    "bank_account_id": "your_bank_account_id"
  }'
```

### Initiate Deposit (Bank-to-App) - WITH SPEED OPTIMIZATION
```bash
# This will automatically use instant settlement for small amounts or parallel processing for larger amounts
curl -X POST ${BASE_URL}/api/transactions/bank-to-app \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 500,
    "currency": "USD",
    "metadata": {
      "source": "test_deposit",
      "description": "Test deposit with speed optimization"
    }
  }'

# Test large amount (will use parallel processing)
curl -X POST ${BASE_URL}/api/transactions/bank-to-app \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 2000,
    "currency": "USD",
    "metadata": {
      "source": "test_large_deposit"
    }
  }'
```

### Initiate Withdrawal (App-to-Bank) - WITH SPEED OPTIMIZATION
```bash
# Small amount - will use instant settlement if available
curl -X POST ${BASE_URL}/api/transactions/app-to-bank \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 300,
    "currency": "USD",
    "bank_account_number": "1234567890",
    "bank_name": "Chase Bank",
    "account_holder_name": "Test User",
    "transaction_pin": "1234",
    "metadata": {
      "purpose": "test_withdrawal"
    }
  }'

# Large amount - will use parallel processing
curl -X POST ${BASE_URL}/api/transactions/app-to-bank \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1500,
    "currency": "USD", 
    "bank_account_number": "1234567890",
    "bank_name": "Chase Bank",
    "account_holder_name": "Test User",
    "transaction_pin": "1234"
  }'
```

### Get Transaction History
```bash
curl -X GET "${BASE_URL}/api/transactions/history?page=1&limit=10" \
  -H "Authorization: Bearer ${TOKEN}"
```

### Get Specific Transaction
```bash
curl -X GET ${BASE_URL}/api/transactions/your_transaction_id_here \
  -H "Authorization: Bearer ${TOKEN}"
```

### Cancel Transaction
```bash
curl -X POST ${BASE_URL}/api/transactions/your_transaction_id_here/cancel \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "reason": "User requested cancellation"
  }'
```

### Retry Transaction
```bash
curl -X POST ${BASE_URL}/api/transactions/your_transaction_id_here/retry \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 💰 4. Wallet Management

### Demo Deposit (Testing Only)
```bash
curl -X POST ${BASE_URL}/api/wallets/deposit \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD"
  }'
```

---

## 🏦 5. Banking Routes

### Bank Account Operations
*Note: These routes exist but specific endpoints need to be checked in the banking routes file*

```bash
# Generic banking operations endpoint
curl -X GET ${BASE_URL}/api/banking/status \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 💡 6. CBUSD Operations

### CBUSD Operations
*Note: These routes exist but specific endpoints need to be checked in the CBUSD routes file*

```bash
# Generic CBUSD operations endpoint
curl -X GET ${BASE_URL}/api/cbusd/status \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 📊 7. System & Health

### Basic Health Check
```bash
curl -X GET ${BASE_URL}/health
```

### Extended Health Check
```bash
curl -X GET ${BASE_URL}/api/health
```

---

## 🔧 8. Admin Operations

### Admin Operations
*Note: Admin routes exist but require admin authentication*

```bash
# Generic admin endpoint (requires admin privileges)
curl -X GET ${BASE_URL}/api/admin/status \
  -H "Authorization: Bearer ${ADMIN_TOKEN}"
```

---

## 🚀 9. Speed Optimization Testing Scenarios

### Test Complete Flow with Speed Optimization

#### 1. Setup Test User
```bash
# Register user
curl -X POST ${BASE_URL}/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Speed",
    "last_name": "Test",
    "email": "speedtest@crossbridge.com",
    "password": "TestPassword123",
    "phone_number": "+2348123456790",
    "country_code": "NG"
  }'

# Verify phone (use actual verification code received)
curl -X POST ${BASE_URL}/api/auth/verify-phone \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+2348123456790",
    "country_code": "NG",
    "verification_code": "123456"
  }'

# Set TOKEN from login response
export TOKEN="your_jwt_token_here"

# Setup PIN
curl -X POST ${BASE_URL}/api/users/setup-pin \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "pin": "1234",
    "confirm_pin": "1234"
  }'
```

#### 2. Test Instant Settlement (Small Amounts)
```bash
# Add demo balance first
curl -X POST ${BASE_URL}/api/wallets/deposit \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "currency": "USD"
  }'

# Test instant deposit (should complete immediately)
curl -X POST ${BASE_URL}/api/transactions/bank-to-app \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 500,
    "currency": "USD"
  }'

# Test instant withdrawal (should complete immediately)
curl -X POST ${BASE_URL}/api/transactions/app-to-bank \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 300,
    "currency": "USD",
    "bank_account_number": "1234567890",
    "bank_name": "Test Bank",
    "account_holder_name": "Speed Test",
    "transaction_pin": "1234"
  }'
```

#### 3. Test Parallel Processing (Large Amounts)
```bash
# Test large deposit (will use parallel processing)
curl -X POST ${BASE_URL}/api/transactions/bank-to-app \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 2000,
    "currency": "USD"
  }'

# Test large withdrawal (will use parallel processing)
curl -X POST ${BASE_URL}/api/transactions/app-to-bank \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1500,
    "currency": "USD",
    "bank_account_number": "1234567890",
    "bank_name": "Test Bank",
    "account_holder_name": "Speed Test",
    "transaction_pin": "1234"
  }'
```

#### 4. Test P2P Transfer Speed
```bash
# Test cross-border P2P with speed optimization
curl -X POST ${BASE_URL}/api/transactions/send \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "recipient_phone": "+14155552671",
    "recipient_country_code": "+1",
    "amount": 10000,
    "currency_from": "CBUSD",
    "currency_to": "CBUSD",
    "narration": "Speed test transfer",
    "transaction_pin": "1234",
    "two_factor_code": "123456"
  }'
```

#### 5. Monitor Transaction Progress
```bash
# Check transaction history to see completion times
curl -X GET "${BASE_URL}/api/transactions/history?limit=5" \
  -H "Authorization: Bearer ${TOKEN}"

# Check specific transaction status
curl -X GET ${BASE_URL}/api/transactions/your_transaction_id_here \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 🎯 Testing Tips

### 1. **Authentication First**
- Always register and verify phone before testing other endpoints
- Set up transaction PIN before attempting financial operations
- Keep tokens fresh using the refresh endpoint

### 2. **Speed Optimization Testing**
- Small amounts (USD <$1000, NGN <₦1.5M) should process instantly
- Large amounts should use parallel processing (30-90 seconds)
- Monitor transaction history to verify speed improvements

### 3. **Error Testing**
- Try operations without proper authentication
- Test with insufficient balances
- Use invalid PIN codes to test security

### 4. **Real Flow Testing**
- Always test complete user journeys from registration to transaction completion
- Test both successful and error scenarios
- Verify all transaction types work correctly

---

## 🚨 Common Issues & Solutions

### 1. **Route Not Found (404)**
- Double-check the endpoint URL
- Ensure you're using the correct HTTP method
- Verify the route exists in the actual codebase

### 2. **Authentication Errors (401)**
- Ensure you have a valid JWT token
- Check if the token has expired
- Verify the Authorization header format: `Bearer token`

### 3. **Validation Errors (400)**
- Check all required fields are included
- Verify data types match expectations
- Ensure phone numbers are in correct format

### 4. **Speed Optimization Not Working**
- Verify the new services are deployed
- Check database migrations have run
- Ensure liquidity pools are funded

---

## ✅ Complete Testing Checklist

After running all commands above, verify:

- [ ] **Authentication**: Registration, verification, and login work
- [ ] **User Management**: Profile updates and PIN operations work
- [ ] **Transactions**: All transaction types process successfully  
- [ ] **Speed Optimizations**: Different processing based on amount
- [ ] **Error Handling**: Appropriate errors for invalid requests
- [ ] **Response Times**: Meet expected performance targets

## 🎉 Success Criteria

Your API is working correctly if:
1. **Authentication Flow**: Complete registration to login works
2. **Transaction Processing**: All transaction types complete successfully
3. **Speed Optimization**: Automatic routing based on transaction size
4. **Error Handling**: Proper error responses for invalid requests
5. **Performance**: Response times are consistently fast

---

*Updated: August 2025 - Based on actual codebase analysis*

### Update User Profile
```bash
curl -X PUT ${BASE_URL}/api/auth/profile \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Test User",
    "phone_number": "+2348123456789"
  }'
```

### Create Transaction PIN
```bash
curl -X POST ${BASE_URL}/api/auth/create-pin \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "pin": "1234",
    "confirm_pin": "1234"
  }'
```

### Verify Transaction PIN
```bash
curl -X POST ${BASE_URL}/api/auth/verify-pin \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "pin": "1234"
  }'
```

---

## 💸 2. Transaction Processing (Core Features)

### Send Money (P2P Transfer)
```bash
curl -X POST ${BASE_URL}/api/transactions/send \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "recipient_phone": "+447123456789",
    "recipient_country_code": "GB", 
    "amount": 100,
    "currency_from": "NGN",
    "currency_to": "GBP",
    "narration": "Test transfer",
    "transaction_pin": "1234"
  }'
```

### Initiate Deposit (Bank-to-App) - WITH SPEED OPTIMIZATION
```bash
# This will automatically use instant settlement for small amounts or parallel processing for larger amounts
curl -X POST ${BASE_URL}/api/transactions/bank-to-app \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 500,
    "currency": "USD",
    "metadata": {
      "source": "test_deposit",
      "description": "Test deposit with speed optimization"
    }
  }'

# Test large amount (will use parallel processing)
curl -X POST ${BASE_URL}/api/transactions/bank-to-app \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 2000,
    "currency": "USD",
    "metadata": {
      "source": "test_large_deposit"
    }
  }'
```

### Initiate Withdrawal (App-to-Bank) - WITH SPEED OPTIMIZATION
```bash
# Small amount - will use instant settlement if available
curl -X POST ${BASE_URL}/api/transactions/app-to-bank \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 300,
    "currency": "USD",
    "bank_account_number": "1234567890",
    "bank_name": "Chase Bank",
    "account_holder_name": "Test User",
    "transaction_pin": "1234",
    "metadata": {
      "purpose": "test_withdrawal"
    }
  }'

# Large amount - will use parallel processing
curl -X POST ${BASE_URL}/api/transactions/app-to-bank \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1500,
    "currency": "USD", 
    "bank_account_number": "1234567890",
    "bank_name": "Chase Bank",
    "account_holder_name": "Test User",
    "transaction_pin": "1234"
  }'
```

### Get Transaction History
```bash
curl -X GET "${BASE_URL}/api/transactions/history?page=1&limit=10" \
  -H "Authorization: Bearer ${TOKEN}"
```

### Get Specific Transaction
```bash
curl -X GET ${BASE_URL}/api/transactions/{transaction_id} \
  -H "Authorization: Bearer ${TOKEN}"
```

### Cancel Transaction
```bash
curl -X POST ${BASE_URL}/api/transactions/{transaction_id}/cancel \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "reason": "User requested cancellation"
  }'
```

---

## ⚡ 3. Speed Optimization Monitoring (NEW - August 2025)

### Check Liquidity Pool Status
```bash
curl -X GET ${BASE_URL}/api/admin/liquidity-pools \
  -H "Authorization: Bearer ${TOKEN}"
```

### Get Instant Settlement Eligibility
```bash
curl -X POST ${BASE_URL}/api/transactions/check-instant-eligibility \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 500,
    "currency": "USD",
    "transaction_type": "deposit"
  }'
```

### Monitor Parallel Processing Tasks
```bash
curl -X GET ${BASE_URL}/api/admin/parallel-tasks \
  -H "Authorization: Bearer ${TOKEN}"
```

### Get Speed Optimization Metrics
```bash
curl -X GET ${BASE_URL}/api/admin/speed-metrics \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 📨 4. Webhook Processing (Enhanced)

### Simulate Stripe Webhook (Enhanced Processing)
```bash
curl -X POST ${BASE_URL}/api/webhooks/stripe \
  -H "Content-Type: application/json" \
  -H "Stripe-Signature: t=1234567890,v1=test_signature" \
  -d '{
    "id": "evt_test_webhook",
    "object": "event",
    "type": "payment_intent.succeeded",
    "data": {
      "object": {
        "id": "pi_test_payment",
        "amount": 50000,
        "currency": "usd",
        "status": "succeeded",
        "metadata": {
          "user_id": "test_user_id",
          "transaction_id": "test_transaction_id"
        }
      }
    }
  }'
```

### Simulate Flutterwave Webhook (Enhanced Processing)
```bash
curl -X POST ${BASE_URL}/api/webhooks/flutterwave \
  -H "Content-Type: application/json" \
  -H "verif-hash: test_hash" \
  -d '{
    "event": "charge.completed",
    "data": {
      "id": 123456,
      "tx_ref": "CB_TEST_123456",
      "amount": 100000,
      "currency": "NGN",
      "status": "successful",
      "customer": {
        "email": "test@crossbridge.com"
      }
    }
  }'
```

### Check Webhook Processing Stats
```bash
curl -X GET ${BASE_URL}/api/admin/webhook-stats \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 💱 5. Exchange Rates & Pricing

### Get Current Exchange Rates
```bash
curl -X GET ${BASE_URL}/api/exchange-rates \
  -H "Authorization: Bearer ${TOKEN}"
```

### Get Specific Currency Rate
```bash
curl -X GET "${BASE_URL}/api/exchange-rates/NGN/USD" \
  -H "Authorization: Bearer ${TOKEN}"
```

### Lock Exchange Rate
```bash
curl -X POST ${BASE_URL}/api/exchange-rates/lock \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "from_currency": "NGN",
    "to_currency": "USD", 
    "amount": 100000
  }'
```

### Verify Rate Lock
```bash
curl -X POST ${BASE_URL}/api/exchange-rates/verify-lock \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "lock_id": "your_lock_id_here"
  }'
```

### Get Pricing Estimate
```bash
curl -X POST ${BASE_URL}/api/pricing/estimate \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 100000,
    "from_currency": "NGN",
    "to_currency": "USD",
    "transaction_type": "send"
  }'
```

---

## 🏦 6. Bank Account Management

### Add Bank Account
```bash
curl -X POST ${BASE_URL}/api/bank-accounts \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "bank_name": "GTBank",
    "account_number": "0123456789",
    "account_name": "Test User",
    "bank_code": "058",
    "currency": "NGN"
  }'
```

### List Bank Accounts
```bash
curl -X GET ${BASE_URL}/api/bank-accounts \
  -H "Authorization: Bearer ${TOKEN}"
```

### Verify Bank Account
```bash
curl -X POST ${BASE_URL}/api/bank-accounts/{account_id}/verify \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "verification_code": "123456"
  }'
```

### Delete Bank Account
```bash
curl -X DELETE ${BASE_URL}/api/bank-accounts/{account_id} \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 💰 7. Wallet & Balance

### Get Wallet Balance
```bash
curl -X GET ${BASE_URL}/api/wallet/balance \
  -H "Authorization: Bearer ${TOKEN}"
```

### Get Wallet Transactions
```bash
curl -X GET "${BASE_URL}/api/wallet/transactions?page=1&limit=20" \
  -H "Authorization: Bearer ${TOKEN}"
```

### Get CBUSD Balance Details
```bash
curl -X GET ${BASE_URL}/api/wallet/cbusd-balance \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 🔧 8. Admin & Monitoring

### System Health Check
```bash
curl -X GET ${BASE_URL}/api/health \
  -H "Authorization: Bearer ${TOKEN}"
```

### Provider Status Check
```bash
curl -X GET ${BASE_URL}/api/admin/provider-status \
  -H "Authorization: Bearer ${TOKEN}"
```

### Get System Metrics
```bash
curl -X GET ${BASE_URL}/api/admin/metrics \
  -H "Authorization: Bearer ${TOKEN}"
```

### Database Connection Test
```bash
curl -X GET ${BASE_URL}/api/admin/db-test \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 🚀 9. Speed Optimization Testing Scenarios

### Test Complete Instant Settlement Flow
```bash
# 1. Check user eligibility for instant settlement
curl -X POST ${BASE_URL}/api/transactions/check-instant-eligibility \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 500,
    "currency": "USD",
    "transaction_type": "deposit"
  }'

# 2. If eligible, process instant deposit
curl -X POST ${BASE_URL}/api/transactions/bank-to-app \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 500,
    "currency": "USD"
  }'

# 3. Check transaction should show as completed immediately
curl -X GET "${BASE_URL}/api/transactions/history?limit=1" \
  -H "Authorization: Bearer ${TOKEN}"
```

### Test Parallel Processing Flow
```bash
# 1. Initiate large deposit (will use parallel processing)
curl -X POST ${BASE_URL}/api/transactions/bank-to-app \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 2000,
    "currency": "USD"
  }'

# 2. Monitor parallel processing tasks
curl -X GET ${BASE_URL}/api/admin/parallel-tasks \
  -H "Authorization: Bearer ${TOKEN}"

# 3. Check processing should complete in 30-90 seconds
```

### Test Enhanced Webhook Batching
```bash
# Simulate multiple webhooks in quick succession
for i in {1..5}; do
  curl -X POST ${BASE_URL}/api/webhooks/stripe \
    -H "Content-Type: application/json" \
    -H "Stripe-Signature: t=1234567890,v1=test_signature_$i" \
    -d "{
      \"id\": \"evt_test_webhook_$i\",
      \"object\": \"event\",
      \"type\": \"payment_intent.succeeded\",
      \"data\": {
        \"object\": {
          \"id\": \"pi_test_payment_$i\",
          \"amount\": 10000,
          \"currency\": \"usd\",
          \"status\": \"succeeded\"
        }
      }
    }" &
done

# Check webhook processing stats
sleep 2
curl -X GET ${BASE_URL}/api/admin/webhook-stats \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 📊 10. Performance Testing & Monitoring

### Monitor Liquidity Pool Performance
```bash
# Get current pool status
curl -X GET ${BASE_URL}/api/admin/liquidity-pools \
  -H "Authorization: Bearer ${TOKEN}"

# Check pool utilization metrics
curl -X GET ${BASE_URL}/api/admin/pool-metrics \
  -H "Authorization: Bearer ${TOKEN}"
```

### Speed Optimization Analytics
```bash
# Get optimization performance stats
curl -X GET ${BASE_URL}/api/admin/speed-metrics \
  -H "Authorization: Bearer ${TOKEN}"

# Get transaction speed analysis
curl -X GET ${BASE_URL}/api/admin/transaction-speed-analysis \
  -H "Authorization: Bearer ${TOKEN}"
```

---

## 🎯 Testing Tips

### 1. **Test Small Amounts First**
- Start with amounts under instant settlement thresholds (USD <$1000, NGN <₦1.5M, GBP <£800)
- These should process instantly

### 2. **Test Large Amounts**
- Use amounts above instant settlement thresholds
- These should use parallel processing (30-90 seconds)

### 3. **Monitor Real-time Updates** 
- Use WebSocket connections to see real-time transaction updates
- Check that notifications are sent properly

### 4. **Test Error Scenarios**
- Try insufficient balance withdrawals
- Test invalid PIN attempts
- Simulate webhook failures

### 5. **Performance Monitoring**
- Use the monitoring endpoints to track optimization performance
- Check liquidity pool levels regularly
- Monitor webhook batch processing efficiency

---

## 🚨 Error Testing Scenarios

### Test Insufficient Balance
```bash
curl -X POST ${BASE_URL}/api/transactions/app-to-bank \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 999999,
    "currency": "USD",
    "bank_account_number": "1234567890",
    "bank_name": "Chase Bank", 
    "account_holder_name": "Test User",
    "transaction_pin": "1234"
  }'
```

### Test Invalid PIN
```bash
curl -X POST ${BASE_URL}/api/transactions/send \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "recipient_phone": "+447123456789",
    "recipient_country_code": "GB",
    "amount": 100,
    "currency_from": "NGN", 
    "currency_to": "GBP",
    "transaction_pin": "9999"
  }'
```

### Test Rate Limiting
```bash
# Send multiple requests quickly to test rate limiting
for i in {1..10}; do
  curl -X GET ${BASE_URL}/api/exchange-rates \
    -H "Authorization: Bearer ${TOKEN}" &
done
```

---

## ✅ Complete Testing Checklist

After running all commands above, verify:

- [ ] **Authentication**: All auth endpoints work correctly
- [ ] **Transactions**: All transaction types process successfully  
- [ ] **Speed Optimizations**: Instant settlement and parallel processing work
- [ ] **Webhooks**: Enhanced batching processes correctly
- [ ] **Exchange Rates**: All rate endpoints return valid data
- [ ] **Bank Accounts**: CRUD operations work properly
- [ ] **Wallet**: Balance and transaction queries work
- [ ] **Admin**: Monitoring endpoints return metrics
- [ ] **Error Handling**: Appropriate errors for invalid requests
- [ ] **Performance**: Response times meet targets (<200ms for most endpoints)

## 🎉 Success Criteria

Your API is working correctly if:
1. **Instant Settlement**: Small amounts complete instantly
2. **Parallel Processing**: Large amounts complete in 30-90 seconds
3. **Webhook Batching**: Multiple webhooks process efficiently
4. **All Endpoints**: Return expected responses with proper status codes
5. **Error Handling**: Invalid requests return appropriate error messages
6. **Performance**: Response times are consistently fast

---

*Updated: August 2025 - Includes all speed optimization features*

## 📋 Testing Checklist

### ✅ Authentication & User Management
- [ ] Register new user
- [ ] Verify phone number
- [ ] Login user  
- [ ] Get user profile
- [ ] Update user profile
- [ ] Create transaction PIN
- [ ] Verify transaction PIN
- [ ] Password reset flow

### ✅ Transaction Processing (Core Features)
- [ ] Get quote
- [ ] Lock exchange rate
- [ ] Send money (P2P transfer)
- [ ] Initiate deposit (bank-to-app)
- [ ] Initiate withdrawal (app-to-bank)
- [ ] Get transaction history
- [ ] Get specific transaction
- [ ] Cancel transaction

### ✅ Speed Optimization Features (NEW)
- [ ] Test instant settlement deposits
- [ ] Test instant settlement withdrawals  
- [ ] Test parallel processing deposits
- [ ] Test parallel processing withdrawals

### ✅ Wallet & Balance
- [ ] Get wallet info
- [ ] Demo deposit (testing)

### ✅ System Health
- [ ] Basic health check
- [ ] System status

---