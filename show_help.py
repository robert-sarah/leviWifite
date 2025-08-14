#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script d'aide pour WiFiHack v3.0
"""

from colorama import init, Fore, Style

# Initialiser colorama
init(autoreset=True)

def show_help():
    """Afficher l'aide personnalisée"""
    help_text = f"""
{Fore.CYAN}
╔══════════════════════════════════════════════════════════════╗
║                    WiFiHack v3.0                             ║
║              Outil de Hacking WiFi Ultra-Avancé             ║
║                    Plus puissant que Wifite                 ║
║                    Mode Automatique Intégré                 ║
╚══════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}

{Fore.GREEN}🔧 WiFiHack v3.0 - Aide{Style.RESET_ALL}
{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}

{Fore.YELLOW}Usage:{Style.RESET_ALL}
    sudo python3 wifihack.py [OPTIONS]

{Fore.YELLOW}Options:{Style.RESET_ALL}
    --help, -h              Afficher cette aide
    --auto, -a              Mode automatique (comme Wifite)
    --interface, -i IFACE   Spécifier l'interface WiFi
    --scan, -s              Scanner les réseaux
    --attack, -t            Attaquer un réseau spécifique
    --crack, -c             Cracker un réseau
    --wordlist, -w          Gérer les wordlists
    --export, -e FILE       Exporter les résultats
    --duration, -d SEC      Durée du scan (défaut: 30)
    --target, -r BSSID      Cibler un réseau spécifique

{Fore.YELLOW}Exemples:{Style.RESET_ALL}
    sudo python3 wifihack.py --auto                    # Mode automatique complet
    sudo python3 wifihack.py --scan --duration 60      # Scan de 60 secondes
    sudo python3 wifihack.py --attack --target AA:BB:CC:DD:EE:FF
    sudo python3 wifihack.py --crack --wordlist /path/to/wordlist.txt
    sudo python3 wifihack.py --export results.json     # Exporter les résultats

{Fore.YELLOW}Fonctionnalités:{Style.RESET_ALL}
    🔍 Scan avancé avec détection de vulnérabilités
    ⚔️  Attaques automatiques (WEP, WPA, WPS, Pixie Dust)
    🔓 Cracking multi-méthodes avec wordlists intelligentes
    📚 Gestion avancée des wordlists
    🎯 Mode automatique comme Wifite
    📊 Analyse détaillée des réseaux et clients
    📁 Export des résultats en JSON

{Fore.YELLOW}Script de lancement:{Style.RESET_ALL}
    sudo ./run.sh --auto                               # Utiliser le script de lancement

{Fore.RED}⚠️  ATTENTION: Utilisez cet outil de manière éthique et responsable !{Style.RESET_ALL}

{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}
"""
    print(help_text)

if __name__ == "__main__":
    show_help()
