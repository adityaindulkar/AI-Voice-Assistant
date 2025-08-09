# AI Voice Assistant     
### A Python-based voice assistant powered by Google's Gemini AI and speech recognition.

## Overview     
JARVIS is a voice-activated AI assistant that listens for user commands, processes them using Google's Gemini AI, and responds verbally. It leverages speech recognition for input and text-to-speech for audible responses.  
## Tech Stack:
**Speech Recognition**: speech_recognition (Google Web Speech API).    
**Text-to-Speech**: pyttsx3 (offline, cross-platform).    
**AI Model**: Google Gemini 1.5 Flash (google-generativeai).    
**Core Language**: Python 3.8+.    

## Features    
**Wake Word Activation**: Responds only when addressed with "Jarvis".     
**Real-Time Speech Recognition**: Uses speech_recognition library with Google's API.    
**AI-Powered Responses**: Generates concise answers (5-7 lines) via Gemini 1.5 Flash.    
**Text-to-Speech (TTS)**: Converts responses to speech using pyttsx3.    
**Error Handling**: Robust exception handling for speech recognition and API failures.    

## Usage
**Activation**: Say "Jarvis" to wake the assistant.    
**Command Input**: Speak your query after the prompt.   
**Example**: "What is the capital of France?"   
**Termination**: Say "stop" to exit the program.

## Error Handling
**Unrecognized Speech**: Logs "Google Speech Recognition could not understand audio."   
**API Failures**: Falls back to error messages in console/TTS.   
**Microphone Issues**: Checks device availability.   
