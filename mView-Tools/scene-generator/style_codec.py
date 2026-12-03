"""Evidence-bounded mView 1.39.02 SCA style codec.

Only supported fixture layouts are accepted. Apply styles BEFORE replacing text,
addresses or other variable-length QStrings. No VXF writer, no editor acceptance.
"""
from __future__ import annotations

from pathlib import Path
import struct

from sca_core import SCAError, SCAObject, SCAScene, read_sca, decode_qstring, encode_qstring

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "style-v1"

# Field offsets are relative to object body, excluding type/size/CRC.
# All enum choices below are observed in the native exports.
TEXT = {"color": (108, 2), "font_size": (102, 1), "bold": (107, 1),
        "align": (112, 1), "fill_pattern": (48, 1), "fill_color": (44, 2)}
SWITCH = {"mode": (0, 1), "confirm": (64, 2)}
LAMP = {"off_color": (100, 2), "on_color": (246, 2), "on_pattern": (250, 1)}
NAV = {"style": (24, 1), "fill_color": (84, 2), "fill_pattern": (88, 1)}
MODES = {"set_on": 0, "alternating": 2, "retention": 3}
ALIGN = {"left": 0, "center": 1}
ENUMS = {"font_size": {9, 14, 20}, "bold": {0, 1}, "align": {0, 1},
         "fill_pattern": {0, 1}, "mode": {0, 2, 3},
         "confirm": {0x0014, 0xffff}, "on_pattern": {1, 2}, "style": {0, 1}}

def rgb565(rgb: str) -> int:
    """RGB888 hex -> RGB565 candidate, truncation to 5/6/5 bits.
    Known palette samples support RGB565; arbitrary RGB awaits editor readback.
    """
    if not isinstance(rgb, str) or len(rgb) != 7 or rgb[0] != "#":
        raise SCAError("expected #RRGGBB")
    try:
        r, g, b = (int(rgb[i:i+2], 16) for i in (1, 3, 5))
    except ValueError as exc:
        raise SCAError("invalid RGB") from exc
    return ((r >> 3) << 11) | ((g >> 2) << 5) | (b >> 3)

def expand565(value: int) -> str:
    if type(value) is not int or not 0 <= value <= 65535:
        raise SCAError("invalid RGB565")
    r, g, b = (value >> 11), (value >> 5) & 63, value & 31
    return f"#{(r << 3) | (r >> 2):02X}{(g << 2) | (g >> 4):02X}{(b << 3) | (b >> 2):02X}"

def get(body, offset, width=1):
    return int.from_bytes(body[offset:offset+width], "little")

def put(body, offset, width, value):
    if type(value) is not int or not 0 <= value < 1 << (8*width):
        raise SCAError("field out of range")
    body[offset:offset+width] = value.to_bytes(width, "little")

class StyleCodec:
    """Strict fixture-family codec; reject unknown layouts, never guess offsets."""

    def __init__(self, directory=FIXTURES):
        self.directory = Path(directory)
        self._cache = {}

    def project(self, name):
        if name not in self._cache:
            self._cache[name] = read_sca(self.directory / (name + ".sca"))
        return self._cache[name].clone()

    def template(self, kind):
        refs = {"text": ("texto_A", 0, 0), "display": ("texto_M", 0, 1),
                "input": ("texto_P", 0, 2), "switch": ("pulso_T", 0, 3),
                "lamp": ("lampara_V", 0, 4), "nav": ("nav_AA", 0, 5),
                "rectangle": ("nav_AE", 1, 1), "round_rectangle": ("nav_AC", 0, 7),
                "progress_constant": ("nav_AD", 0, 6)}
        if kind not in refs:
            raise SCAError("unsupported fixture kind")
        name, scene, index = refs[kind]
        return self.project(name).scenes[scene].objects[index].clone()

    @staticmethod
    def _guard(obj, reference, fields, *, navigation=False):
        if (obj.header_a, obj.header_b, len(obj.body)) != (reference.header_a, reference.header_b, len(reference.body)):
            raise SCAError("unsupported widget signature/length")
        mask = set(range(4, 20))  # known geometry
        for offset, width in fields.values():
            mask.update(range(offset, offset+width))
        if navigation:
            mask.update(range(len(obj.body)-4, len(obj.body)))
        if any(a != b for i, (a, b) in enumerate(zip(obj.body, reference.body)) if i not in mask):
            raise SCAError("unsupported widget body; style before QString replacement")

    def _fixed(self, obj, kind):
        fields = {"text": TEXT, "switch": SWITCH, "lamp": LAMP, "nav": NAV}.get(kind)
        if fields is None:
            raise SCAError("unsupported fixed style family")
        self._guard(obj, self.template(kind), fields, navigation=kind == "nav")
        return fields

    def decode(self, obj, kind):
        fields = self._fixed(obj, kind)
        return {name: get(obj.body, offset, width) for name, (offset, width) in fields.items()}

    def style(self, obj, kind, **values):
        fields = self._fixed(obj, kind)
        body = bytearray(obj.body)
        for name, value in values.items():
            if name not in fields:
                raise SCAError("unverified property: " + name)
            if name.endswith("color") and isinstance(value, str):
                value = rgb565(value)
            if name == "mode" and isinstance(value, str):
                value = MODES.get(value, -1)
            if name == "align" and isinstance(value, str):
                value = ALIGN.get(value, -1)
            if name == "confirm" and value == "press_action":
                value = 0xffff
            if name in ENUMS and value not in ENUMS[name]:
                raise SCAError("unverified enum: " + name)
            put(body, *fields[name], value)
        result = obj.clone()
        result.body = bytes(body)
        return result

    def background(self, scene: SCAScene, color):
        # Only the tested 34-byte scene metadata layout, exact invariant bytes.
        reference = self.project("texto_K").scenes[0].meta
        if len(scene.meta) != 34 or scene.meta[:22] != reference[:22] or scene.meta[24:] != reference[24:]:
            raise SCAError("unsupported scene metadata layout")
        out = scene.clone()
        body = bytearray(out.meta)
        put(body, 22, 2, rgb565(color) if isinstance(color, str) else color)
        out.meta = bytes(body)
        return out

    def _display_layout(self, obj):
        # 4 and 10-digit samples: digit count, presentation and three width fields.
        for name, shift in (("texto_M", 0), ("texto_O", 12)):
            ref = self.project(name).scenes[0].objects[1]
            fields = {"format": (130+shift, 1),
                      "width1": (134+shift, 1), "width2": (150+shift, 1),
                      "width3": (160+shift, 1)}
            try:
                self._guard(obj, ref, fields)
            except SCAError:
                continue
            return shift, fields
        raise SCAError("unsupported display layout")

    def display_info(self, obj):
        shift, fields = self._display_layout(obj)
        raw = [get(obj.body, fields[k][0]) for k in ("width1", "width2", "width3")]
        if len(set(raw)) != 1 or raw[0] not in (3, 5):
            raise SCAError("inconsistent or unknown display width")
        fmt = get(obj.body, fields["format"][0])
        if fmt not in (0, 2):
            raise SCAError("unknown display format")
        return {"bits": 16 if raw[0] == 3 else 32, "format": "decimal" if fmt == 0 else "hex",
                "digits": get(obj.body, 122+shift)}

    def display(self, obj, *, bits=None, digits=None, format=None):
        info = self.display_info(obj)
        shift, fields = self._display_layout(obj)
        bits = info["bits"] if bits is None else bits
        digits = info["digits"] if digits is None else digits
        format = info["format"] if format is None else format
        if bits not in (16, 32) or digits not in (4, 10) or format not in ("decimal", "hex"):
            raise SCAError("unverified display setting")
        # Reuse the proven native digit layout, rather than guessing extra offsets.
        target = self.project("texto_M" if digits == 4 else "texto_O").scenes[0].objects[1]
        target.set_rect(obj.rect)
        _, target_fields = self._display_layout(target)
        body = bytearray(target.body)
        for key in ("width1", "width2", "width3"):
            put(body, *target_fields[key], 3 if bits == 16 else 5)
        put(body, *target_fields["format"], 0 if format == "decimal" else 2)
        target.body = bytes(body)
        return target

    def _input_layout(self, obj):
        # P -> Q adds six UTF-16 code units to Max, shifting trailing width fields.
        for name, shift in (("texto_P", 0), ("texto_Q", 12)):
            ref = self.project(name).scenes[0].objects[2]
            fields = {"width1": (226, 1), "width2": (242, 1),
                      "width3": (260+shift, 1), "width4": (274+shift, 1)}
            try:
                self._guard(obj, ref, fields)
            except SCAError:
                continue
            return fields
        raise SCAError("unsupported numeric input layout")

    def input_info(self, obj):
        fields = self._input_layout(obj)
        raw = [get(obj.body, offset) for offset, _ in fields.values()]
        if len(set(raw)) != 1 or raw[0] not in (3, 5):
            raise SCAError("inconsistent or unknown input width")
        maximum, _ = decode_qstring(obj.body, 246)
        if maximum not in ("3000", "2000000000"):
            raise SCAError("unknown max field")
        return {"bits": 16 if raw[0] == 3 else 32, "max": int(maximum)}

    def numeric_input(self, obj, *, bits=None, maximum=None):
        info = self.input_info(obj)
        bits = info["bits"] if bits is None else bits
        maximum = info["max"] if maximum is None else maximum
        if bits not in (16, 32) or maximum not in (3000, 2000000000):
            raise SCAError("unverified input setting")
        if bits == 16 and maximum > 32767:
            raise SCAError("maximum does not fit signed 16-bit")
        result = self.project("texto_P" if maximum == 3000 else "texto_Q").scenes[0].objects[2]
        result.set_rect(obj.rect)
        fields = self._input_layout(result)
        body = bytearray(result.body)
        for offset, width in fields.values():
            put(body, offset, width, 3 if bits == 16 else 5)
        result.body = bytes(body)
        return result

    def numeric_label_candidate(self, obj, kind, **values):
        """Candidate common Label fields; NOT native numeric-style readback.

        The numeric widget stores the same Tahoma QString / label prefix as
        static text. Fixed native layouts are checked before writing. Keep this
        separate from style(), whose setters have isolated native evidence.
        Apply after display()/numeric_input() and before replacing QStrings.
        """
        if kind == "display":
            shift, functional = self._display_layout(obj)
            font_offset = 78 + shift
        elif kind == "input":
            functional = self._input_layout(obj)
            font_offset = 78
        else:
            raise SCAError("unsupported numeric label family")
        font, end = decode_qstring(obj.body, font_offset)
        if font != "Tahoma":
            raise SCAError("unexpected numeric font anchor")
        fields = {"font_size": (end, 1), "bold": (end+5, 1),
                  "color": (end+6, 2), "align": (end+10, 1),
                  "fill_color": (44, 2), "fill_pattern": (48, 1)}
        # The same offsets relative to the font terminator are observed in
        # static labels. Never touch numeric width, mask, limits or address.
        touched = {i for off, width in fields.values() for i in range(off, off+width)}
        protected = {i for off, width in functional.values() for i in range(off, off+width)}
        if touched & protected or max(touched) >= len(obj.body):
            raise SCAError("numeric label fields overlap protected data")
        body = bytearray(obj.body)
        for name, value in values.items():
            if name not in fields:
                raise SCAError("unverified numeric label property: " + name)
            if name.endswith("color") and isinstance(value, str):
                value = rgb565(value)
            if name == "align" and isinstance(value, str):
                value = ALIGN.get(value, -1)
            if name in ENUMS and value not in ENUMS[name]:
                raise SCAError("unverified numeric label enum: " + name)
            put(body, *fields[name], value)
        result = obj.clone()
        result.body = bytes(body)
        return result
