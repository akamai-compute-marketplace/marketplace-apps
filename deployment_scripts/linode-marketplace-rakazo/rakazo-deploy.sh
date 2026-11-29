#!/bin/bash
# <UDF name="user_name" label="New limited sudo user to create (lowercase)">
set -Eeuo pipefail
umask 077
exec > >(tee -a /var/log/stackscript.log) 2>&1

work_dir="$(mktemp -d)"
trap 'rm -rf -- "$work_dir"' EXIT
trap 'echo "Rakazo provisioning failed at line $LINENO" >&2' ERR

export DEBIAN_FRONTEND=noninteractive
export USER_NAME="${USER_NAME:?Set the limited sudo username}"
apt-get update
apt-get install -y --no-install-recommends ca-certificates curl git iptables openssh-server python3-venv sudo ufw
git clone --depth 1 --branch "${BRANCH:-main}" \
  "${GIT_REPO:-https://github.com/${GH_USER:-akamai-compute-marketplace}/marketplace-apps.git}" \
  "$work_dir/marketplace-apps"
cd "$work_dir/marketplace-apps/apps/linode-marketplace-rakazo"
python3 -m venv "$work_dir/ansible"
"$work_dir/ansible/bin/pip" install -r requirements.txt
"$work_dir/ansible/bin/ansible-playbook" -i localhost, site.yml
