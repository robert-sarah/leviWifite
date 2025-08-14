#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module de validation pour WiFiHack v3.0
"""

import re
import os
import subprocess
from colorama import Fore, Style

class WiFiValidator:
    """Validateur pour WiFiHack"""
    
    @staticmethod
    def validate_bssid(bssid):
        """Valider un BSSID (MAC address)"""
        if not bssid:
            return False, "BSSID vide"
        
        # Format: XX:XX:XX:XX:XX:XX
        bssid_pattern = re.compile(r'^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$')
        
        if not bssid_pattern.match(bssid):
            return False, "Format BSSID invalide (XX:XX:XX:XX:XX:XX)"
        
        return True, "BSSID valide"
    
    @staticmethod
    def validate_interface(interface):
        """Valider une interface WiFi"""
        if not interface:
            return False, "Interface vide"
        
        try:
            # Vérifier si l'interface existe
            result = subprocess.run(['iwconfig', interface], 
                                  capture_output=True, text=True)
            
            if result.returncode != 0:
                return False, f"Interface {interface} non trouvée"
            
            # Vérifier si c'est une interface WiFi
            if 'IEEE 802.11' not in result.stdout:
                return False, f"Interface {interface} n'est pas une interface WiFi"
            
            return True, f"Interface {interface} valide"
            
        except Exception as e:
            return False, f"Erreur lors de la validation de l'interface: {e}"
    
    @staticmethod
    def validate_channel(channel):
        """Valider un canal WiFi"""
        if not channel:
            return False, "Canal vide"
        
        try:
            channel_num = int(channel)
            if 1 <= channel_num <= 14:  # Canaux 2.4GHz
                return True, f"Canal {channel} valide (2.4GHz)"
            elif 36 <= channel_num <= 165:  # Canaux 5GHz
                return True, f"Canal {channel} valide (5GHz)"
            else:
                return False, f"Canal {channel} invalide (1-14 ou 36-165)"
        except ValueError:
            return False, "Canal doit être un nombre"
    
    @staticmethod
    def validate_essid(essid):
        """Valider un ESSID"""
        if not essid:
            return False, "ESSID vide"
        
        if len(essid) > 32:
            return False, "ESSID trop long (max 32 caractères)"
        
        # Vérifier les caractères valides
        invalid_chars = ['<', '>', '"', '|', '?', '*']
        for char in invalid_chars:
            if char in essid:
                return False, f"ESSID contient un caractère invalide: {char}"
        
        return True, "ESSID valide"
    
    @staticmethod
    def validate_wordlist(wordlist_path):
        """Valider un fichier wordlist"""
        if not wordlist_path:
            return False, "Chemin de wordlist vide"
        
        if not os.path.exists(wordlist_path):
            return False, f"Fichier wordlist non trouvé: {wordlist_path}"
        
        if not os.path.isfile(wordlist_path):
            return False, f"Le chemin n'est pas un fichier: {wordlist_path}"
        
        # Vérifier la taille du fichier
        file_size = os.path.getsize(wordlist_path)
        if file_size == 0:
            return False, "Fichier wordlist vide"
        
        if file_size > 1024 * 1024 * 1024:  # 1GB
            return False, "Fichier wordlist trop volumineux (>1GB)"
        
        return True, f"Wordlist valide ({file_size} bytes)"
    
    @staticmethod
    def validate_duration(duration):
        """Valider une durée"""
        if not duration:
            return False, "Durée vide"
        
        try:
            duration_num = int(duration)
            if duration_num <= 0:
                return False, "Durée doit être positive"
            if duration_num > 3600:  # 1 heure
                return False, "Durée trop longue (max 3600 secondes)"
            return True, f"Durée valide: {duration_num} secondes"
        except ValueError:
            return False, "Durée doit être un nombre"
    
    @staticmethod
    def validate_network_info(network_info):
        """Valider les informations d'un réseau"""
        if not network_info:
            return False, "Informations réseau vides"
        
        required_fields = ['bssid', 'channel']
        for field in required_fields:
            if field not in network_info:
                return False, f"Champ requis manquant: {field}"
        
        # Valider BSSID
        bssid_valid, bssid_msg = WiFiValidator.validate_bssid(network_info['bssid'])
        if not bssid_valid:
            return False, bssid_msg
        
        # Valider canal
        channel_valid, channel_msg = WiFiValidator.validate_channel(network_info['channel'])
        if not channel_valid:
            return False, channel_msg
        
        # Valider ESSID si présent
        if 'essid' in network_info and network_info['essid']:
            essid_valid, essid_msg = WiFiValidator.validate_essid(network_info['essid'])
            if not essid_valid:
                return False, essid_msg
        
        return True, "Informations réseau valides"
    
    @staticmethod
    def validate_file_path(file_path):
        """Valider un chemin de fichier"""
        if not file_path:
            return False, "Chemin de fichier vide"
        
        # Vérifier les caractères dangereux
        dangerous_chars = ['..', '~', '*', '?', '[', ']', '{', '}', '|', ';', '&', '$', '(', ')', '`']
        for char in dangerous_chars:
            if char in file_path:
                return False, f"Chemin contient un caractère dangereux: {char}"
        
        # Vérifier la longueur
        if len(file_path) > 255:
            return False, "Chemin trop long (max 255 caractères)"
        
        return True, "Chemin de fichier valide"
    
    @staticmethod
    def validate_encryption_type(encryption):
        """Valider un type de chiffrement"""
        if not encryption:
            return False, "Type de chiffrement vide"
        
        valid_types = ['WEP', 'WPA', 'WPA2', 'WPA3', 'OPEN', 'NONE']
        encryption_upper = encryption.upper()
        
        for valid_type in valid_types:
            if valid_type in encryption_upper:
                return True, f"Type de chiffrement valide: {encryption}"
        
        return False, f"Type de chiffrement invalide: {encryption}"
    
    @staticmethod
    def validate_signal_strength(signal):
        """Valider une puissance de signal"""
        if not signal:
            return False, "Puissance de signal vide"
        
        try:
            signal_num = int(signal)
            if signal_num < -100 or signal_num > 0:
                return False, "Puissance de signal invalide (-100 à 0 dBm)"
            return True, f"Puissance de signal valide: {signal_num} dBm"
        except ValueError:
            return False, "Puissance de signal doit être un nombre"
    
    @staticmethod
    def validate_attack_type(attack_type):
        """Valider un type d'attaque"""
        if not attack_type:
            return False, "Type d'attaque vide"
        
        valid_attacks = [
            'deauth', 'fakeauth', 'arpreplay', 'chopchop', 
            'fragment', 'interactive', 'wps', 'pixiedust',
            'wep', 'wpa', 'handshake'
        ]
        
        if attack_type.lower() in valid_attacks:
            return True, f"Type d'attaque valide: {attack_type}"
        
        return False, f"Type d'attaque invalide: {attack_type}"
    
    @staticmethod
    def validate_export_format(format_type):
        """Valider un format d'export"""
        if not format_type:
            return False, "Format d'export vide"
        
        valid_formats = ['json', 'csv', 'txt', 'xml']
        
        if format_type.lower() in valid_formats:
            return True, f"Format d'export valide: {format_type}"
        
        return False, f"Format d'export invalide: {format_type}"
    
    @staticmethod
    def print_validation_result(is_valid, message, prefix=""):
        """Afficher le résultat de validation"""
        if is_valid:
            print(f"{prefix}{Fore.GREEN}✅ {message}{Style.RESET_ALL}")
        else:
            print(f"{prefix}{Fore.RED}❌ {message}{Style.RESET_ALL}")
        
        return is_valid
