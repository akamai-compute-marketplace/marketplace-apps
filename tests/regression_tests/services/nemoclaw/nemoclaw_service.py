import shlex
import time


class NemoClawService:
    """
    CLI and first-login onboarding actions for NemoClaw over SSH
    """

    CLI = "/usr/local/bin/nemoclaw"
    USER = "nemoclaw"
    TMUX_SESSION = "nemoclaw-onboarding"
    ONBOARDING_PROMPT = "Do you want to run the nemoclaw onboard wizard?"
    WIZARD_WELCOME = "Welcome to NemoClaw"
    ONBOARDING_RETRY = "Try Onboarding again by logging in"

    def __init__(self, remote_exec):
        self._run = remote_exec

    def version(self):
        out, _, code = self._run(f"runuser -u {self.USER} -- {self.CLI} --version </dev/null")
        return out, code

    def open_root_login(self):
        self.close_root_login()
        self._run(f"tmux new-session -d -s {self.TMUX_SESSION} -x 200 -y 50 'bash -l'")
        return self._wait_for_screen(self.ONBOARDING_PROMPT)

    def start_onboarding(self):
        self._send_keys("y", "Enter")
        return self._wait_for_screen(self.WIZARD_WELCOME, timeout=120)

    def exit_onboarding(self):
        self._send_keys("Escape")
        return self._wait_for_screen(self.ONBOARDING_RETRY)

    def close_root_login(self):
        self._run(f"tmux kill-session -t {self.TMUX_SESSION} 2>/dev/null || true")

    def _send_keys(self, *keys):
        self._run(f"tmux send-keys -t {self.TMUX_SESSION} {shlex.join(keys)}")

    def _wait_for_screen(self, text, timeout=60):
        deadline = time.monotonic() + timeout
        while True:
            screen, _, _ = self._run(f"tmux capture-pane -p -t {self.TMUX_SESSION}")
            if text in screen or time.monotonic() > deadline:
                return screen
            time.sleep(2)
