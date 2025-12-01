# StayGenie-AI - Quick Setup Guide
🚀 How They Work Together:

  User Query: "Find quiet hotel for remote work in Miami"
      ↓
  Meta-Orchestrator → Route: debate_mode (complex query)
      ↓
  Persona Modeler → Update: Add "remote-work" to travel_style
      ↓
  Hotel Universe → Filter: 15 synthetic hotels available
      ↓
  Multi-Agent Debate:
    Advocate: "Hotel A has WiFi 5/5, noise 1/5 - perfect!"
    Skeptic: "But it's 10km from center, commute may be issue"
    Critic: "Verified: All claims match hotel data. No hallucinations."
    Mediator: "Recommending Hotel A, B, C based on trade-offs"
      ↓
  Trip Composer → Generate 3-day itinerary with coworking cafes
      ↓
  User sees: Hotels + Map + Attractions + Detailed Itinerary

## Prerequisites

1. **Python 3.8 or higher** installed
2. **OpenAI API Key** (get from https://platform.openai.com/api-keys)

## Setup Steps

### Option 1: Using Start Scripts (Recommended)

#### On Mac/Linux:
```bash
./start.sh
```

#### On Windows:
```bash
start.bat
```

The script will automatically:
- Create a virtual environment if needed
- Install all dependencies
- Check for OpenAI API key
- Start the Flask server

### Option 2: Manual Setup

#### Step 1: Create Virtual Environment
```bash
python3 -m venv venv

# Activate on Mac/Linux:
source venv/bin/activate

# Activate on Windows:
venv\Scripts\activate
```

#### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 3: Set OpenAI API Key

**Mac/Linux:**
```bash
export OPENAI_API_KEY="your-api-key-here"
```

**Windows:**
```bash
set OPENAI_API_KEY=your-api-key-here
```

**Or create a .env file:**
```
OPENAI_API_KEY=your-api-key-here
```

#### Step 4: Start the Server
```bash
cd backend
python app.py
```

#### Step 5: Open Browser
Navigate to: http://localhost:5000

## First Time Usage

### 1. Generate Hotels
Click the **"Generate Hotels"** button to create the synthetic hotel universe. This will:
- Generate 15 unique hotels across Florida
- Create 8 intelligent archetypes
- Take ~30 seconds to complete

### 2. Start Searching
Enter a natural language query like:
- "Find me a quiet hotel for remote work"
- "I need a family-friendly beach hotel"
- "Looking for a romantic luxury escape"

### 3. Watch AI Agents Work
The system will run a multi-agent debate and show you:
- Advocate's recommendations
- Skeptic's challenges
- Critic's validation
- Mediator's final decision

### 4. Generate Itinerary
Click **"Plan Trip"** on any recommended hotel to get a personalized 3-day itinerary.

## Troubleshooting

### "Module not found" Error
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### "OpenAI API Key not found"
Make sure you've set the environment variable:
```bash
export OPENAI_API_KEY="your-key-here"
```

Or created a `.env` file in the project root:
```
OPENAI_API_KEY=your-key-here
```

### Port 5000 Already in Use
Edit `backend/app.py` and change the port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed from 5000
```

### Hotels Not Generating
- Check your OpenAI API key is valid
- Ensure you have API credits available
- Check the terminal for error messages

## Testing Individual Components

### Test Hotel Generation
```bash
cd backend
python hotel_universe.py
```

### Test Multi-Agent Debate
```bash
cd backend
python debate_agents.py
```

### Test Persona Modeler
```bash
cd backend
python persona_modeler.py
```

## Project Structure

```
staygenie/
├── backend/              # Python Flask backend
│   ├── app.py           # Main Flask application
│   ├── core_setup.py    # OpenAI configuration
│   ├── hotel_universe.py
│   ├── debate_agents.py
│   ├── persona_modeler.py
│   ├── trip_composer.py
│   └── meta_orchestrator.py
├── frontend/            # HTML/CSS/JS frontend
│   ├── templates/
│   └── static/
├── data/                # Generated hotel data
├── requirements.txt     # Python dependencies
├── README.md           # Full documentation
└── SETUP.md           # This file
```

## Need Help?

1. Check the full [README.md](README.md) for detailed documentation
2. Review the terminal output for error messages
3. Ensure all dependencies are installed correctly
4. Verify your OpenAI API key is set and valid

## Ready to Go!

Once setup is complete, you should see:
```
🚀 Starting StayGenie-AI Backend...
============================================================
📍 http://localhost:5000
============================================================
✅ Loaded X existing hotels
```

Open http://localhost:5000 in your browser and start exploring!
