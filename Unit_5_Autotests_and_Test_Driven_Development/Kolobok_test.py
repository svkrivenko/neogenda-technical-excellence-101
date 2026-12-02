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


def test_has_section_1(text):
    assert '## 1. Как колобок появился' in text


def test_has_subheader_3_1(text):
    assert '### 3.1 Заяц' in text


def test_has_gray_wolf(text):
    lowered = text.lower()
    forms = (
        'серый волк',    # именительный
        'серого волка',  # родительный и винительный
        'серому волку',  # дательный
        'серым волком',  # творительный
        'сером волке',   # предложный
    )
    assert any(form in lowered for form in forms)