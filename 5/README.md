# Assignment 5 - Express Frontend + Flask Backend (Docker)

Node.js Express frontend with a student registration form that submits to a Flask backend. Both services run via Docker Compose on a shared network.

## Project Structure

```
5/
├── backend/          # Flask API
├── frontend/         # Express app
└── docker-compose.yaml
```

## Run with Docker Compose

```bash
cd 5
docker compose up --build
```

- Frontend: http://localhost:3000
- Backend: http://localhost:5000

## Docker Hub Images

- `toto3107/assignment5-frontend`
- `toto3107/assignment5-backend`

Build and push:

```bash
cd 5/frontend
docker build -t toto3107/assignment5-frontend .
docker push toto3107/assignment5-frontend

cd ../backend
docker build -t toto3107/assignment5-backend .
docker push toto3107/assignment5-backend
```

## Run Locally (without Docker)

**Backend:**
```bash
cd backend
pip install -r requirements.txt
python app.py
```

**Frontend:**
```bash
cd frontend
npm install
npm start
```

Open http://localhost:3000 and submit the form.
