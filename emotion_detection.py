import requests

def emotion_detector(text_to_analyze):
    """
    Function to detect emotions in the given text using Watson NLP EmotionPredict API.

    Args:
        text_to_analyze (str): The text to analyze for emotions.

    Returns:
        dict: The response containing detected emotions.
    """
    # Define the API URL and headers
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # Define the input JSON payload
    payload = {
        "raw_document": {
            "text": text_to_analyze
        }
    }
    
    # Send POST request to Watson NLP API
    response = requests.post(url, json=payload, headers=headers)
    
    # Check for successful response
    if response.status_code == 200:
        return response.json()  # Return the JSON response
    else:
        raise Exception(f"Error: {response.status_code}, {response.text}")