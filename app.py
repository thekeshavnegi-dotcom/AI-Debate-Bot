"""
AI Debate Bot Flask Application
Main application file that handles routing and HTTP requests.
"""

from flask import Flask, render_template, request, jsonify, session
from utils.debate_engine import debate_engine
import os
from datetime import datetime

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Configure app
app.config['SESSION_TYPE'] = 'filesystem'


@app.route('/')
def index():
    """
    Render the homepage with topic suggestions.
    
    Returns:
        Rendered HTML template for homepage
    """
    return render_template('index.html')


@app.route('/api/suggestions', methods=['GET'])
def get_topic_suggestions():
    """
    API endpoint to get suggested debate topics.
    
    Returns:
        JSON: List of 5 suggested debate topics
    """
    suggestions = debate_engine.get_topic_suggestions()
    return jsonify({
        'status': 'success',
        'suggestions': suggestions
    })


@app.route('/api/start-debate', methods=['POST'])
def start_debate():
    """
    API endpoint to initialize a new debate.
    
    Expected JSON payload:
        {
            'topic': str - The debate topic,
            'stance': str - 'for' or 'against'
        }
    
    Returns:
        JSON: AI's opening argument and debate info
    """
    try:
        data = request.get_json()
        
        # Validate input
        if not data or 'topic' not in data or 'stance' not in data:
            return jsonify({
                'status': 'error',
                'message': 'Missing required fields: topic and stance'
            }), 400
        
        topic = data['topic'].strip()
        stance = data['stance'].lower()
        
        # Validate stance
        if stance not in ['for', 'against']:
            return jsonify({
                'status': 'error',
                'message': 'Stance must be "for" or "against"'
            }), 400
        
        # Validate topic length
        if len(topic) < 3 or len(topic) > 200:
            return jsonify({
                'status': 'error',
                'message': 'Topic must be between 3 and 200 characters'
            }), 400
        
        # Start debate session
        opening_argument = debate_engine.start_debate(topic, stance)
        
        return jsonify({
            'status': 'success',
            'topic': debate_engine.topic,
            'user_stance': debate_engine.user_stance,
            'ai_stance': debate_engine.ai_stance,
            'opening_argument': opening_argument,
            'round': 1,
            'max_rounds': debate_engine.max_rounds
        }), 200
    
    except Exception as e:
        app.logger.error(f"Error in start_debate: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': 'An unexpected error occurred'
        }), 500


@app.route('/api/debate', methods=['POST'])
def process_debate():
    """
    API endpoint to handle user's argument and get AI response.
    
    Expected JSON payload:
        {
            'argument': str - User's debate argument
        }
    
    Returns:
        JSON: AI's response, scores, and debate status
    """
    try:
        data = request.get_json()
        
        # Validate input
        if not data or 'argument' not in data:
            return jsonify({
                'status': 'error',
                'message': 'Missing required field: argument'
            }), 400
        
        user_argument = data['argument'].strip()
        
        # Validate argument length
        if len(user_argument) < 3 or len(user_argument) > 1000:
            return jsonify({
                'status': 'error',
                'message': 'Argument must be between 3 and 1000 characters'
            }), 400
        
        # Check if debate is active
        if not debate_engine.is_debate_active():
            return jsonify({
                'status': 'error',
                'message': 'Debate has ended. Please start a new debate.'
            }), 400
        
        # Process user argument and get AI response
        result = debate_engine.process_user_input(user_argument)
        
        # Prepare response
        response_data = {
            'status': 'success',
            'user_argument': user_argument,
            'user_strength_score': result['user_score'],
            'ai_response': result['response'],
            'ai_strength_score': result['ai_score'],
            'round': result['round'],
            'max_rounds': debate_engine.max_rounds,
            'total_user_score': result['total_user_score'],
            'total_ai_score': result['total_ai_score'],
            'is_final': result['is_final']
        }
        
        # Include debate summary if debate has ended
        if result['is_final']:
            response_data['summary'] = debate_engine.get_debate_summary()
        
        return jsonify(response_data), 200
    
    except Exception as e:
        app.logger.error(f"Error in process_debate: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': 'An unexpected error occurred while processing your argument'
        }), 500


@app.route('/api/scores', methods=['GET'])
def get_scores():
    """
    API endpoint to get current debate scores.
    
    Returns:
        JSON: Current scores and round information
    """
    try:
        scores = debate_engine.get_current_scores()
        return jsonify({
            'status': 'success',
            'scores': scores
        }), 200
    except Exception as e:
        app.logger.error(f"Error in get_scores: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': 'An unexpected error occurred'
        }), 500


@app.route('/api/end-debate', methods=['POST'])
def end_debate():
    """
    API endpoint to manually end the current debate.
    
    Returns:
        JSON: Debate summary
    """
    try:
        summary = debate_engine.get_debate_summary()
        
        # Reset debate engine for next debate
        debate_engine.debate_history = []
        debate_engine.user_stance = None
        debate_engine.ai_stance = None
        debate_engine.topic = None
        debate_engine.round_number = 0
        debate_engine.user_score = 0
        debate_engine.ai_score = 0
        
        return jsonify({
            'status': 'success',
            'summary': summary
        }), 200
    except Exception as e:
        app.logger.error(f"Error in end_debate: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': 'An unexpected error occurred'
        }), 500


@app.errorhandler(404)
def page_not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'status': 'error',
        'message': 'Page not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({
        'status': 'error',
        'message': 'Internal server error'
    }), 500


if __name__ == '__main__':
    # Create necessary directories if they don't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('utils', exist_ok=True)
    
    # Run the Flask app
    # Development mode: debug=True enables auto-reload and better error messages
    port = int(os.getenv('FLASK_PORT', 5001))  # Changed default to 5001
    app.run(
        host='0.0.0.0',
        port=port,
        debug=True
    )
