# StayGenie-AI Architecture Diagrams

**Generated from Mermaid diagrams**
**Project**: GenAI-First Hotel Discovery Platform
**Course**: COT6930 - Generative AI, Florida Atlantic University

---

## Diagram Overview

This directory contains 8 comprehensive architecture diagrams illustrating the StayGenie-AI system design and data flow.

### Diagram Files

| File | Diagram | Description | Size |
|------|---------|-------------|------|
| `01_high_level_system.png` | **High-Level System Architecture** | Complete system overview showing all layers: Frontend, API, Orchestration, Processing Pipelines, Support Services, Data Layer, and External Services | 2400×1800px |
| `02_multi_agent_debate.png` | **Multi-Agent Debate Flow** | Sequential execution of 4 AI agents (Advocate → Skeptic → Critic → Mediator) with temperature settings and context flow | 3000×1600px |
| `03_group_planning.png` | **Group Planning (Pareto Optimization)** | 5-stage process: Conflict Analysis → Scoring → Pareto Filtering → Compromise Generation → Member Explanations | 2400×2400px |
| `04_hybrid_hotel_data.png` | **Hybrid Hotel Data Generation** | 7-stage pipeline: API Fetching → Normalization → LLM Enrichment → Archetype Classification → Synthetic Generation → Merging → Metadata | 2400×2600px |
| `05_persona_evolution.png` | **Persona Evolution Flow** | User profile evolution across multiple queries showing attribute extraction and cumulative learning | 3000×1400px |
| `06_meta_orchestrator.png` | **Meta-Orchestrator Decision Flow** | Query analysis and routing logic with 4 processing modes (Fast, Group, Info, Full Debate) | 2400×2000px |
| `07_trip_composition.png` | **Trip Composition Flow** | Day-by-day itinerary generation with persona-aware activities and budget breakdown | 2400×2400px |
| `08_complete_data_flow.png` | **Complete Data Flow (Sequence Diagram)** | End-to-end sequence for all three main flows: Individual search, Group planning, Hotel generation | 2400×3000px |

---

## Diagram Details

### 1. High-Level System Architecture

**Purpose**: System overview showing all components and their interactions

**Key Components**:
- Frontend Layer (HTML5 + CSS3 + JavaScript)
- API Layer (Flask REST with 7 endpoints)
- Orchestration Layer (Meta-Orchestrator)
- Processing Pipelines (Debate, Group Synthesis, Hotel Generation)
- Support Services (Persona Modeler, Trip Composer)
- Data Layer (API Integration, Hotel Universe)
- External Services (OpenAI API, Xotelo API)

**Color Coding**:
- Blue: User-facing components
- Orange: API/routing layer
- Purple: Analysis/orchestration
- Green: Core processing
- Yellow: Support services
- Red: External services

**Use Case**: Understanding overall system architecture and component relationships

---

### 2. Multi-Agent Debate Flow

**Purpose**: Detailed view of the 4-agent debate system

**Agents**:
1. **Advocate** (temp=0.8): Persuasive recommendations with enthusiasm
2. **Skeptic** (temp=0.6): Critical analysis and risk identification
3. **Critic** (temp=0.3): Rigorous validation and hallucination prevention
4. **Mediator** (temp=0.3): Balanced synthesis of all perspectives

**Flow**:
- Input: User query, hotel universe, user persona
- Sequential execution with context accumulation
- Output: 4 distinct perspectives + final decision

**Use Case**: Understanding emergent intelligence through multi-agent collaboration

---

### 3. Group Planning Flow (Pareto Optimization)

**Purpose**: Multi-user consensus finding through Pareto optimization

**5 Stages**:
1. **Conflict Analysis**: Identify shared preferences and conflicts (temp=0.4)
2. **Scoring**: Score each hotel for each member (temp=0.3)
3. **Pareto Filtering**: Find non-dominated solutions (temp=0.5)
4. **Compromise Generation**: Create spatial/temporal/amenity-based solutions (temp=0.5)
5. **Explanations**: Generate member-specific trade-off explanations (temp=0.4)

**Key Concept**: Hotels where no member can improve without hurting another

**Use Case**: Solving multi-objective optimization problems with GenAI

---

### 4. Hybrid Hotel Data Generation

**Purpose**: Combining real API data with AI-generated content

**7 Stages**:
1. **API Fetching**: Xotelo API call with graceful degradation
2. **Normalization**: Map to StayGenie schema
3. **LLM Enrichment**: Estimate WiFi quality, noise level, safety score (temp=0.3)
4. **Archetype Classification**: Assign to 8 predefined archetypes (temp=0.2)
5. **Synthetic Generation**: Create diverse hotels (temp=0.8)
6. **Merging**: Combine API + synthetic hotels
7. **Metadata**: Add source tracking

**Output**: 15 hotels (5 API + 10 synthetic) with complete 14-field schema

**Use Case**: GenAI augmentation of incomplete real-world data

---

### 5. Persona Evolution Flow

**Purpose**: User profile adaptation through conversational inference

**Evolution Process**:
- Initial state: null or minimal persona
- Query 1: Extract initial attributes
- Query 2: Refine preferences
- Query 3: Solidify travel style
- Result: Increasingly personalized recommendations

**Extracted Attributes**:
- Risk tolerance (conservative → moderate → adventurous)
- Budget sensitivity (unknown → low/medium/high)
- Travel style (remote work, beach, cultural, etc.)
- Hotel preferences (noise tolerance, amenity priorities)
- Trip purpose (business → leisure → family → romantic)

**Use Case**: Generative personalization without explicit user input

---

### 6. Meta-Orchestrator Decision Flow

**Purpose**: Dynamic pipeline routing based on query analysis

**Decision Tree**:
- Simple query? → **Fast Mode** (8s, Advocate only, temp=0.6)
- Group request? → **Group Mode** (28s, temp=0.4-0.5)
- Info request? → **Info Mode** (5s, temp=0.3)
- Complex query? → **Full Debate Mode** (22s, temp=0.3-0.8)

**Benefits**:
- Resource optimization (fast mode for simple queries)
- Appropriate complexity matching
- Cost-effective LLM usage

**Use Case**: Self-adaptive systems that configure themselves

---

### 7. Trip Composition Flow

**Purpose**: Autonomous itinerary generation with persona awareness

**Components**:
- **Input**: Selected hotel, user persona, trip duration, additional context
- **Composer**: Trip Composer LLM (temp=0.7)
- **Day-by-Day Generation**: Morning, afternoon, evening activities per day
- **Persona-Aware**: Work-friendly, cultural, dining suggestions matched to style
- **Contextual**: Near hotel (20min), use amenities, local insights
- **Budget Breakdown**: Accommodation + meals + activities + transportation

**Output**: Complete 3-day itinerary with realistic timing and budget

**Use Case**: AI-powered autonomous trip planning

---

### 8. Complete Data Flow (Sequence Diagram)

**Purpose**: End-to-end sequence for all major user flows

**Three Flows Illustrated**:

1. **Individual Hotel Search** (22 seconds):
   - User query → Persona update → Meta-orchestrator routing
   - Multi-agent debate (4 sequential LLM calls)
   - Response with 4 perspectives

2. **Group Planning** (28 seconds):
   - Configure members → Conflict analysis
   - Score each hotel for each member (loop)
   - Find Pareto optimal solutions
   - Generate compromises + member explanations (loop)
   - Return consensus hotels

3. **Hotel Generation** (28 seconds):
   - Request generation → Fetch API + enrich (5 hotels)
   - Generate synthetic (10 hotels)
   - Merge + metadata
   - Return hotel universe

**Use Case**: Understanding complete system operation and timing

---

## Color Legend

### By Component Type
- **Blue** (#e1f5ff): User-facing components, outputs
- **Orange** (#fff3e0): API/routing layer
- **Purple** (#f3e5f5): Analysis/orchestration
- **Green** (#e8f5e9): Core processing (debate, synthesis, generation)
- **Yellow** (#fff9c4): Support services (persona, trip)
- **Red** (#ffebee): External services (OpenAI, Xotelo)
- **Light Green** (#c8e6c9): Final results/outputs

### By Agent Role (Diagram 2)
- **Coral** (#ffccbc): Advocate (enthusiastic)
- **Yellow** (#fff9c4): Skeptic (cautious)
- **Light Purple** (#c5cae9): Critic (rigorous)
- **Light Green** (#c8e6c9): Mediator (balanced)

---

## Temperature Guide

Temperature settings across all diagrams:

| Range | Purpose | Components |
|-------|---------|------------|
| **0.2-0.3** | Deterministic, consistent | Validation, routing, estimation, classification |
| **0.4-0.5** | Balanced | Conflict analysis, persona evolution, compromise generation |
| **0.6-0.7** | Creative but controlled | Trip planning, skeptic analysis |
| **0.8** | High creativity | Hotel generation, advocate recommendations |

---

## Usage in Documentation

### For Academic Reports

**Recommended figures**:
- **Figure 1**: High-Level System Architecture (`01_high_level_system.png`)
  - Caption: "StayGenie-AI system architecture showing GenAI-first design with LLMs at the core"

- **Figure 2**: Multi-Agent Debate Flow (`02_multi_agent_debate.png`)
  - Caption: "Sequential multi-agent debate system demonstrating emergent intelligence"

- **Figure 3**: Group Planning Flow (`03_group_planning.png`)
  - Caption: "Pareto optimal group consensus finding through 5-stage synthesis"

- **Figure 4**: Complete Data Flow (`08_complete_data_flow.png`)
  - Caption: "End-to-end sequence diagram for all three major user flows"

### For Presentations

**Slide recommendations**:
1. **Slide 1**: `01_high_level_system.png` - System Overview
2. **Slide 2**: `02_multi_agent_debate.png` - Core Innovation #1
3. **Slide 3**: `03_group_planning.png` - Core Innovation #2
4. **Slide 4**: `04_hybrid_hotel_data.png` - Data Architecture
5. **Slide 5**: `08_complete_data_flow.png` - Live Demo Flow

### For README.md

Embed diagrams in markdown:

```markdown
## System Architecture

![High-Level Architecture](architecture_diagrams/01_high_level_system.png)

## Multi-Agent Debate System

![Multi-Agent Debate](architecture_diagrams/02_multi_agent_debate.png)
```

---

## Regenerating Diagrams

If you need to regenerate any diagram:

```bash
cd architecture_diagrams

# Regenerate single diagram
mmdc -i 01_high_level_system.mmd -o 01_high_level_system.png -t default -b transparent -w 2400 -H 1800

# Regenerate all diagrams
for mmd in *.mmd; do
  png="${mmd%.mmd}.png"
  echo "Converting $mmd to $png..."
  mmdc -i "$mmd" -o "$png" -t default -b transparent
done
```

**Requirements**:
- Node.js and npm installed
- `@mermaid-js/mermaid-cli` package: `npm install -g @mermaid-js/mermaid-cli`

---

## Source Files

All source Mermaid files (`.mmd`) are included:
- `01_high_level_system.mmd`
- `02_multi_agent_debate.mmd`
- `03_group_planning.mmd`
- `04_hybrid_hotel_data.mmd`
- `05_persona_evolution.mmd`
- `06_meta_orchestrator.mmd`
- `07_trip_composition.mmd`
- `08_complete_data_flow.mmd`

Master file with all diagrams: `../ARCHITECTURE.mmd`

---

## File Sizes

Total size: ~2.3 MB (8 PNG files)

Individual sizes:
- Smallest: 154 KB (02_multi_agent_debate.png)
- Largest: 301 KB (08_complete_data_flow.png)
- Average: ~225 KB per diagram

All diagrams are optimized for:
- Print quality (300 DPI equivalent)
- Presentation slides (readable at full screen)
- Academic papers (embedded figures)
- Web documentation (responsive)

---

## License & Attribution

**Project**: StayGenie-AI
**Course**: COT6930 - Generative AI
**Institution**: Florida Atlantic University
**Year**: 2025

These diagrams are part of the academic submission for COT6930 and document the GenAI-first architecture of the StayGenie-AI hotel discovery platform.

---

**Last Updated**: November 2025
**Total Diagrams**: 8
**Format**: PNG (transparent background)
**Tool**: Mermaid CLI (mmdc)
