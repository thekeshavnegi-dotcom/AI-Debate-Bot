"""
AI Debate Bot Engine - Core logic for debate generation and analysis.
Uses NLP techniques for argument generation and sentiment analysis.
"""

import random
import re
from collections import Counter
from datetime import datetime

# Predefined argument templates for different topics
OPENING_ARGUMENTS = {
    "for": [
        "That's an interesting perspective. Let me present my position: {topic} is beneficial because it {reason}.",
        "I agree with exploring this topic. Here's why I believe {topic}: {reason}.",
        "Excellent starting point. From my analysis, {topic} because {reason}.",
    ],
    "against": [
        "I see your point, but let me counter: {topic} is problematic because {reason}.",
        "While that's one view, I must disagree. {topic} actually {reason}.",
        "I respectfully challenge that. Evidence shows {topic}: {reason}.",
    ]
}

COUNTERARGUMENTS = {
    "for": [
        "However, that argument overlooks {point}. In reality, {counter}.",
        "I must challenge that claim. Studies suggest {counter}.",
        "While your point has merit, consider this: {counter}.",
    ],
    "against": [
        "That's a fair concern, but consider: {point}. Nevertheless, {counter}.",
        "I understand that perspective. However, {counter}.",
        "Valid point, yet research indicates {counter}.",
    ]
}

REBUTTALS = [
    "I appreciate your input. However, let me clarify: {rebuttal}",
    "That's noted. But the evidence suggests: {rebuttal}",
    "Interesting perspective. My counterpoint: {rebuttal}",
]

# Argument reasons database
ARGUMENT_REASONS = {
    "technology": {
        "for": [
            "improves efficiency and productivity in society",
            "creates innovation and drives economic growth",
            "solves real-world problems and enhances quality of life",
            "enables connection and communication globally",
        ],
        "against": [
            "disrupts employment and traditional industries",
            "raises privacy and security concerns",
            "can increase inequality and digital divide",
            "may lead to dependency and loss of human skills",
        ]
    },
    "education": {
        "for": [
            "is the foundation for personal and societal development",
            "increases employment opportunities and income potential",
            "teaches critical thinking and problem-solving skills",
            "empowers individuals to make informed decisions",
        ],
        "against": [
            "is too expensive and creates student debt",
            "doesn't guarantee meaningful employment",
            "often lacks practical real-world skills training",
            "can reinforce existing social inequalities",
        ]
    },
    "environment": {
        "for": [
            "protection ensures survival of future generations",
            "sustainable practices reduce long-term costs",
            "clean environment improves public health",
            "creates green jobs and economic opportunities",
        ],
        "against": [
            "environmental regulations cost businesses heavily",
            "developing nations need industrial growth first",
            "nature is resilient and adapts over time",
            "technology will solve environmental problems",
        ]
    },
}

# Generic argument reasons for undefined topics
GENERIC_REASONS = {
    "for": [
        "provides measurable benefits to individuals and society",
        "promotes innovation and positive change",
        "creates opportunities for improvement and growth",
        "enhances overall well-being and human potential",
        "shifts perspective toward a more progressive view",
    ],
    "against": [
        "creates unintended negative consequences",
        "places unnecessary burden on resources",
        "conflicts with established values and traditions",
        "creates risks without proportional benefits",
        "requires unsustainable levels of investment",
    ]
}


class DebateEngine:
    """
    Core engine for generating debate arguments and managing debate state.
    """
    
    def __init__(self):
        self.debate_history = []
        self.user_stance = None
        self.ai_stance = None
        self.topic = None
        self.round_number = 0
        self.user_score = 0
        self.ai_score = 0
        self.max_rounds = 5
    
    def start_debate(self, topic, user_stance):
        """
        Initialize a new debate session.
        
        Args:
            topic (str): The debate topic
            user_stance (str): User's position ('for' or 'against')
        """
        self.topic = topic.strip()
        self.user_stance = user_stance.lower()
        self.ai_stance = "against" if self.user_stance == "for" else "for"
        self.round_number = 0
        self.user_score = 0
        self.ai_score = 0
        self.debate_history = []
        
        # Generate AI opening argument
        opening = self._generate_opening_argument()
        self.debate_history.append({
            "role": "ai",
            "content": opening,
            "timestamp": datetime.now().isoformat(),
            "round": 0,
            "strength_score": self._calculate_strength_score(opening)
        })
        
        return opening
    
    def _generate_opening_argument(self):
        """Generate AI's opening argument based on chosen stance."""
        template = random.choice(OPENING_ARGUMENTS[self.ai_stance])
        reason = self._get_argument_reason(self.ai_stance)
        argument = template.format(topic=self.topic, reason=reason)
        return argument
    
    def _get_argument_reason(self, stance):
        """Get appropriate argument reason for the topic and stance."""
        # Extract main keyword from topic
        keywords = self.topic.lower().split()
        
        # Search for matching topic in predefined database
        for topic_key, arguments in ARGUMENT_REASONS.items():
            if any(word in self.topic.lower() for word in topic_key.split()):
                return random.choice(arguments[stance])
        
        # Fallback to generic reasons
        return random.choice(GENERIC_REASONS[stance])
    
    def _tokenize_text(self, text):
        """Simple tokenization - split on whitespace and punctuation."""
        tokens = re.findall(r'\b\w+\b', text.lower())
        return tokens
    
    def _calculate_strength_score(self, argument):
        """
        Calculate argument strength score (0-100).
        Based on length, word variety, and keyword presence.
        """
        tokens = self._tokenize_text(argument)
        
        # Length score (50 points for optimal length 20-50 words)
        word_count = len(tokens)
        length_score = min(50, (word_count / 25) * 50) if word_count > 0 else 0
        
        # Variety score (unique words)
        unique_ratio = len(set(tokens)) / max(len(tokens), 1)
        variety_score = unique_ratio * 30
        
        # Keywords score (presence of strong argument keywords)
        strong_keywords = ['evidence', 'research', 'studies', 'proven', 'fact',
                          'develop', 'improve', 'benefit', 'efficient', 'quality',
                          'innovation', 'growth', 'increase']
        keyword_score = sum(10 for kw in strong_keywords if kw in tokens)
        keyword_score = min(20, keyword_score)
        
        total_score = min(100, max(35, length_score + variety_score + keyword_score))
        return round(total_score, 1)
    
    def process_user_input(self, user_argument):
        """
        Process user's argument and generate AI counterargument.
        
        Args:
            user_argument (str): User's argument in the debate
            
        Returns:
            dict: Contains AI response and debate stats
        """
        self.round_number += 1
        
        # Store user's argument
        user_score = self._calculate_strength_score(user_argument)
        self.user_score += user_score
        
        self.debate_history.append({
            "role": "user",
            "content": user_argument,
            "timestamp": datetime.now().isoformat(),
            "round": self.round_number,
            "strength_score": user_score
        })
        
        # Determine if this rounds should be final
        is_final_round = self.round_number >= self.max_rounds
        
        # Generate AI response
        if is_final_round:
            ai_response = self._generate_closing_statement(user_argument)
        else:
            ai_response = self._generate_counterargument(user_argument)
        
        ai_score = self._calculate_strength_score(ai_response)
        self.ai_score += ai_score
        
        self.debate_history.append({
            "role": "ai",
            "content": ai_response,
            "timestamp": datetime.now().isoformat(),
            "round": self.round_number,
            "strength_score": ai_score
        })
        
        return {
            "response": ai_response,
            "user_score": user_score,
            "ai_score": ai_score,
            "round": self.round_number,
            "is_final": is_final_round,
            "total_user_score": self.user_score,
            "total_ai_score": self.ai_score
        }
    
    def _generate_counterargument(self, user_argument):
        """Generate a counterargument response to user's argument."""
        template = random.choice(COUNTERARGUMENTS[self.ai_stance])
        counter = self._extract_counter_point(user_argument)
        response = template.format(point=self._get_main_point(user_argument),
                                   counter=counter)
        return response
    
    def _generate_closing_statement(self, user_argument):
        """Generate a closing statement to wrap up the debate."""
        closing_statements = [
            f"In conclusion, while you've presented some interesting points about {self.topic}, "
            f"I maintain that the weight of evidence supports my position that {self.topic} is {self.ai_stance} beneficial. "
            f"The key differentiators are the long-term impacts and measurable outcomes.",
            
            f"As we conclude this debate on {self.topic}, I believe my arguments have demonstrated "
            f"why the {self.ai_stance} position is more persuasive. Thank you for this engaging discussion.",
            
            f"In summary, regarding {self.topic}, the preponderance of evidence suggests that my "
            f"{self.ai_stance} position has stronger logical foundations. This has been an excellent debate.",
        ]
        return random.choice(closing_statements)
    
    def _get_main_point(self, text):
        """Extract main point from user's argument."""
        sentences = re.split(r'[.!?]', text)
        main_sentence = max((s.strip() for s in sentences if s.strip()), 
                           key=len, default=text[:50])
        return main_sentence[:100]
    
    def _extract_counter_point(self, user_argument):
        """Generate a counter point based on the user's argument."""
        counter_points = [
            "while that perspective has merit, empirical research shows otherwise",
            "however, that overlooks the systemic inefficiencies involved",
            "that's a valid concern, but the long-term benefits outweigh short-term costs",
            "I must respectfully disagree; the data contradicts that assertion",
            "that's an interesting argument, yet it fails to account for unintended consequences",
            "true, but when examined closely, the underlying assumptions are flawed",
        ]
        return random.choice(counter_points)
    
    def get_debate_summary(self):
        """Generate a comprehensive debate summary."""
        total_rounds = self.round_number
        user_avg_score = (self.user_score / total_rounds) if total_rounds > 0 else 0
        ai_avg_score = (self.ai_score / total_rounds) if total_rounds > 0 else 0
        
        # Determine winner
        if self.user_score > self.ai_score:
            winner = "User"
            margin = abs(self.user_score - self.ai_score)
        elif self.ai_score > self.user_score:
            winner = "AI"
            margin = abs(self.ai_score - self.user_score)
        else:
            winner = "Tie"
            margin = 0
        
        summary = {
            "topic": self.topic,
            "user_stance": self.user_stance,
            "ai_stance": self.ai_stance,
            "total_rounds": total_rounds,
            "user_total_score": round(self.user_score, 1),
            "ai_total_score": round(self.ai_score, 1),
            "user_avg_score": round(user_avg_score, 1),
            "ai_avg_score": round(ai_avg_score, 1),
            "winner": winner,
            "margin": round(margin, 1),
            "debate_history": self.debate_history
        }
        
        return summary
    
    def get_topic_suggestions(self):
        """Return list of suggested debate topics."""
        suggestions = [
            "Artificial Intelligence is beneficial to society",
            "Climate change is primarily caused by human activity",
            "Remote work is more productive than office work",
            "Social media has a negative impact on mental health",
            "Nuclear energy should be expanded as a clean energy source",
            "Universal basic income would improve the economy",
            "Space exploration is worth the investment",
            "Cryptocurrencies will become the standard currency",
            "Autonomous vehicles are safer than human drivers",
            "Traditional education is obsolete in the digital age",
        ]
        return random.sample(suggestions, min(5, len(suggestions)))
    
    def get_current_scores(self):
        """Get current debate scores."""
        return {
            "user_score": self.user_score,
            "ai_score": self.ai_score,
            "round": self.round_number,
            "max_rounds": self.max_rounds
        }
    
    def is_debate_active(self):
        """Check if debate is still ongoing."""
        return self.round_number < self.max_rounds and self.topic is not None


# Initialize global engine instance
debate_engine = DebateEngine()
