# 🤖 AI Debate Bot - Web Application

A sophisticated web-based AI debate platform where users can engage in intelligent debates with an AI opponent. The application uses Python Flask backend with advanced NLP techniques to generate contextual arguments and counterarguments.

---

## 📋 Features

### Core Debate Functionality
- **Interactive Chat Interface**: Real-time debate experience with typing animations
- **Multiple Debate Topics**: Pre-loaded topic suggestions or custom topics
- **Stance Selection**: Choose to argue "For" or "Against" any topic
- **AI Counterarguments**: Smart argument generation based on user input
- **Multiple Rounds**: Debates run for up to 5 rounds of arguments
- **Automatic Debate Flow**: Seamless back-and-forth conversation

### Scoring & Analytics
- **Argument Strength Scoring**: Each argument is rated 0-100 based on:
  - Word count and content length
  - Vocabulary variety and complexity
  - Presence of strong argument keywords
- **Real-time Score Display**: Track scores for both user and AI throughout debate
- **Score History**: Round-by-round score breakdown
- **Winner Determination**: Automatic winner announcement based on total score

### User Experience
- **Modern, Professional UI**: Gradient backgrounds, smooth animations, responsive design
- **Chat-style Interface**: Familiar messaging layout similar to popular apps
- **Real-time Strength Indicator**: Visual feedback as you type your argument
- **Typing Animations**: AI responses appear with typing effect for engagement
- **Error Handling**: Helpful error messages for invalid inputs
- **Mobile Responsive**: Optimized for desktop, tablet, and mobile devices

### Extra Features
- **Topic Suggestions**: Load random debate topics to get started
- **Debate Summary**: Comprehensive breakdown after each debate
- **Score Comparison**: Visual comparison of user vs AI performance
- **Multiple Debates**: Start new debates without restarting the application

---

## 🛠️ Tech Stack

### Backend
- **Framework**: Flask 2.3.3
- **Language**: Python 3.8+
- **NLP**: Built-in tokenization and sentiment analysis (rule-based approach)
- **Server**: Development server (Flask) / Production-ready (Gunicorn)

### Frontend
- **Markup**: HTML5
- **Styling**: CSS3 (with animations and gradients)
- **Interactivity**: Vanilla JavaScript (ES6+)
- **Architecture**: Single Page Application (SPA)

### Additional Libraries
- Werkzeug: WSGI utilities for Flask
- Jinja2: Template engine
- Optional: NLTK, spaCy for enhanced NLP capabilities

---

## 📁 Project Structure

```
AI Debate Bot/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── templates/
│   └── index.html             # Main HTML template (SPA)
├── static/
│   ├── style.css              # Complete styling and animations
│   └── script.js              # Frontend logic and API calls
└── utils/
    └── debate_engine.py       # Core debate logic and NLP
```

---

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation

#### 1. Clone or Download the Project
```bash
# Navigate to the project directory
cd "/Users/keshavnegi/Desktop/AI Debate Bot"
```

#### 2. Create a Virtual Environment (Recommended)
```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Run the Application
```bash
python app.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

#### 5. Open in Browser
Visit: **http://localhost:5000** in your web browser

---

## 📖 Usage Guide

### Starting a Debate

1. **Enter Topic**: Type a debate topic in the input field
   - Minimum 3 characters, maximum 200 characters
   - Examples:
     - "AI is beneficial to society"
     - "Climate change is urgent"
     - "Remote work is more productive"

2. **Choose Topic Suggestion** (Optional):
   - Click on any of the 5 suggested topics
   - These are automatically loaded when the page loads

3. **Select Your Stance**:
   - Click the **"For"** button to argue in favor
   - Click the **"Against"** button to argue against the topic

4. **Click "Start Debate"**:
   - AI will generate an opening argument
   - Debate screen will initialize

### During the Debate

1. **View Debate Information**:
   - Topic is displayed at the top
   - Your stance and AI's stance are shown
   - Current round number (max 5)
   - Real-time scores for both parties

2. **Type Your Argument**:
   - Enter your argument in the text area (3-1000 characters)
   - Watch the **Strength Indicator** update in real-time
   - Character count shows how many characters you've used

3. **Send Argument**:
   - Click **"Send Argument"** button
   - Or press **Ctrl+Enter** (Windows/Linux) or **Cmd+Enter** (Mac)
   - Your argument appears in the chat

4. **AI Response**:
   - AI generates a contextual counterargument
   - Response appears with typing animation
   - Shows strength score for the argument

5. **Scores Update**:
   - Both scores are recalculated each round
   - Scores accumulate throughout the debate

6. **End Debate Early** (Optional):
   - Click **"End Debate"** button anytime
   - Generates a summary based on debated rounds
   - Can start a new debate after

### Debate End Conditions

- **Automatic**: After 5 rounds of arguments (max_rounds setting)
- **Manual**: Click "End Debate" button
- AI will generate a closing statement

### Viewing Results

1. **Debate Summary Screen** appears automatically
2. **Winner Announcement**:
   - Shows winner with emoji celebration
   - Displays final scores
3. **Statistics Section**:
   - Total rounds debated
   - Your total and average scores
   - AI total and average scores
4. **Round Breakdown**:
   - Score for each round (User vs AI)
   - Visual comparison of performance
5. **Start New Debate**:
   - Click "Start New Debate" to return to setup
   - Or press **Alt+S** for quick reset

---

## 🎯 Scoring System Explanation

### How Arguments Are Scored

Each argument receives a strength score (0-100) based on:

1. **Length Score** (0-50 points):
   - Optimal range: 20-50 words
   - Too short or too long reduces score
   
2. **Variety Score** (0-30 points):
   - Ratio of unique words to total words
   - Higher vocabulary variety = higher score

3. **Keywords Score** (0-20 points):
   - Presence of strong argument keywords:
     - Evidence, research, proven, fact, develop, improve, benefit, innovation, quality, etc.

4. **Bonus Factors**:
   - Minimum score is 35 (to encourage participation)
   - Maximum is 100

### Overall Winner

- Total user score vs total AI score
- Higher total wins the debate
- Displayed in the summary with margin

---

## 🧠 Debate Engine Features

### Argument Generation

- **Opening Arguments**: AI generates contextually relevant opening statement
- **Counterarguments**: AI analyzes user input and generates targeted responses
- **Closing Statements**: After max rounds, AI provides concluding remarks
- **Topic-Specific Logic**: Database of arguments for common debate topics

### Available Topics

Pre-loaded debate topics include:

- Artificial Intelligence is beneficial to society
- Climate change is primarily caused by human activity
- Remote work is more productive than office work
- Social media has a negative impact on mental health
- Nuclear energy should be expanded as a clean energy source
- Universal basic income would improve the economy
- Space exploration is worth the investment
- Cryptocurrencies will become the standard currency
- Autonomous vehicles are safer than human drivers
- Traditional education is obsolete in the digital age

### NLP Techniques Used

1. **Tokenization**: Breaking text into words/tokens
2. **Stopword Removal**: Filtering common words for analysis
3. **Sentiment Analysis**: Rule-based sentiment scoring
4. **Keyword Recognition**: Identifying strong argument indicators
5. **Context Awareness**: Generating relevant responses

---

## 🔧 Configuration

### Customization Options

Edit `utils/debate_engine.py` to customize:

```python
# Max rounds (change before starting debate)
self.max_rounds = 5

# Add custom argument templates
OPENING_ARGUMENTS["for"] = [...]
OPENING_ARGUMENTS["against"] = [...]

# Add more debate topics
ARGUMENT_REASONS["your_topic"] = {
    "for": [...],
    "against": [...]
}
```

Edit `app.py` to configure Flask:

```python
# Change port
app.run(host='0.0.0.0', port=5000, debug=True)

# Change debug mode
debug=False  # for production
```

---

## 🌐 Deployment

### Production Deployment

1. **Install Gunicorn** (production server):
```bash
pip install gunicorn
```

2. **Run with Gunicorn**:
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

3. **Using Docker** (optional):
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:app"]
```

### Security Considerations

- Change `app.secret_key` in production
- Enable HTTPS/SSL
- Use environment variables for sensitive data
- Add CORS protection if needed
- Validate all user inputs

---

## 📚 API Endpoints

### REST API Reference

#### 1. Get Topic Suggestions
```
GET /api/suggestions
```
**Response:**
```json
{
    "status": "success",
    "suggestions": ["Topic 1", "Topic 2", ...]
}
```

#### 2. Start a Debate
```
POST /api/start-debate
```
**Request Body:**
```json
{
    "topic": "AI is beneficial to society",
    "stance": "for"
}
```
**Response:**
```json
{
    "status": "success",
    "topic": "AI is beneficial to society",
    "user_stance": "for",
    "ai_stance": "against",
    "opening_argument": "...",
    "round": 1,
    "max_rounds": 5
}
```

#### 3. Send Argument
```
POST /api/debate
```
**Request Body:**
```json
{
    "argument": "Your argument text here"
}
```
**Response:**
```json
{
    "status": "success",
    "user_argument": "...",
    "user_strength_score": 75.5,
    "ai_response": "...",
    "ai_strength_score": 82.3,
    "round": 1,
    "total_user_score": 75.5,
    "total_ai_score": 82.3,
    "is_final": false
}
```

#### 4. Get Current Scores
```
GET /api/scores
```
**Response:**
```json
{
    "status": "success",
    "scores": {
        "user_score": 150.5,
        "ai_score": 165.8,
        "round": 2,
        "max_rounds": 5
    }
}
```

#### 5. End Debate
```
POST /api/end-debate
```
**Response:**
```json
{
    "status": "success",
    "summary": {
        "topic": "...",
        "total_rounds": 3,
        "user_total_score": 225.3,
        "ai_total_score": 248.9,
        "winner": "AI",
        "debate_history": [...]
    }
}
```

---

## 🐛 Troubleshooting

### Issue: Port 5000 already in use
```bash
# Change port in app.py or use environment variable
export FLASK_PORT=5001
python app.py
```

### Issue: Module not found (e.g., Flask)
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

### Issue: CSS/JavaScript not loading
- Clear browser cache (Ctrl+Shift+Delete)
- Check browser console for errors (F12)
- Ensure `templates/` and `static/` folders exist with correct files

### Issue: AI responses are slow
- This is normal on first debate (initialization)
- Subsequent debates should be faster
- If persistent, check system resources

### Issue: Debate won't start
- Check console for error messages (F12)
- Ensure topic is 3+ characters
- Ensure stance is selected
- Try refreshing the page

---

## 💡 Tips & Tricks

### For Best Results

1. **Be Specific**: Detailed arguments score higher than vague ones
2. **Use Evidence**: Mention studies, facts, or examples
3. **Vary Vocabulary**: Use diverse words (avoid repetition)
4. **Aim for 30-80 words**: Optimal argument length
5. **Be Logical**: Well-structured arguments score better

### Keyboard Shortcuts

- **Ctrl/Cmd + Enter**: Send argument (from input field)
- **Alt + S**: Reset and return to setup

### Browser Tips

- Use modern browsers (Chrome, Firefox, Safari, Edge)
- Enable JavaScript (required for app to work)
- Use fullscreen for better experience (F11)

---

## 📊 Performance Metrics

### Expected Performance

- **Page Load**: < 2 seconds
- **API Response**: < 1 second
- **Typing Animation**: 1-3 seconds
- **Debate Session**: 5-15 minutes (typical)

### System Requirements

- **Minimum RAM**: 512 MB
- **Python**: 3.8+
- **Disk Space**: ~50 MB
- **Network**: Stable internet connection (for initial load)

---

## 🎓 Learning Outcomes

This project demonstrates:

- **Backend Development**: Flask framework, routing, REST APIs
- **Frontend Development**: HTML, CSS, JavaScript (ES6+)
- **NLP Techniques**: Tokenization, sentiment analysis, keyword extraction
- **UI/UX Design**: Responsive design, animations, user experience
- **Full-Stack Integration**: Frontend-backend communication
- **Best Practices**: Clean code, error handling, documentation

---

## 🤝 Contributing & Improvements

### Possible Enhancements

1. **Database Integration**: Store debates and user profiles
2. **Advanced NLP**: Integrate NLTK or spaCy for better analysis
3. **AI Integration**: Connect to OpenAI API for smarter responses
4. **User Accounts**: Login system with debate history
5. **Statistics Dashboard**: Track user performance over time
6. **Multiplayer**: Real debates between users, not just AI
7. **Debate Library**: Historical arguments from real debates
8. **Mobile App**: Native iOS/Android applications

### Development Notes

- Comment your code thoroughly
- Follow PEP 8 for Python code style
- Use semantic HTML and accessible elements
- Test thoroughly before deployment

---

## 📝 License

This project is open-source and available for educational and personal use.

---

## 🎉 Acknowledgments

- Inspired by debate formats and persuasion techniques
- Built with modern web technologies
- Designed for an engaging user experience
- Perfect for learning about NLP and web development

---

## 📞 Support

For issues, questions, or suggestions:

1. Check the **Troubleshooting** section above
2. Review error messages in browser console (F12)
3. Ensure all files are in correct directories
4. Verify Python and dependencies are installed correctly

---

## 🚀 Quick Commands Reference

```bash
# Navigate to project
cd "/Users/keshavnegi/Desktop/AI Debate Bot"

# Activate virtual environment (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py

# Access in browser
http://localhost:5000

# Deactivate virtual environment
deactivate
```

---

## 🎯 Project Status

✅ **Complete and Production-Ready**

- All core features implemented
- Tested and optimized
- Professional UI/UX
- Comprehensive documentation
- Ready for deployment

---

**Happy Debating! 🤖⚡**

*AI Debate Bot - Where AI Meets Argumentation*
