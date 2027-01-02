from incidentdesk.models import Postmortem
from incidentdesk.postmortems import missing_sections


def make_postmortem(**sections) -> Postmortem:
    filled = {"summary": "Logins failed for 20 minutes", "impact": "Some customers could not sign in",
              "root_cause": "An expired certificate", "actions": ["Alert before certificates expire"]}
    return Postmortem(**{**filled, **sections})


def test_nothing_is_missing_when_all_sections_are_filled_in():
    assert missing_sections(make_postmortem()) == []


def test_draft_without_a_root_cause():
    assert missing_sections(make_postmortem(root_cause=None)) == ["root_cause"]


def test_empty_postmortem_misses_all_sections_in_order():
    assert missing_sections(Postmortem()) == ["summary", "impact", "root_cause", "actions"]
