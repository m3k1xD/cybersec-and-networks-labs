# Linux Hardening Baseline Checklist (SMR / ASIR)

## 1. Updates & Package Hygiene
```bash
sudo apt update && sudo apt upgrade -y
sudo apt autoremove -y
```

## 2. SSH Hardening (`/etc/ssh/sshd_config`)
- Disable root login: `PermitRootLogin no`
- Prefer SSH keys over passwords: `PasswordAuthentication no`
- Limit auth retries: `MaxAuthTries 3`
- Restart & verify:
```bash
sudo sshd -t && sudo systemctl restart ssh
```

## 3. Firewall (`ufw`)
```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp
sudo ufw enable
sudo ufw status verbose
```

## 4. Users, Sudo & File Permissions
- Check `sudo` group members: `getent group sudo`
- Inspect listening ports: `ss -tulpn`
- Find world-writable files: `find / -xdev -type f -perm -0002 2>/dev/null`
