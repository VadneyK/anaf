"""Every language with a lashon kit: the kit gives the same switch settings as config/language_switches.json (while the config entry is
kept as the fallback, 2026-12-12)."""
import pytest

from lexeme_aligner import kit_settings, language_switches as lsw

kits = pytest.importorskip("lashon.kits")


@pytest.mark.parametrize("iso", kits.available())
def test_kit_equals_config(iso, monkeypatch):
    for name in kit_settings.KIT_SWITCHES:
        k = kit_settings.setting(name, iso)
        monkeypatch.setenv("ALIGNER_KITS", "0"); c = kit_settings.setting(name, iso); monkeypatch.delenv("ALIGNER_KITS")
        assert (k is None) == (c is None), (iso, name)
        if k is None:
            continue
        assert k["from"] == f"lashon kit {iso}" and c["from"] == "config"
        assert {f: k[f] for f in ("value", "measured_on", "list")} == {f: c[f] for f in ("value", "measured_on", "list")}, (iso, name)


def test_language_without_kit_reads_config(monkeypatch):
    """A language lashon has no kit for reads the config (simulated: kits.available() empty; every language with a switch may get a kit)."""
    monkeypatch.setattr(kits, "available", lambda: [])
    s = kit_settings.setting("verb_complex", "hin")
    assert s is not None and s["from"] == "config" and s["value"] == lsw._config()["verb_complex"]["hin"]["value"] and s["list"]


def test_switch_off_by_environment(monkeypatch):
    monkeypatch.setenv("ALIGNER_VERB_COMPLEX", "0")
    assert kit_settings.setting("verb_complex", "hin") is None
