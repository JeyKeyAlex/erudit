from erudit.core.greeting import greeting


def test_greeting_addresses_user_by_name() -> None:
    assert greeting("Аня") == "Привет, Аня! Это бот Erudit."
