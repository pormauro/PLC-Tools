# Style codec v1 — candidate, mView 1.39.02

Evidence: fixture commit 430be959245bc174968a39995a5013a0ee022dd7; [capture log](fixtures/style-v1/README.md) and pairs.csv. This implementation is a guarded codec for the exact synthetic native layouts. It uses existing sca_core for cloning, geometry and nested CRC. No production files changed, no editor tests, no VXF writer.

## Supported candidate operations
- Text: foreground/fill RGB565, Tahoma 9/14/20, bold, top left/center, fill pattern.
- Scene: RGB565 background on matching metadata.
- Display: signed 16/32-bit (three synchronized fields), decimal/hex, 4/10 digits (native reference layouts).
- Input: signed 16/32-bit (four synchronized fields), maximum 3000/2000000000.
- Switch: Set ON/Alternating/Retention; immediate Press.action (0xffff). Prior confirm 0x0014 is not named.
- Lamp: OFF/ON RGB565 and ON pattern; preserve conditions 0/1.
- Navigation: observed Bevel style and fill color/pattern on extended native layout. NV01 changes structure and remains unexplained; do not patch old layout.
- Shapes/progress: clone references only; no proven fill/border setters or dynamic progress.

Example:
```python
from style_codec import StyleCodec
c = StyleCodec()
text = c.style(c.template("text"), "text", color="#39C7E8", font_size=20, bold=1)
text.replace_strings({"MUESTRA": "DEPROS"}).set_rect((21,7,119,33))
button = c.style(c.template("switch"), "switch", mode="retention", confirm="press_action")
```

Apply style before replacing variable-length strings. Guard matches all invariant bytes and permits known rect/style/target fields only. Different layouts fail closed. Numeric constructors select matching native layout, then retain geometry. Do not use them on unrelated widgets. RGB conversion is inferred from known palette samples, not native proof for arbitrary colors. Min D34=0, ten-digit input, numeric and button typography/colors, rounded/straight rectangle colors, scene metadata variants and native import/readback still need evidence. Do not promote the stamp project's toolchain pin until tests and editor gate pass.

CI tests verify manifest, SCA roundtrip and exact object/scene byte equivalence for 23 isolated comparisons (NV01 excluded), plus rejection tests. CI result pending at commit. 
