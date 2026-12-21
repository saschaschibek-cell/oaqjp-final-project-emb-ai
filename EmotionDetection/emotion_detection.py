"""Send text to the Watson NLP emotion detection service."""

import json

import requests


def emotion_detector(text_to_analyze):
    """Return the five emotion scores and the highest-scoring emotion."""
    names = ("anger", "disgust", "fear", "joy", "sadness")
    if not text_to_analyze.strip():
        return dict.fromkeys((*names, "dominant_emotion"), None)

    url = (
        "https://sn-watson-emotion.labs.skills.network/v1/"
        "watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    input_json = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(url, json=input_json, headers=headers, timeout=15)
    if response.status_code == 400:
        return dict.fromkeys((*names, "dominant_emotion"), None)
    response.raise_for_status()
    data = json.loads(response.text)
    emotions = data["emotionPredictions"][0]["emotion"]
    scores = {name: emotions[name] for name in names}
    scores["dominant_emotion"] = max(scores, key=scores.get)
    return scores
