---
title: Deploy Rakazo on Akamai Cloud
description: Run Rakazo on Ubuntu and create your first account over an SSH tunnel.
---

Rakazo is an open-source application for self-hosting a team of AI bots. Use
Ubuntu 24.04 LTS with at least 2 vCPUs and 4 GB RAM. Choose a larger instance
if several bot computers will run at the same time.

## Configure the deployment

1. Select an SSH public key when creating the instance.
2. Enter a new lowercase limited sudo username, for example `rakazo-admin`.
   See the [limited sudo user guide](https://github.com/linode/docs/blob/develop/docs/products/tools/marketplace/_shortguides/marketplace-required-limited-user-fields-shortguide/index.md).
3. Allow several minutes for the installer to download the images and start the
   containers. The provisioning log is `/var/log/stackscript.log`.

## Sign in

1. Open a tunnel from your computer. Substitute the username and IP address
   you used to deploy the instance.

   ```sh
   ssh -N -L 5173:127.0.0.1:5173 rakazo-admin@YOUR_INSTANCE_IP
   ```

2. Open [http://127.0.0.1:5173](http://127.0.0.1:5173) and create your
   Rakazo account. Use the same email and password to sign in again.
3. Connect your model provider in Rakazo. Model credentials are supplied
   by the operator through the application.
4. To make Rakazo public, point a domain at the instance, then run
   `sudo bash /opt/rakazo/setup-server.sh --domain app.example.com --close-signup`.
   Open the domain over HTTPS and sign in with the account you created.

The SSH account uses the selected public key. The first Rakazo account is
created through the web interface. Service credentials are generated on the
server and stored in root-readable `/opt/rakazo/.env`. Back up the database
and retain the instance's encryption key securely.

[Self-hosting guide](https://github.com/elie222/rakazo/blob/v0.16.0/docs/self-host.md) · [Project and support](https://github.com/elie222/rakazo)
