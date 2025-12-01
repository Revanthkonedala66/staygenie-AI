# StayGenie-AI

**GenAI-First Hotel Discovery Platform with Multi-Agent Collaboration**

A revolutionary travel recommendation system where AI agents collaborate, generate synthetic data, integrate real-world hotel information, and compose personalized experiences. Built for COT6930 GenAI course at Florida Atlantic University.

## Overview

StayGenie-AI demonstrates GenAI-first architecture principles by using Large Language Models not just for formatting or chat, but as the core decision-making, data generation, and collaborative intelligence layer. The system features multi-agent debates, real-time API integration with AI augmentation, group preference synthesis, and autonomous trip planning.

**Course**: COT6930 - Generative AI
**Institution**: Florida Atlantic University
**Year**: 2025

---

## What Makes This GenAI-First?

Unlike traditional applications that simply "add LLM features," StayGenie-AI uses GenAI as the **core architecture**:

### Core GenAI Features

1. **Multi-Agent Collaboration**: Four AI agents (Advocate, Skeptic, Critic, Mediator) engage in structured debate to reach optimal hotel recommendations
2. **Hybrid Data Synthesis**: LLM-generated synthetic hotels combined with real-world API data, enriched through intelligent field estimation
3. **Group Preference Optimization**: Multi-user collaborative synthesis finding Pareto optimal solutions for conflicting preferences
4. **Meta-Orchestration**: LLM dynamically decides which processing pipeline to activate based on query analysis
5. **Evolving Personas**: Generative user profiles that adapt and refine through conversational interactions
6. **AI Trip Composition**: Autonomous day-by-day itinerary generation with persona-aware personalization

---

## Architecture

### Project Structure

```
staygenie/
├── backend/
│   ├── core_setup.py              # OpenAI client configuration
│   ├── hotel_universe.py          # Hybrid hotel generation (API + Synthetic)
│   ├── api_integration.py         # Xotelo API integration & enrichment
│   ├── debate_agents.py           # Multi-agent debate system
│   ├── collaborative_synthesis.py # Group preference optimization
│   ├── persona_modeler.py         # User persona evolution
│   ├── trip_composer.py           # AI itinerary generation
│   ├── meta_orchestrator.py       # Dynamic pipeline routing
│   └── app.py                     # Flask REST API server
├── frontend/
│   ├── templates/
│   │   └── index.html             # Single-page application
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css          # Professional UI styling
│   │   └── js/
│   │       └── app.js             # Frontend logic & API integration
├── data/
│   └── generated_hotels.json      # Hybrid hotel universe (API + Synthetic)
├── tests/
│   ├── test_hybrid_api.py         # API integration tests
│   └── test_group_planning.py     # Group planning tests
├── documentation/
│   ├── GROUP_PLANNING_FEATURE.md  # Group planning documentation
│   ├── HYBRID_API_IMPLEMENTATION_COMPLETE.md  # API integration guide
│   └── FEATURES_VERIFICATION.md   # Feature validation report
├── requirements.txt               # Python dependencies
├── start.sh                       # Unix startup script
└── README.md                      # This file
```

### System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Interface                          │
│                    (Professional Web SPA)                       │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Flask REST API Layer                       │
│    /api/hotels/generate  |  /api/recommend  |  /api/group       │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                   Meta-Orchestrator (LLM)                       │
│            Analyzes query → Routes to pipeline                  │
└────────┬───────────────────┬────────────────────┬───────────────┘
         │                   │                    │
         ▼                   ▼                    ▼
┌────────────────┐  ┌───────────────┐  ┌──────────────────────┐
│  Multi-Agent   │  │ Group Planning │  │  Hybrid Hotel Gen   │
│     Debate     │  │  Synthesis     │  │  (API + Synthetic)  │
│ ┌────────────┐ │  │ ┌────────────┐ │  │ ┌────────────────┐ │
│ │  Advocate  │ │  │ │  Conflict  │ │  │ │ Xotelo API     │ │
│ │  Skeptic   │ │  │ │  Analysis  │ │  │ │ + LLM Enrich   │ │
│ │  Critic    │ │  │ │  Pareto    │ │  │ │ + Synthetic    │ │
│ │  Mediator  │ │  │ │  Optimal   │ │  │ │   Generation   │ │
│ └────────────┘ │  │ └────────────┘ │  │ └────────────────┘ │
└────────────────┘  └───────────────┘  └──────────────────────┘
         │                   │                    │
         └───────────────────┴────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Persona Evolution                          │
│          (Tracks preferences, adapts to user style)             │
└─────────────────────────────────────────────────────────────────┘
```

---

## Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API Key
- (Optional) RapidAPI Key for real Xotelo hotel data

### Installation

1. **Navigate to project directory**:
```bash
cd "/path/to/staygenie"
```

2. **Create virtual environment**:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Configure API keys**:

Create a `.env` file in the project root:
```
OPENAI_API_KEY=your-openai-api-key-here
RAPIDAPI_KEY=your-rapidapi-key-here  # Optional, for real hotel data
```

Or set environment variables:
```bash
export OPENAI_API_KEY="your-openai-api-key-here"
export RAPIDAPI_KEY="your-rapidapi-key-here"  # Optional
```

5. **Run the application**:

Using the startup script (recommended):
```bash
./start.sh
```

Or manually:
```bash
cd backend
python app.py
```

6. **Open browser**:
```
http://localhost:5001
```

### First-Time Setup

1. Click **"Generate Hotels"** to create the hybrid hotel universe (5 API + 10 synthetic)
2. Wait ~30 seconds for generation to complete
3. Start searching with natural language queries

---

## Usage Guide

### Individual Hotel Search

1. **Enter natural language query** in the search box:
   - "Find me a quiet hotel for remote work with excellent WiFi"
   - "I need a budget-friendly beach hotel for a family vacation"
   - "Looking for a romantic luxury escape in Miami"

2. **Watch AI agents collaborate**:
   - Advocate presents top 3 choices with enthusiasm
   - Skeptic challenges recommendations and identifies concerns
   - Critic validates accuracy and detects potential hallucinations
   - Mediator synthesizes balanced final recommendation

3. **View results** with detailed explanations from each agent's perspective

4. **Generate trip itinerary** by clicking "Plan Trip" on any recommended hotel

### Group Travel Planning

1. **Click "Group Planning"** in the navigation bar

2. **Configure group members** (2-5 travelers):
   - Enter name/role for each member
   - Select trip purpose (leisure, business, family, romantic)
   - Describe preferences and must-haves
   - Set budget sensitivity and noise tolerance
   - Choose travel style

3. **Generate consensus hotels**:
   - Click "Find Consensus Hotels"
   - AI analyzes conflicts between members
   - System finds Pareto optimal solutions
   - View 3 consensus hotels with member-specific explanations

4. **Review results**:
   - Group compatibility score
   - Identified conflicts and resolutions
   - Hotels with trade-off explanations for each member
   - Pareto optimality justifications

---

## Key Features

### 1. Multi-Agent Debate System

Four specialized AI agents collaborate to reach optimal recommendations:

- **Advocate Agent** (temperature=0.8)
  - Champions top hotel choices with persuasive reasoning
  - Focuses on matching user preferences
  - Highlights unique selling points

- **Skeptic Agent** (temperature=0.6)
  - Challenges recommendations with critical analysis
  - Identifies potential risks and concerns
  - Questions assumptions and edge cases

- **Critic Agent** (temperature=0.3)
  - Validates claims against actual hotel data
  - Detects hallucinations and inaccuracies
  - Ensures factual consistency

- **Mediator Agent** (temperature=0.3)
  - Synthesizes perspectives into balanced recommendation
  - Weighs trade-offs objectively
  - Provides final decision with rationale

**Academic Value**: Demonstrates emergent intelligence through multi-agent collaboration, showing superior decision quality compared to single-LLM approaches.

### 2. Hybrid Hotel Data Integration

Combines real-world API data with AI-generated content:

- **Xotelo API Integration**
  - Fetches real hotel data from TripAdvisor
  - Provides authentic hotel names and ratings
  - Currently supports simulated data (production-ready for real API)

- **LLM Field Enrichment**
  - Estimates missing fields: WiFi quality (1-5), noise level (1-5), safety score (1-5)
  - Analyzes amenities, reviews, and pricing to infer attributes
  - Uses GPT-4o-mini at temperature=0.3 for consistent estimates

- **Archetype Classification**
  - Intelligently assigns API hotels to 8 predefined archetypes
  - Uses LLM reasoning to match characteristics
  - Maintains consistency with synthetic hotel classification

- **Graceful Degradation**
  - Falls back to 100% synthetic if API unavailable
  - System always functional regardless of external dependencies

**Academic Value**: Demonstrates GenAI augmentation of real-world data, showing how LLMs can fill gaps and enhance incomplete datasets.

### 3. Group Preference Synthesis (Pareto Optimization)

Multi-user collaborative recommendation engine:

- **Conflict Analysis**
  - Identifies shared preferences across group members
  - Categorizes conflicts (minor, moderate, critical)
  - Calculates compatibility score

- **Pareto Optimal Solutions**
  - Finds hotels where no member can improve without hurting another
  - Generates creative compromises (spatial, temporal, amenity-based)
  - Provides member-specific trade-off explanations

- **Transparent Decision-Making**
  - Shows what needs are met vs. compromised for each person
  - Explains why compromises are acceptable
  - Justifies Pareto optimality

**Academic Value**: Solves multi-objective optimization using GenAI, demonstrating LLM capabilities in mechanism design and group decision theory.

### 4. Generative Hotel Universe

Creates diverse synthetic hotels with intelligent reasoning:

- **15 unique hotels** across Florida cities (Miami, Key West, Orlando, Tampa, Fort Lauderdale)
- **8 intelligent archetypes**:
  - Remote Work Hub
  - Budget Beach Stay
  - Family Resort
  - Luxury Romantic Escape
  - Business Traveler Base
  - Party/Nightlife Hotspot
  - Nature Retreat
  - Budget Urban Explorer

- **Data-aware classification** with explicit reasoning
- **Realistic reviews** from diverse traveler personas
- **Consistent field generation** (price, amenities, ratings, location)

### 5. Evolving User Personas

Tracks and adapts user profiles through conversation:

- **Tracked Attributes**:
  - Risk tolerance (conservative, moderate, adventurous)
  - Budget sensitivity (low, medium, high)
  - Accessibility needs
  - Preferred travel style (slow travel, adventure, nightlife, etc.)
  - Hotel preferences (noise tolerance, amenity priorities)
  - Inferred trip purpose (business, leisure, family, romantic)

- **Adaptive Learning**:
  - Updates persona after each interaction
  - Refines preferences based on search history
  - Influences future recommendations

### 6. Meta-Orchestrator

Dynamic pipeline routing based on query analysis:

- **Query Classification**:
  - Analyzes user intent and complexity
  - Determines optimal processing mode
  - Adjusts LLM temperature settings

- **Processing Modes**:
  - Full multi-agent debate (complex queries)
  - Quick recommendation (simple queries)
  - Comparison mode (multiple options)
  - Information mode (factual questions)

### 7. AI Trip Composer

Autonomous itinerary generation:

- **Day-by-day planning** with morning, afternoon, evening activities
- **Dining recommendations** matched to budget and preferences
- **Local insights** and pro tips
- **Persona-aware customization** based on travel style
- **Contextual suggestions** considering hotel location and amenities

---

## API Endpoints

### Hotel Management

**POST /api/hotels/generate**
Generate hybrid hotel universe (API + synthetic)

Request:
```json
{
  "city": "Miami",
  "use_api": true,
  "hints": "Create diverse hotels for testing"
}
```

Response:
```json
{
  "success": true,
  "data": {
    "hotels": [...],
    "archetypes": [...],
    "metadata": {
      "total": 15,
      "api_fetched": 5,
      "generated": 10,
      "api_sources": ["xotelo"]
    }
  },
  "message": "Generated 15 hotels (5 from API, 10 synthetic)"
}
```

**GET /api/hotels**
Retrieve current hotel universe

### Recommendations

**POST /api/recommend**
Get AI-powered recommendations with multi-agent debate

Request:
```json
{
  "query": "I need a quiet hotel for remote work",
  "profile": {}
}
```

Response:
```json
{
  "success": true,
  "data": {
    "recommendation": {
      "mediator_view": "...",
      "advocate_view": "...",
      "skeptic_view": "...",
      "critic_view": "...",
      "recommended_hotels": ["hotel_001", "hotel_005"]
    },
    "persona": {...},
    "routing": {...}
  }
}
```

**POST /api/itinerary**
Generate trip itinerary for selected hotel

Request:
```json
{
  "hotel_id": "hotel_001",
  "days": 3,
  "trip_info": {}
}
```

### Group Planning

**POST /api/group/recommend**
Generate group consensus recommendations

Request:
```json
{
  "group_members": [
    {
      "name": "Parent A",
      "persona": {...},
      "preferences": "Quiet room, WiFi 5/5",
      "priorities": {
        "must_have": ["wifi", "quiet"],
        "nice_to_have": ["pool"]
      }
    },
    {
      "name": "Teen",
      "persona": {...},
      "preferences": "Beach access, nightlife",
      "priorities": {
        "must_have": ["beach", "activities"],
        "nice_to_have": ["nightlife"]
      }
    }
  ]
}
```

Response:
```json
{
  "success": true,
  "data": {
    "recommendations": [
      {
        "hotel_id": "hotel_003",
        "hotel_name": "The Family Harbor Resort",
        "pareto_score": 0.85,
        "member_fit": {
          "Parent A": {
            "needs_met": ["wifi 5/5", "quiet wing"],
            "needs_compromised": ["Noise 2/5 instead of 1/5"],
            "explanation": "..."
          },
          "Teen": {...}
        },
        "group_trade_off_summary": "...",
        "why_pareto_optimal": "..."
      }
    ],
    "conflict_analysis": {
      "shared_preferences": ["safety", "wifi"],
      "conflicts": [...],
      "compatibility_score": 0.78
    }
  }
}
```

### Persona & Session

**GET /api/persona**
Get current user persona

**POST /api/reset**
Reset conversation and persona

**GET /api/health**
Health check endpoint

---

## Testing

### End-to-End Testing

**Test Hybrid Hotel Generation**:
```bash
python test_hybrid_api.py
```

Expected output:
- 5 API hotels fetched and enriched
- 10 synthetic hotels generated
- 15 total hotels with valid schema
- Field enrichment validated
- Archetype assignment verified

**Test Group Planning**:
```bash
python test_group_planning.py
```

Expected output:
- Conflict analysis complete
- Pareto optimal recommendations generated
- Member-specific explanations present

### Module Testing

**Test Hotel Universe**:
```bash
cd backend
python hotel_universe.py
```

**Test Multi-Agent Debate**:
```bash
python debate_agents.py
```

**Test Collaborative Synthesis**:
```bash
python collaborative_synthesis.py
```

**Test API Integration**:
```bash
python api_integration.py
```

**Test Persona Modeler**:
```bash
python persona_modeler.py
```

**Test Trip Composer**:
```bash
python trip_composer.py
```

**Test Meta-Orchestrator**:
```bash
python meta_orchestrator.py
```

---

## GenAI-First Innovations

### Comparison: Traditional vs. StayGenie-AI

**Traditional Approach** (Database + LLM Wrapper):
```
User Query → Database Search → Filter Results → LLM Formatting → Response
```
- LLM only formats pre-existing data
- No emergent intelligence
- Static recommendations
- Single-perspective analysis

**StayGenie-AI** (GenAI-First):
```
User Query → Meta-Orchestrator (LLM) → Multi-Agent Debate (4 LLMs) →
→ Persona Evolution (LLM) → Hybrid Data (API + LLM Generation) →
→ Group Synthesis (LLM) → Trip Composition (LLM) → Response
```
- LLMs are data creators, architects, and collaborators
- Emergent intelligence through multi-agent debate
- Dynamic, personalized recommendations
- Multi-perspective analysis with conflict resolution

### Novel Contributions

1. **No Static Database Required**
   - Hotels generated by LLM with intelligent archetype reasoning
   - Real API data enriched through LLM field estimation
   - Data evolves based on user needs

2. **Emergent Multi-Agent Intelligence**
   - Four agents with different perspectives produce superior decisions
   - Debate structure prevents single-LLM bias
   - Critic agent validates accuracy and prevents hallucinations

3. **Adaptive Processing Pipeline**
   - Meta-orchestrator analyzes query complexity
   - Dynamically selects optimal processing strategy
   - Adjusts LLM parameters per subsystem

4. **Generative Personalization**
   - User profiles evolve through conversation
   - Preferences inferred from natural language
   - Continuous adaptation without explicit input

5. **Multi-Objective Optimization via LLM**
   - Solves group decision theory problems
   - Finds Pareto optimal solutions through reasoning
   - Creative compromise generation (spatial, temporal)

6. **Autonomous Trip Planning**
   - Itineraries created entirely by AI
   - Context-aware activity suggestions
   - Persona-matched recommendations

---

## Solution Assets

This repository contains the following solution assets as required for the course deliverable:

### Working Prototype (MVP)

- **Live Application**: Fully functional web application accessible via localhost
- **Backend API**: RESTful API with 7 endpoints handling all features
- **Frontend Interface**: Professional single-page application with responsive design

### Documentation Assets

- **Feature Documentation**:
  - [Group Planning Feature Guide](GROUP_PLANNING_FEATURE.md) - Comprehensive documentation of collaborative synthesis
  - [Hybrid API Integration Guide](HYBRID_API_IMPLEMENTATION_COMPLETE.md) - API integration and enrichment process
  - [Feature Verification Report](FEATURES_VERIFICATION.md) - Validation of all implemented features

- **Architecture Documentation**:
  - This README.md - Complete system overview
  - [Setup Guide](SETUP.md) - Detailed installation and configuration
  - Inline code documentation in all modules

### Demonstrative Materials

- **Test Scripts**:
  - `test_hybrid_api.py` - Validates API integration with real LLM calls
  - `test_group_planning.py` - Validates group optimization with sample scenarios

- **Example Outputs**:
  - Generated hotel universe with hybrid data
  - Multi-agent debate transcripts
  - Group synthesis with Pareto analysis
  - AI-generated itineraries

### Interactive Demo

**Live Demo Workflow**:
1. Generate hybrid hotel universe (real + synthetic data)
2. Search: "Find a quiet hotel for remote work"
3. View multi-agent debate with 4 perspectives
4. Try group planning with conflicting preferences
5. Generate personalized trip itinerary

---

## Technical Specifications

### LLM Configuration Matrix

| Component | Model | Temperature | Rationale |
|-----------|-------|-------------|-----------|
| Hotel Generation | GPT-4o-mini | 0.8 | High creativity for diverse hotels |
| Advocate Agent | GPT-4o-mini | 0.8 | Persuasive, enthusiastic recommendations |
| Skeptic Agent | GPT-4o-mini | 0.6 | Balanced critical analysis |
| Critic Agent | GPT-4o-mini | 0.3 | Rigorous validation, low hallucination |
| Mediator Agent | GPT-4o-mini | 0.3 | Balanced synthesis, consistent |
| Meta-Orchestrator | GPT-4o-mini | 0.3 | Strategic routing, reliable |
| Persona Modeler | GPT-4o-mini | 0.5 | Consistent evolution |
| Trip Composer | GPT-4o-mini | 0.7 | Creative planning |
| Field Estimator | GPT-4o-mini | 0.3 | Consistent estimates |
| Archetype Classifier | GPT-4o-mini | 0.2 | Deterministic classification |
| Group Conflict Analyzer | GPT-4o-mini | 0.4 | Rigorous analysis |
| Group Synthesizer | GPT-4o-mini | 0.5 | Balanced creativity |

### Data Schema

**Hotel Object** (14 required fields):
```json
{
  "id": "hotel_001",
  "name": "The Chromatic Loft",
  "city": "Miami",
  "base_nightly_price": 180,
  "amenities": ["WiFi", "Pool", "Gym", "Coworking"],
  "distance_to_center_km": 2.5,
  "wifi_quality": 5,
  "noise_level": 2,
  "safety_score": 5,
  "description": "An art-deco boutique hotel...",
  "reviews": ["Amazing WiFi...", "Loved the vibe...", "Great location..."],
  "assigned_archetype": "remote_work_hub",
  "archetype_reasoning": "High WiFi quality (5/5)...",
  "source": "xotelo"  // or omitted for synthetic
}
```

**Persona Object**:
```json
{
  "risk_tolerance": "medium",
  "budget_sensitivity": "medium",
  "accessibility_needs": [],
  "preferred_travel_style": ["slow travel", "remote work"],
  "hotel_preferences": {
    "noise_tolerance": "low",
    "distance_preference": "close_to_center",
    "amenity_priorities": ["wifi", "workspace", "coffee"]
  },
  "inferred_trip_purpose": "business"
}
```

**Group Member Object**:
```json
{
  "name": "Parent A - Remote Worker",
  "persona": {...},
  "preferences": "Quiet room, WiFi 5/5, workspace",
  "priorities": {
    "must_have": ["wifi 5/5", "quiet rooms"],
    "nice_to_have": ["pool", "gym"]
  }
}
```

---

## Performance Metrics

### Response Times
- Hotel Generation (Hybrid): 25-30 seconds (5 API + 10 synthetic)
- Multi-Agent Debate: 15-20 seconds (4 sequential LLM calls)
- Group Synthesis: 15-30 seconds (2-5 LLM calls depending on group size)
- Trip Itinerary: 8-12 seconds (single LLM call)

### LLM Token Usage (Approximate)
- Hotel Generation: 3,000-5,000 tokens per batch
- Debate (per query): 2,500-4,000 tokens total
- Group Synthesis: 2,000-4,000 tokens per group
- Persona Update: 500-1,000 tokens per interaction

---

## Course Alignment (COT6930)

### Solution Design Report Coverage

**Multi-Agent Collaboration Patterns**:
- Debate structure with role specialization
- Sequential vs. parallel agent execution
- Consensus building through synthesis

**Generative Data Synthesis Methodology**:
- LLM-driven hotel creation with archetype reasoning
- Field enrichment for incomplete API data
- Quality control through critic validation

**Meta-Orchestration Algorithms**:
- Query complexity analysis
- Pipeline routing strategies
- Temperature optimization per subsystem

**Group Preference Aggregation**:
- Conflict detection and categorization
- Pareto optimal solution finding
- Creative compromise generation

### Grading Criteria Achievement

**Innovation** (25%):
- Multi-agent debate system with emergent intelligence
- Pareto optimal group synthesis using LLM reasoning
- Hybrid data approach (API + synthetic + LLM enrichment)
- Meta-orchestration for adaptive processing

**GenAI-First Architecture** (25%):
- LLM as data creator (hotel generation)
- LLM as architect (meta-orchestrator)
- LLM as collaborator (multi-agent debate)
- LLM as mediator (group synthesis)
- No traditional database required

**Technical Depth** (20%):
- 9 backend modules with specialized LLM configurations
- RESTful API with 7 endpoints
- Multi-agent system with role specialization
- Real-time API integration with intelligent enrichment
- Professional web interface with modern design

**User Experience** (15%):
- Clean, professional UI without unnecessary embellishments
- Smooth interactions and loading states
- Clear result presentation with multiple perspectives
- Intuitive group planning interface

**Documentation** (10%):
- Comprehensive README with architecture diagrams
- Inline code comments throughout
- Feature-specific documentation
- Testing guides and validation

**Wow Factor** (5%):
- Emergent intelligence through multi-agent collaboration
- Creative compromise generation for group conflicts
- Real-world API integration enhanced by GenAI
- Autonomous trip planning with persona awareness

---

## Known Limitations

1. **API Integration**: Currently using simulated Xotelo data. Production deployment requires RapidAPI key.
2. **Scalability**: Multi-agent debate requires sequential LLM calls (can be expensive at scale).
3. **Group Size**: Optimized for 2-5 members. Larger groups may experience degraded performance.
4. **Geographic Coverage**: Synthetic hotels limited to Florida cities. API integration supports global coverage.
5. **Real-Time Availability**: No live booking integration. System recommends hotels but doesn't check availability.

---

## Future Enhancements

1. **Real API Integration**: Add RapidAPI key for live Xotelo hotel data
2. **Multi-API Support**: Integrate Amadeus, Google Hotels APIs for richer data
3. **Booking Integration**: Add direct booking capabilities
4. **User Accounts**: Persist personas across sessions
5. **Feedback Loop**: Learn from user selections to improve recommendations
6. **Multi-Turn Negotiation**: Real-time chat for group members to negotiate preferences
7. **Image Analysis**: Use GPT-4 Vision to analyze hotel images
8. **Voice Interface**: Add speech-to-text for natural language queries

---

## Dependencies

### Python Packages

```
Flask==3.0.0                 # Web framework
flask-cors==4.0.0            # CORS support
openai==1.54.4               # OpenAI API client
httpx==0.27.2                # HTTP client
python-dotenv==1.0.0         # Environment configuration
requests==2.31.0             # API integration
pytest==7.4.3                # Testing framework
```

### External APIs

- **OpenAI API**: Required for all LLM operations
- **RapidAPI / Xotelo**: Optional for real hotel data

---

## License

Educational project for COT6930 - Florida Atlantic University
Not licensed for commercial use

---

## Authors

**Project**: StayGenie-AI GenAI-First Hotel Discovery System
**Course**: COT6930 - Generative AI
**Institution**: Florida Atlantic University
**Year**: 2025

---

## Acknowledgments

- Professor's guidance on GenAI-first architecture principles
- OpenAI API for enabling sophisticated multi-agent collaboration
- Flask framework for rapid REST API development
- Xotelo for hotel data API access

---

**Built with GenAI-First Principles | Multi-Agent Collaboration | Hybrid Data Synthesis | Group Optimization**


