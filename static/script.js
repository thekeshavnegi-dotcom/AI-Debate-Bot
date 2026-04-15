/**
 * AI Debate Bot - Frontend JavaScript
 * Handles UI interactions, API calls, and debate flow
 */

// ===== STATE MANAGEMENT =====

const state = {
    currentScreen: 'setup',
    topic: null,
    userStance: null,
    aiStance: null,
    debateActive: false,
    currentRound: 0,
    maxRounds: 5,
    debateHistory: [],
};

// ===== DOM SELECTORS =====

const screens = {
    setup: document.getElementById('setupScreen'),
    debate: document.getElementById('debateScreen'),
    summary: document.getElementById('summaryScreen'),
};

const setupElements = {
    topicInput: document.getElementById('topicInput'),
    charCount: document.getElementById('charCount'),
    suggestionsContainer: document.getElementById('suggestionsContainer'),
    stanceBtns: document.querySelectorAll('.stance-btn'),
    startBtn: document.getElementById('startDebateBtn'),
    errorMsg: document.getElementById('setupError'),
};

const debateElements = {
    topic: document.getElementById('debateTopic'),
    userStance: document.getElementById('userStance'),
    aiStance: document.getElementById('aiStance'),
    userScore: document.getElementById('userTotalScore'),
    aiScore: document.getElementById('aiTotalScore'),
    chatMessages: document.getElementById('chatMessages'),
    currentRound: document.getElementById('currentRound'),
    argumentInput: document.getElementById('argumentInput'),
    charCountDebate: document.getElementById('debateCharCount'),
    sendBtn: document.getElementById('sendArgumentBtn'),
    endDebateBtn: document.getElementById('endDebateBtn'),
    strengthFill: document.getElementById('strengthFill'),
    strengthScore: document.getElementById('strengthScore'),
    errorMsg: document.getElementById('debateError'),
};

const summaryElements = {
    winnerAnnouncement: document.getElementById('winnerAnnouncement'),
    topic: document.getElementById('summaryTopic'),
    rounds: document.getElementById('summaryRounds'),
    userScore: document.getElementById('summaryUserScore'),
    aiScore: document.getElementById('summaryAiScore'),
    userAvg: document.getElementById('summaryUserAvg'),
    aiAvg: document.getElementById('summaryAiAvg'),
    roundBreakdown: document.getElementById('roundBreakdown'),
    newDebateBtn: document.getElementById('newDebateBtn'),
};

const templates = {
    message: document.getElementById('messageTemplate'),
    round: document.getElementById('roundTemplate'),
};

const loadingIndicator = document.getElementById('loadingIndicator');

// ===== INITIALIZATION =====

document.addEventListener('DOMContentLoaded', () => {
    initializeSetupScreen();
    attachEventListeners();
});

// ===== EVENT LISTENERS =====

function attachEventListeners() {
    // Setup Screen
    setupElements.topicInput.addEventListener('input', handleTopicInput);
    setupElements.topicInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !setupElements.startBtn.disabled) {
            setupElements.startBtn.click();
        }
    });
    
    setupElements.stanceBtns.forEach(btn => {
        btn.addEventListener('click', handleStanceSelection);
    });
    
    setupElements.startBtn.addEventListener('click', handleStartDebate);
    
    // Debate Screen
    debateElements.argumentInput.addEventListener('input', handleArgumentInput);
    debateElements.argumentInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && e.ctrlKey && !debateElements.sendBtn.disabled) {
            debateElements.sendBtn.click();
        }
    });
    
    debateElements.sendBtn.addEventListener('click', handleSendArgument);
    debateElements.endDebateBtn.addEventListener('click', handleEndDebate);
    
    // Summary Screen
    summaryElements.newDebateBtn.addEventListener('click', () => {
        resetState();
        switchScreen('setup');
    });
}

// ===== SETUP SCREEN HANDLERS =====

function initializeSetupScreen() {
    loadTopicSuggestions();
}

function loadTopicSuggestions() {
    fetch('/api/suggestions')
        .then(response => response.json())
        .then(data => {
            if (data.status === 'success') {
                displayTopicSuggestions(data.suggestions);
            }
        })
        .catch(error => {
            console.error('Error loading suggestions:', error);
        });
}

function displayTopicSuggestions(suggestions) {
    setupElements.suggestionsContainer.innerHTML = '';
    
    suggestions.forEach(suggestion => {
        const btn = document.createElement('button');
        btn.className = 'suggestion-btn';
        btn.textContent = suggestion;
        btn.addEventListener('click', () => {
            setupElements.topicInput.value = suggestion;
            setupElements.topicInput.dispatchEvent(new Event('input'));
            btn.classList.add('active');
        });
        setupElements.suggestionsContainer.appendChild(btn);
    });
}

function handleTopicInput(e) {
    const value = e.target.value;
    setupElements.charCount.textContent = value.length;
    updateStartButton();
}

function handleStanceSelection(e) {
    setupElements.stanceBtns.forEach(btn => btn.classList.remove('active'));
    e.target.closest('.stance-btn').classList.add('active');
    state.userStance = e.target.closest('.stance-btn').dataset.stance;
    updateStartButton();
}

function updateStartButton() {
    const hasValidTopic = setupElements.topicInput.value.trim().length >= 3;
    const hasStance = state.userStance !== null;
    setupElements.startBtn.disabled = !hasValidTopic || !hasStance;
}

async function handleStartDebate() {
    const topic = setupElements.topicInput.value.trim();
    
    if (!topic || !state.userStance) {
        showError(setupElements.errorMsg, 'Please enter a topic and select a stance');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch('/api/start-debate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                topic: topic,
                stance: state.userStance
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            state.topic = data.topic;
            state.userStance = data.user_stance;
            state.aiStance = data.ai_stance;
            state.debateActive = true;
            state.currentRound = 1;
            state.debateHistory = [];
            
            initializeDebateScreen(data);
            switchScreen('debate');
        } else {
            showError(setupElements.errorMsg, data.message || 'Error starting debate');
        }
    } catch (error) {
        console.error('Error:', error);
        showError(setupElements.errorMsg, 'Failed to start debate. Please try again.');
    } finally {
        showLoading(false);
    }
}

// ===== DEBATE SCREEN HANDLERS =====

function initializeDebateScreen(data) {
    debateElements.topic.textContent = data.topic;
    debateElements.userStance.textContent = capitalizeStance(data.user_stance);
    debateElements.aiStance.textContent = capitalizeStance(data.ai_stance);
    debateElements.currentRound.textContent = '1';
    debateElements.chatMessages.innerHTML = '';
    
    // Add AI's opening argument
    addMessageToChat({
        sender: 'AI',
        text: data.opening_argument,
        strength: data.strength_score || 0,
        role: 'ai'
    });
    
    state.maxRounds = data.max_rounds;
}

function handleArgumentInput(e) {
    const value = e.target.value;
    debateElements.charCountDebate.textContent = value.length;
    
    // Update strength indicator based on input
    updateStrengthIndicator(value);
    
    // Enable send button if valid
    debateElements.sendBtn.disabled = value.trim().length < 3;
}

function updateStrengthIndicator(text) {
    // Simple strength calculation
    const tokens = text.toLowerCase().split(/\W+/);
    const wordCount = tokens.filter(t => t.length > 0).length;
    const uniqueRatio = new Set(tokens).size / Math.max(tokens.length, 1);
    
    // Calculate score (0-100)
    let score = 0;
    score += Math.min(30, (wordCount / 20) * 30); // Length score
    score += uniqueRatio * 40; // Variety score
    score += Math.min(30, (text.length / 300) * 30); // Content richness
    
    const finalScore = Math.min(100, Math.max(0, score));
    
    // Update UI
    debateElements.strengthFill.style.width = finalScore + '%';
    debateElements.strengthScore.textContent = Math.round(finalScore) + '/100';
    
    // Color based on strength
    if (finalScore < 40) {
        debateElements.strengthFill.style.background = 'linear-gradient(90deg, #ef4444 0%, #f59e0b 50%, #10b981 100%)';
    } else if (finalScore < 70) {
        debateElements.strengthFill.style.background = 'linear-gradient(90deg, #f59e0b 0%, #10b981 50%, #06b6d4 100%)';
    } else {
        debateElements.strengthFill.style.background = 'linear-gradient(90deg, #10b981 0%, #06b6d4 100%)';
    }
}

async function handleSendArgument() {
    const argument = debateElements.argumentInput.value.trim();
    
    if (!argument || argument.length < 3) {
        showError(debateElements.errorMsg, 'Argument must be at least 3 characters');
        return;
    }
    
    // Add user message to chat
    addMessageToChat({
        sender: 'You',
        text: argument,
        strength: 0,
        role: 'user'
    });
    
    // Clear input
    debateElements.argumentInput.value = '';
    debateElements.charCountDebate.textContent = '0';
    debateElements.sendBtn.disabled = true;
    debateElements.strengthFill.style.width = '0%';
    
    showLoading(true);
    
    try {
        const response = await fetch('/api/debate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ argument: argument })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            // Update scores
            debateElements.userScore.textContent = data.total_user_score.toFixed(1);
            debateElements.aiScore.textContent = data.total_ai_score.toFixed(1);
            
            // Add AI response with typing animation
            addMessageWithTyping({
                sender: 'AI',
                text: data.ai_response,
                strength: data.ai_strength_score,
                role: 'ai'
            });
            
            // Update round number
            state.currentRound = data.round;
            debateElements.currentRound.textContent = data.round;
            
            // Check if debate has ended
            if (data.is_final) {
                await new Promise(resolve => setTimeout(resolve, 2000)); // Wait for typing animation
                showDebateSummary(data.summary);
            }
        } else {
            showError(debateElements.errorMsg, data.message || 'Error processing argument');
        }
    } catch (error) {
        console.error('Error:', error);
        showError(debateElements.errorMsg, 'Failed to process your argument. Please try again.');
    } finally {
        showLoading(false);
    }
}

function addMessageToChat(message) {
    const clone = templates.message.content.cloneNode(true);
    
    const messageDiv = clone.querySelector('.message');
    messageDiv.classList.add(`${message.role}-message`);
    
    const avatar = clone.querySelector('.message-avatar');
    avatar.textContent = message.role === 'user' ? '👤' : '🤖';
    
    const sender = clone.querySelector('.message-sender');
    sender.textContent = message.sender;
    
    const time = clone.querySelector('.message-time');
    time.textContent = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    
    const text = clone.querySelector('.message-text');
    text.textContent = message.text;
    
    if (message.strength) {
        const meta = clone.querySelector('.message-meta');
        meta.textContent = `Strength: ${message.strength}/100`;
    }
    
    debateElements.chatMessages.appendChild(clone);
    debateElements.chatMessages.scrollTop = debateElements.chatMessages.scrollHeight;
}

function addMessageWithTyping(message) {
    const clone = templates.message.content.cloneNode(true);
    
    const messageDiv = clone.querySelector('.message');
    messageDiv.classList.add(`${message.role}-message`);
    
    const avatar = clone.querySelector('.message-avatar');
    avatar.textContent = message.role === 'user' ? '👤' : '🤖';
    
    const sender = clone.querySelector('.message-sender');
    sender.textContent = message.sender;
    
    const time = clone.querySelector('.message-time');
    time.textContent = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    
    const text = clone.querySelector('.message-text');
    const meta = clone.querySelector('.message-meta');
    
    // Add typing indicator
    text.innerHTML = '<div class="typing-indicator"><div class="typing-dot"></div><div class="typing-dot"></div><div class="typing-dot"></div></div>';
    if (message.strength) {
        meta.textContent = `Strength: ${message.strength}/100`;
    }
    
    debateElements.chatMessages.appendChild(clone);
    debateElements.chatMessages.scrollTop = debateElements.chatMessages.scrollHeight;
    
    // Simulate typing duration based on message length
    const typingDuration = Math.min(3000, message.text.length * 10);
    
    setTimeout(() => {
        text.innerHTML = message.text;
        debateElements.chatMessages.scrollTop = debateElements.chatMessages.scrollHeight;
    }, typingDuration);
}

async function handleEndDebate() {
    if (confirm('Are you sure you want to end this debate?')) {
        showLoading(true);
        
        try {
            const response = await fetch('/api/end-debate', { method: 'POST' });
            const data = await response.json();
            
            if (data.status === 'success') {
                showDebateSummary(data.summary);
            }
        } catch (error) {
            showError(debateElements.errorMsg, 'Failed to end debate');
        } finally {
            showLoading(false);
        }
    }
}

// ===== SUMMARY SCREEN HANDLERS =====

function showDebateSummary(summary) {
    // Winner announcement
    const winnerDiv = summaryElements.winnerAnnouncement;
    
    let winnerEmoji, winnerMessage, messageClass;
    if (summary.winner === 'User') {
        winnerEmoji = '🎉';
        winnerMessage = `You won! ${summary.user_total_score.toFixed(1)} vs ${summary.ai_total_score.toFixed(1)}`;
        messageClass = 'win';
    } else if (summary.winner === 'AI') {
        winnerEmoji = '🤖';
        winnerMessage = `AI won! ${summary.ai_total_score.toFixed(1)} vs ${summary.user_total_score.toFixed(1)}`;
        messageClass = 'loss';
    } else {
        winnerEmoji = '🤝';
        winnerMessage = `It's a tie! Both scored ${summary.user_total_score.toFixed(1)}`;
        messageClass = 'tie';
    }
    
    winnerDiv.innerHTML = `
        <div class="winner-emoji">${winnerEmoji}</div>
        <div class="winner-text ${messageClass}">${winnerMessage}</div>
    `;
    
    // Statistics
    summaryElements.topic.textContent = summary.topic;
    summaryElements.rounds.textContent = summary.total_rounds;
    summaryElements.userScore.textContent = summary.user_total_score.toFixed(1);
    summaryElements.aiScore.textContent = summary.ai_total_score.toFixed(1);
    summaryElements.userAvg.textContent = summary.user_avg_score.toFixed(1);
    summaryElements.aiAvg.textContent = summary.ai_avg_score.toFixed(1);
    
    // Round breakdown
    summaryElements.roundBreakdown.innerHTML = '';
    summary.debate_history.forEach((item, index) => {
        if (item.role === 'ai' && index > 0) { // Skip opening argument
            const round = Math.ceil(index / 2);
            const clone = templates.round.content.cloneNode(true);
            
            const roundNum = clone.querySelector('.round-number');
            roundNum.textContent = `Round ${round}`;
            
            // Get corresponding user score
            const userMessage = summary.debate_history[index - 1];
            const userScore = userMessage.strength_score || 0;
            
            const scorePair = clone.querySelector('.score-pair');
            scorePair.innerHTML = `
                <span class="score-user">${userScore.toFixed(1)}</span>
                <span class="score-separator">vs</span>
                <span class="score-ai">${item.strength_score.toFixed(1)}</span>
            `;
            
            summaryElements.roundBreakdown.appendChild(clone);
        }
    });
    
    switchScreen('summary');
}

// ===== UTILITY FUNCTIONS =====

function switchScreen(screenName) {
    Object.values(screens).forEach(screen => screen.classList.remove('active'));
    screens[screenName].classList.add('active');
    state.currentScreen = screenName;
}

function resetState() {
    state.currentScreen = 'setup';
    state.topic = null;
    state.userStance = null;
    state.aiStance = null;
    state.debateActive = false;
    state.currentRound = 0;
    state.maxRounds = 5;
    state.debateHistory = [];
    
    setupElements.topicInput.value = '';
    setupElements.charCount.textContent = '0';
    setupElements.stanceBtns.forEach(btn => btn.classList.remove('active'));
    setupElements.startBtn.disabled = true;
    setupElements.errorMsg.classList.remove('show');
    
    debateElements.argumentInput.value = '';
    debateElements.charCountDebate.textContent = '0';
    debateElements.sendBtn.disabled = true;
    debateElements.errorMsg.classList.remove('show');
}

function capitalizeStance(stance) {
    return stance.charAt(0).toUpperCase() + stance.slice(1);
}

function showError(element, message) {
    element.textContent = message;
    element.classList.add('show');
    setTimeout(() => {
        element.classList.remove('show');
    }, 5000);
}

function showLoading(show) {
    if (show) {
        loadingIndicator.classList.remove('hidden');
    } else {
        loadingIndicator.classList.add('hidden');
    }
}

// ===== KEYBOARD SHORTCUTS =====

document.addEventListener('keydown', (e) => {
    // Alt + S to switch to setup
    if (e.altKey && e.key === 's') {
        resetState();
        switchScreen('setup');
    }
});

// ===== PERFORMANCE OPTIMIZATION =====

// Debounce helper
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Optimize scroll performance
const debouncedScroll = debounce(() => {
    // Scroll optimization code here if needed
}, 150);

document.addEventListener('scroll', debouncedScroll);

// ===== ACCESSIBILITY =====

// Add focus management
setupElements.topicInput.setAttribute('aria-label', 'Debate topic input');
debateElements.argumentInput.setAttribute('aria-label', 'Debate argument input');
setupElements.startBtn.setAttribute('aria-label', 'Start debate button');
debateElements.sendBtn.setAttribute('aria-label', 'Send argument button');

console.log('AI Debate Bot initialized successfully! 🤖');
