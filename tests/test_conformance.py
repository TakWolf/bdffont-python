from pathlib import Path

from bdffont import BdfFont


def test_load_save(test_font_path: Path, tmp_path: Path) -> None:
    save_path = tmp_path.joinpath(test_font_path.name)
    font = BdfFont.load(test_font_path)
    font.save(save_path)
    assert test_font_path.read_bytes().replace(b'\r\n', b'\n').replace(b'\nBITMAP \n', b'\nBITMAP\n') == save_path.read_bytes()


def test_parse_dump(test_font_path: Path) -> None:
    data = test_font_path.read_text('utf-8')
    font = BdfFont.parse(data)
    assert font.dump_to_string() == data.replace('\r\n', '\n').replace('\nBITMAP \n', '\nBITMAP\n')
