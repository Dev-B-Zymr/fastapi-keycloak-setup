# FastAPI + Keycloak Demo

## Test Credentials

### Admin User
- **Username**: admin
- **Password**: root
- **Role**: ADMIN

### Regular User
- **Username**: dev_bachani
- **Password**: root
- **Role**: USER

## API Endpoints

1. **Login**
   ```bash
   curl -X POST "http://localhost:8000/login" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=admin&password=root"
   ```

2. **Protected Endpoint** (Requires authentication)
   ```bash
   curl -X GET "http://localhost:8000/protected" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
   ```

3. **Admin Endpoint** (Requires ADMIN role)
   ```bash
   curl -X GET "http://localhost:8000/admin" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
   ```

## Setup
1. Start services: `docker-compose up -d`
2. Run FastAPI: `cd src && uvicorn main:app --reload --port 8000`
