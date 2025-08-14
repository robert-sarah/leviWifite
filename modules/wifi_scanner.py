#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module de scan WiFi avancé
"""

import subprocess
import re
import time
import os
import signal
from threading import Thread, Lock

class WiFiScanner:
    """Scanner WiFi avancé avec détection automatique"""
    
    def __init__(self):
        self.networks = []
        self.lock = Lock()
        self.scanning = False
        self.interface = None
        
    def get_interfaces(self):
        """Obtenir la liste des interfaces WiFi"""
        try:
            result = subprocess.run(['iwconfig'], capture_output=True, text=True)
            interfaces = []
            for line in result.stdout.split('\n'):
                if 'IEEE 802.11' in line:
                    interface = line.split()[0]
                    interfaces.append(interface)
            return interfaces
        except Exception as e:
            print(f"❌ Erreur lors de la détection des interfaces: {e}")
            return []
    
    def set_interface(self, interface):
        """Définir l'interface WiFi"""
        self.interface = interface
        
    def start_monitor_mode(self):
        """Activer le mode monitor"""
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
    
    def scan_networks(self, duration=10):
        """Scanner les réseaux WiFi"""
        if not self.interface:
            print("❌ Aucune interface sélectionnée")
            return []
        
        self.scanning = True
        self.networks = []
        
        print(f"🔍 Scan des réseaux WiFi pendant {duration} secondes...")
        
        # Démarrer le scan en arrière-plan
        scan_thread = Thread(target=self._scan_background, args=(duration,))
        scan_thread.daemon = True
        scan_thread.start()
        
        # Attendre la fin du scan
        scan_thread.join()
        
        return self.networks
    
    def _scan_background(self, duration):
        """Scan en arrière-plan"""
        start_time = time.time()
        
        while self.scanning and (time.time() - start_time) < duration:
            try:
                # Utiliser airodump-ng pour le scan
                cmd = ['airodump-ng', '--output-format', 'csv', '--write', '/tmp/wifi_scan', self.interface]
                process = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                
                time.sleep(5)  # Attendre 5 secondes
                process.terminate()
                process.wait()
                
                # Analyser les résultats
                self._parse_scan_results()
                
            except Exception as e:
                print(f"❌ Erreur lors du scan: {e}")
                break
    
    def _parse_scan_results(self):
        """Analyser les résultats du scan"""
        try:
            # Lire le fichier CSV généré par airodump-ng
            csv_file = '/tmp/wifi_scan-01.csv'
            if not os.path.exists(csv_file):
                return
            
            with open(csv_file, 'r') as f:
                lines = f.readlines()
            
            networks = []
            for line in lines:
                if line.strip() and ',' in line:
                    parts = line.split(',')
                    if len(parts) >= 14:
                        bssid = parts[0].strip()
                        if bssid and bssid != 'BSSID' and 'Station' not in line:
                            network = {
                                'bssid': bssid,
                                'essid': parts[13].strip().strip('"'),
                                'channel': parts[3].strip(),
                                'encryption': parts[5].strip(),
                                'signal': parts[8].strip(),
                                'beacons': parts[9].strip(),
                                'ivs': parts[10].strip()
                            }
                            networks.append(network)
            
            with self.lock:
                self.networks = networks
                
        except Exception as e:
            print(f"❌ Erreur lors de l'analyse des résultats: {e}")
    
    def get_network_info(self, bssid):
        """Obtenir des informations détaillées sur un réseau"""
        for network in self.networks:
            if network['bssid'] == bssid:
                return network
        return None
    
    def stop_scan(self):
        """Arrêter le scan"""
        self.scanning = False
    
    def list_networks(self):
        """Lister les réseaux trouvés"""
        if not self.networks:
            print("❌ Aucun réseau trouvé")
            return
        
        print("\n📡 Réseaux WiFi détectés:")
        print("-" * 80)
        print(f"{'BSSID':<18} {'ESSID':<20} {'Channel':<8} {'Encryption':<12} {'Signal':<8}")
        print("-" * 80)
        
        for i, network in enumerate(self.networks, 1):
            bssid = network['bssid']
            essid = network['essid'][:18] if network['essid'] else 'Hidden'
            channel = network['channel']
            encryption = network['encryption']
            signal = network['signal']
            
            print(f"{bssid:<18} {essid:<20} {channel:<8} {encryption:<12} {signal:<8}")
        
        print("-" * 80)
        print(f"Total: {len(self.networks)} réseaux trouvés\n")
