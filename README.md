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
  - [ ] Use podgraph.graphlab.ai domain / pod.cat.graph.dog
  - [ ] Add hosting of downloaded files for transcription
- [ ] Add other sources, other podcasts (not just Youtube)
- [ ] Allow for adding single episode
- [ ] Frontend GUI
- [ ] Email digest sent immediately
- [ ] Cronjob
- [ ] Implement with GQLAlchemy + Pydantic
- [ ] Add support for > 2 speakers
- [ ] Add contraints for dbpedia_uri for Paragraph nodes
- [ ] API:
  - [ ] async import (import endpoint, podcast or episode)
  - [ ] search, ask, add, check status
- [ ] GraphRAG
      -> summaries of certain people (eg. Diesen's views on XYZ)
      -> free form questions: agentic answering, no time limit
      -> topics, with multiple view points. template for answer.

## Roadmap

#### GUI

- showing podcast episodes
  - easy reading of paragraphs (and easy choice of one sentence, few sentences, full text)
- search for topics, entities, where they are mentioned. return text snippets, with links
  to full text, or directly to podcast episode at timestamp.
- semantic search, returning paragraphs that discuss search query
