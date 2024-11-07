import logging
import fireplan


def test_init_success(requests_mock, caplog):
    caplog.set_level(logging.INFO)
    secret = "BA4568A-F5A89EF"
    division = "Musterhausen"
    token = "***REMOVED***"
    requests_mock.get(
        "https://fireplanapi.azurewebsites.net/api/registerV2",
        text=token,
        status_code=200,
    )
    fp = fireplan.Fireplan(secret, division)
    assert requests_mock.called is True
    assert requests_mock.last_request.headers["cxsecret"] == secret
    assert requests_mock.last_request.headers["abteilung"] == division
    assert "User Token erfolgreich generiert!" in caplog.text
    assert fp.headers["utoken"] == token


def test_init_fail(requests_mock, caplog):
    secret = "INVALID-SECRET"
    division = "Musterhausen"
    requests_mock.get(
        "https://fireplanapi.azurewebsites.net/api/registerV2", text="", status_code=401
    )
    fp = fireplan.Fireplan(secret, division)
    assert requests_mock.called is True
    assert requests_mock.last_request.headers["cxsecret"] == secret
    assert requests_mock.last_request.headers["abteilung"] == division
    assert "Fehler beim generieren des User Token!" in caplog.text
    assert fp.headers["utoken"] is None
