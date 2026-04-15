# 🚀 AI Debate Bot - Quick Start Guide

## For the Impatient 🏃

Get the AI Debate Bot running in less than 5 minutes!

---

## ⚡ 30-Second Setup (macOS/Linux)

```bash
cd "/Users/keshavnegi/Desktop/AI Debate Bot"
chmod +x run.sh
./run.sh
```

Then open: **http://localhost:5000**

---

## ⚡ 30-Second Setup (Windows)

```cmd
cd "C:\Users\YourUsername\Desktop\AI Debate Bot"
run.bat
```

Then open: **http://localhost:5000**

---

## 🔍 What Happened?

The script automatically:
- ✅ Created a Python virtual environment
- ✅ Installed Flask and dependencies
- ✅ Started the web server
- ✅ Opened the application on localhost

---

## 💬 First Debate - Step by Step

### 1️⃣ Enter a Topic
Type any debate topic:
- "AI is harmful to society" ✓
- "Remote work is better" ✓
- "Social media hurts mental health" ✓

**Minimum 3 characters**, maximum 200

### 2️⃣ Choose Your Stance
Click either:
- **👍 "For"** - You agree with the topic
- **👎 "Against"** - You disagree with the topic

### 3️⃣ Click "Start Debate"
AI will:
- Generate an opening argument
- Show it in the chat
- Wait for your response

### 4️⃣ Type Your Argument
- Make your counter-argument
- Watch the strength meter update
- Click **"Send Argument"** or press **Ctrl+Enter**

### 5️⃣ AI Responds
- AI generates a counterargument
- Scores appear next to each message
- Chat shows round number

### 6️⃣ Keep Debating
- Debate continues for **5 rounds** maximum
- Scores accumulate
- Challenge each other!

### 7️⃣ See Results
- After 5 rounds, you get a summary
- See who won and why
- Check round-by-round breakdown
- Start a new debate!

---

## 🎯 Example Debate

**Topic:** "AI is beneficial to society"  
**Your Stance:** "For"

```
🤖 AI: "While AI brings efficiency, it also creates job displacement 
and raises privacy concerns..."

👤 You: "However, AI creates new job opportunities in tech fields 
and helps solve problems faster..."

🤖 AI: "True, but the transition period causes economic disruption..."

👤 You: "That's why we need proper education programs for reskilling..."
```

**Result:** You win! 180 vs 160 points 🎉

---

## ⚙️ Common Issues & Fixes

### ❌ "Port 5000 already in use"
```bash
# Use a different port
export FLASK_PORT=5001
python app.py
```

### ❌ "Python: command not found"
- Install Python: https://www.python.org/
- Add to PATH during installation
- Restart terminal

### ❌ "Module not found: Flask"
```bash
# Activate virtual environment first
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate  # Windows

# Then install
pip install -r requirements.txt
```

### ❌ "This site can't be reached"
- Check if Flask is running (should say "Running on http://...")
- Refresh browser (Ctrl+R or Cmd+R)
- Try http://localhost:5000 (not https)

### ❌ "Debate won't start"
- Check topic is 3+ characters
- Ensure stance is selected (button highlighted)
- Try refreshing the page
- Check browser console (F12) for errors

---

## 🎮 Pro Tips

### Typing Tips
- **Longer arguments** score more points
- **Varied vocabulary** boosts score
- **Evidence words** like "research", "proven", "fact" help
- **30-80 words** is the sweet spot

### Strategy Tips
- Read AI's argument carefully
- Address specific points they made
- Use examples or statistics
- Be logical and clear
- Avoid repetition

### Keyboard Shortcuts
- **Ctrl+Enter** (or **Cmd+Enter** Mac): Send argument quickly
- **Alt+S**: Reset and start new debate

---

## 📊 Understanding Scores

Score breakdown for each argument:

| Factor | Points | How |
|--------|--------|-----|
| Length | 0-50 | 20-50 words optimal |
| Variety | 0-30 | Use different words |
| Keywords | 0-20 | Use: evidence, proven, research |
| **Total** | **0-100** | Combined score |

**Winner:** Highest total score across all rounds

---

## 🔧 Customization (Optional)

### Change Maximum Rounds
Edit `utils/debate_engine.py`:
```python
self.max_rounds = 10  # Instead of 5
```

### Add Custom Topics
Edit `utils/debate_engine.py`:
```python
GENERIC_REASONS = {
    "for": ["reason 1", "reason 2", ...],
    "against": ["reason 1", "reason 2", ...]
}
```

### Change Port
Edit `app.py`:
```python
app.run(port=8000)  # Instead of 5000
```

---

## 📱 Open in Browser

After running, visit:

**http://localhost:5000**

Or click: [Click Here to Open](http://localhost:5000)

(Only works after Flask server is running)

---

## 🛑 Stop the Server

Press **Ctrl+C** in the terminal

---

## 🔄 Run Again

```bash
# macOS/Linux
./run.sh

# Windows
run.bat

# Or manually
source venv/bin/activate
python app.py
```

---

## 📚 Learn More

- See **README.md** for complete documentation
- Check **FEATURES.md** for advanced features
- Review **API.md** for technical details

---

## 🎓 What You'll Learn

- 💻 **Web Development**: Flask, HTML, CSS, JavaScript
- 🧠 **AI/NLP**: Argument generation, scoring algorithms
- 🎨 **UI/UX**: Modern responsive design
- 🔗 **APIs**: Frontend-backend communication
- 📊 **Data**: Storing and analyzing debates

---

## 🎉 You're Ready!

```bash
./run.sh  # macOS/Linux
# OR
run.bat   # Windows
```

**Then visit: http://localhost:5000**

**Happy Debating! 🤖⚡**

---

## 📞 Quick Reference

| Need | How To |
|------|--------|
| Create venv | `python3 -m venv venv` |
| Activate (Mac/Linux) | `source venv/bin/activate` |
| Activate (Windows) | `venv\Scripts\activate` |
| Install deps | `pip install -r requirements.txt` |
| Run app | `python app.py` |
| Open in browser | `http://localhost:5000` |
| Stop server | `Ctrl+C` |
| Deactivate venv | `deactivate` |

---

**Version:** 1.0  
**Last Updated:** 2024  
**Status:** ✅ Ready to Use
