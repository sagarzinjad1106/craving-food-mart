#!/bin/bash
# नवीन Ubuntu EC2 सर्व्हरवर Docker, Nginx आणि SSL एका क्लिकमध्ये सेट करण्यासाठी स्क्रिप्ट

DOMAIN="cravingfoodmart.sagarzinjad.online"
EMAIL="sagarzinjad1106@gmail.com"

sudo apt update
sudo apt install -y docker.io nginx certbot python3-certbot-nginx
sudo systemctl enable --now docker
sudo usermod -aG docker ubuntu

sudo tee /etc/nginx/sites-available/cravingfoodmart > /dev/null <<EOF
server {
    listen 80;
    server_name $DOMAIN;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

sudo ln -sf /etc/nginx/sites-available/cravingfoodmart /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl restart nginx

# SSL सर्टिफिकेटसाठी (आधी Hostinger DNS मध्ये नवीन EC2 IP अपडेट करा)
sudo certbot --nginx -d $DOMAIN --non-interactive --agree-tos -m $EMAIL --redirect
