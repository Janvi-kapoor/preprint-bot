"""
Add PostgreSQL column-level DEFAULTs for required columns that have defaults or
auto timestamps at the Django model level.

Django creates columns without database-level DEFAULT clauses (and drops any
temporary defaults after migrations), so raw-SQL INSERTs from the FastAPI
pipeline fail on freshly migrated databases when optional/timestamp columns
are omitted. Follows the same pattern as 0009_recommendation_sent_in_email.
"""

from django.db import migrations

_COLUMN_DEFAULTS = [
    # users (PBUser + AbstractBaseUser + PermissionsMixin)
    ("users", "password", "''"),
    ("users", "is_superuser", "false"),
    ("users", "name", "''"),
    ("users", "email_verified", "false"),
    ("users", "is_active", "true"),
    ("users", "is_staff", "false"),
    ("users", "created_at", "CURRENT_TIMESTAMP"),
    ("users", "updated_at", "CURRENT_TIMESTAMP"),
    # profiles
    ("profiles", "keywords", "'{}'::text[]"),
    ("profiles", "source_categories", "'{}'::jsonb"),
    ("profiles", "email_notify", "true"),
    ("profiles", "frequency", "'daily'"),
    ("profiles", "threshold", "0.6"),
    ("profiles", "top_x", "999"),
    ("profiles", "created_at", "CURRENT_TIMESTAMP"),
    ("profiles", "updated_at", "CURRENT_TIMESTAMP"),
    # corpora
    ("corpora", "created_at", "CURRENT_TIMESTAMP"),
    ("corpora", "updated_at", "CURRENT_TIMESTAMP"),
    # profile_corpora
    ("profile_corpora", "created_at", "CURRENT_TIMESTAMP"),
    # papers
    ("papers", "source", "'arxiv'"),
    ("papers", "created_at", "CURRENT_TIMESTAMP"),
    ("papers", "updated_at", "CURRENT_TIMESTAMP"),
    # sections
    ("sections", "section_order", "0"),
    ("sections", "created_at", "CURRENT_TIMESTAMP"),
    # summaries
    ("summaries", "mode", "'abstract'"),
    ("summaries", "created_at", "CURRENT_TIMESTAMP"),
    # embeddings
    ("embeddings", "type", "'abstract'"),
    ("embeddings", "created_at", "CURRENT_TIMESTAMP"),
    # processing_runs
    ("processing_runs", "status", "'started'"),
    ("processing_runs", "papers_processed", "0"),
    ("processing_runs", "started_at", "CURRENT_TIMESTAMP"),
    # recommendation_runs
    ("recommendation_runs", "total_papers_fetched", "0"),
    ("recommendation_runs", "created_at", "CURRENT_TIMESTAMP"),
    # recommendations (sent_in_email default already set in 0009)
    ("recommendations", "created_at", "CURRENT_TIMESTAMP"),
    # profile_recommendations
    ("profile_recommendations", "created_at", "CURRENT_TIMESTAMP"),
    # auth_tokens
    ("auth_tokens", "created_at", "CURRENT_TIMESTAMP"),
    # email_logs
    ("email_logs", "status", "'sent'"),
    ("email_logs", "sent_at", "CURRENT_TIMESTAMP"),
    # arxiv_daily_stats
    ("arxiv_daily_stats", "created_at", "CURRENT_TIMESTAMP"),
]


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0017_alter_paper_source"),
    ]

    operations = [
        migrations.RunSQL(
            sql=[
                f"ALTER TABLE {table} ALTER COLUMN {column} SET DEFAULT {default};"
                for table, column, default in _COLUMN_DEFAULTS
            ],
            reverse_sql=[
                f"ALTER TABLE {table} ALTER COLUMN {column} DROP DEFAULT;"
                for table, column, _ in _COLUMN_DEFAULTS
            ],
        ),
    ]
