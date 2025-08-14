#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Scanner WiFi ultra-avancé avec détection automatique
"""

import subprocess
import time
import os
import re
import json
from threading import Thread, Lock

class AdvancedScanner:
    """Scanner WiFi ultra-avancé avec détection automatique"""
    
    def __init__(self):
        self.networks = []
        self.clients = []
        self.lock = Lock()
        self.scanning = False
        self.interface = None
        
    def get_interfaces(self):
        """Obtenir toutes les interfaces WiFi"""
        interfaces = []
        
        try:
            # Méthode 1: iwconfig
            result = subprocess.run(['iwconfig'], capture_output=True, text=True)
            for line in result.stdout.split('\n'):
                if 'IEEE 802.11' in line:
                    interface = line.split()[0]
                    interfaces.append(interface)
            
            # Méthode 2: ip link
            if not interfaces:
                result = subprocess.run(['ip', 'link'], capture_output=True, text=True)
                for line in result.stdout.split('\n'):
                    if 'wlan' in line or 'wifi' in line:
                        match = re.search(r'(\w+):', line)
                        if match:
                            interfaces.append(match.group(1))
            
            # Méthode 3: ls /sys/class/net
            if not interfaces:
                result = subprocess.run(['ls', '/sys/class/net'], capture_output=True, text=True)
                for line in result.stdout.split('\n'):
                    if 'wlan' in line or 'wifi' in line:
                        interfaces.append(line.strip())
            
            return list(set(interfaces))  # Supprimer les doublons
            
        except Exception as e:
            print(f"❌ Erreur lors de la détection des interfaces: {e}")
            return []
    
    def set_interface(self, interface):
        """Définir l'interface WiFi"""
        self.interface = interface
        
    def start_monitor_mode(self):
        """Activer le mode monitor automatiquement"""
        if not self.interface:
            print("❌ Aucune interface sélectionnée")
            return False
        
        try:
            # Arrêter l'interface
            subprocess.run(['ifconfig', self.interface, 'down'], check=True)
            
            # Activer le mode monitor
            subprocess.run(['iwconfig', self.interface, 'mode', 'monitor'], check=True)
            
            # Redémarrer l'interface
            subprocess.run(['ifconfig', self.interface, 'up'], check=True)
            
            print(f"✅ Mode monitor activé sur {self.interface}")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Erreur lors de l'activation du mode monitor: {e}")
            return False
    
    def stop_monitor_mode(self):
        """Désactiver le mode monitor"""
        if not self.interface:
            return
        
        try:
            # Arrêter l'interface
            subprocess.run(['ifconfig', self.interface, 'down'], check=True)
            
            # Activer le mode managed
            subprocess.run(['iwconfig', self.interface, 'mode', 'managed'], check=True)
            
            # Redémarrer l'interface
            subprocess.run(['ifconfig', self.interface, 'up'], check=True)
            
            print(f"✅ Mode monitor désactivé sur {self.interface}")
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Erreur lors de la désactivation du mode monitor: {e}")
    
    def scan_networks_advanced(self, duration=30):
        """Scan avancé des réseaux WiFi"""
        if not self.interface:
            print("❌ Aucune interface sélectionnée")
            return []
        
        self.scanning = True
        self.networks = []
        
        print(f"🔍 Scan avancé des réseaux WiFi pendant {duration} secondes...")
        
        # Démarrer le scan en arrière-plan
        scan_thread = Thread(target=self._scan_background_advanced, args=(duration,))
        scan_thread.daemon = True
        scan_thread.start()
        
        # Attendre la fin du scan
        scan_thread.join()
        
        return self.networks
    
    def _scan_background_advanced(self, duration):
        """Scan en arrière-plan avancé"""
        start_time = time.time()
        
        while self.scanning and (time.time() - start_time) < duration:
            try:
                # Utiliser airodump-ng pour le scan
                cmd = [
                    'airodump-ng',
                    '--output-format', 'csv',
                    '--write', '/tmp/advanced_scan',
                    '--write-interval', '5',
                    self.interface
                ]
                
                process = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                
                time.sleep(10)  # Attendre 10 secondes
                process.terminate()
                process.wait()
                
                # Analyser les résultats
                self._parse_scan_results_advanced()
                
            except Exception as e:
                print(f"❌ Erreur lors du scan: {e}")
                break
    
    def _parse_scan_results_advanced(self):
        """Analyser les résultats du scan de manière avancée"""
        try:
            # Lire le fichier CSV généré par airodump-ng
            csv_file = '/tmp/advanced_scan-01.csv'
            if not os.path.exists(csv_file):
                return
            
            with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
            
            networks = []
            for line in lines:
                if line.strip() and ',' in line:
                    parts = line.split(',')
                    if len(parts) >= 14:
                        bssid = parts[0].strip()
                        if bssid and bssid != 'BSSID' and 'Station' not in line:
                            # Analyser le chiffrement
                            encryption = self._analyze_encryption(parts[5].strip())
                            
                            # Analyser la puissance du signal
                            signal_strength = self._analyze_signal_strength(parts[8].strip())
                            
                            # Détecter les vulnérabilités
                            vulnerabilities = self._detect_vulnerabilities(parts)
                            
                            network = {
                                'bssid': bssid,
                                'essid': parts[13].strip().strip('"'),
                                'channel': parts[3].strip(),
                                'encryption': encryption,
                                'signal': parts[8].strip(),
                                'signal_strength': signal_strength,
                                'beacons': parts[9].strip(),
                                'ivs': parts[10].strip(),
                                'vulnerabilities': vulnerabilities,
                                'manufacturer': self._get_manufacturer(bssid),
                                'security_level': self._get_security_level(encryption),
                                'attack_difficulty': self._get_attack_difficulty(encryption, vulnerabilities)
                            }
                            networks.append(network)
            
            with self.lock:
                self.networks = networks
                
        except Exception as e:
            print(f"❌ Erreur lors de l'analyse des résultats: {e}")
    
    def _analyze_encryption(self, encryption_raw):
        """Analyser le type de chiffrement"""
        encryption = encryption_raw.lower()
        
        if 'wep' in encryption:
            return 'WEP (Vulnérable)'
        elif 'wpa' in encryption and 'wpa2' in encryption:
            return 'WPA2 (Sécurisé)'
        elif 'wpa' in encryption:
            return 'WPA (Modérément sécurisé)'
        elif 'open' in encryption or not encryption:
            return 'Open (Non sécurisé)'
        else:
            return encryption_raw
    
    def _analyze_signal_strength(self, signal_raw):
        """Analyser la puissance du signal"""
        try:
            signal = int(signal_raw)
            if signal >= -50:
                return "Excellent"
            elif signal >= -60:
                return "Bon"
            elif signal >= -70:
                return "Moyen"
            else:
                return "Faible"
        except:
            return "Inconnu"
    
    def _detect_vulnerabilities(self, parts):
        """Détecter les vulnérabilités"""
        vulnerabilities = []
        
        try:
            # Vérifier WPS
            if 'WPS' in str(parts):
                vulnerabilities.append('WPS activé')
            
            # Vérifier les IVs pour WEP
            ivs = parts[10].strip()
            if ivs.isdigit() and int(ivs) > 10000:
                vulnerabilities.append('IVs élevés (WEP vulnérable)')
            
            # Vérifier la puissance du signal
            signal = parts[8].strip()
            if signal.isdigit() and int(signal) > -40:
                vulnerabilities.append('Signal très fort')
            
            # Vérifier les beacons
            beacons = parts[9].strip()
            if beacons.isdigit() and int(beacons) > 1000:
                vulnerabilities.append('Trafic élevé')
                
        except:
            pass
        
        return vulnerabilities
    
    def _get_manufacturer(self, bssid):
        """Obtenir le fabricant à partir du BSSID"""
        try:
            # Extraire les 3 premiers octets (OUI)
            oui = bssid.replace(':', '')[:6].upper()
            
            # Base de données simple des fabricants
            manufacturers = {
                '000C41': 'Cisco',
                '001A11': 'Google',
                '002272': 'American Micro-Fuel Device Corp',
                '00AABB': 'Cisco',
                '00B0D0': 'Cisco',
                '00D0B7': 'Cisco',
                '00E0B0': 'Cisco',
                '001122': 'Cisco',
                'AABBCC': 'Cisco',
                'CCBBAA': 'Cisco'
            }
            
            return manufacturers.get(oui, 'Inconnu')
            
        except:
            return 'Inconnu'
    
    def _get_security_level(self, encryption):
        """Obtenir le niveau de sécurité"""
        if 'WEP' in encryption:
            return 'Très faible'
        elif 'Open' in encryption:
            return 'Aucune'
        elif 'WPA2' in encryption:
            return 'Élevé'
        elif 'WPA' in encryption:
            return 'Moyen'
        else:
            return 'Inconnu'
    
    def _get_attack_difficulty(self, encryption, vulnerabilities):
        """Obtenir la difficulté d'attaque"""
        if 'Open' in encryption:
            return 'Très facile'
        elif 'WEP' in encryption:
            return 'Facile'
        elif 'WPS' in str(vulnerabilities):
            return 'Modérée'
        elif 'WPA' in encryption:
            return 'Difficile'
        else:
            return 'Très difficile'
    
    def get_clients_advanced(self, target_bssid):
        """Obtenir les clients connectés de manière avancée"""
        try:
            # Utiliser airodump-ng pour obtenir les clients
            cmd = [
                'airodump-ng',
                '--bssid', target_bssid,
                '--output-format', 'csv',
                '--write', '/tmp/clients_advanced',
                self.interface
            ]
            
            process = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(15)  # Attendre 15 secondes
            process.terminate()
            process.wait()
            
            # Analyser les résultats
            clients = []
            csv_file = '/tmp/clients_advanced-01.csv'
            
            if os.path.exists(csv_file):
                with open(csv_file, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = f.readlines()
                
                for line in lines:
                    if line.strip() and ',' in line:
                        parts = line.split(',')
                        if len(parts) >= 6:
                            station_mac = parts[0].strip()
                            if station_mac and station_mac != 'Station MAC' and 'BSSID' not in line:
                                client = {
                                    'mac': station_mac,
                                    'first_seen': parts[1].strip(),
                                    'last_seen': parts[2].strip(),
                                    'power': parts[3].strip(),
                                    'packets': parts[4].strip(),
                                    'bssid': parts[5].strip(),
                                    'manufacturer': self._get_manufacturer(station_mac),
                                    'connection_time': self._calculate_connection_time(parts[1].strip(), parts[2].strip()),
                                    'activity_level': self._get_activity_level(parts[4].strip())
                                }
                                clients.append(client)
            
            return clients
            
        except Exception as e:
            print(f"❌ Erreur lors de la récupération des clients: {e}")
            return []
    
    def _calculate_connection_time(self, first_seen, last_seen):
        """Calculer le temps de connexion"""
        try:
            # Format: HH:MM:SS
            first_parts = first_seen.split(':')
            last_parts = last_seen.split(':')
            
            if len(first_parts) == 3 and len(last_parts) == 3:
                first_seconds = int(first_parts[0]) * 3600 + int(first_parts[1]) * 60 + int(first_parts[2])
                last_seconds = int(last_parts[0]) * 3600 + int(last_parts[1]) * 60 + int(last_parts[2])
                
                duration = last_seconds - first_seconds
                
                if duration < 60:
                    return f"{duration}s"
                elif duration < 3600:
                    return f"{duration//60}m {duration%60}s"
                else:
                    return f"{duration//3600}h {(duration%3600)//60}m"
            
            return "Inconnu"
            
        except:
            return "Inconnu"
    
    def _get_activity_level(self, packets):
        """Obtenir le niveau d'activité"""
        try:
            packet_count = int(packets)
            if packet_count > 1000:
                return "Très actif"
            elif packet_count > 100:
                return "Actif"
            elif packet_count > 10:
                return "Modéré"
            else:
                return "Inactif"
        except:
            return "Inconnu"
    
    def list_networks_advanced(self):
        """Lister les réseaux avec informations avancées"""
        if not self.networks:
            print("❌ Aucun réseau trouvé")
            return
        
        print("\n📡 Réseaux WiFi détectés (Analyse avancée):")
        print("=" * 120)
        print(f"{'BSSID':<18} {'ESSID':<20} {'Channel':<8} {'Encryption':<20} {'Signal':<8} {'Security':<12} {'Vulnérabilités':<20}")
        print("=" * 120)
        
        for network in self.networks:
            bssid = network['bssid']
            essid = network['essid'][:18] if network['essid'] else 'Hidden'
            channel = network['channel']
            encryption = network['encryption'][:18]
            signal = network['signal']
            security = network['security_level']
            vulns = ', '.join(network['vulnerabilities'][:2]) if network['vulnerabilities'] else 'Aucune'
            
            print(f"{bssid:<18} {essid:<20} {channel:<8} {encryption:<20} {signal:<8} {security:<12} {vulns:<20}")
        
        print("=" * 120)
        print(f"Total: {len(self.networks)} réseaux trouvés\n")
    
    def export_results(self, filename):
        """Exporter les résultats en JSON"""
        try:
            results = {
                'scan_time': time.strftime('%Y-%m-%d %H:%M:%S'),
                'interface': self.interface,
                'networks': self.networks,
                'clients': self.clients
            }
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Résultats exportés vers {filename}")
            
        except Exception as e:
            print(f"❌ Erreur lors de l'export: {e}")
    
    def stop_scan(self):
        """Arrêter le scan"""
        self.scanning = False
