#!/bin/bash
# Экспорт таблиц в CSV на сервере
set -e

DB_USER="portfolio_user"
DB_PASSWORD="Zydfhm2025"
DB_NAME="portfolio"

TABLES="anki_notes anki_cardprogress anki_note auth_user portfolio_portfolio portfolio_project portfolio_yearachievements portfolio_about portfolio_certificate portfolio_certificateitem portfolio_education portfolio_educationitem portfolio_workexperience portfolio_workexperienceitem blog_post blog_tag blog_post_tags django_content_type django_migrations django_session django_admin_log auth_group auth_group_permissions auth_permission auth_user_groups auth_user_user_permissions"

for table in $TABLES; do
    echo "Exporting $table..."
    docker exec migration-db-1 psql -U $DB_USER -d $DB_NAME -c "\copy $table TO '/tmp/${table}.csv' WITH CSV HEADER"
done

echo "Done!"
