from collections import defaultdict
from datetime import datetime
from databasedb import DatabaseManager
from modulesalert_system import AlertSystem
from modulesweb_attack_detector import WebAttackDetector
from modulesip_blocker import IPBlocker
import time


class IntrusionDetection:
 
    def inspect_web_payload(
    self,
    source_ip,
    payload
):

    # SQL Injection
     if self.web_detector.detect_sql_injection(
        payload
    ):

        print(
            f"\n[ALERT] SQL Injection "
            f"Detected from {source_ip}"
        )

        self.db.log_attack(
            source_ip,
            "SQL Injection",
            "Critical"
        )

        self.alert.send_email_alert(
            "SQL Injection",
            source_ip,
            "Critical"
        )
        self.blocker.block_ip(
            source_ip
        )

    # XSS
     elif self.web_detector.detect_xss(
        payload
    ):

        print(
            f"\n[ALERT] XSS Attack "
            f"Detected from {source_ip}"
        )

        self.db.log_attack(
            source_ip,
            "XSS Attack",
            "High"
        )

        self.alert.send_email_alert(
            "XSS Attack",
            source_ip,
            "High"
        )
        self.blocker.block_ip(
            source_ip
        )

    # Command Injection
     elif self.web_detector.detect_command_injection(
        payload
    ):

        print(
            f"\n[ALERT] Command Injection "
            f"Detected from {source_ip}"
        )

        self.db.log_attack(
            source_ip,
            "Command Injection",
            "Critical"
        )

        self.alert.send_email_alert(
            "Command Injection",
            source_ip,
            "Critical"
        )
        self.blocker.block_ip(
            source_ip
        )

    def __init__(self):

        self.blocker = IPBlocker()

        self.web_detector = WebAttackDetector()   

        self.alert = AlertSystem()  

        self.db = DatabaseManager()
        # Track scanned ports
        self.port_scan_tracker = defaultdict(list)

        # Track SYN packets
        self.syn_tracker = defaultdict(int)

        # Detection thresholds
        self.PORT_SCAN_THRESHOLD = 3
        self.TIME_WINDOW = 30

    def detect_port_scan(self, source_ip, destination_port):

        current_time = time.time()

        self.port_scan_tracker[source_ip].append(
            (destination_port, current_time)
        )

        recent_attempts = []

        for port, timestamp in self.port_scan_tracker[source_ip]:

            if current_time - timestamp <= self.TIME_WINDOW:
                recent_attempts.append((port, timestamp))

        self.port_scan_tracker[source_ip] = recent_attempts

        unique_ports = set(
            port for port, _ in recent_attempts
        )

        print(f"DEBUG: {source_ip} scanned {len(unique_ports)} ports")

        if len(unique_ports) >= self.PORT_SCAN_THRESHOLD:

            print(
                f"\n[ALERT] PORT SCAN DETECTED!"
                f"\nAttacker IP: {source_ip}"
                f"\nPorts Scanned: {len(unique_ports)}\n"
            )
            self.db.log_attack(
                source_ip,
                "Port Scan",
                "High"
            )
            self.alert.send_email_alert(
                "Port Scan",
                source_ip,
                "High"
            )
            self.blocker.block_ip(
                source_ip
            )

            return True

        return False

    def detect_syn_scan(self, source_ip):

        self.syn_tracker[source_ip] += 1

        if self.syn_tracker[source_ip] >= 20:

            print(
                f"\n[ALERT] SYN FLOOD / SCAN DETECTED!"
                f"\nAttacker IP: {source_ip}\n"
            )
            self.db.log_attack(
                source_ip,
                "SYN Scan",
                "Critical"
            )
            self.alert.send_email_alert(
                "SYN Scan",
                source_ip,
                "Critical"
            )
            self.blocker.block_ip(
                source_ip
            )

            return True

        return False