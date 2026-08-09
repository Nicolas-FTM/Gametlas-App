#!/bin/bash
# ============================================================================
# init-db.sh
# Runs automatically the first time the postgres container initializes its
# data volume. Fase 0: no-op placeholder — schema arrives via Alembic
# migrations in Fase 1, not raw SQL here.
# ============================================================================
set -e

echo "Gametlas: database container initialized. Schema is managed via Alembic (Backend/alembic)."
