#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module de logging pour WiFiHack v3.0
"""

import logging
import os
import time
from datetime import datetime
from colorama import Fore, Style

class WiFiLogger:
    """Système de logging avancé pour WiFiHack"""
    
    def __init__(self, log_level="INFO", log_file=None):
        self.log_level = getattr(logging, log_level.upper())
        self.log_file = log_file or f"/tmp/wifihack_{int(time.time())}.log"
        
        # Configurer le logger
        self.logger = logging.getLogger('WiFiHack')
        self.logger.setLevel(self.log_level)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        # Handler pour fichier
        file_handler = logging.FileHandler(self.log_file)
        file_handler.setLevel(self.log_level)
        file_handler.setFormatter(formatter)
        
        # Handler pour console
        console_handler = logging.StreamHandler()
        console_handler.setLevel(self.log_level)
        console_handler.setFormatter(formatter)
        
        # Ajouter les handlers
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
        
        # Démarrer la session
        self.start_session()
    
    def start_session(self):
        """Démarrer une nouvelle session de logging"""
        self.logger.info("=" * 60)
        self.logger.info("WiFiHack v3.0 - Nouvelle session démarrée")
        self.logger.info(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        self.logger.info("=" * 60)
    
    def log_scan_start(self, interface, duration):
        """Logger le début d'un scan"""
        self.logger.info(f"🔍 Scan démarré - Interface: {interface}, Durée: {duration}s")
    
    def log_scan_results(self, networks_found):
        """Logger les résultats d'un scan"""
        self.logger.info(f"📡 Scan terminé - {networks_found} réseaux trouvés")
    
    def log_attack_start(self, target_bssid, attack_type):
        """Logger le début d'une attaque"""
        self.logger.info(f"⚔️ Attaque démarrée - Cible: {target_bssid}, Type: {attack_type}")
    
    def log_attack_success(self, target_bssid, attack_type, result):
        """Logger une attaque réussie"""
        self.logger.info(f"✅ Attaque réussie - Cible: {target_bssid}, Type: {attack_type}, Résultat: {result}")
    
    def log_attack_failed(self, target_bssid, attack_type, reason):
        """Logger une attaque échouée"""
        self.logger.warning(f"❌ Attaque échouée - Cible: {target_bssid}, Type: {attack_type}, Raison: {reason}")
    
    def log_cracking_start(self, target_bssid, method, wordlist):
        """Logger le début d'un cracking"""
        self.logger.info(f"🔓 Cracking démarré - Cible: {target_bssid}, Méthode: {method}, Wordlist: {wordlist}")
    
    def log_cracking_success(self, target_bssid, password):
        """Logger un cracking réussi"""
        self.logger.info(f"✅ Cracking réussi - Cible: {target_bssid}, Mot de passe: {password}")
    
    def log_cracking_failed(self, target_bssid, reason):
        """Logger un cracking échoué"""
        self.logger.warning(f"❌ Cracking échoué - Cible: {target_bssid}, Raison: {reason}")
    
    def log_error(self, error_msg, details=None):
        """Logger une erreur"""
        if details:
            self.logger.error(f"❌ Erreur: {error_msg} - Détails: {details}")
        else:
            self.logger.error(f"❌ Erreur: {error_msg}")
    
    def log_warning(self, warning_msg):
        """Logger un avertissement"""
        self.logger.warning(f"⚠️ Avertissement: {warning_msg}")
    
    def log_info(self, info_msg):
        """Logger une information"""
        self.logger.info(f"ℹ️ Info: {info_msg}")
    
    def log_debug(self, debug_msg):
        """Logger un message de debug"""
        self.logger.debug(f"🔧 Debug: {debug_msg}")
    
    def log_interface_selection(self, interface):
        """Logger la sélection d'une interface"""
        self.logger.info(f"📡 Interface sélectionnée: {interface}")
    
    def log_network_selection(self, bssid, essid):
        """Logger la sélection d'un réseau"""
        self.logger.info(f"🎯 Réseau sélectionné: {essid} ({bssid})")
    
    def log_wordlist_operation(self, operation, wordlist_name):
        """Logger une opération sur les wordlists"""
        self.logger.info(f"📚 Wordlist {operation}: {wordlist_name}")
    
    def log_export(self, filename, data_type):
        """Logger une exportation"""
        self.logger.info(f"📁 Export {data_type} vers: {filename}")
    
    def log_session_end(self):
        """Logger la fin de session"""
        self.logger.info("=" * 60)
        self.logger.info("WiFiHack v3.0 - Session terminée")
        self.logger.info(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        self.logger.info("=" * 60)
    
    def get_log_file(self):
        """Obtenir le chemin du fichier de log"""
        return self.log_file
    
    def clear_log(self):
        """Effacer le fichier de log"""
        try:
            with open(self.log_file, 'w') as f:
                f.write("")
            self.logger.info("📝 Fichier de log effacé")
        except Exception as e:
            self.logger.error(f"Impossible d'effacer le log: {e}")
    
    def export_log_summary(self, filename):
        """Exporter un résumé du log"""
        try:
            with open(self.log_file, 'r') as f:
                log_content = f.read()
            
            summary = {
                'timestamp': datetime.now().isoformat(),
                'log_file': self.log_file,
                'summary': {
                    'total_entries': len(log_content.split('\n')),
                    'errors': log_content.count('ERROR'),
                    'warnings': log_content.count('WARNING'),
                    'successes': log_content.count('✅'),
                    'failures': log_content.count('❌')
                }
            }
            
            import json
            with open(filename, 'w') as f:
                json.dump(summary, f, indent=2)
            
            self.logger.info(f"📊 Résumé du log exporté vers: {filename}")
            
        except Exception as e:
            self.logger.error(f"Impossible d'exporter le résumé: {e}")
