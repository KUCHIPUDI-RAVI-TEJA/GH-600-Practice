from incidentdesk.models import Postmortem
from incidentdesk.postmortems import missing_sections


def test_complete_postmortem_has_no_missing_sections():
    postmortem = Postmortem(
        summary="The service was unavailable.",
        impact="Customers could not sign in.",
        root_cause="The database was unavailable.",
        actions=["Improve database monitoring."],
    )

    assert missing_sections(postmortem) == []


def test_draft_without_root_cause_is_missing_it():
    postmortem = Postmortem(
        summary="The service was unavailable.",
        impact="Customers could not sign in.",
        root_cause=None,
        actions=["Improve database monitoring."],
    )

    assert missing_sections(postmortem) == ["root_cause"]


def test_empty_postmortem_is_missing_every_section():
    assert missing_sections(Postmortem()) == ["summary", "impact", "root_cause", "actions"]
