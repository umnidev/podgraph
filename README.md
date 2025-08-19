# PodGraph

## Run

#### Ensure http server is running:

```bash

cd podgraph/downloads
python3 -m http.server

# Ensure ngrok reverse proxy is running
ngrok http 8000

```

#### Run services

```bash

docker compose up -d

```

#### Run import job

```bash
uv run python main.py
```

### Todo

- [ ] Move to Hetzner VM
  - [ ] Copy over Docker volume
  - [ ] Set up permanent hosting server
  - [ ] Open port for Memgraph Lab (:3000)
  - [ ] Set up firewall
  - [ ] Host frontend
  - [ ] Handle cookies, not so easy on VM
- [ ] Use podgraph.graphlab.ai domain
- [ ] Add hosting of downloaded files for transcription
- [ ] Cronjob
- [ ] Implement with GQLAlchemy
