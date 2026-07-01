# Docker + Nginx Deployment Template

A production-style deployment template: a Python (FastAPI) app served through
Gunicorn/Uvicorn workers, running behind an Nginx reverse proxy — all
orchestrated with docker-compose.

## What it demonstrates

- Multi-stage `Dockerfile` for a lean Python image
- Nginx as reverse proxy (gzip, security headers, TLS-ready)
- docker-compose with healthchecks and restart policies
- Environment-based configuration (`.env`)
- A drop-in shape you can point at any FastAPI/Flask backend — e.g. the
  Todo REST API or Crypto Wallet Bot in this portfolio

## Stack

- Docker / docker-compose
- Nginx
- FastAPI + Gunicorn/Uvicorn workers

## Quick start

```bash
git clone https://github.com/<you>/docker-nginx-deploy.git
cd docker-nginx-deploy
cp .env.example .env
docker compose up -d --build
```

App available at `http://localhost/` (proxied through Nginx to the app
container on port 8000). Health check: `http://localhost/health`.

## Project structure

```
docker-nginx-deploy/
├── docker-compose.yml
├── app/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── nginx/
│   └── nginx.conf
└── .env.example
```

## Production notes

- Swap the plain HTTP server block for a TLS one (Let's Encrypt / certbot)
  once you point a real domain at it.
- Scale horizontally by adding more `app` replicas to the `upstream` block
  in `nginx.conf` and `docker-compose.yml`.
- Add a `docker-compose.prod.yml` override for resource limits / logging
  drivers in a real deployment.
