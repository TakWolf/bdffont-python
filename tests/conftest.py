from pathlib import Path

import pytest
from pytest import FixtureRequest


@pytest.fixture(scope='session')
def project_root_dir() -> Path:
    return Path(__file__).parents[1]


@pytest.fixture(scope='session')
def assets_dir(project_root_dir: Path) -> Path:
    return project_root_dir.joinpath('assets')


@pytest.fixture(
    params=[
        ('demo', 'demo.bdf'),
        ('misaki', 'misaki_gothic.bdf'),
        ('misaki', 'misaki_gothic_2nd.bdf'),
        ('misaki', 'misaki_mincho.bdf'),
        ('unifont', 'unifont-18.0.01.bdf'),
    ],
    ids=repr,
)
def test_font_path(
        request: FixtureRequest,
        assets_dir: Path,
) -> Path:
    font_dir, font_file_name = request.param
    return assets_dir.joinpath(font_dir, font_file_name)
