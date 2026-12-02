#!/bin/bash
set -e

cat > /etc/systemd/system/msr-news.service <<'EOF'
[Unit]
Description=MSR News Application
After=network.target

[Service]
User=root
WorkingDirectory=/opt/msr-news
ExecStart=/opt/msr-news/venv/bin/gunicorn \
    --workers 2 \
    --bind 0.0.0.0:8000 app:app
Restart=always

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable msr-news
systemctl restart msr-news