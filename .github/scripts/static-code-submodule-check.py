import subprocess
import sys

SUBMODULE_PATH = 'apps/linode_helpers'
HELPERS_URL = 'https://github.com/akamai-compute-marketplace/linode_helpers.git'


def run_git(*args):
    return subprocess.run(['git', *args], check=True, stdout=subprocess.PIPE, text=True).stdout


def get_current_pointer():
    output = run_git('ls-tree', 'HEAD', SUBMODULE_PATH)
    return output.split()[2]


def get_latest_commit():
    return run_git('ls-remote', HELPERS_URL, 'HEAD').split()[0]


def main():
    current = get_current_pointer()
    latest = get_latest_commit()

    if current != latest:
        print(f'ERROR: {SUBMODULE_PATH} points to {current[:7]}, expected latest linode_helpers commit {latest[:7]}')
        print('To bump to the latest commit, run from the repo root:')
        print(f'  git submodule update --init --remote {SUBMODULE_PATH}')
        print(f'  git add {SUBMODULE_PATH}')
        print(f'  git commit -m "bump linode_helpers to {latest[:7]}"')
        sys.exit(1)

    print(f'{SUBMODULE_PATH} points to latest linode_helpers commit {latest[:7]}')


if __name__ == '__main__':
    main()
