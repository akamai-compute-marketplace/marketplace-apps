# Linode Orchestrator Deployment One-Click APP

Orchestrator is a self-hosted hosting control panel. It deploys Laravel, WordPress, Node.js and static sites from Git with zero-downtime releases and instant rollback, issues free Let's Encrypt certificates, manages MariaDB databases and backups, keeps a history of every nginx, PHP-FPM, `.env` and worker config change, and monitors the server with alerts to Telegram, Slack, Discord or e-mail.

The Community plan is free with no time limit. Pro and Agency plans are sold on [orch.digital](https://orch.digital/pricing) and activated in the panel with a licence key.

## Software Included

| Software  | Version   | Description   |
| :---      | :----     | :---          |
| Orchestrator | Latest release | The control panel, installed by its official installer. The release package's SHA-256 checksum and Ed25519 signature are verified before anything is installed. |
| Nginx     | From Ubuntu | Serves the panel and the hosted sites. |
| PHP       | 8.1 – 8.5 | PHP-FPM pools for hosted PHP sites. |
| MariaDB   | From Ubuntu | Databases for the hosted sites. |
| Redis     | From Ubuntu | Cache and queues for hosted sites. |
| Node.js   | 22 LTS | Runs the panel and hosted Node.js sites. |
| Composer, Supervisor, Certbot | Latest | Site builds, workers and certificates. |

**Supported Distributions:**

- Ubuntu 24.04 LTS

## Linode Helpers Included

| Name  | Action  |
| :---  | :---    |
| Hostname   | Works out the Linode's fully qualified domain name and sets it as the hostname. |
| Update Packages   | Brings the system packages up to date before anything else is installed. |
| UFW   | Turns on the firewall and opens only ports 22, 80 and 443 (`roles/common/tasks/ufw_rules.yml`). |
| Fail2Ban   | Installs and starts Fail2Ban to block repeated failed logins. |

## Post-installation

### Create your admin account

The deployment takes about 15 minutes; it has finished when the Lish console (or `/var/log/stackscript.log`) ends with `Installation Complete`. The panel then runs at `https://<domain>`: the domain you provided, or the Linode's default rDNS name (`<ip>.ip.linodeusercontent.com`). It has no admin account yet. The one-time link that creates it is in the credentials file (log in as root with the root password you chose, or as the sudo user with an SSH key: the sudo user's password is in that same file):

```
sudo cat /home/<user>/.credentials
```

Open the link and create your admin account. The link works once.

If the certificate could not be issued (usually because a custom domain did not point at the Linode yet), the panel runs on `http://<domain>` and the link in the credentials file says so. When DNS is right, run:

```
sudo certbot --nginx -d <domain> -m <email> --agree-tos --redirect
```

### File locations

| Path | Contents |
| :--- | :--- |
| `/opt/orchestrator` | The panel. |
| `/opt/orchestrator/apps/api/.env` | The panel's generated secrets and settings (mode 600). |
| `/var/lib/orchestrator` | The panel's database and backups. |
| `/var/log/orchestrator-install.log` | The install log. |

### Manage and upgrade

The panel runs as the `orchestrator-api` systemd service.

```
sudo systemctl status orchestrator-api
sudo journalctl -u orchestrator-api -f
```

Updates are installed from the panel under **System → Panel update**. Each release is verified, started on a spare port to prove it boots, and rolled back automatically if it does not stay healthy. Hosted sites keep running during an update.

### Notes

- The panel manages nginx, PHP-FPM, MariaDB and certificates on this Linode, so install it on a fresh Linode and manage hosted sites through the panel.
- The panel itself runs as root. Disabling root access over SSH does not affect it.
- Fail2Ban blocks an IP address for 10 minutes after repeated failed SSH logins; use the Lish console meanwhile.
- New accounts have outbound SMTP restricted. Telegram, Slack and Discord alerts work straight away; e-mail notifications need the restriction lifted through a support ticket.

## Use our API

Make sure that the following values are updated at the top of the code block before running the commands:
- TOKEN
- ROOT_PASS

```
export TOKEN="YOUR API TOKEN"
export ROOT_PASS="aComplexP@ssword"
export USERNAME="user1"
export SOA_EMAIL_ADDRESS="user@domain.tld"

curl -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${TOKEN}" \
    -X POST -d '{
      "image": "linode/ubuntu24.04",
      "root_pass": "${ROOT_PASS}",
      "stackscript_id": 0,
      "stackscript_data": {
        "soa_email_address": "${SOA_EMAIL_ADDRESS}",
        "user_name" : "${USERNAME}"
      },
      "booted": true,
      "label": "orchestrator",
      "type": "g6-standard-1",
      "region": "us-east"
    }' \
https://api.linode.com/v4/linode/instances
```

## Resources

- [Orchestrator documentation](https://orch.digital/docs)
- [Support](https://orch.digital/support)
