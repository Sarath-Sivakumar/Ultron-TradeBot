from summarizer import Summarizer
from transformers import AutoModelForSequenceClassification, AutoTokenizer
import torch
import torch.nn.functional as F

class Analyzer:

    def __init__(self):
        self.summarizer = Summarizer()
        print("Summarizer init complete.")
        self.model_name = "nlptown/bert-base-multilingual-uncased-sentiment"
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name)
        print("Analyzer init complete.")

    @staticmethod
    def add_int_to_float(integer_value, float_value):
        result = float(str(integer_value) + str(float_value)[1:])
        return result

    async def analyze(self, article):
        summary = self.summarizer(article)
        print(summary)
        inputs = self.tokenizer(summary, return_tensors="pt")
        outputs = self.model(**inputs)
        logits = outputs.logits
        # Apply softmax to get probabilities
        probs = F.softmax(logits, dim=1)
        # Get the predicted class and confidence score
        predicted_class = torch.argmax(probs, dim=1).item()
        score = torch.max(probs).item()
        scoreCutOff = 0.6
        sentiment_labels = [-2, -1, 0, 1, 2]
        if score<scoreCutOff:
            # print(f"Score:{score} Original sentiment{sentiment_labels[predicted_class]}")
            if predicted_class<2:
                predicted_class = predicted_class+1
            elif predicted_class>2:
                predicted_class = predicted_class-1
        # Map the predicted class to sentiment label [--ve, -ve, neutral, +ve, ++ve]
        sentiment = sentiment_labels[predicted_class]  
        return self.add_int_to_float(sentiment, score)