#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module de génération de rapports pour WiFiHack v3.0
"""

import json
import os
import time
from datetime import datetime
from colorama import Fore, Style

class ReportGenerator:
    """Générateur de rapports avancé pour WiFiHack"""
    
    def __init__(self, output_dir="./reports"):
        self.output_dir = output_dir
        self.report_data = {
            'metadata': {
                'tool': 'WiFiHack v3.0',
                'timestamp': datetime.now().isoformat(),
                'version': '3.0.0'
            },
            'scan_results': [],
            'attack_results': [],
            'cracking_results': [],
            'statistics': {}
        }
        
        # Créer le répertoire de sortie
        os.makedirs(output_dir, exist_ok=True)
    
    def add_scan_result(self, networks):
        """Ajouter les résultats de scan"""
        self.report_data['scan_results'] = networks
        self.report_data['statistics']['networks_found'] = len(networks)
        
        # Analyser les statistiques
        encryption_stats = {}
        signal_stats = {'excellent': 0, 'good': 0, 'medium': 0, 'poor': 0}
        
        for network in networks:
            # Statistiques de chiffrement
            encryption = network.get('encryption', 'Unknown')
            encryption_stats[encryption] = encryption_stats.get(encryption, 0) + 1
            
            # Statistiques de signal
            signal = network.get('signal_strength', 'Unknown')
            if signal in signal_stats:
                signal_stats[signal] += 1
        
        self.report_data['statistics']['encryption_distribution'] = encryption_stats
        self.report_data['statistics']['signal_distribution'] = signal_stats
    
    def add_attack_result(self, target, attack_type, success, details=None):
        """Ajouter un résultat d'attaque"""
        attack_result = {
            'target': target,
            'attack_type': attack_type,
            'success': success,
            'timestamp': datetime.now().isoformat(),
            'details': details or {}
        }
        
        self.report_data['attack_results'].append(attack_result)
    
    def add_cracking_result(self, target, method, success, password=None, details=None):
        """Ajouter un résultat de cracking"""
        cracking_result = {
            'target': target,
            'method': method,
            'success': success,
            'password': password,
            'timestamp': datetime.now().isoformat(),
            'details': details or {}
        }
        
        self.report_data['cracking_results'].append(cracking_result)
    
    def generate_json_report(self, filename=None):
        """Générer un rapport JSON"""
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"wifihack_report_{timestamp}.json"
        
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(self.report_data, f, indent=2, ensure_ascii=False)
            
            print(f"{Fore.GREEN}✅ Rapport JSON généré: {filepath}{Style.RESET_ALL}")
            return filepath
            
        except Exception as e:
            print(f"{Fore.RED}❌ Erreur lors de la génération du rapport JSON: {e}{Style.RESET_ALL}")
            return None
    
    def generate_text_report(self, filename=None):
        """Générer un rapport texte"""
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"wifihack_report_{timestamp}.txt"
        
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self._generate_text_content())
            
            print(f"{Fore.GREEN}✅ Rapport texte généré: {filepath}{Style.RESET_ALL}")
            return filepath
            
        except Exception as e:
            print(f"{Fore.RED}❌ Erreur lors de la génération du rapport texte: {e}{Style.RESET_ALL}")
            return None
    
    def _generate_text_content(self):
        """Générer le contenu du rapport texte"""
        content = []
        
        # En-tête
        content.append("=" * 80)
        content.append("WiFiHack v3.0 - Rapport de Sécurité WiFi")
        content.append("=" * 80)
        content.append(f"Généré le: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        content.append(f"Version: {self.report_data['metadata']['version']}")
        content.append("")
        
        # Statistiques générales
        content.append("📊 STATISTIQUES GÉNÉRALES")
        content.append("-" * 40)
        stats = self.report_data['statistics']
        content.append(f"Réseaux trouvés: {stats.get('networks_found', 0)}")
        content.append(f"Attaques effectuées: {len(self.report_data['attack_results'])}")
        content.append(f"Cracking effectués: {len(self.report_data['cracking_results'])}")
        content.append("")
        
        # Distribution des chiffrements
        if 'encryption_distribution' in stats:
            content.append("🔐 DISTRIBUTION DES CHIFFREMENTS")
            content.append("-" * 40)
            for encryption, count in stats['encryption_distribution'].items():
                content.append(f"{encryption}: {count}")
            content.append("")
        
        # Distribution des signaux
        if 'signal_distribution' in stats:
            content.append("📡 DISTRIBUTION DES SIGNAUX")
            content.append("-" * 40)
            for signal, count in stats['signal_distribution'].items():
                content.append(f"{signal}: {count}")
            content.append("")
        
        # Résultats de scan
        if self.report_data['scan_results']:
            content.append("📡 RÉSEAUX DÉTECTÉS")
            content.append("-" * 40)
            for i, network in enumerate(self.report_data['scan_results'], 1):
                content.append(f"{i}. {network.get('essid', 'Hidden')} ({network.get('bssid', 'N/A')})")
                content.append(f"   Canal: {network.get('channel', 'N/A')}")
                content.append(f"   Chiffrement: {network.get('encryption', 'N/A')}")
                content.append(f"   Signal: {network.get('signal_strength', 'N/A')}")
                content.append("")
        
        # Résultats d'attaques
        if self.report_data['attack_results']:
            content.append("⚔️ RÉSULTATS D'ATTAQUES")
            content.append("-" * 40)
            for attack in self.report_data['attack_results']:
                status = "✅ Réussi" if attack['success'] else "❌ Échoué"
                content.append(f"• {attack['attack_type']} sur {attack['target']}: {status}")
            content.append("")
        
        # Résultats de cracking
        if self.report_data['cracking_results']:
            content.append("🔓 RÉSULTATS DE CRACKING")
            content.append("-" * 40)
            for crack in self.report_data['cracking_results']:
                status = "✅ Réussi" if crack['success'] else "❌ Échoué"
                content.append(f"• {crack['method']} sur {crack['target']}: {status}")
                if crack['success'] and crack['password']:
                    content.append(f"  Mot de passe: {crack['password']}")
            content.append("")
        
        # Recommandations
        content.append("💡 RECOMMANDATIONS")
        content.append("-" * 40)
        content.append("• Utilisez WPA3 ou WPA2 avec des mots de passe forts")
        content.append("• Désactivez WPS si possible")
        content.append("• Surveillez régulièrement votre réseau")
        content.append("• Utilisez un pare-feu et un antivirus")
        content.append("")
        
        content.append("=" * 80)
        content.append("Rapport généré par WiFiHack v3.0")
        content.append("Utilisez cet outil de manière éthique et responsable !")
        content.append("=" * 80)
        
        return "\n".join(content)
    
    def generate_html_report(self, filename=None):
        """Générer un rapport HTML"""
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"wifihack_report_{timestamp}.html"
        
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            html_content = self._generate_html_content()
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            print(f"{Fore.GREEN}✅ Rapport HTML généré: {filepath}{Style.RESET_ALL}")
            return filepath
            
        except Exception as e:
            print(f"{Fore.RED}❌ Erreur lors de la génération du rapport HTML: {e}{Style.RESET_ALL}")
            return None
    
    def _generate_html_content(self):
        """Générer le contenu HTML"""
        html = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WiFiHack v3.0 - Rapport de Sécurité</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
        .container { max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 20px rgba(0,0,0,0.1); }
        h1 { color: #2c3e50; text-align: center; border-bottom: 3px solid #3498db; padding-bottom: 10px; }
        h2 { color: #34495e; border-left: 4px solid #3498db; padding-left: 15px; }
        .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin: 20px 0; }
        .stat-card { background: #ecf0f1; padding: 20px; border-radius: 8px; text-align: center; }
        .stat-number { font-size: 2em; font-weight: bold; color: #3498db; }
        .network-list { background: #f8f9fa; padding: 20px; border-radius: 8px; margin: 20px 0; }
        .network-item { background: white; padding: 15px; margin: 10px 0; border-radius: 5px; border-left: 4px solid #3498db; }
        .success { color: #27ae60; }
        .failure { color: #e74c3c; }
        .warning { color: #f39c12; }
        .info { color: #3498db; }
        table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background-color: #3498db; color: white; }
        tr:nth-child(even) { background-color: #f2f2f2; }
        .footer { text-align: center; margin-top: 40px; padding-top: 20px; border-top: 1px solid #ddd; color: #7f8c8d; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔧 WiFiHack v3.0 - Rapport de Sécurité WiFi</h1>
        <p class="info">Généré le: """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """</p>
        
        <h2>📊 Statistiques Générales</h2>
        <div class="stats">
            <div class="stat-card">
                <div class="stat-number">""" + str(self.report_data['statistics'].get('networks_found', 0)) + """</div>
                <div>Réseaux trouvés</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">""" + str(len(self.report_data['attack_results'])) + """</div>
                <div>Attaques effectuées</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">""" + str(len(self.report_data['cracking_results'])) + """</div>
                <div>Cracking effectués</div>
            </div>
        </div>
        
        <h2>📡 Réseaux Détectés</h2>
        <div class="network-list">
"""
        
        for network in self.report_data['scan_results']:
            html += f"""
            <div class="network-item">
                <strong>{network.get('essid', 'Hidden')}</strong> ({network.get('bssid', 'N/A')})<br>
                Canal: {network.get('channel', 'N/A')} | 
                Chiffrement: {network.get('encryption', 'N/A')} | 
                Signal: {network.get('signal_strength', 'N/A')}
            </div>
"""
        
        html += """
        </div>
        
        <h2>⚔️ Résultats d'Attaques</h2>
        <table>
            <tr>
                <th>Cible</th>
                <th>Type d'Attaque</th>
                <th>Statut</th>
                <th>Timestamp</th>
            </tr>
"""
        
        for attack in self.report_data['attack_results']:
            status_class = "success" if attack['success'] else "failure"
            status_text = "✅ Réussi" if attack['success'] else "❌ Échoué"
            html += f"""
            <tr>
                <td>{attack['target']}</td>
                <td>{attack['attack_type']}</td>
                <td class="{status_class}">{status_text}</td>
                <td>{attack['timestamp']}</td>
            </tr>
"""
        
        html += """
        </table>
        
        <h2>🔓 Résultats de Cracking</h2>
        <table>
            <tr>
                <th>Cible</th>
                <th>Méthode</th>
                <th>Statut</th>
                <th>Mot de passe</th>
            </tr>
"""
        
        for crack in self.report_data['cracking_results']:
            status_class = "success" if crack['success'] else "failure"
            status_text = "✅ Réussi" if crack['success'] else "❌ Échoué"
            password = crack.get('password', 'N/A') if crack['success'] else 'N/A'
            html += f"""
            <tr>
                <td>{crack['target']}</td>
                <td>{crack['method']}</td>
                <td class="{status_class}">{status_text}</td>
                <td>{password}</td>
            </tr>
"""
        
        html += """
        </table>
        
        <h2>💡 Recommandations de Sécurité</h2>
        <ul>
            <li>Utilisez WPA3 ou WPA2 avec des mots de passe forts</li>
            <li>Désactivez WPS si possible</li>
            <li>Surveillez régulièrement votre réseau</li>
            <li>Utilisez un pare-feu et un antivirus</li>
            <li>Changez les mots de passe par défaut</li>
            <li>Mettez à jour régulièrement vos équipements</li>
        </ul>
        
        <div class="footer">
            <p>Rapport généré par WiFiHack v3.0</p>
            <p class="warning">⚠️ Utilisez cet outil de manière éthique et responsable !</p>
        </div>
    </div>
</body>
</html>
"""
        
        return html
    
    def generate_all_reports(self, base_filename=None):
        """Générer tous les types de rapports"""
        if not base_filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            base_filename = f"wifihack_report_{timestamp}"
        
        reports = {}
        
        # Générer JSON
        reports['json'] = self.generate_json_report(f"{base_filename}.json")
        
        # Générer texte
        reports['text'] = self.generate_text_report(f"{base_filename}.txt")
        
        # Générer HTML
        reports['html'] = self.generate_html_report(f"{base_filename}.html")
        
        return reports
