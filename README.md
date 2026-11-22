# Adaptive AI-Powered Cloud Honeypot

## Project Overview

The Adaptive AI-Powered Cloud Honeypot is a cybersecurity project that uses Artificial Intelligence to identify suspicious activities and automatically change a fake computer environment based on attacker behaviour.

The system attracts attackers to a simulated environment, records their activities, analyses their commands using AI, and adapts the deception environment.

## Main Features

- **AI-Based Threat Detection:** Analyses commands and classifies their risk levels.
- **Adaptive Deception:** Changes simulated system behaviour based on detected activity.
- **Multiple Fake Environments:** Simulates Linux, database and web-server environments.
- **Genuine User Application:** Provides a separate application with user authentication.
- **Administrator Dashboard:** Displays honeypot activity and threat analysis.
- **Docker Network Isolation:** Separates the honeypot container from the genuine application.
- **Security Controls:** Includes password hashing, role-based dashboard access and CSRF protection.

## Technologies Used

- Python
- Flask
- Scikit-learn
- Cowrie Honeypot
- Docker
- HAProxy
- SQLite
- HTML
- Git and GitHub

## Project Architecture

1. A user connects to the genuine application or the simulated SSH honeypot.
2. Cowrie records activity inside the fake environment.
3. The AI engine analyses captured commands.
4. The adaptive deception engine selects an appropriate simulated environment.
5. The administrator dashboard displays security activity and analysis.

## Current Development Status

The project currently runs locally on Windows 11 using Docker Desktop.

AWS deployment is planned as a future stage.

## Project Purpose

This project demonstrates how Artificial Intelligence and adaptive deception can be combined to study suspicious behaviour while helping protect genuine application resources.