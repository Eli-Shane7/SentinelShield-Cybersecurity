from flask import Flask, render_template
import sqlite3
from collections import Counter
import plotly.express as px
import plotly.io as pio

app = Flask(__name__)


def get_attack_data():

    conn = sqlite3.connect(
        "database/sentinelshield.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM attacks
    ORDER BY id DESC
    """)

    attacks = cursor.fetchall()

    conn.close()

    return attacks


@app.route("/")
def dashboard():

    attacks = get_attack_data()

    total_attacks = len(attacks)

    attack_types = [
        attack[3]
        for attack in attacks
    ]

    severities = [
        attack[4]
        for attack in attacks
    ]

    source_ips = [
        attack[2]
        for attack in attacks
    ]

    attack_counter = Counter(
        attack_types
    )

    severity_counter = Counter(
        severities
    )

    ip_counter = Counter(
        source_ips
    )

    # Attack Type Chart
    attack_fig = px.bar(
        x=list(attack_counter.keys()),
        y=list(attack_counter.values()),
        labels={
            "x": "Attack Type",
            "y": "Count"
        },
        title="Attack Distribution"
    )

    attack_chart = pio.to_html(
        attack_fig,
        full_html=False
    )

    # Severity Chart
    severity_fig = px.pie(
        names=list(severity_counter.keys()),
        values=list(
            severity_counter.values()
        ),
        title="Severity Levels"
    )

    severity_chart = pio.to_html(
        severity_fig,
        full_html=False
    )

    top_attackers = ip_counter.most_common(5)

    return render_template(
        "index.html",
        attacks=attacks,
        total_attacks=total_attacks,
        attack_chart=attack_chart,
        severity_chart=severity_chart,
        top_attackers=top_attackers
    )


if __name__ == "__main__":
    app.run(debug=True)