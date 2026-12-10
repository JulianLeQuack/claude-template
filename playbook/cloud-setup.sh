#!/bin/bash
# Optional setup script for the Claude cloud environment (Project settings > Environment).
# Runs as root on Ubuntu 24.04 before Claude starts; must exit 0 and finish in ~5 minutes
# so the environment can be cached. Chrome for Testing is already preinstalled (CHROME_PATH).
# Add only tools that are missing, e.g.:
# apt-get update && apt-get install -y <package> || true
exit 0
