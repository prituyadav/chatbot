"""
NLP Pipeline for text classification, speech-to-text, and text-to-speech
"""

import speech_recognition as sr
import pyttsx3
from typing import Dict, List, Any, Optional
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle
import os

# Download required NLTK data
try:
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)
except:
    pass

class TextClassifier:
    """Text classification using ML"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.classifier = MultinomialNB()
        self.is_trained = False
        self.categories = ["positive", "negative", "neutral"]
    
    def train(self, texts: List[str], labels: List[str]) -> bool:
        """Train the text classifier"""
        try:
            # Vectorize texts
            X = self.vectorizer.fit_transform(texts)
            
            # Train classifier
            self.classifier.fit(X, labels)
            self.is_trained = True
            
            return True
        except Exception as e:
            print(f"Training error: {e}")
            return False
    
    def predict(self, text: str) -> Dict[str, Any]:
        """Predict text category"""
        if not self.is_trained:
            return {"category": "neutral", "confidence": 0.0}
        
        try:
            # Vectorize input text
            X = self.vectorizer.transform([text])
            
            # Predict
            prediction = self.classifier.predict(X)[0]
            probabilities = self.classifier.predict_proba(X)[0]
            
            # Get confidence
            confidence = max(probabilities)
            
            return {
                "category": prediction,
                "confidence": float(confidence),
                "probabilities": dict(zip(self.classifier.classes_, probabilities))
            }
        except Exception as e:
            print(f"Prediction error: {e}")
            return {"category": "neutral", "confidence": 0.0}
    
    def save_model(self, filepath: str) -> bool:
        """Save the trained model"""
        try:
            model_data = {
                "vectorizer": self.vectorizer,
                "classifier": self.classifier,
                "categories": self.categories,
                "is_trained": self.is_trained
            }
            
            with open(filepath, 'wb') as f:
                pickle.dump(model_data, f)
            
            return True
        except Exception as e:
            print(f"Save error: {e}")
            return False
    
    def load_model(self, filepath: str) -> bool:
        """Load a trained model"""
        try:
            with open(filepath, 'rb') as f:
                model_data = pickle.load(f)
            
            self.vectorizer = model_data["vectorizer"]
            self.classifier = model_data["classifier"]
            self.categories = model_data["categories"]
            self.is_trained = model_data["is_trained"]
            
            return True
        except Exception as e:
            print(f"Load error: {e}")
            return False

class SpeechToText:
    """Speech-to-text conversion"""
    
    def __init__(self, engine: str = "google"):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.engine = engine
        
        # Adjust recognizer settings
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
    
    def listen_from_microphone(self, timeout: int = 5) -> Dict[str, Any]:
        """Listen for speech from microphone"""
        try:
            with self.microphone as source:
                print("Listening...")
                audio = self.recognizer.listen(source, timeout=timeout)
            
            # Recognize speech
            if self.engine == "google":
                text = self.recognizer.recognize_google(audio)
            elif self.engine == "sphinx":
                text = self.recognizer.recognize_sphinx(audio)
            else:
                text = self.recognizer.recognize_google(audio)
            
            return {
                "success": True,
                "text": text,
                "confidence": 1.0  # Google doesn't provide confidence by default
            }
        
        except sr.WaitTimeoutError:
            return {"success": False, "error": "Listening timeout"}
        except sr.UnknownValueError:
            return {"success": False, "error": "Could not understand audio"}
        except sr.RequestError as e:
            return {"success": False, "error": f"API error: {e}"}
        except Exception as e:
            return {"success": False, "error": f"Error: {e}"}
    
    def recognize_from_file(self, audio_file: str) -> Dict[str, Any]:
        """Recognize speech from audio file"""
        try:
            with sr.AudioFile(audio_file) as source:
                audio = self.recognizer.record(source)
            
            # Recognize speech
            if self.engine == "google":
                text = self.recognizer.recognize_google(audio)
            elif self.engine == "sphinx":
                text = self.recognizer.recognize_sphinx(audio)
            else:
                text = self.recognizer.recognize_google(audio)
            
            return {
                "success": True,
                "text": text,
                "confidence": 1.0
            }
        
        except Exception as e:
            return {"success": False, "error": f"Error: {e}"}

class TextToSpeech:
    """Text-to-speech conversion"""
    
    def __init__(self, engine: str = "sapi5", voice_rate: int = 200):
        self.engine = pyttsx3.init(engine)
        self.voice_rate = voice_rate
        
        # Configure voice
        self.engine.setProperty('rate', voice_rate)
        
        # Set voice (prefer female voice if available)
        voices = self.engine.getProperty('voices')
        for voice in voices:
            if 'female' in voice.gender.lower():
                self.engine.setProperty('voice', voice.id)
                break
    
    def speak(self, text: str, save_to_file: str = None) -> Dict[str, Any]:
        """Convert text to speech"""
        try:
            if save_to_file:
                # Save to file
                self.engine.save_to_file(text, save_to_file)
                self.engine.runAndWait()
                return {"success": True, "file": save_to_file}
            else:
                # Speak directly
                self.engine.say(text)
                self.engine.runAndWait()
                return {"success": True}
        
        except Exception as e:
            return {"success": False, "error": f"TTS error: {e}"}
    
    def get_available_voices(self) -> List[Dict[str, Any]]:
        """Get list of available voices"""
        voices = []
        for voice in self.engine.getProperty('voices'):
            voices.append({
                "id": voice.id,
                "name": voice.name,
                "gender": voice.gender,
                "languages": voice.languages
            })
        return voices
    
    def set_voice(self, voice_id: str) -> bool:
        """Set voice by ID"""
        try:
            self.engine.setProperty('voice', voice_id)
            return True
        except:
            return False
    
    def set_rate(self, rate: int) -> bool:
        """Set speech rate"""
        try:
            self.engine.setProperty('rate', rate)
            return True
        except:
            return False

class NLPPipeline:
    """Main NLP pipeline integrating all components"""
    
    def __init__(self):
        self.text_classifier = TextClassifier()
        self.speech_to_text = SpeechToText()
        self.text_to_speech = TextToSpeech()
    
    def classify_text(self, text: str) -> Dict[str, Any]:
        """Classify text sentiment/category"""
        return self.text_classifier.predict(text)
    
    def speech_to_text_conversion(self, timeout: int = 5) -> Dict[str, Any]:
        """Convert speech to text"""
        return self.speech_to_text.listen_from_microphone(timeout)
    
    def text_to_speech_conversion(self, text: str, save_to_file: str = None) -> Dict[str, Any]:
        """Convert text to speech"""
        return self.text_to_speech.speak(text, save_to_file)
    
    def process_voice_input(self, timeout: int = 5) -> Dict[str, Any]:
        """Process voice input and return text with classification"""
        # Convert speech to text
        stt_result = self.speech_to_text_conversion(timeout)
        
        if stt_result["success"]:
            text = stt_result["text"]
            
            # Classify the text
            classification = self.classify_text(text)
            
            return {
                "success": True,
                "text": text,
                "classification": classification
            }
        
        return stt_result
    
    def process_voice_response(self, text: str, save_to_file: str = None) -> Dict[str, Any]:
        """Process text response and convert to speech"""
        # Convert text to speech
        tts_result = self.text_to_speech_conversion(text, save_to_file)
        
        return tts_result
