#!/usr/bin/env python3
"""Выгрузка данных из PostgreSQL (target-srv) в JSON файлы"""
import subprocess
import json
import sys
import os

DB_USER = "portfolio_user"
DB_PASSWORD = "Zydfhm2025"
DB_NAME = "portfolio"
DB_HOST = "db"
DB_PORT = "5432"

TABLES = [
    "anki_notes",
    "anki_cardprogress",
    "anki_note",
    "auth_user",
    "portfolio_portfolio",
    "portfolio_project",
    "portfolio_yearachievements",
    "portfolio_about",
    "portfolio_certificate",
    "portfolio_certificateitem",
    "portfolio_education",
    "portfolio_educationitem",
    "portfolio_workexperience",
    "portfolio_workexperienceitem",
    "blog_post",
    "blog_tag",
    "blog_post_tags",
    "django_content_type",
    "django_migrations",
    "django_session",
    "django_admin_log",
    "auth_group",
    "auth_group_permissions",
    "auth_permission",
    "auth_user_groups",
    "auth_user_user_permissions",
]

def export_table(table_name):
    """Выгрузить таблицу в JSON через ssh + docker exec psql"""
    cmd = (
        f'ssh target-srv "docker exec migration-db-1 psql -U {DB_USER} -d {DB_NAME} '
        f'-c \\\"COPY (SELECT row_to_json(t) FROM (SELECT * FROM {table_name}) t) TO STDOUT\\\""'
    )
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error exporting {table_name}: {result.stderr[:200]}", file=sys.stderr)
        return []
    
    rows = []
    for line in result.stdout.strip().split('\n'):
        line = line.strip()
        if line:
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                print(f"JSON parse error in {table_name}: {e}", file=sys.stderr)
    return rows


def main():
    os.makedirs("scripts/data", exist_ok=True)
    
    for table in TABLES:
        print(f"Exporting {table}...")
        data = export_table(table)
        if data:
            with open(f"scripts/data/{table}.json", "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, default=str)
            print(f"  -> {len(data)} rows saved")
        else:
            print(f"  -> empty")


if __name__ == "__main__":
    main()
