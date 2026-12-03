from otree.api import *
from pathlib import Path


doc = """
Introduction for the retest (wave 2): consent, entry of the participant code from wave 1
and general instructions. The code is checked against _used_codes.txt (all codes issued
in wave 1, copied from the lab server), so both waves can be linked.
"""

# codes issued in wave 1 (copy _used_codes.txt from the lab server next to settings.py)
USED_CODES_FILE = Path(__file__).resolve().parent.parent / "_used_codes.txt"


def wave1_codes():
    if not USED_CODES_FILE.exists():
        return set()
    return {line.strip() for line in USED_CODES_FILE.read_text(encoding="utf-8").splitlines() if line.strip()}


class C(BaseConstants):
    NAME_IN_URL = 'intro'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1


class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass


class Player(BasePlayer):
    participant_code = models.StringField(label="")

    consent = models.BooleanField(
        label="Souhlasíte s účastí ve studii?",
        choices=[
            [True, "Souhlasím a chci pokračovat"],
            [False, "Nesouhlasím"],
        ],
        widget=widgets.RadioSelect,
    )


# PAGES
class Intro(Page):
    pass


class Consent(Page):
    form_model = 'player'
    form_fields = ['consent']

    @staticmethod
    def error_message(player, values):
        if not values['consent']:
            return ("Bez souhlasu s účastí nelze ve studii pokračovat. "
                    "Pokud se studie nechcete zúčastnit, zvedněte prosím ruku "
                    "a vyčkejte příchodu administrátora.")


class Kod(Page):
    form_model = 'player'
    form_fields = ['participant_code']

    @staticmethod
    def error_message(player, values):
        code = values['participant_code'].strip()
        if code not in wave1_codes():
            return ("Tento kód nebyl nalezen. Zkontrolujte ho prosím. "
                    "Pokud si kód nepamatujete, zvedněte ruku a vyčkejte příchodu administrátora.")

    @staticmethod
    def before_next_page(player, timeout_happened):
        player.participant_code = player.participant_code.strip()
        player.participant.participant_code = player.participant_code


class ObecneInstrukce(Page):
    pass


page_sequence = [Intro, Consent, Kod, ObecneInstrukce]
