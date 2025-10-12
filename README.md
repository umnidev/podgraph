# PodGraph: AI-Powered Knowledge Graph for Podcast Analysis

An intelligent system that transforms podcast content into a structured knowledge graph using advanced AI/LLM techniques for entity extraction, speaker identification, and semantic analysis.

## 🤖 AI/LLM Features

### **Advanced Language Model Integration**

- **DSPy Framework**: Implements structured AI pipelines with Chain-of-Thought reasoning
- **Multi-Model Architecture**: Uses both fast (`gpt-5-mini`) and strong (`gpt-5`) models for different tasks
- **Context-Aware Processing**: Leverages episode metadata and speaker context for improved accuracy

### **Intelligent Content Processing**

- **Speaker Diarization & Identification**: AI-powered speaker recognition and role assignment (host/guest)
- **Transcript Cleaning**: LLM-based text normalization and error correction
- **Multi-Level Summarization**: Generates one-sentence, few-sentences, and full-text summaries

### **Named Entity Recognition (NER)**

- **DBPedia Integration**: Maps entities to structured knowledge base URIs
- **Confidence-Based Filtering**: Only processes high-confidence entities (>0.8 threshold)
- **Relation Extraction**: Identifies semantic relationships between entities
- **Duplicate Resolution**: AI-driven entity deduplication using relationship analysis

### **Vector Embeddings & Semantic Search**

- **VoyageAI Integration**: Generates contextualized embeddings for semantic search
- **Multi-Modal Embeddings**: Creates vectors for paragraphs, summaries, and speaker content
- **Graph Database Integration**: Stores embeddings in Memgraph with vector indexing

### **GraphRAG Architecture**

- **Knowledge Graph Construction**: Builds interconnected networks of people, topics, and claims
- **Semantic Query Processing**: Enables natural language queries over structured data
- **Reference Tracking**: Maintains traceability from AI insights back to source content

## 🏗️ Technical Architecture

### **AI Pipeline Components**

```python
# Core AI signatures using DSPy
CleanTranscript      # Text normalization and summarization
DefineSpeakers       # Speaker identification and role assignment
ExtractEntities      # NER with DBPedia ontology mapping
AssignDBPediaUri     # Knowledge base entity resolution
DetermineDuplicateToKeep # AI-powered deduplication
```

### **Data Flow**

1. **Audio Processing**: Downloads and transcribes podcast episodes using Replicate
2. **AI Analysis**: Processes transcripts through multiple LLM stages
3. **Graph Construction**: Builds knowledge graph with entities, relationships, and embeddings
4. **Semantic Indexing**: Creates searchable vector representations

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- Docker & Docker Compose
- OpenAI API key
- VoyageAI API key
- Replicate API key

### Setup

```bash
# Start Memgraph database
docker compose up -d

# Install dependencies
uv sync

# Configure environment variables
cp .env.example .env  # Add your API keys

# Run the AI pipeline
uv run python podgraph/main.py
```

## 📊 Data Model

The system creates a rich knowledge graph with:

- **Podcast/Episode nodes**: Metadata and content
- **Person nodes**: Speakers with roles and descriptions
- **Paragraph nodes**: Segmented content with embeddings
- **Entity nodes**: People, places, organizations from DBPedia
- **Claim relationships**: Semantic connections between entities

## 🔧 Configuration

Key AI model configurations:

- `OPENAI_FAST_MODEL`: For lightweight processing tasks
- `OPENAI_STRONG_MODEL`: For complex reasoning and entity extraction
- `VOYAGE_API_KEY`: For embedding generation
- `TRANSCRIPTION_MODEL`: Replicate model for audio processing

## 🎯 Use Cases

- **Research & Analysis**: Extract insights from podcast discussions
- **Content Discovery**: Find specific topics or viewpoints across episodes
- **Speaker Analysis**: Track individual perspectives and expertise
- **Knowledge Management**: Build searchable knowledge bases from audio content

## 🛠️ Development Status

Currently processing political/international affairs podcasts with plans for:

- Web interface for querying the knowledge graph
- Additional podcast sources beyond YouTube
- Real-time processing capabilities
- Advanced GraphRAG query answering

---

_Built with modern AI/ML stack: DSPy, OpenAI GPT-5, VoyageAI, Memgraph, and Replicate_
