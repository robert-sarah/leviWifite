#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gestionnaire de configuration pour WiFiHack v3.0
"""

import json
import os
from colorama import Fore, Style

class ConfigManager:
    """Gestionnaire de configuration avancé"""
    
    def __init__(self, config_file="config.json"):
        self.config_file = config_file
        self.config = self.load_config()
    
    def load_config(self):
        """Charger la configuration"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                print(f"{Fore.GREEN}✅ Configuration chargée depuis {self.config_file}{Style.RESET_ALL}")
                return config
            else:
                print(f"{Fore.YELLOW}⚠️ Fichier de configuration non trouvé, utilisation des valeurs par défaut{Style.RESET_ALL}")
                return self.get_default_config()
        except Exception as e:
            print(f"{Fore.RED}❌ Erreur lors du chargement de la configuration: {e}{Style.RESET_ALL}")
            return self.get_default_config()
    
    def get_default_config(self):
        """Obtenir la configuration par défaut"""
        return {
            "version": "3.0",
            "default_settings": {
                "interface": "wlan0",
                "scan_duration": 30,
                "attack_timeout": 300,
                "wordlist_dir": "/usr/share/wordlists",
                "custom_wordlist_dir": "./wordlists",
                "capture_dir": "/tmp",
                "log_level": "INFO",
                "auto_save_results": True,
                "export_format": "json"
            },
            "attack_settings": {
                "deauth_packets": 0,
                "wps_timeout": 300,
                "pixie_dust_timeout": 60,
                "handshake_timeout": 60,
                "max_retries": 3
            },
            "wordlist_settings": {
                "default_wordlists": [
                    "/usr/share/wordlists/rockyou.txt",
                    "/usr/share/wordlists/fasttrack.txt",
                    "/usr/share/wordlists/metasploit/common_passwords.txt"
                ],
                "custom_patterns": [
                    "123456",
                    "password",
                    "admin",
                    "root",
                    "wifi",
                    "internet"
                ]
            },
            "scan_settings": {
                "min_signal_strength": -80,
                "max_networks": 100,
                "channel_hop": True,
                "save_captures": True
            },
            "ui_settings": {
                "colors": True,
                "progress_bars": True,
                "verbose_output": False,
                "show_debug": False
            }
        }
    
    def save_config(self):
        """Sauvegarder la configuration"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            print(f"{Fore.GREEN}✅ Configuration sauvegardée dans {self.config_file}{Style.RESET_ALL}")
            return True
        except Exception as e:
            print(f"{Fore.RED}❌ Erreur lors de la sauvegarde de la configuration: {e}{Style.RESET_ALL}")
            return False
    
    def get_setting(self, section, key, default=None):
        """Obtenir un paramètre de configuration"""
        try:
            return self.config[section][key]
        except KeyError:
            return default
    
    def set_setting(self, section, key, value):
        """Définir un paramètre de configuration"""
        if section not in self.config:
            self.config[section] = {}
        self.config[section][key] = value
    
    def get_interface(self):
        """Obtenir l'interface par défaut"""
        return self.get_setting("default_settings", "interface", "wlan0")
    
    def get_scan_duration(self):
        """Obtenir la durée de scan par défaut"""
        return self.get_setting("default_settings", "scan_duration", 30)
    
    def get_attack_timeout(self):
        """Obtenir le timeout d'attaque par défaut"""
        return self.get_setting("default_settings", "attack_timeout", 300)
    
    def get_wordlist_dir(self):
        """Obtenir le répertoire des wordlists"""
        return self.get_setting("default_settings", "wordlist_dir", "/usr/share/wordlists")
    
    def get_custom_wordlist_dir(self):
        """Obtenir le répertoire des wordlists personnalisées"""
        return self.get_setting("default_settings", "custom_wordlist_dir", "./wordlists")
    
    def get_capture_dir(self):
        """Obtenir le répertoire de capture"""
        return self.get_setting("default_settings", "capture_dir", "/tmp")
    
    def get_log_level(self):
        """Obtenir le niveau de log"""
        return self.get_setting("default_settings", "log_level", "INFO")
    
    def get_export_format(self):
        """Obtenir le format d'export par défaut"""
        return self.get_setting("default_settings", "export_format", "json")
    
    def get_default_wordlists(self):
        """Obtenir les wordlists par défaut"""
        return self.get_setting("wordlist_settings", "default_wordlists", [])
    
    def get_custom_patterns(self):
        """Obtenir les patterns personnalisés"""
        return self.get_setting("wordlist_settings", "custom_patterns", [])
    
    def get_ui_colors(self):
        """Obtenir si les couleurs sont activées"""
        return self.get_setting("ui_settings", "colors", True)
    
    def get_ui_progress_bars(self):
        """Obtenir si les barres de progression sont activées"""
        return self.get_setting("ui_settings", "progress_bars", True)
    
    def get_ui_verbose(self):
        """Obtenir si le mode verbose est activé"""
        return self.get_setting("ui_settings", "verbose_output", False)
    
    def get_ui_debug(self):
        """Obtenir si le mode debug est activé"""
        return self.get_setting("ui_settings", "show_debug", False)
    
    def show_config(self):
        """Afficher la configuration actuelle"""
        print(f"\n{Fore.CYAN}🔧 Configuration WiFiHack v3.0{Style.RESET_ALL}")
        print("=" * 60)
        
        for section, settings in self.config.items():
            print(f"\n{Fore.YELLOW}{section.upper()}:{Style.RESET_ALL}")
            for key, value in settings.items():
                if isinstance(value, list):
                    print(f"  {key}: {len(value)} éléments")
                elif isinstance(value, dict):
                    print(f"  {key}: {len(value)} paramètres")
                else:
                    print(f"  {key}: {value}")
    
    def edit_config_interactive(self):
        """Éditer la configuration de manière interactive"""
        print(f"\n{Fore.CYAN}🔧 Édition de la configuration{Style.RESET_ALL}")
        print("=" * 60)
        
        while True:
            print(f"\n{Fore.YELLOW}Sections disponibles:{Style.RESET_ALL}")
            sections = list(self.config.keys())
            for i, section in enumerate(sections, 1):
                print(f"  {i}. {section}")
            print(f"  0. Sauvegarder et quitter")
            
            try:
                choice = input(f"\n{Fore.YELLOW}Choisir une section (0-{len(sections)}): {Style.RESET_ALL}")
                
                if choice == '0':
                    if self.save_config():
                        print(f"{Fore.GREEN}✅ Configuration sauvegardée{Style.RESET_ALL}")
                    break
                
                choice_num = int(choice)
                if 1 <= choice_num <= len(sections):
                    self._edit_section(sections[choice_num - 1])
                else:
                    print(f"{Fore.RED}❌ Choix invalide{Style.RESET_ALL}")
                    
            except ValueError:
                print(f"{Fore.RED}❌ Entrée invalide{Style.RESET_ALL}")
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}⚠️ Édition annulée{Style.RESET_ALL}")
                break
    
    def _edit_section(self, section):
        """Éditer une section de configuration"""
        print(f"\n{Fore.CYAN}Édition de la section: {section}{Style.RESET_ALL}")
        print("-" * 40)
        
        settings = self.config[section]
        setting_keys = list(settings.keys())
        
        for i, key in enumerate(setting_keys, 1):
            current_value = settings[key]
            print(f"{i}. {key}: {current_value}")
        
        try:
            choice = input(f"\n{Fore.YELLOW}Choisir un paramètre (1-{len(setting_keys)}): {Style.RESET_ALL}")
            choice_num = int(choice)
            
            if 1 <= choice_num <= len(setting_keys):
                key = setting_keys[choice_num - 1]
                current_value = settings[key]
                
                print(f"\n{Fore.CYAN}Modification de: {key}{Style.RESET_ALL}")
                print(f"Valeur actuelle: {current_value}")
                
                new_value = input(f"{Fore.YELLOW}Nouvelle valeur: {Style.RESET_ALL}")
                
                # Convertir le type si nécessaire
                if isinstance(current_value, bool):
                    new_value = new_value.lower() in ['true', '1', 'yes', 'oui']
                elif isinstance(current_value, int):
                    new_value = int(new_value)
                elif isinstance(current_value, float):
                    new_value = float(new_value)
                
                settings[key] = new_value
                print(f"{Fore.GREEN}✅ Paramètre mis à jour{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}❌ Choix invalide{Style.RESET_ALL}")
                
        except ValueError:
            print(f"{Fore.RED}❌ Entrée invalide{Style.RESET_ALL}")
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}⚠️ Édition annulée{Style.RESET_ALL}")
    
    def reset_to_defaults(self):
        """Réinitialiser la configuration aux valeurs par défaut"""
        print(f"{Fore.YELLOW}⚠️ Réinitialisation de la configuration aux valeurs par défaut...{Style.RESET_ALL}")
        self.config = self.get_default_config()
        if self.save_config():
            print(f"{Fore.GREEN}✅ Configuration réinitialisée{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}❌ Erreur lors de la réinitialisation{Style.RESET_ALL}")
    
    def validate_config(self):
        """Valider la configuration"""
        errors = []
        
        # Vérifier les répertoires
        dirs_to_check = [
            self.get_wordlist_dir(),
            self.get_custom_wordlist_dir(),
            self.get_capture_dir()
        ]
        
        for directory in dirs_to_check:
            if not os.path.exists(directory):
                errors.append(f"Répertoire inexistant: {directory}")
        
        # Vérifier les valeurs numériques
        if self.get_scan_duration() <= 0:
            errors.append("Durée de scan doit être positive")
        
        if self.get_attack_timeout() <= 0:
            errors.append("Timeout d'attaque doit être positif")
        
        if errors:
            print(f"{Fore.RED}❌ Erreurs de configuration détectées:{Style.RESET_ALL}")
            for error in errors:
                print(f"  • {error}")
            return False
        else:
            print(f"{Fore.GREEN}✅ Configuration valide{Style.RESET_ALL}")
            return True
