# VPS Deploy

1. Run `scripts/bootstrap_vps.sh` once on Ubuntu host.
2. Copy repo to VPS path (or use GitHub Actions deploy).
3. Create `.env` from `.env.example` and set secrets.
4. Start with:
   `docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build`
5. Validate:
   - `curl http://localhost/healthz`
   - `curl http://localhost/api/health`
