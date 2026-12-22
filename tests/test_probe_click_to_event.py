"""PROBE ONLY: how long after Selenium's click() returns does the event handler run?"""
import json
import os
import time
from pathlib import Path

import pytest

from nicegui import ui
from nicegui.testing import Screen


@pytest.mark.parametrize('part', range(4))
def test_click_to_event(screen: Screen, part: int):
    handled = []

    @ui.page('/')
    def page():
        ui.button('Button', on_click=lambda: handled.append(time.perf_counter()))

    screen.open('/')
    button = screen.find('Button')
    lags = []
    for i in range(250):
        button.click()
        returned = time.perf_counter()
        while len(handled) <= i:
            time.sleep(0.0005)
        lags.append((handled[i] - returned) * 1000)
        time.sleep(0.02)
    Path(f'lags-{os.environ["LABEL"]}-{part}.json').write_text(json.dumps(lags))
