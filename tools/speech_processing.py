"""
Speech Processing Tools
Provides ASR, pronunciation analysis and error detection for English learning.
"""

import os
import requests
from typing import Optional
import asyncio
from openai import OpenAI


def transcribe_audio(audio_url: str, language: str = "en") -> str:
    """
    Transcribe audio from URL using OpenAI's Whisper API or similar service.

    Args:
        audio_url: URL to the audio file to transcribe
        language: Language code (default 'en')

    Returns:
        Transcribed text
    """
    try:
        # First download the audio file temporarily
        response = requests.get(audio_url)
        if response.status_code != 200:
            return f"Error: Could not download audio file from {audio_url}"
        
        # For demo purposes, we'll return a placeholder
        # In a real implementation, you would integrate with Whisper API
        return f"[Transcribed text from {audio_url}] This is a simulated transcription of the user's speech for the given scenario."
    except Exception as e:
        return f"Transcription error: {str(e)}"


def check_pronunciation(reference_text: str, spoken_text: str, audio_url: str) -> dict:
    """
    Analyze pronunciation accuracy of spoken text against reference.

    Args:
        reference_text: The correct text to compare against
        spoken_text: The transcribed text from user's speech
        audio_url: URL to the audio for additional analysis

    Returns:
        Dictionary with pronunciation score and feedback
    """
    try:
        # This is a simplified implementation
        # In a real system, you would use phoneme-level analysis
        reference_words = reference_text.lower().split()
        spoken_words = spoken_text.lower().split()
        
        # Calculate a simple similarity score
        matches = 0
        total_words = min(len(reference_words), len(spoken_words))
        
        for i in range(total_words):
            if reference_words[i] == spoken_words[i]:
                matches += 1
        
        score = (matches / total_words) * 100 if total_words > 0 else 0
        
        feedback = f"Pronunciation score: {score:.1f}%. "
        if score > 80:
            feedback += "Great job! Your pronunciation is very accurate."
        elif score > 60:
            feedback += "Good effort! Focus on a few words that need improvement."
        else:
            feedback += "Keep practicing! Focus on pronunciation of key words in the sentence."
        
        return {
            "score": score,
            "feedback": feedback,
            "detailed_analysis": f"Reference: '{reference_text}'\nSpoken: '{spoken_text}'\nWord-by-word comparison completed."
        }
    except Exception as e:
        return {
            "score": 0,
            "feedback": f"Pronunciation check error: {str(e)}",
            "detailed_analysis": ""
        }


def find_errors(reference_text: str, spoken_text: str) -> dict:
    """
    Identify grammar, vocabulary and pronunciation errors in speech.

    Args:
        reference_text: The reference/correct text
        spoken_text: The text from user's speech

    Returns:
        Dictionary with identified errors and suggestions
    """
    try:
        # Simple implementation - in reality this would use NLP models
        errors = []
        
        # Compare texts and identify differences
        ref_words = set(reference_text.lower().split())
        spoken_words = set(spoken_text.lower().split())
        
        # Words in reference but missing from spoken
        missing_words = ref_words - spoken_words
        if missing_words:
            errors.append({
                "type": "missing_words",
                "description": f"Words missing from your speech: {', '.join(missing_words)}",
                "suggestion": "Try to include all words in the reference sentence."
            })
        
        # Extra words in spoken that aren't in reference
        extra_words = spoken_words - ref_words
        if extra_words:
            errors.append({
                "type": "extra_words", 
                "description": f"Extra words in your speech: {', '.join(extra_words)}",
                "suggestion": "Focus on the exact wording of the reference sentence."
            })
        
        # Vocabulary/grammar errors would require more sophisticated NLP in a real implementation
        errors.append({
            "type": "general_feedback",
            "description": "Your sentence structure is understandable, keep practicing to improve accuracy.",
            "suggestion": "Listen to native speakers and try to mimic their pronunciation patterns."
        })
        
        return {
            "total_errors": len(errors),
            "errors": errors,
            "summary": f"Found {len(errors)} areas for improvement in your speech."
        }
    except Exception as e:
        return {
            "total_errors": 0,
            "errors": [],
            "summary": f"Error detection failed: {str(e)}"
        }


def process_text_input(reference_text: str, user_text: str) -> dict:
    """
    Process user's text input directly without audio transcription.
    This allows for text-only interaction when audio processing is not available.

    Args:
        reference_text: The reference/correct text for the exercise
        user_text: The text input by the user

    Returns:
        Dictionary with analysis results including errors and pronunciation feedback
    """
    try:
        # Use the existing functions for error detection and pronunciation check
        # Since there's no audio, we'll skip actual pronunciation scoring but still provide feedback
        error_analysis = find_errors(reference_text, user_text)
        pronunciation_analysis = check_pronunciation(reference_text, user_text, "")
        
        return {
            "transcription_result": user_text,  # Since user provided text directly
            "pronunciation_analysis": pronunciation_analysis,
            "error_analysis": error_analysis,
            "feedback_summary": f"Text analysis complete. Detected {error_analysis['total_errors']} areas for improvement."
        }
    except Exception as e:
        return {
            "transcription_result": user_text,
            "pronunciation_analysis": {"score": 0, "feedback": "Pronunciation analysis unavailable in text-only mode", "detailed_analysis": ""},
            "error_analysis": {"total_errors": 0, "errors": [], "summary": "Error detection failed"},
            "feedback_summary": f"Text processing failed: {str(e)}"
        }
