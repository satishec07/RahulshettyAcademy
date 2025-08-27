import pytest
from pageObjects.dragDrop import DragDrop


@pytest.mark.usefixtures('setup_teardown')
class TestDragDrop:
    def test_dropDown(self):
        dragdrop = DragDrop(self.driver)
