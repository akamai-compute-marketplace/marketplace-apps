import re
from playwright.sync_api import expect
from regression_tests.pages.nemoclaw.nemoclaw_tech_docs_page import NemoclawTechDocsPage
from regression_tests.services.nemoclaw.nemoclaw_service import NemoClawService


def test_nemoclaw_cli_up(remote_exec):
    # Verifies that the NemoClaw CLI is installed and runs as its service user.
    service = NemoClawService(remote_exec)
    out, code = service.version()
    assert code == 0, f"nemoclaw CLI did not run (exit {code}): {out}"
    assert re.fullmatch(r"nemoclaw \d+\.\d+\.\d+[-+\w.]*", out), f"unexpected nemoclaw version output: {out}"


def test_nemoclaw_onboarding_starts(remote_exec):
    # Verifies that root login offers onboarding and starts the wizard; Esc leaves it before anything is saved.
    service = NemoClawService(remote_exec)
    screen = service.open_root_login()
    assert service.ONBOARDING_PROMPT in screen, f"root login did not offer onboarding:\n{screen}"

    screen = service.start_onboarding()
    assert service.WIZARD_WELCOME in screen, f"onboarding wizard did not start:\n{screen}"

    screen = service.exit_onboarding()
    service.close_root_login()
    assert service.ONBOARDING_RETRY in screen, f"onboarding wizard did not exit back to the shell:\n{screen}"


def test_nemoclaw_tech_docs(context, techdocs_url):
    """Verify that the Nemoclaw tech docs page is accessible."""
    tech_docs_page = NemoclawTechDocsPage(context)
    tech_docs_page.navigate(techdocs_url)
    expect(context, "Nemoclaw tech docs page did not load.").to_have_title("NemoClaw")
    expect(tech_docs_page.nemoclaw_header, "Nemoclaw tech docs header did not render.").to_be_visible()
