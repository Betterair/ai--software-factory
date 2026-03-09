# VPS Setup (Production Runtime)

## Prerequisites
- Ubuntu 22.04/24.04 VPS
- Domain pointed to VPS
- SSH access

## Install Docker
```bash
sudo apt-get update
sudo apt-get install -y ca-certificates curl gnupg
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
sudo chmod a+r /etc/apt/keyrings/docker.gpg

echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin git
```

## Deployment Directory
```bash
sudo mkdir -p /opt/ai-software-factory
sudo chown -R $USER:$USER /opt/ai-software-factory
cd /opt/ai-software-factory
```

## Clone Repo
```bash
git clone <YOUR_REPO_URL> .
```

## Create VPS .env
```bash
cp .env.example .env
nano .env
chmod 600 .env
```

## First Deployment
```bash
docker compose -f docker-compose.prod.yml up -d --build
docker compose -f docker-compose.prod.yml run --rm api alembic -c alembic.ini upgrade head
docker compose -f docker-compose.prod.yml run --rm api python scripts/seed_pipeline_stages.py
curl -fsS http://localhost/api/health
```

## Restart
```bash
docker compose -f docker-compose.prod.yml restart
```

## Logs
```bash
docker compose -f docker-compose.prod.yml logs -f --tail=200
```

## Migrations
```bash
docker compose -f docker-compose.prod.yml run --rm api alembic -c alembic.ini upgrade head
```

## Rollback (basic)
```bash
git log --oneline -n 5
git checkout <PREVIOUS_COMMIT>
docker compose -f docker-compose.prod.yml up -d --build
```
