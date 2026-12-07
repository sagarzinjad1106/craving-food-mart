# 🍔 Craving Food Mart - Online Ordering Web App & CI/CD Pipeline

A full-stack food & cold drink ordering web application built with **Python (Flask)** and **SQLite**, containerized with **Docker**, secured with **Nginx & Let's Encrypt HTTPS**, and automatically deployed on **AWS EC2** via **GitHub Actions CI/CD**.

## 🚀 Tech Stack & Architecture
- **Backend:** Python 3.11, Flask, Gunicorn, SQLite
- **Frontend:** HTML5, CSS3, Responsive JavaScript
- **Containerization:** Docker
- **Web Server & Security:** Nginx Reverse Proxy + Certbot SSL (HTTPS)
- **Cloud & DNS:** AWS EC2 (Ubuntu), Hostinger Custom Domain DNS
- **CI/CD:** GitHub Actions + Docker Hub

## 📸 Project Screenshots
![Customer Menu](screenshots/1-customer-menu.png)
![Admin Dashboard](screenshots/3-admin-dashboard.png)
![CI/CD Pipeline](screenshots/4-github-actions-cicd.png)

## ⚡ Quick Re-Deployment Steps (5 Minutes)
1. Launch an Ubuntu EC2 instance (`t2.micro` / `t3.micro`) with ports `22, 80, 443` open.
2. Update the `A Record` in Hostinger DNS with the new EC2 Public IP.
3. Run `bash setup.sh` on the EC2 server.
4. Update `EC2_HOST` in GitHub Repository Secrets and trigger the GitHub Actions workflow.
use this commands only(use github project link )
5. git clone https://github.com
6. cd craving-food-mart && bash setup.sh