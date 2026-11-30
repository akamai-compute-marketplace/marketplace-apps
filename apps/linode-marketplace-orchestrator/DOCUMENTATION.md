---
title: "Deploy Orchestrator"
description: "Orchestrator is a self-hosted hosting control panel. Follow this guide to deploy Orchestrator on Linode using Quick Deploy Apps."
published: 2026-12-01
keywords: ['orchestrator','control panel','hosting panel','laravel','wordpress','node.js','quick deploy apps']
tags: ["ubuntu","cloud manager","linode platform","quick deploy apps","ssl","web applications","control panels"]
external_resources:
- '[Orchestrator documentation](https://orch.digital/docs)'
aliases: []
authors: ["Orchestrator"]
contributors: ["Orchestrator"]
license: '[CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0)'
marketplace_app_id: 0
marketplace_app_name: "Orchestrator"
---

[Orchestrator](https://orch.digital) is a self-hosted hosting control panel: it deploys Laravel, WordPress, Node.js and static sites from Git with zero-downtime releases and instant rollback, issues free Let's Encrypt certificates, manages MariaDB databases and backups, and monitors the server with alerts. The Community plan is free; Pro and Agency are activated in the panel with a licence key from [orch.digital](https://orch.digital/pricing).

## Deploying a Quick Deploy App

{{% content "deploy-marketplace-apps-shortguide" %}}

{{% content "marketplace-verify-standard-shortguide" %}}

{{< note >}}
**Estimated deployment time:** Orchestrator should be fully installed within 10–15 minutes after the Compute Instance has finished provisioning.
{{< /note >}}

## Configuration Options

- **Supported distributions:** Ubuntu 24.04 LTS
- **Recommended plan:** Shared CPU 2 GB (Linode 2 GB) or larger. The smallest plan, Nanode 1 GB, works for a few small sites.

### Orchestrator Options

- **Email address** *(required)*: the address Let's Encrypt sends certificate expiry notices to.

{{% content "marketplace-required-limited-user-fields-shortguide" %}}

{{% content "marketplace-custom-domain-fields-shortguide" %}}

If you leave the domain empty, the panel uses the Linode's default rDNS name (`<ip>.ip.linodeusercontent.com`), which gets a certificate straight away. You can host your own sites' domains in the panel either way.

{{% content "marketplace-special-character-limitations-shortguide" %}}

## Getting Started After Deployment

### Create your admin account

1. Wait until the deployment has finished: the Lish console (or `/var/log/stackscript.log`) ends with `Installation Complete`. Until then the credentials file does not exist yet.
1. Log in to the Compute Instance over SSH. The limited sudo user's password is generated during deployment and stored in the credentials file, so log in either as `root` with the root password you chose, or as the sudo user if you added an SSH key to the deployment.

    {{< note >}}
    Fail2Ban is active: repeated failed SSH logins block your IP address for 10 minutes. If that happens, wait, or use the Lish console.
    {{< /note >}}

1. The login message shows the panel's address. Display the credentials file (as root, replace `$USER` with the sudo user's name):

    ```command
    sudo cat /home/$USER/.credentials
    ```

    It holds the sudo user's password and the one-time link that creates the panel's admin account:

    ```output
    Sudo Username: example-user
    Sudo Password: ...

    Orchestrator panel: https://192-0-2-1.ip.linodeusercontent.com
    Create your admin account (this link works once):
    https://192-0-2-1.ip.linodeusercontent.com/setup?token=...
    ```

1. Open the link in your browser and create the admin account (name, e-mail and password). You are signed in to the dashboard.

    ![Orchestrator dashboard](orchestrator-dashboard.png)

1. Add your first site under **Sites → New site**. The full guide is at [orch.digital/docs/first-steps](https://orch.digital/docs/first-steps).

### Login credentials

| What | Where |
| :--- | :--- |
| Sudo user and password | `/home/<user>/.credentials` |
| One-time admin setup link | `/home/<user>/.credentials` (works once; afterwards log in with the account you created) |
| Panel secrets (mode 600) | `/opt/orchestrator/apps/api/.env` |

### Updates and support

Update the panel from **System → Panel update**. Each release is verified, started on a spare port to prove it boots, and rolled back automatically if it does not stay healthy. Logs: `sudo journalctl -u orchestrator-api -f`.

### E-mail notifications

New Akamai Cloud accounts have outbound SMTP ports restricted. Alerts to Telegram, Slack and Discord work straight away; for e-mail notifications, open a support ticket to lift the SMTP restriction.

Support: [orch.digital/support](https://orch.digital/support), info@orch.digital.

{{% content "marketplace-update-note-shortguide" %}}
