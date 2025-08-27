import pytest


@pytest.mark.usefixtures("setup_teardown")
class TestGoogle:

    def test_title(self):
        assert "Bing" in self.driver.title
