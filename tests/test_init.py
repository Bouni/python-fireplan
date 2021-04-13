import logging
import string
import random
import fireplan


def test_init(requests_mock):
    secret = "BA4568A-F5A89EF"
    division = "Musterhausen"
    token = "***REMOVED***"
    requests_mock.get(
        "https://fireplanapi.azurewebsites.net/api/registerV2", text=token
    )
    fp = fireplan.Fireplan(secret, division)
    assert requests_mock.called == True
    assert fp.headers["utoken"] == token
