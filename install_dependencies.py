#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verificador e Instalador de Dependências
Detecta e instala pacotes faltantes automaticamente
"""

import sys
import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent

def verificar_e_instalar_dependencias():
    """Verifica e instala dependências faltantes"""
    
    print("\n" + "=" * 70)
    print("VERIFICADOR DE DEPENDÊNCIAS")
    print("=" * 70)
    
    # Dependências necessárias
    dependencias = {
        "google": "google-genai",
        "dotenv": "python-dotenv",
        "google.auth": "google-auth-oauthlib",  # Vem com google-auth
        "googleapiclient": "google-api-python-client",
        "google.oauth2": "google-auth",  # Vem com google-auth-oauthlib
    }
    
    faltantes = []
    
    print("\n🔍 Verificando dependências instaladas...\n")
    
    for modulo, pacote in dependencias.items():
        try:
            __import__(modulo)
            print(f"  ✅ {modulo:<30} (pacote: {pacote})")
        except ImportError:
            print(f"  ❌ {modulo:<30} (pacote: {pacote}) - FALTANDO!")
            if pacote not in faltantes:
                faltantes.append(pacote)
    
    if not faltantes:
        print("\n✅ Todas as dependências estão instaladas!")
        return True
    
    print(f"\n⚠️  {len(faltantes)} pacote(s) faltando:")
    for pkg in faltantes:
        print(f"  • {pkg}")
    
    print("\n" + "-" * 70)
    print("INSTALANDO DEPENDÊNCIAS FALTANTES...")
    print("-" * 70 + "\n")
    
    # Instalar via pip
    for pacote in faltantes:
        print(f"📦 Instalando {pacote}...")
        try:
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", pacote, "--quiet"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            print(f"   ✅ {pacote} instalado com sucesso!")
        except subprocess.CalledProcessError:
            print(f"   ❌ Erro ao instalar {pacote}")
            print(f"   Tente manualmente: pip install {pacote}")
            return False
    
    # Verificar novamente
    print("\n" + "-" * 70)
    print("VERIFICAÇÃO FINAL")
    print("-" * 70 + "\n")
    
    todas_ok = True
    for modulo, pacote in dependencias.items():
        try:
            __import__(modulo)
            print(f"  ✅ {modulo}")
        except ImportError:
            print(f"  ❌ {modulo} - AINDA FALTANDO")
            todas_ok = False
    
    if todas_ok:
        print("\n✅ TODAS AS DEPENDÊNCIAS FORAM INSTALADAS COM SUCESSO!")
        return True
    else:
        print("\n❌ Algumas dependências ainda estão faltando")
        print("Tente instalar manualmente:")
        print(f"\n  pip install -r {PROJECT_ROOT / 'requirements.txt'}")
        return False

def opcao_instalacao_rapida():
    """Oferece opção de instalação rápida"""
    
    print("\n" + "=" * 70)
    print("INSTALAÇÃO RÁPIDA DE TODAS AS DEPENDÊNCIAS")
    print("=" * 70)
    print("\nIsso vai instalar todos os pacotes do requirements.txt:\n")
    
    dependencias = [
        "google-genai>=0.3.0",
        "python-dotenv>=1.0.0",
        "google-auth-oauthlib>=1.1.0",
        "google-auth-httplib2>=0.2.0",
        "google-api-python-client>=2.100.0",
    ]
    
    for dep in dependencias:
        print(f"  • {dep}")
    
    print("\nExecutando: pip install -r requirements.txt\n")
    
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "-r", str(PROJECT_ROOT / "requirements.txt")]
        )
        print("\n✅ Todas as dependências instaladas!")
        return True
    except subprocess.CalledProcessError:
        print("\n❌ Erro durante instalação")
        return False

def main():
    """Função principal"""
    
    print("""
╔════════════════════════════════════════════════════════════════════╗
║                   GERENCIADOR DE DEPENDÊNCIAS                     ║
║              Python-Gemini + Google Calendar                      ║
╚════════════════════════════════════════════════════════════════════╝
    """)
    
    while True:
        print("""
1. Verificar e instalar dependências faltantes
2. Instalar TODAS as dependências (recomendado)
3. Apenas verificar (sem instalar)
4. Sair
        """)
        
        escolha = input("Escolha uma opção (1-4): ").strip()
        
        if escolha == "1":
            if verificar_e_instalar_dependencias():
                print("\n✅ Pronto! Agora você pode usar as integrações.")
                print("   Execute: python test_integracao.py")
                input("\nPressione ENTER para continuar...")
            else:
                input("\nPressione ENTER para continuar...")
        
        elif escolha == "2":
            if opcao_instalacao_rapida():
                print("\n✅ Pronto! Todas as dependências foram instaladas.")
                print("   Execute: python test_integracao.py")
                input("\nPressione ENTER para continuar...")
            else:
                input("\nPressione ENTER para continuar...")
        
        elif escolha == "3":
            verificar_e_instalar_dependencias()
            input("\nPressione ENTER para continuar...")
        
        elif escolha == "4":
            print("\n👋 Até logo!\n")
            break
        
        else:
            print("\n❌ Opção inválida!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Até logo!\n")
        sys.exit(0)
