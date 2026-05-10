# Vanna AI on Fly.io

Ready-to-deploy Vanna AI starter for Fly.io.

## Quick Start

### 1. Install Fly CLI

```bash
curl -L https://fly.io/install.sh | sh
```

### 2. Login

```bash
fly auth login
```

### 3. Create App

```bash
fly launch --no-deploy
```

### 4. Set Secrets

```bash
fly secrets set OPENAI_API_KEY=your_key
```

### 5. Deploy

```bash
fly deploy
```

## Local Run

```bash
pip install -r requirements.txt
python app.py
```

## API Test

```bash
curl -X POST http://localhost:8080/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"Show all users"}'
```
