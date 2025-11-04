'''Emotion detection module'''
import json
import requests  # Import the requests library to handle HTTP requests

def emotion_detector(text_to_analyse):
    ''' Define a function named emotion_detector that takes a string input (text_to_analyse)
    '''

    # URL of the emotion detection service
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    # Create a dictionary with the text to be analyzed
    myobj = { "raw_document": { "text": text_to_analyse }}
    # Set the headers required for the API request
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

    #send a POST request to emotion detection AI with text and headers and format the JSON response
    response = requests.post(url, json = myobj, headers=header, timeout=10)
    formatted_response = json.loads(response.text)

    dominant_emotion = None
    max_score = 0

    if response.status_code == 200:
        anger_score = formatted_response['emotionPredictions'][0]['emotion']['anger']
        if anger_score > max_score:
            dominant_emotion = 'anger'
            max_score = anger_score

        disgust_score = formatted_response['emotionPredictions'][0]['emotion']['disgust']
        if disgust_score > max_score:
            dominant_emotion = 'disgust'
            max_score = disgust_score

        fear_score = formatted_response['emotionPredictions'][0]['emotion']['fear']
        if fear_score > max_score:
            dominant_emotion = 'fear'
            max_score = fear_score

        joy_score = formatted_response['emotionPredictions'][0]['emotion']['joy']
        if joy_score > max_score:
            dominant_emotion = 'joy'
            max_score = joy_score

        sadness_score = formatted_response['emotionPredictions'][0]['emotion']['sadness']
        if sadness_score > max_score:
            dominant_emotion = 'sadness'
            max_score = sadness_score
    # If the response status code is 400, set label and score to None
    elif response.status_code == 400:
        anger_score = None
        disgust_score = None
        fear_score = None
        joy_score = None
        sadness_score = None

    emotion_dictionary = {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': dominant_emotion
        }

    return emotion_dictionary
