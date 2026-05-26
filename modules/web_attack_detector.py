import re


class WebAttackDetector:

    def __init__(self):

        self.sql_patterns = [

            r"(\%27)|(\')|(\-\-)|(\%23)|(#)",

            r"(?i)(union\s+select)",

            r"(?i)(drop\s+table)",

            r"(?i)(or\s+1=1)"
        ]

        self.xss_patterns = [

            r"(?i)<script.*?>.*?</script>",

            r"(?i)javascript:",

            r"(?i)onerror="
        ]

        self.command_patterns = [

            r";",

            r"&&",

            r"\|",

            r"whoami",

            r"ipconfig",

            r"cat /etc/passwd"
        ]

    def detect_sql_injection(
        self,
        payload
    ):

        for pattern in self.sql_patterns:

            if re.search(
                pattern,
                payload
            ):
                return True

        return False

    def detect_xss(
        self,
        payload
    ):

        for pattern in self.xss_patterns:

            if re.search(
                pattern,
                payload
            ):
                return True

        return False

    def detect_command_injection(
        self,
        payload
    ):

        for pattern in self.command_patterns:

            if re.search(
                pattern,
                payload
            ):
                return True

        return False