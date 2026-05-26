import os
import platform


class IPBlocker:

    def __init__(self):

        self.blocked_ips = set()

    def block_ip(
        self,
        ip_address
    ):

        if ip_address in self.blocked_ips:

            return

        self.blocked_ips.add(
            ip_address
        )

        print(
            f"\n[BLOCKED] "
            f"{ip_address}"
        )

        # DEMO MODE ONLY
        print(
            "[IPS MODE] "
            "Firewall rule simulated"
        )

        # Uncomment later
        """
        system = platform.system()

        try:

            if system == "Windows":

                command = (
                    f'netsh advfirewall '
                    f'firewall add rule '
                    f'name="SentinelShield" '
                    f'dir=in action=block '
                    f'remoteip={ip_address}'
                )

            elif system == "Linux":

                command = (
                    f"sudo iptables -A INPUT "
                    f"-s {ip_address} -j DROP"
                )

            os.system(command)

            print(
                f"[FIREWALL BLOCKED] "
                f"{ip_address}"
            )

        except Exception as e:

            print(
                f"[BLOCK ERROR] {e}"
            )
        """