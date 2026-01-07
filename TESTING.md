# Authentication System - End-to-End Testing Guide

This document provides comprehensive guidance for manually testing the JWT-based authentication system implemented with Better Auth.

## Table of Contents
- [Prerequisites](#prerequisites)
- [Setup Instructions](#setup-instructions)
- [Manual Testing Scenarios](#manual-testing-scenarios)
- [API Endpoints](#api-endpoints)
- [Expected Behaviors](#expected-behaviors)
- [Troubleshooting](#troubleshooting)

## Prerequisites

Before starting the manual testing, ensure you have:

- Node.js (v16 or higher)
- npm or yarn package manager
- A modern web browser (Chrome, Firefox, Safari, Edge)
- Postman or curl for API testing (optional but recommended)

## Setup Instructions

### 1. Install Dependencies
```bash
cd C:\TODO\todo-app\frontend
npm install
```

### 2. Environment Configuration
Create a `.env.local` file in the `frontend` directory with the following content:

```env
BETTER_AUTH_SECRET=your-super-secret-jwt-token-with-minimum-length-of-32-characters
BETTER_AUTH_URL=http://localhost:3000
```

> **Note**: For production, use a strong, randomly generated secret key.

### 3. Start the Development Server
```bash
npm run dev
```

The application should now be running at `http://localhost:3000`.

## Manual Testing Scenarios

### Test Case 1: User Registration
**Objective**: Verify successful user registration with valid inputs.

**Steps**:
1. Navigate to `http://localhost:3000` (or your registration page)
2. Enter a valid email address (e.g., `test@example.com`)
3. Enter a password with at least 6 characters
4. Submit the registration form
5. Verify that:
   - Registration is successful
   - User is redirected or receives success feedback
   - JWT token is stored in HttpOnly cookie
   - User session is active

**Expected Result**: User account is created successfully, and user is logged in automatically.

### Test Case 2: Registration Validation
**Objective**: Verify input validation on registration.

**Sub-tests**:
1. **Empty fields**: Submit form with empty email and password
   - Expected: Error message "Email and password are required"
2. **Invalid email format**: Enter invalid email (e.g., `invalid-email`)
   - Expected: Error message "Invalid email format"
3. **Short password**: Enter password less than 6 characters
   - Expected: Error message "Password must be at least 6 characters"
4. **Long email**: Enter email longer than 254 characters
   - Expected: Error message "Email is too long"
5. **Long password**: Enter password longer than 128 characters
   - Expected: Error message "Password is too long"
6. **Duplicate email**: Register with an email that already exists
   - Expected: Error message "Email already exists"

### Test Case 3: User Login
**Objective**: Verify successful user login with valid credentials.

**Steps**:
1. Navigate to the login page
2. Enter the email and password of a registered user
3. Submit the login form
4. Verify that:
   - Login is successful
   - User is redirected or receives success feedback
   - JWT token is stored in HttpOnly cookie
   - User session is active

**Expected Result**: User is authenticated successfully and can access protected resources.

### Test Case 4: Login Validation
**Objective**: Verify login validation and error handling.

**Sub-tests**:
1. **Empty fields**: Submit login form with empty email and password
   - Expected: Error message "Email and password are required"
2. **Invalid credentials**: Enter incorrect email/password combination
   - Expected: Generic error message "Invalid credentials"
3. **Non-existent email**: Enter an email that doesn't exist
   - Expected: Generic error message "Invalid credentials" (to prevent user enumeration)

### Test Case 5: Protected API Access
**Objective**: Verify that protected endpoints require authentication.

**Steps**:
1. Without logging in, try to access `http://localhost:3000/api/protected/data`
2. Verify that you receive a 401 Unauthorized response
3. Log in to the application
4. Try to access the protected endpoint again
5. Verify that you receive a 200 OK response with protected data

**Expected Result**: Protected endpoints are accessible only when authenticated.

### Test Case 6: Logout Functionality
**Objective**: Verify proper logout functionality.

**Steps**:
1. Log in to the application
2. Navigate to the logout functionality or call the logout API
3. Verify that:
   - JWT token cookie is cleared
   - User session is terminated
   - User is redirected or receives logout confirmation
   - Subsequent attempts to access protected resources fail

**Expected Result**: User is logged out and cannot access protected resources without re-authenticating.

### Test Case 7: Session Persistence
**Objective**: Verify that user sessions persist across page refreshes.

**Steps**:
1. Log in to the application
2. Refresh the browser page
3. Verify that the user remains logged in
4. Navigate to different pages in the application
5. Verify that the user remains authenticated

**Expected Result**: User session persists across page refreshes and navigation.

### Test Case 8: Token Expiration
**Objective**: Verify behavior when JWT token expires.

**Steps**:
1. Log in to the application
2. Wait for the token to expire (7 days in this implementation)
3. Try to access protected resources
4. Verify that you are redirected to login or receive appropriate error

**Expected Result**: User is notified of expired session and required to re-authenticate.

### Test Case 9: Security Headers
**Objective**: Verify that security headers are present in all authentication responses.

**Steps**:
1. Use browser developer tools or Postman to inspect API responses
2. Check the following headers in authentication responses:
   - `X-Content-Type-Options: nosniff`
   - `X-Frame-Options: DENY`
   - `X-XSS-Protection: 1; mode=block`
   - `Strict-Transport-Security: max-age=31536000; includeSubDomains; preload`
   - `Referrer-Policy: no-referrer-when-downgrade`

**Expected Result**: All security headers are present in authentication responses.

## API Endpoints for Testing

### Registration
- **Endpoint**: `POST /api/auth/register`
- **Request Body**: `{"email": "user@example.com", "password": "password123"}`
- **Success Response**: 201 Created with user data
- **Error Responses**: 400 Bad Request with error details

### Login
- **Endpoint**: `POST /api/auth/login`
- **Request Body**: `{"email": "user@example.com", "password": "password123"}`
- **Success Response**: 200 OK with user data
- **Error Responses**: 401 Unauthorized with error details

### Logout
- **Endpoint**: `POST /api/auth/logout`
- **Success Response**: 200 OK
- **Error Responses**: 400 Bad Request or 500 Internal Server Error

### Protected Data
- **Endpoint**: `GET /api/protected/data`
- **Success Response**: 200 OK with protected data
- **Error Responses**: 401 Unauthorized

## Testing with cURL Commands

### Registration
```bash
curl -X POST http://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "password123"}'
```

### Login
```bash
curl -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "password123"}' \
  -c cookies.txt
```

### Access Protected Data
```bash
curl -X GET http://localhost:3000/api/protected/data \
  -b cookies.txt
```

### Logout
```bash
curl -X POST http://localhost:3000/api/auth/logout \
  -b cookies.txt
```

## Expected Behaviors

### Security Behaviors
- All authentication responses include security headers
- HttpOnly and Secure flags are set on JWT cookies
- SameSite=Strict attribute prevents CSRF attacks
- Generic error messages prevent user enumeration
- Input sanitization prevents injection attacks

### User Experience Behaviors
- Clear error messages for validation failures
- Smooth redirect after successful authentication
- Appropriate feedback for all actions
- Session persistence across page refreshes

## Troubleshooting

### Common Issues

**Issue**: Cannot register new users
- **Solution**: Check that the server is running and environment variables are properly set

**Issue**: Login fails with valid credentials
- **Solution**: Verify that the user was successfully registered and that credentials match

**Issue**: Protected endpoints return 401 even when logged in
- **Solution**: Check that the JWT cookie is being sent with requests and hasn't expired

**Issue**: Security headers missing from responses
- **Solution**: Verify that the API route files have been updated with security headers

### Debugging Tips

1. **Check browser developer tools**:
   - Network tab to inspect API requests/responses
   - Application tab to verify cookies are being set
   - Console tab for any JavaScript errors

2. **Verify server logs**:
   - Check the terminal where `npm run dev` is running
   - Look for any error messages or stack traces

3. **Test with Postman or similar tools**:
   - This allows you to inspect headers and responses more easily
   - You can also test API endpoints directly

## Testing Checklist

- [ ] Registration works with valid inputs
- [ ] Registration validation works for all error cases
- [ ] Login works with valid credentials
- [ ] Login validation works for all error cases
- [ ] Protected endpoints require authentication
- [ ] Logout terminates the session properly
- [ ] Session persists across page refreshes
- [ ] Security headers are present in responses
- [ ] Error messages are appropriate and secure
- [ ] Cookies are properly set with HttpOnly and Secure flags

## Next Steps

After completing manual testing, consider:

1. **Automated Testing**: Implement automated end-to-end tests using tools like Cypress or Playwright
2. **Performance Testing**: Test the authentication system under load
3. **Security Testing**: Conduct security audits and penetration testing
4. **User Acceptance Testing**: Have real users test the authentication flow