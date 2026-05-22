#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exemplo prático: Como usar o Chat Gemini
Execute este arquivo para conversar com o Gemini AI
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

import app_console

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("CHAT COM GOOGLE GEMINI")
    print("=" * 60)
    print("\nDigite suas mensagens e o Gemini responderá.")
    print("Digite 'exit' ou 'quit' para sair.\n")
    
    app_console.chat()
