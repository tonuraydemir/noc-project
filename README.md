# Comprehensive NOC Monitoring & Event Management

This repository contains a three-tier custom monitoring infrastructure designed for Network Operations Centers (NOC). It demonstrates active polling, passive event listening, and UI customization for enterprise-grade monitoring.

## 🏗️ Architecture Layers

* **Layer A (Active Polling):** A custom YAML-based template (`noc_db.yml`) designed to actively probe critical services (e.g., TCP Port 3306) and measure response times in milliseconds.
* **Layer B (Passive Syslog Listener):** A lightweight Python-based UDP socket listener that captures real-time infrastructure alerts and Syslog messages on port 514.
* **Layer C (Dashboard Customization):** Custom JSON configurations for Turkish localization (i18n) and a corporate Dark Mode theme tailored for NOC operators.

## 🛠️ Technologies & Protocols
* **Languages & Formats:** Python, YAML, JSON
* **Network Protocols:** TCP (Telnet), UDP (Syslog)
* **Monitoring Concept:** HertzBeat Custom Protocol Integration

## 🚀 How It Works
The system combines active service checks with real-time log capturing, unifying them under a localized, operator-friendly visual interface.
