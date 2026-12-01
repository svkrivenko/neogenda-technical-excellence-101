# -*- coding: utf-8 -*-

import os
import pytest


@pytest.fixture()
def change_test_dir(request):
    os.chdir(request.fspath.dirname)
    yield
    os.chdir(request.config.invocation_dir)


@pytest.fixture()
def text(change_test_dir):
    with open('./Kolobok.md', mode='r', encoding="utf-8") as output_file:
        return output_file.read()


def test_has_header(text):
    assert '# Сказка про колобка' in text


def test_has_subheader_3_4(text):
    assert '### 3.4 Медведь' in text


def test_no_gray_dog(text):
    lowered = text.lower()
    assert 'серая собака' not in lowered and 'собака серая' not in lowered


def test_meets_gray_wolf(text):
    assert 'серый волк' in text.lower()