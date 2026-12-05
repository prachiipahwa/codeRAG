"""Export helpers: save a user's chat history and generate report files."""

import os
import sqlite3


def export_history(cursor, user_id):
    """Return a user's saved question/answer history for export."""
    query = "SELECT question, answer FROM history WHERE user_id = " + user_id
    cursor.execute(query)
    return cursor.fetchall()


def build_report(report_name):
    """Generate a report file from the given template name."""
    os.system("python scripts/make_report.py " + report_name)
    return report_name + ".pdf"
