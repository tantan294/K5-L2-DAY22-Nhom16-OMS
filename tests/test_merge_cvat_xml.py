import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "merge_cvat_xml", Path(__file__).resolve().parents[1] / "src" / "merge_cvat_xml.py"
)
mc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mc)

MANIFEST = {
    f"d22_wb{i:02d}.jpg": {"file_name": f"d22_wb{i:02d}.jpg", "width": 960, "height": 640,
                           "pose_required": i in (1, 3)}
    for i in (1, 2, 3)
}


def _xml(tmp_path, name, images, meta=True):
    body = "".join(
        f'<image id="{k}" name="{n}" width="{w}" height="640">'
        f'<box label="person" occluded="0" xtl="1" ytl="1" xbr="50" ybr="50" z_order="0"/></image>'
        for k, (n, w) in enumerate(images)
    )
    meta_xml = "<meta><task><name>x</name></task></meta>" if meta else ""
    p = tmp_path / name
    p.write_text(f'<?xml version="1.0"?><annotations><version>1.1</version>{meta_xml}{body}</annotations>',
                 encoding="utf-8")
    return p


def test_merge_sorts_renumbers_and_drops_meta(tmp_path):
    a = _xml(tmp_path, "a.xml", [("d22_wb03.jpg", 960)])
    b = _xml(tmp_path, "b.xml", [("d22_wb02.jpg", 960), ("d22_wb01.jpg", 960)])
    data, errors = mc.merge([a, b], MANIFEST, "oms")
    assert errors == []
    text = data.decode()
    assert "<meta>" not in text
    assert text.index('id="0" name="d22_wb01.jpg"') < text.index('id="2" name="d22_wb03.jpg"')
    assert text.count("<box ") == 3


def test_duplicate_missing_size_and_scope_are_errors(tmp_path):
    a = _xml(tmp_path, "a.xml", [("d22_wb01.jpg", 960), ("d22_wb02.jpg", 1000)])
    b = _xml(tmp_path, "b.xml", [("d22_wb01.jpg", 960)])
    data, errors = mc.merge([a, b], MANIFEST, "pose")
    assert data is None
    joined = "\n".join(errors)
    assert "không thuộc phạm vi pose" in joined      # wb02 không cần pose
    assert "có trong cả a.xml và b.xml" in joined    # wb01 trùng
    assert "thiếu ảnh: d22_wb03.jpg" in joined


def test_allow_partial(tmp_path):
    a = _xml(tmp_path, "a.xml", [("d22_wb01.jpg", 960)])
    data, errors = mc.merge([a], MANIFEST, "oms", allow_partial=True)
    assert errors == [] and b"d22_wb01.jpg" in data
