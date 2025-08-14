#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WiFiHack - Outil de hacking WiFi ultra-avancé
Version: 3.0 - Plus puissant que Wifite avec automatisation complète
"""

import os
import sys
import time
import signal
import argparse
from datetime import datetime
from colorama import init, Fore, Back, Style

# Initialiser colorama
init(autoreset=True)

# Import des modules
from modules.wifi_scanner import WiFiScanner
from modules.advanced_scanner import AdvancedScanner
from modules.wifi_attacker import WiFiAttacker
from modules.wifi_cracker import WiFiCracker
from modules.auto_attacker import AutoAttacker
from modules.wordlist_manager import WordlistManager
from modules.logger import WiFiLogger
from modules.validator import WiFiValidator
from modules.progress_bar import ProgressBar, Spinner, StatusDisplay
from modules.report_generator import ReportGenerator
from modules.config_manager import ConfigManager

class WiFiHack:
    """Application principale de hacking WiFi ultra-avancée"""

    def __init__(self):
        # Initialiser la configuration
        self.config_manager = ConfigManager()
        
        # Initialiser les modules
        self.scanner = WiFiScanner()
        self.advanced_scanner = AdvancedScanner()
        self.attacker = None
        self.cracker = None
        self.auto_attacker = None
        self.wordlist_manager = WordlistManager()
        
        # Initialiser le logger
        log_level = self.config_manager.get_log_level()
        self.logger = WiFiLogger(log_level=log_level)
        
        # Initialiser le validateur
        self.validator = WiFiValidator()
        
        # Initialiser le générateur de rapports
        self.report_generator = ReportGenerator()
        
        # Variables d'état
        self.selected_network = None
        self.selected_interface = None
        self.capture_file = None
        self.auto_mode = False
        self.results = {}
        self.session_start_time = time.time()
        
        # Interface utilisateur
        self.progress_bar = None
        self.spinner = None
        self.status_display = StatusDisplay()
        
        # Gestion des signaux pour un arrêt propre
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
        
        # Log du démarrage
        self.logger.log_info("WiFiHack v3.0 démarré")

    def signal_handler(self, signum, frame):
        """Gestionnaire de signaux pour arrêt propre"""
        print(f"\n{Fore.YELLOW}⚠️  Arrêt en cours...{Style.RESET_ALL}")
        self.cleanup()
        sys.exit(0)

    def cleanup(self):
        """Nettoyage avant arrêt"""
        self.logger.log_info("Nettoyage en cours...")
        
        # Arrêter les barres de progression
        if self.progress_bar:
            self.progress_bar.stop()
        if self.spinner:
            self.spinner.stop()
        
        # Arrêter les modules
        if self.scanner:
            self.scanner.stop_monitor_mode()
        if self.advanced_scanner:
            self.advanced_scanner.stop_monitor_mode()
        if self.attacker:
            self.attacker.stop_all_attacks()
        if self.cracker:
            self.cracker.stop_cracking()
        if self.auto_attacker:
            self.auto_attacker.stop_all_attacks()
        
        # Générer le rapport final
        self._generate_final_report()
        
        # Log de fin de session
        session_duration = time.time() - self.session_start_time
        self.logger.log_info(f"Session terminée - Durée: {session_duration:.1f} secondes")
        self.logger.log_session_end()

    def show_banner(self):
        """Afficher la bannière"""
        banner = f"""
{Fore.CYAN}
╔══════════════════════════════════════════════════════════════╗
║                    WiFiHack v3.0                             ║
║              Outil de Hacking WiFi Ultra-Avancé             ║
║                    Plus puissant que Wifite                 ║
║                    Mode Automatique Intégré                 ║
╚══════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
        print(banner)

    def show_help(self):
        """Afficher l'aide"""
        help_text = f"""
{Fore.GREEN}🔧 WiFiHack v3.0 - Aide{Style.RESET_ALL}
{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}

{Fore.YELLOW}Usage:{Style.RESET_ALL}
    python3 wifihack.py [OPTIONS]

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
    python3 wifihack.py --auto                    # Mode automatique complet
    python3 wifihack.py --scan --duration 60      # Scan de 60 secondes
    python3 wifihack.py --attack --target AA:BB:CC:DD:EE:FF
    python3 wifihack.py --crack --wordlist /path/to/wordlist.txt
    python3 wifihack.py --export results.json     # Exporter les résultats

{Fore.YELLOW}Fonctionnalités:{Style.RESET_ALL}
    🔍 Scan avancé avec détection de vulnérabilités
    ⚔️  Attaques automatiques (WEP, WPA, WPS, Pixie Dust)
    🔓 Cracking multi-méthodes avec wordlists intelligentes
    📚 Gestion avancée des wordlists
    🎯 Mode automatique comme Wifite
    📊 Analyse détaillée des réseaux et clients
    📁 Export des résultats en JSON

{Fore.RED}⚠️  ATTENTION: Utilisez cet outil de manière éthique et responsable !{Style.RESET_ALL}
"""
        print(help_text)

    def show_main_menu(self):
        """Afficher le menu principal"""
        # Afficher le statut actuel
        self._show_current_status()
        
        menu = f"""
{Fore.GREEN}🔧 MENU PRINCIPAL{Style.RESET_ALL}
{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}

{Fore.YELLOW}1.{Style.RESET_ALL} 📡 Scanner les réseaux WiFi (Avancé)
{Fore.YELLOW}2.{Style.RESET_ALL} ⚔️  Attaques WiFi
{Fore.YELLOW}3.{Style.RESET_ALL} 🔓 Cracking WiFi
{Fore.YELLOW}4.{Style.RESET_ALL} 📚 Gestion des Wordlists
{Fore.YELLOW}5.{Style.RESET_ALL} 🤖 Mode Automatique (Comme Wifite)
{Fore.YELLOW}6.{Style.RESET_ALL} 📊 Analyse Avancée
{Fore.YELLOW}7.{Style.RESET_ALL} ⚙️  Configuration
{Fore.YELLOW}8.{Style.RESET_ALL} 📁 Export des Résultats
{Fore.YELLOW}9.{Style.RESET_ALL} 📋 Générer Rapport Complet
{Fore.YELLOW}0.{Style.RESET_ALL} 🚪 Quitter

{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}
"""
        print(menu)

    def show_scan_menu(self):
        """Menu de scan WiFi"""
        menu = f"""
{Fore.GREEN}📡 SCAN WIFI AVANCÉ{Style.RESET_ALL}
{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}

{Fore.YELLOW}1.{Style.RESET_ALL} 🔍 Scanner les interfaces WiFi
{Fore.YELLOW}2.{Style.RESET_ALL} 📡 Scanner les réseaux (Basique)
{Fore.YELLOW}3.{Style.RESET_ALL} 🔬 Scanner les réseaux (Avancé)
{Fore.YELLOW}4.{Style.RESET_ALL} 📋 Lister les réseaux trouvés
{Fore.YELLOW}5.{Style.RESET_ALL} 🎯 Sélectionner un réseau
{Fore.YELLOW}6.{Style.RESET_ALL} 👥 Analyser les clients
{Fore.YELLOW}7.{Style.RESET_ALL} 🔍 Analyser les vulnérabilités
{Fore.YELLOW}0.{Style.RESET_ALL} 🔙 Retour

{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}
"""
        print(menu)

    def show_attack_menu(self):
        """Menu d'attaques"""
        menu = f"""
{Fore.GREEN}⚔️ ATTAQUES WIFI{Style.RESET_ALL}
{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}

{Fore.YELLOW}1.{Style.RESET_ALL} 💥 Attaque de déauthentification
{Fore.YELLOW}2.{Style.RESET_ALL} 🎭 Attaque d'authentification factice
{Fore.YELLOW}3.{Style.RESET_ALL} 🔄 Attaque ARP replay
{Fore.YELLOW}4.{Style.RESET_ALL} 🔪 Attaque ChopChop
{Fore.YELLOW}5.{Style.RESET_ALL} 🧩 Attaque de fragmentation
{Fore.YELLOW}6.{Style.RESET_ALL} 🎯 Attaque interactive
{Fore.YELLOW}7.{Style.RESET_ALL} 📡 Capturer des paquets
{Fore.YELLOW}8.{Style.RESET_ALL} 🤖 Attaque automatique complète
{Fore.YELLOW}9.{Style.RESET_ALL} ⏹️ Arrêter toutes les attaques
{Fore.YELLOW}0.{Style.RESET_ALL} 🔙 Retour

{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}
"""
        print(menu)

    def show_crack_menu(self):
        """Menu de cracking"""
        menu = f"""
{Fore.GREEN}🔓 CRACKING WIFI{Style.RESET_ALL}
{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}

{Fore.YELLOW}1.{Style.RESET_ALL} 🔓 Cracker WEP
{Fore.YELLOW}2.{Style.RESET_ALL} 🔓 Cracker WPA/WPA2
{Fore.YELLOW}3.{Style.RESET_ALL} 🔓 Cracker WPS
{Fore.YELLOW}4.{Style.RESET_ALL} 🔓 Attaque Pixie Dust
{Fore.YELLOW}5.{Style.RESET_ALL} 🤝 Cracker un handshake
{Fore.YELLOW}6.{Style.RESET_ALL} 📡 Extraire un handshake
{Fore.YELLOW}7.{Style.RESET_ALL} 🔄 Convertir un fichier de capture
{Fore.YELLOW}8.{Style.RESET_ALL} 🤖 Cracking automatique multi-méthodes
{Fore.YELLOW}9.{Style.RESET_ALL} ⏹️ Arrêter le cracking
{Fore.YELLOW}0.{Style.RESET_ALL} 🔙 Retour

{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}
"""
        print(menu)

    def show_auto_menu(self):
        """Menu du mode automatique"""
        menu = f"""
{Fore.GREEN}🤖 MODE AUTOMATIQUE (Comme Wifite){Style.RESET_ALL}
{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}

{Fore.YELLOW}1.{Style.RESET_ALL} 🎯 Attaque automatique d'un réseau
{Fore.YELLOW}2.{Style.RESET_ALL} 🔄 Attaque automatique de tous les réseaux
{Fore.YELLOW}3.{Style.RESET_ALL} 🎯 Attaque ciblée par type de chiffrement
{Fore.YELLOW}4.{Style.RESET_ALL} 📊 Statistiques des attaques
{Fore.YELLOW}5.{Style.RESET_ALL} 📁 Exporter les résultats
{Fore.YELLOW}0.{Style.RESET_ALL} 🔙 Retour

{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}
"""
        print(menu)

    def scan_interfaces(self):
        """Scanner les interfaces WiFi"""
        print(f"{Fore.CYAN}🔍 Scan des interfaces WiFi...{Style.RESET_ALL}")

        interfaces = self.advanced_scanner.get_interfaces()

        if not interfaces:
            print(f"{Fore.RED}❌ Aucune interface WiFi trouvée{Style.RESET_ALL}")
            return

        print(f"\n{Fore.GREEN}📡 Interfaces WiFi trouvées:{Style.RESET_ALL}")
        for i, interface in enumerate(interfaces, 1):
            print(f"  {i}. {interface}")

        try:
            choice = int(input(f"\n{Fore.YELLOW}🎯 Sélectionner une interface (1-{len(interfaces)}): {Style.RESET_ALL}"))
            if 1 <= choice <= len(interfaces):
                self.selected_interface = interfaces[choice - 1]
                self.scanner.set_interface(self.selected_interface)
                self.advanced_scanner.set_interface(self.selected_interface)
                print(f"{Fore.GREEN}✅ Interface sélectionnée: {self.selected_interface}{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}❌ Choix invalide{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}❌ Entrée invalide{Style.RESET_ALL}")

    def scan_networks_basic(self):
        """Scanner les réseaux WiFi (basique)"""
        if not self.selected_interface:
            print(f"{Fore.RED}❌ Aucune interface sélectionnée{Style.RESET_ALL}")
            return

        print(f"{Fore.CYAN}📡 Activation du mode monitor...{Style.RESET_ALL}")
        if not self.scanner.start_monitor_mode():
            print(f"{Fore.RED}❌ Impossible d'activer le mode monitor{Style.RESET_ALL}")
            return

        duration = input(f"{Fore.YELLOW}⏱️ Durée du scan (secondes, défaut: 30): {Style.RESET_ALL}")
        try:
            duration = int(duration) if duration else 30
        except ValueError:
            duration = 30

        networks = self.scanner.scan_networks(duration)

        if networks:
            print(f"{Fore.GREEN}✅ {len(networks)} réseaux trouvés{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}⚠️ Aucun réseau trouvé{Style.RESET_ALL}")

    def scan_networks_advanced(self):
        """Scanner les réseaux WiFi (avancé)"""
        if not self.selected_interface:
            print(f"{Fore.RED}❌ Aucune interface sélectionnée{Style.RESET_ALL}")
            return

        print(f"{Fore.CYAN}📡 Activation du mode monitor...{Style.RESET_ALL}")
        if not self.advanced_scanner.start_monitor_mode():
            print(f"{Fore.RED}❌ Impossible d'activer le mode monitor{Style.RESET_ALL}")
            return

        duration = input(f"{Fore.YELLOW}⏱️ Durée du scan (secondes, défaut: 30): {Style.RESET_ALL}")
        try:
            duration = int(duration) if duration else 30
        except ValueError:
            duration = 30

        networks = self.advanced_scanner.scan_networks_advanced(duration)

        if networks:
            print(f"{Fore.GREEN}✅ {len(networks)} réseaux trouvés avec analyse avancée{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}⚠️ Aucun réseau trouvé{Style.RESET_ALL}")

    def list_networks(self):
        """Lister les réseaux trouvés"""
        if self.advanced_scanner.networks:
            self.advanced_scanner.list_networks_advanced()
        elif self.scanner.networks:
            self.scanner.list_networks()
        else:
            print(f"{Fore.RED}❌ Aucun réseau disponible{Style.RESET_ALL}")

    def select_network(self):
        """Sélectionner un réseau"""
        networks = self.advanced_scanner.networks or self.scanner.networks
        
        if not networks:
            print(f"{Fore.RED}❌ Aucun réseau disponible{Style.RESET_ALL}")
            return

        print(f"\n{Fore.GREEN}🎯 Sélection d'un réseau:{Style.RESET_ALL}")
        for i, network in enumerate(networks, 1):
            essid = network['essid'] if network['essid'] else 'Hidden'
            bssid = network['bssid']
            encryption = network.get('encryption', 'Unknown')
            print(f"  {i}. {essid} ({bssid}) - {encryption}")

        try:
            choice = int(input(f"\n{Fore.YELLOW}🎯 Sélectionner un réseau (1-{len(networks)}): {Style.RESET_ALL}"))
            if 1 <= choice <= len(networks):
                self.selected_network = networks[choice - 1]
                print(f"{Fore.GREEN}✅ Réseau sélectionné: {self.selected_network['essid']}{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}❌ Choix invalide{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}❌ Entrée invalide{Style.RESET_ALL}")

    def analyze_clients(self):
        """Analyser les clients connectés"""
        if not self.selected_network:
            print(f"{Fore.RED}❌ Aucun réseau sélectionné{Style.RESET_ALL}")
            return

        if not self.attacker:
            self.attacker = WiFiAttacker(self.selected_interface)

        clients = self.attacker.get_clients(self.selected_network['bssid'])
        self.attacker.list_clients(clients)

    def start_auto_attack(self):
        """Démarrer une attaque automatique"""
        if not self.selected_network:
            print(f"{Fore.RED}❌ Aucun réseau sélectionné{Style.RESET_ALL}")
            return

        if not self.auto_attacker:
            self.auto_attacker = AutoAttacker(self.selected_interface)

        print(f"{Fore.CYAN}🤖 Démarrage de l'attaque automatique...{Style.RESET_ALL}")
        success = self.auto_attacker.auto_attack_network(self.selected_network)

        if success:
            results = self.auto_attacker.get_results()
            self.results.update(results)
            print(f"{Fore.GREEN}✅ Attaque automatique réussie!{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}⚠️ Attaque automatique échouée{Style.RESET_ALL}")

    def auto_attack_all_networks(self):
        """Attaque automatique de tous les réseaux"""
        networks = self.advanced_scanner.networks or self.scanner.networks
        
        if not networks:
            print(f"{Fore.RED}❌ Aucun réseau disponible{Style.RESET_ALL}")
            return

        if not self.auto_attacker:
            self.auto_attacker = AutoAttacker(self.selected_interface)

        print(f"{Fore.CYAN}🤖 Attaque automatique de tous les réseaux...{Style.RESET_ALL}")
        
        successful_attacks = 0
        for i, network in enumerate(networks, 1):
            print(f"\n{Fore.YELLOW}🎯 Attaque {i}/{len(networks)}: {network['essid']}{Style.RESET_ALL}")
            
            success = self.auto_attacker.auto_attack_network(network)
            if success:
                successful_attacks += 1
                results = self.auto_attacker.get_results()
                self.results.update(results)

        print(f"\n{Fore.GREEN}✅ Attaques terminées: {successful_attacks}/{len(networks)} réussies{Style.RESET_ALL}")

    def export_results(self, filename=None):
        """Exporter les résultats"""
        if not filename:
            filename = input(f"{Fore.YELLOW}📁 Nom du fichier d'export: {Style.RESET_ALL}")

        try:
            # Combiner tous les résultats
            all_results = {
                'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
                'interface': self.selected_interface,
                'selected_network': self.selected_network,
                'attack_results': self.results,
                'networks_found': len(self.advanced_scanner.networks or self.scanner.networks)
            }

            import json
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(all_results, f, indent=2, ensure_ascii=False)

            print(f"{Fore.GREEN}✅ Résultats exportés vers {filename}{Style.RESET_ALL}")

        except Exception as e:
            print(f"{Fore.RED}❌ Erreur lors de l'export: {e}{Style.RESET_ALL}")

    def run_interactive(self):
        """Exécuter l'application en mode interactif"""
        self.show_banner()

        while True:
            self.show_main_menu()

            try:
                choice = input(f"{Fore.YELLOW}🎯 Votre choix: {Style.RESET_ALL}")

                if choice == '1':
                    self.scan_menu()
                elif choice == '2':
                    self.attack_menu()
                elif choice == '3':
                    self.crack_menu()
                elif choice == '4':
                    self.wordlist_menu()
                elif choice == '5':
                    self.auto_menu()
                elif choice == '6':
                    self.analysis_menu()
                elif choice == '7':
                    self.config_menu()
                elif choice == '8':
                    self.export_results()
                elif choice == '0':
                    print(f"{Fore.GREEN}👋 Au revoir!{Style.RESET_ALL}")
                    self.cleanup()
                    break
                else:
                    print(f"{Fore.RED}❌ Choix invalide{Style.RESET_ALL}")

            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}⚠️ Arrêt demandé par l'utilisateur{Style.RESET_ALL}")
                self.cleanup()
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Erreur: {e}{Style.RESET_ALL}")

    def scan_menu(self):
        """Menu de scan"""
        while True:
            self.show_scan_menu()

            try:
                choice = input(f"{Fore.YELLOW}🎯 Votre choix: {Style.RESET_ALL}")

                if choice == '1':
                    self.scan_interfaces()
                elif choice == '2':
                    self.scan_networks_basic()
                elif choice == '3':
                    self.scan_networks_advanced()
                elif choice == '4':
                    self.list_networks()
                elif choice == '5':
                    self.select_network()
                elif choice == '6':
                    self.analyze_clients()
                elif choice == '7':
                    print(f"{Fore.YELLOW}⚠️ Analyse des vulnérabilités intégrée dans le scan avancé{Style.RESET_ALL}")
                elif choice == '0':
                    break
                else:
                    print(f"{Fore.RED}❌ Choix invalide{Style.RESET_ALL}")

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Erreur: {e}{Style.RESET_ALL}")

    def attack_menu(self):
        """Menu d'attaques"""
        while True:
            self.show_attack_menu()

            try:
                choice = input(f"{Fore.YELLOW}🎯 Votre choix: {Style.RESET_ALL}")

                if choice == '1':
                    self.start_deauth_attack()
                elif choice == '7':
                    self.start_capture()
                elif choice == '8':
                    self.start_auto_attack()
                elif choice == '9':
                    if self.attacker:
                        self.attacker.stop_all_attacks()
                    print(f"{Fore.GREEN}✅ Toutes les attaques arrêtées{Style.RESET_ALL}")
                elif choice == '0':
                    break
                else:
                    print(f"{Fore.YELLOW}⚠️ Fonctionnalité en cours de développement{Style.RESET_ALL}")

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Erreur: {e}{Style.RESET_ALL}")

    def crack_menu(self):
        """Menu de cracking"""
        while True:
            self.show_crack_menu()

            try:
                choice = input(f"{Fore.YELLOW}🎯 Votre choix: {Style.RESET_ALL}")

                if choice == '2':
                    self.crack_wpa()
                elif choice == '8':
                    self.start_auto_attack()
                elif choice == '9':
                    if self.cracker:
                        self.cracker.stop_cracking()
                    print(f"{Fore.GREEN}✅ Cracking arrêté{Style.RESET_ALL}")
                elif choice == '0':
                    break
                else:
                    print(f"{Fore.YELLOW}⚠️ Fonctionnalité en cours de développement{Style.RESET_ALL}")

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Erreur: {e}{Style.RESET_ALL}")

    def auto_menu(self):
        """Menu du mode automatique"""
        while True:
            self.show_auto_menu()

            try:
                choice = input(f"{Fore.YELLOW}🎯 Votre choix: {Style.RESET_ALL}")

                if choice == '1':
                    self.start_auto_attack()
                elif choice == '2':
                    self.auto_attack_all_networks()
                elif choice == '3':
                    print(f"{Fore.YELLOW}⚠️ Fonctionnalité en cours de développement{Style.RESET_ALL}")
                elif choice == '4':
                    print(f"{Fore.CYAN}📊 Résultats des attaques: {self.results}{Style.RESET_ALL}")
                elif choice == '5':
                    self.export_results()
                elif choice == '0':
                    break
                else:
                    print(f"{Fore.RED}❌ Choix invalide{Style.RESET_ALL}")

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Erreur: {e}{Style.RESET_ALL}")

    def wordlist_menu(self):
        """Menu de gestion des wordlists"""
        while True:
            self.wordlist_manager.show_menu()

            try:
                choice = input(f"{Fore.YELLOW}🎯 Votre choix: {Style.RESET_ALL}")

                if choice == '1':
                    self.wordlist_manager.list_wordlists()
                elif choice == '0':
                    break
                else:
                    print(f"{Fore.YELLOW}⚠️ Fonctionnalité en cours de développement{Style.RESET_ALL}")

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Erreur: {e}{Style.RESET_ALL}")

    def analysis_menu(self):
        """Menu d'analyse avancée"""
        print(f"{Fore.YELLOW}⚠️ Menu d'analyse avancée en cours de développement{Style.RESET_ALL}")

    def config_menu(self):
        """Menu de configuration"""
        print(f"{Fore.YELLOW}⚠️ Menu de configuration en cours de développement{Style.RESET_ALL}")

    def start_deauth_attack(self):
        """Démarrer une attaque de déauthentification"""
        if not self.selected_network:
            print(f"{Fore.RED}❌ Aucun réseau sélectionné{Style.RESET_ALL}")
            return

        if not self.attacker:
            self.attacker = WiFiAttacker(self.selected_interface)

        duration = input(f"{Fore.YELLOW}⏱️ Durée de l'attaque (secondes, défaut: 30): {Style.RESET_ALL}")
        try:
            duration = int(duration) if duration else 30
        except ValueError:
            duration = 30

        # Démarrer l'attaque dans un thread séparé
        import threading
        attack_thread = threading.Thread(
            target=self.attacker.deauth_attack,
            args=(self.selected_network['bssid'], None, duration)
        )
        attack_thread.daemon = True
        attack_thread.start()

        print(f"{Fore.GREEN}✅ Attaque de déauthentification démarrée{Style.RESET_ALL}")

    def start_capture(self):
        """Démarrer la capture de paquets"""
        if not self.selected_network:
            print(f"{Fore.RED}❌ Aucun réseau sélectionné{Style.RESET_ALL}")
            return

        if not self.attacker:
            self.attacker = WiFiAttacker(self.selected_interface)

        self.capture_file = f"/tmp/capture_{self.selected_network['bssid'].replace(':', '')}"

        process = self.attacker.start_capture(
            self.selected_network['bssid'],
            self.selected_network['channel'],
            self.capture_file
        )

        if process:
            print(f"{Fore.GREEN}✅ Capture démarrée: {self.capture_file}{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}❌ Erreur lors du démarrage de la capture{Style.RESET_ALL}")

    def crack_wpa(self):
        """Cracker un réseau WPA/WPA2"""
        if not self.capture_file or not os.path.exists(self.capture_file):
            print(f"{Fore.RED}❌ Aucun fichier de capture disponible{Style.RESET_ALL}")
            self.logger.log_error("Aucun fichier de capture disponible")
            return

        if not self.cracker:
            self.cracker = WiFiCracker(self.selected_interface)

        # Sélectionner une wordlist
        wordlists = self.wordlist_manager.get_available_wordlists()
        if not wordlists:
            print(f"{Fore.RED}❌ Aucune wordlist disponible{Style.RESET_ALL}")
            self.logger.log_error("Aucune wordlist disponible")
            return

        print(f"\n{Fore.GREEN}📚 Sélection d'une wordlist:{Style.RESET_ALL}")
        for i, wordlist in enumerate(wordlists[:10], 1):  # Afficher les 10 premières
            name = os.path.basename(wordlist)
            print(f"  {i}. {name}")

        try:
            choice = int(input(f"\n{Fore.YELLOW}🎯 Sélectionner une wordlist (1-{min(10, len(wordlists))}): {Style.RESET_ALL}"))
            if 1 <= choice <= min(10, len(wordlists)):
                selected_wordlist = wordlists[choice - 1]

                # Valider la wordlist
                is_valid, message = self.validator.validate_wordlist(selected_wordlist)
                if not is_valid:
                    print(f"{Fore.RED}❌ {message}{Style.RESET_ALL}")
                    return

                # Démarrer le cracking avec barre de progression
                essid = self.selected_network['essid'] if self.selected_network else None
                
                self.logger.log_cracking_start(
                    self.selected_network['bssid'] if self.selected_network else "Unknown",
                    "WPA/WPA2",
                    selected_wordlist
                )
                
                # Créer une barre de progression pour le cracking
                self.progress_bar = ProgressBar(total=100, title="Cracking WPA/WPA2")
                self.progress_bar.start()
                
                # Simuler la progression (dans un vrai cas, cela viendrait du processus de cracking)
                import threading
                def update_progress():
                    for i in range(101):
                        time.sleep(0.1)
                        self.progress_bar.update(i)
                        if i >= 100:
                            break
                
                progress_thread = threading.Thread(target=update_progress)
                progress_thread.daemon = True
                progress_thread.start()
                
                # Démarrer le cracking
                success = self.cracker.crack_wpa(self.capture_file, selected_wordlist, essid)
                
                # Arrêter la barre de progression
                if success:
                    self.progress_bar.finish()
                    print(f"{Fore.GREEN}✅ Cracking réussi!{Style.RESET_ALL}")
                    self.logger.log_cracking_success(
                        self.selected_network['bssid'] if self.selected_network else "Unknown",
                        "Mot de passe trouvé"
                    )
                    
                    # Ajouter au rapport
                    self.report_generator.add_cracking_result(
                        self.selected_network['bssid'] if self.selected_network else "Unknown",
                        "WPA/WPA2",
                        True,
                        "Mot de passe trouvé"
                    )
                else:
                    self.progress_bar.stop()
                    print(f"{Fore.YELLOW}⚠️ Cracking échoué{Style.RESET_ALL}")
                    self.logger.log_cracking_failed(
                        self.selected_network['bssid'] if self.selected_network else "Unknown",
                        "Mot de passe non trouvé"
                    )
                    
                    # Ajouter au rapport
                    self.report_generator.add_cracking_result(
                        self.selected_network['bssid'] if self.selected_network else "Unknown",
                        "WPA/WPA2",
                        False,
                        None,
                        {"reason": "Mot de passe non trouvé"}
                    )
            else:
                print(f"{Fore.RED}❌ Choix invalide{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}❌ Entrée invalide{Style.RESET_ALL}")

    def _show_current_status(self):
        """Afficher le statut actuel"""
        print(f"\n{Fore.CYAN}📊 STATUT ACTUEL{Style.RESET_ALL}")
        print("-" * 40)
        
        # Interface
        interface_status = self.selected_interface if self.selected_interface else "Non sélectionnée"
        print(f"📡 Interface: {interface_status}")
        
        # Réseau sélectionné
        network_status = "Non sélectionné"
        if self.selected_network:
            essid = self.selected_network.get('essid', 'Hidden')
            bssid = self.selected_network.get('bssid', 'N/A')
            network_status = f"{essid} ({bssid})"
        print(f"🎯 Réseau: {network_status}")
        
        # Fichier de capture
        capture_status = "Non disponible"
        if self.capture_file and os.path.exists(self.capture_file):
            capture_status = os.path.basename(self.capture_file)
        print(f"📁 Capture: {capture_status}")
        
        # Résultats
        results_count = len(self.results)
        print(f"📊 Résultats: {results_count} entrées")
        
        print("-" * 40)
    
    def _generate_final_report(self):
        """Générer le rapport final"""
        try:
            # Ajouter les résultats de scan
            networks = self.advanced_scanner.networks or self.scanner.networks
            if networks:
                self.report_generator.add_scan_result(networks)
            
            # Générer tous les types de rapports
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            reports = self.report_generator.generate_all_reports(f"wifihack_session_{timestamp}")
            
            print(f"\n{Fore.GREEN}📋 Rapports générés:{Style.RESET_ALL}")
            for report_type, filepath in reports.items():
                if filepath:
                    print(f"  • {report_type.upper()}: {filepath}")
            
            self.logger.log_export("Rapports de session", "Tous formats")
            
        except Exception as e:
            self.logger.log_error(f"Erreur lors de la génération du rapport final: {e}")
    
    def generate_complete_report(self):
        """Générer un rapport complet"""
        print(f"\n{Fore.CYAN}📋 Génération d'un rapport complet...{Style.RESET_ALL}")
        
        # Ajouter les résultats de scan
        networks = self.advanced_scanner.networks or self.scanner.networks
        if networks:
            self.report_generator.add_scan_result(networks)
        
        # Générer les rapports
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        reports = self.report_generator.generate_all_reports(f"wifihack_complete_{timestamp}")
        
        print(f"\n{Fore.GREEN}✅ Rapports générés:{Style.RESET_ALL}")
        for report_type, filepath in reports.items():
            if filepath:
                print(f"  • {report_type.upper()}: {filepath}")
        
        self.logger.log_export("Rapport complet", "Tous formats")
    
    def config_menu(self):
        """Menu de configuration"""
        while True:
            print(f"\n{Fore.GREEN}⚙️  CONFIGURATION{Style.RESET_ALL}")
            print(f"{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}")
            
            print(f"{Fore.YELLOW}1.{Style.RESET_ALL} 📋 Afficher la configuration actuelle")
            print(f"{Fore.YELLOW}2.{Style.RESET_ALL} ✏️  Éditer la configuration")
            print(f"{Fore.YELLOW}3.{Style.RESET_ALL} 🔄 Réinitialiser aux valeurs par défaut")
            print(f"{Fore.YELLOW}4.{Style.RESET_ALL} ✅ Valider la configuration")
            print(f"{Fore.YELLOW}0.{Style.RESET_ALL} 🔙 Retour")
            
            try:
                choice = input(f"\n{Fore.YELLOW}🎯 Votre choix: {Style.RESET_ALL}")
                
                if choice == '1':
                    self.config_manager.show_config()
                elif choice == '2':
                    self.config_manager.edit_config_interactive()
                elif choice == '3':
                    self.config_manager.reset_to_defaults()
                elif choice == '4':
                    self.config_manager.validate_config()
                elif choice == '0':
                    break
                else:
                    print(f"{Fore.RED}❌ Choix invalide{Style.RESET_ALL}")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Erreur: {e}{Style.RESET_ALL}")
    
    def analysis_menu(self):
        """Menu d'analyse avancée"""
        while True:
            print(f"\n{Fore.GREEN}📊 ANALYSE AVANCÉE{Style.RESET_ALL}")
            print(f"{Fore.CYAN}══════════════════════════════════════════════════════════════{Style.RESET_ALL}")
            
            print(f"{Fore.YELLOW}1.{Style.RESET_ALL} 📈 Statistiques des réseaux")
            print(f"{Fore.YELLOW}2.{Style.RESET_ALL} 🔍 Analyse de vulnérabilités")
            print(f"{Fore.YELLOW}3.{Style.RESET_ALL} 📊 Analyse des signaux")
            print(f"{Fore.YELLOW}4.{Style.RESET_ALL} 🏭 Analyse des fabricants")
            print(f"{Fore.YELLOW}5.{Style.RESET_ALL} 📋 Rapport de sécurité")
            print(f"{Fore.YELLOW}0.{Style.RESET_ALL} 🔙 Retour")
            
            try:
                choice = input(f"\n{Fore.YELLOW}🎯 Votre choix: {Style.RESET_ALL}")
                
                if choice == '1':
                    self._show_network_statistics()
                elif choice == '2':
                    self._show_vulnerability_analysis()
                elif choice == '3':
                    self._show_signal_analysis()
                elif choice == '4':
                    self._show_manufacturer_analysis()
                elif choice == '5':
                    self._show_security_report()
                elif choice == '0':
                    break
                else:
                    print(f"{Fore.RED}❌ Choix invalide{Style.RESET_ALL}")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Erreur: {e}{Style.RESET_ALL}")
    
    def _show_network_statistics(self):
        """Afficher les statistiques des réseaux"""
        networks = self.advanced_scanner.networks or self.scanner.networks
        
        if not networks:
            print(f"{Fore.RED}❌ Aucun réseau disponible pour l'analyse{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}📈 STATISTIQUES DES RÉSEAUX{Style.RESET_ALL}")
        print("=" * 50)
        
        # Statistiques générales
        total_networks = len(networks)
        hidden_networks = sum(1 for n in networks if not n.get('essid'))
        visible_networks = total_networks - hidden_networks
        
        print(f"📡 Total de réseaux: {total_networks}")
        print(f"👁️  Réseaux visibles: {visible_networks}")
        print(f"🙈 Réseaux cachés: {hidden_networks}")
        
        # Distribution par chiffrement
        encryption_stats = {}
        for network in networks:
            encryption = network.get('encryption', 'Unknown')
            encryption_stats[encryption] = encryption_stats.get(encryption, 0) + 1
        
        print(f"\n🔐 Distribution par chiffrement:")
        for encryption, count in encryption_stats.items():
            percentage = (count / total_networks) * 100
            print(f"  • {encryption}: {count} ({percentage:.1f}%)")
        
        # Distribution par signal
        signal_stats = {'Excellent': 0, 'Bon': 0, 'Moyen': 0, 'Faible': 0}
        for network in networks:
            signal = network.get('signal_strength', 'Unknown')
            if signal in signal_stats:
                signal_stats[signal] += 1
        
        print(f"\n📶 Distribution par signal:")
        for signal, count in signal_stats.items():
            if count > 0:
                percentage = (count / total_networks) * 100
                print(f"  • {signal}: {count} ({percentage:.1f}%)")
    
    def _show_vulnerability_analysis(self):
        """Afficher l'analyse de vulnérabilités"""
        networks = self.advanced_scanner.networks or self.scanner.networks
        
        if not networks:
            print(f"{Fore.RED}❌ Aucun réseau disponible pour l'analyse{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}🔍 ANALYSE DE VULNÉRABILITÉS{Style.RESET_ALL}")
        print("=" * 50)
        
        vulnerable_networks = []
        
        for network in networks:
            vulnerabilities = []
            
            # Vérifier le type de chiffrement
            encryption = network.get('encryption', '').lower()
            if 'wep' in encryption:
                vulnerabilities.append('WEP (Très vulnérable)')
            elif 'open' in encryption or not encryption:
                vulnerabilities.append('Réseau ouvert')
            
            # Vérifier WPS
            if 'WPS' in str(network):
                vulnerabilities.append('WPS activé')
            
            # Vérifier la puissance du signal
            signal = network.get('signal', '0')
            try:
                signal_int = int(signal)
                if signal_int > -40:
                    vulnerabilities.append('Signal très fort')
            except:
                pass
            
            if vulnerabilities:
                vulnerable_networks.append({
                    'network': network,
                    'vulnerabilities': vulnerabilities
                })
        
        if vulnerable_networks:
            print(f"⚠️  {len(vulnerable_networks)} réseaux vulnérables détectés:")
            for vuln_net in vulnerable_networks:
                network = vuln_net['network']
                vulnerabilities = vuln_net['vulnerabilities']
                
                essid = network.get('essid', 'Hidden')
                bssid = network.get('bssid', 'N/A')
                
                print(f"\n🎯 {essid} ({bssid}):")
                for vuln in vulnerabilities:
                    print(f"  • {vuln}")
        else:
            print(f"{Fore.GREEN}✅ Aucune vulnérabilité majeure détectée{Style.RESET_ALL}")
    
    def _show_signal_analysis(self):
        """Afficher l'analyse des signaux"""
        networks = self.advanced_scanner.networks or self.scanner.networks
        
        if not networks:
            print(f"{Fore.RED}❌ Aucun réseau disponible pour l'analyse{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}📊 ANALYSE DES SIGNAUX{Style.RESET_ALL}")
        print("=" * 50)
        
        # Trier par puissance de signal
        sorted_networks = sorted(networks, key=lambda x: int(x.get('signal', -100)), reverse=True)
        
        print(f"📶 Top 10 des réseaux les plus forts:")
        for i, network in enumerate(sorted_networks[:10], 1):
            essid = network.get('essid', 'Hidden')
            bssid = network.get('bssid', 'N/A')
            signal = network.get('signal', 'N/A')
            signal_strength = network.get('signal_strength', 'Unknown')
            
            print(f"{i:2d}. {essid} ({bssid}) - {signal} dBm ({signal_strength})")
    
    def _show_manufacturer_analysis(self):
        """Afficher l'analyse des fabricants"""
        networks = self.advanced_scanner.networks or self.scanner.networks
        
        if not networks:
            print(f"{Fore.RED}❌ Aucun réseau disponible pour l'analyse{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}🏭 ANALYSE DES FABRICANTS{Style.RESET_ALL}")
        print("=" * 50)
        
        manufacturer_stats = {}
        
        for network in networks:
            manufacturer = network.get('manufacturer', 'Inconnu')
            manufacturer_stats[manufacturer] = manufacturer_stats.get(manufacturer, 0) + 1
        
        print(f"📊 Distribution par fabricant:")
        for manufacturer, count in manufacturer_stats.items():
            percentage = (count / len(networks)) * 100
            print(f"  • {manufacturer}: {count} ({percentage:.1f}%)")
    
    def _show_security_report(self):
        """Afficher le rapport de sécurité"""
        networks = self.advanced_scanner.networks or self.scanner.networks
        
        if not networks:
            print(f"{Fore.RED}❌ Aucun réseau disponible pour l'analyse{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}🛡️  RAPPORT DE SÉCURITÉ{Style.RESET_ALL}")
        print("=" * 50)
        
        # Calculer le score de sécurité global
        security_score = 0
        total_networks = len(networks)
        
        for network in networks:
            encryption = network.get('encryption', '').lower()
            
            if 'wpa3' in encryption:
                security_score += 10
            elif 'wpa2' in encryption:
                security_score += 8
            elif 'wpa' in encryption:
                security_score += 6
            elif 'wep' in encryption:
                security_score += 2
            else:
                security_score += 1
        
        average_security = security_score / total_networks
        
        print(f"📊 Score de sécurité moyen: {average_security:.1f}/10")
        
        if average_security >= 8:
            print(f"{Fore.GREEN}✅ Sécurité excellente{Style.RESET_ALL}")
        elif average_security >= 6:
            print(f"{Fore.YELLOW}⚠️  Sécurité bonne{Style.RESET_ALL}")
        elif average_security >= 4:
            print(f"{Fore.RED}❌ Sécurité faible{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}🚨 Sécurité critique{Style.RESET_ALL}")
        
        # Recommandations
        print(f"\n💡 Recommandations:")
        print(f"  • Utilisez WPA3 ou WPA2 avec des mots de passe forts")
        print(f"  • Désactivez WPS si possible")
        print(f"  • Surveillez régulièrement votre réseau")
        print(f"  • Utilisez un pare-feu et un antivirus")

def main():
    """Fonction principale"""
    parser = argparse.ArgumentParser(description='WiFiHack v3.0 - Outil de hacking WiFi ultra-avancé')
    parser.add_argument('--auto', '-a', action='store_true', help='Mode automatique (comme Wifite)')
    parser.add_argument('--interface', '-i', type=str, help='Spécifier l\'interface WiFi')
    parser.add_argument('--scan', '-s', action='store_true', help='Scanner les réseaux')
    parser.add_argument('--attack', '-t', action='store_true', help='Attaquer un réseau spécifique')
    parser.add_argument('--crack', '-c', action='store_true', help='Cracker un réseau')
    parser.add_argument('--wordlist', '-w', action='store_true', help='Gérer les wordlists')
    parser.add_argument('--export', '-e', type=str, help='Exporter les résultats')
    parser.add_argument('--duration', '-d', type=int, default=30, help='Durée du scan (défaut: 30)')
    parser.add_argument('--target', '-r', type=str, help='Cibler un réseau spécifique')

    args = parser.parse_args()

    # Vérifier les privilèges root
    if os.geteuid() != 0:
        print(f"{Fore.RED}❌ Ce script nécessite les privilèges root{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}💡 Utilisez: sudo python3 wifihack.py{Style.RESET_ALL}")
        sys.exit(1)

    # Vérifier les dépendances
    required_tools = ['aircrack-ng', 'airodump-ng', 'aireplay-ng']
    missing_tools = []

    for tool in required_tools:
        if os.system(f"which {tool} > /dev/null 2>&1") != 0:
            missing_tools.append(tool)

    if missing_tools:
        print(f"{Fore.RED}❌ Outils manquants: {', '.join(missing_tools)}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}💡 Installez aircrack-ng: sudo apt install aircrack-ng{Style.RESET_ALL}")
        sys.exit(1)

    # Créer l'application
    app = WiFiHack()

    # Traiter les arguments
    # L'aide est gérée automatiquement par argparse

    if args.interface:
        app.selected_interface = args.interface
        app.scanner.set_interface(args.interface)
        app.advanced_scanner.set_interface(args.interface)

    if args.auto:
        # Mode automatique
        app.show_banner()
        print(f"{Fore.CYAN}🤖 Mode automatique activé{Style.RESET_ALL}")
        
        if not app.selected_interface:
            app.scan_interfaces()
        
        if app.selected_interface:
            app.scan_networks_advanced()
            app.auto_attack_all_networks()
            app.export_results('auto_results.json')
        return

    if args.scan:
        # Mode scan
        app.show_banner()
        if not app.selected_interface:
            app.scan_interfaces()
        if app.selected_interface:
            app.scan_networks_advanced()
        return

    if args.attack:
        # Mode attaque
        app.show_banner()
        if not app.selected_interface:
            app.scan_interfaces()
        if app.selected_interface and args.target:
            # Créer un réseau factice pour l'attaque
            fake_network = {'bssid': args.target, 'essid': 'Target', 'channel': '1'}
            app.selected_network = fake_network
            app.start_auto_attack()
        return

    if args.export:
        app.export_results(args.export)
        return

    # Mode interactif par défaut
    app.run_interactive()

if __name__ == "__main__":
    main()
