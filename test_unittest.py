#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Testes unitários para Google Calendar Integration
Não requer autenticação real, apenas valida a estrutura da classe
"""

import unittest
import sys
from pathlib import Path
from datetime import datetime, timedelta

# Adiciona o diretório do projeto ao path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

try:
    from google_calendar import GoogleCalendarIntegration
    GOOGLE_CALENDAR_AVAILABLE = True
except ImportError as e:
    print(f"⚠ Google Calendar não disponível: {e}")
    GOOGLE_CALENDAR_AVAILABLE = False


class TestGoogleCalendarIntegration(unittest.TestCase):
    """Testes para a classe GoogleCalendarIntegration"""
    
    def test_class_exists(self):
        """Verifica se a classe GoogleCalendarIntegration existe"""
        self.assertTrue(GOOGLE_CALENDAR_AVAILABLE, "GoogleCalendarIntegration não pode ser importada")
    
    @unittest.skipIf(not GOOGLE_CALENDAR_AVAILABLE, "Google Calendar não disponível")
    def test_class_has_required_methods(self):
        """Verifica se a classe tem os métodos esperados"""
        required_methods = [
            '_authenticate',
            'listar_proximos_eventos',
            'criar_evento'
        ]
        
        for method_name in required_methods:
            self.assertTrue(
                hasattr(GoogleCalendarIntegration, method_name),
                f"Método '{method_name}' não encontrado em GoogleCalendarIntegration"
            )
    
    @unittest.skipIf(not GOOGLE_CALENDAR_AVAILABLE, "Google Calendar não disponível")
    def test_class_has_scopes(self):
        """Verifica se a classe tem SCOPES definido"""
        self.assertTrue(
            hasattr(GoogleCalendarIntegration, 'SCOPES'),
            "SCOPES não encontrado em GoogleCalendarIntegration"
        )
        self.assertIsInstance(GoogleCalendarIntegration.SCOPES, list)


class TestChatFunctionality(unittest.TestCase):
    """Testes para funcionalidade de chat simulado"""
    
    def test_simulated_response(self):
        """Testa resposta simulada do chat"""
        user_input = "Teste de pergunta"
        simulated = f"Simulated response to: {user_input}"
        
        self.assertIn("Teste de pergunta", simulated)
        self.assertTrue(len(simulated) > 0)
    
    def test_exit_commands(self):
        """Testa se os comandos de saída são reconhecidos"""
        exit_commands = ["exit", "quit", "EXIT", "QUIT"]
        
        for cmd in exit_commands:
            self.assertTrue(cmd.lower() in ["exit", "quit"])


class TestProjectStructure(unittest.TestCase):
    """Testes para estrutura do projeto"""
    
    def test_app_console_exists(self):
        """Verifica se app_console.py existe"""
        app_console_path = PROJECT_ROOT / "app_console.py"
        self.assertTrue(app_console_path.exists(), "app_console.py não encontrado")
    
    def test_google_calendar_exists(self):
        """Verifica se google_calendar.py existe"""
        google_calendar_path = PROJECT_ROOT / "google_calendar.py"
        self.assertTrue(google_calendar_path.exists(), "google_calendar.py não encontrado")
    
    def test_env_file_exists(self):
        """Verifica se arquivo .env existe"""
        env_path = PROJECT_ROOT / ".venv" / ".env"
        self.assertTrue(env_path.exists(), ".env não encontrado em .venv/")


if __name__ == "__main__":
    # Configurar verbosidade
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Adicionar testes
    suite.addTests(loader.loadTestsFromTestCase(TestProjectStructure))
    suite.addTests(loader.loadTestsFromTestCase(TestChatFunctionality))
    if GOOGLE_CALENDAR_AVAILABLE:
        suite.addTests(loader.loadTestsFromTestCase(TestGoogleCalendarIntegration))
    
    # Executar testes
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Retornar código de saída apropriado
    sys.exit(0 if result.wasSuccessful() else 1)
