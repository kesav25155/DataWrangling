from transformers import pipeline

def analyze_sentiment_emotion_huggingface(texts):
    # Load the sentiment analysis pipeline with a multilingual model
    sentiment_analyzer = pipeline('sentiment-analysis', model='nlptown/bert-base-multilingual-uncased-sentiment')
    
    # Load the emotion analysis pipeline with a general-purpose emotion model
    # Note: Replace with a suitable model if available for Tamil emotions
    emotion_analyzer = pipeline('text-classification', model='Hemanth-thunder/emotion-detect-tamil')
    
    for text in texts:
        # Get sentiment analysis result
        sentiment_result = sentiment_analyzer(text)[0]
        sentiment_label = sentiment_result['label']
        
        # Convert sentiment label to a simplified form
        if sentiment_label == '5 stars' or sentiment_label == '4 stars':
            sentiment = 'positive'
        elif sentiment_label == '3 stars':
            sentiment = 'neutral'
        else:
            sentiment = 'negative'
        
        # Get emotion analysis results
        emotion_results = emotion_analyzer(text)
        
        # Extract primary and potential secondary emotions
        primary_emotion = emotion_results[0]
        primary_emotion_label = primary_emotion['label']
        primary_emotion_score = primary_emotion['score']
        
        secondary_emotion_label = None
        secondary_emotion_score = None
        
        if primary_emotion_label == 'joy' and len(emotion_results) > 1:
            secondary_emotion = max(emotion_results[1:], key=lambda x: x['score'])
            if secondary_emotion['score'] > 0.2:
                secondary_emotion_label = secondary_emotion['label']
                secondary_emotion_score = secondary_emotion['score']
        
        # Print the text and results
        print("Text:", text)
        print("Sentiment:", sentiment)
        print("Primary Emotion:", primary_emotion_label, f"({primary_emotion_score:.2f})")
        if secondary_emotion_label:
            print("Secondary Emotion:", secondary_emotion_label, f"({secondary_emotion_score:.2f})")
        print()

# Example list of Tamil texts

analyze_sentiment_emotion_huggingface(texts)
