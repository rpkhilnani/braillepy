import pytest
from braillepy import char_to_braille, words_to_braille, __version__
from braillepy.main import braille_dict, braille_contractions

@pytest.mark.parametrize('fn', [char_to_braille, words_to_braille])
@pytest.mark.parametrize('source,expected', [('abc','⠁⠃⠉'),('ABC','⠠⠁⠠⠃⠠⠉'),('123','⠼⠁⠼⠃⠼⠉'),('“','⠦'),('',''),(' \n\t',' \n\t'),('🙂','🙂'),('⠁','⠁')])
def test_legacy(fn,source,expected):
    assert fn(source)==expected

@pytest.mark.parametrize('fn', [char_to_braille, words_to_braille])
def test_errors(fn):
    assert fn('a🙂',errors='ignore')=='⠁'
    assert fn('a🙂',errors='replace')=='⠁⠦'
    with pytest.raises(ValueError,match='U\\+1F642'):
        fn('a🙂',errors='strict')
    with pytest.raises(ValueError):
        fn('',errors='bad')
    with pytest.raises(TypeError):
        fn(123)

def test_custom_contraction(monkeypatch):
    monkeypatch.setitem(braille_contractions,'and','⠯')
    assert words_to_braille('and')=='⠯'

def test_mapping_values():
    assert all(c.isspace() or '\u2800'<=c<='\u28ff' for v in braille_dict.values() for c in v)
    assert braille_dict['(']=='⠐⠩'
    assert __version__=='2026.12.1'
