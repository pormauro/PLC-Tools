"""Native-export differential regression tests, no synthetic substitution."""
import csv
import hashlib
import unittest

from sca_core import SCAError, parse_sca_bytes
from style_codec import StyleCodec, FIXTURES, rgb565, expand565

class TestStyleCodec(unittest.TestCase):
    def setUp(self):
        self.codec = StyleCodec()

    def obj(self, name, index, scene=0):
        return self.codec.project(name).scenes[scene].objects[index]

    def same(self, candidate, expected):
        self.assertEqual(candidate.to_bytes(), expected.to_bytes())

    def test_manifest_and_roundtrip(self):
        for line in (FIXTURES / "SHA256SUMS").read_text().splitlines():
            sha, name = line.split()
            with self.subTest(name=name):
                raw = (FIXTURES / name).read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(), sha)
                if name.endswith(".sca"):
                    p = parse_sca_bytes(raw)
                    self.assertEqual(parse_sca_bytes(p.build()).payload_bytes(), p.payload_bytes())
        self.assertEqual((FIXTURES/"texto_A.sca").read_bytes(), (FIXTURES/"texto_A_repetido.sca").read_bytes())

    def test_text_pairs(self):
        for a,b,settings in [
            ("texto_A","texto_C",{"color":"#FF00FF"}),
            ("texto_A","texto_D",{"color":"#00FFFF"}),
            ("texto_D","texto_E",{"font_size":14}),
            ("texto_E","texto_F",{"font_size":20}),
            ("texto_F","texto_G",{"bold":1}),
            ("texto_G","texto_H",{"align":"left"}),
            ("texto_H","texto_I",{"fill_pattern":1}),
            ("texto_I","texto_J",{"fill_color":"#00FF00"}),
        ]:
            with self.subTest(a=a,b=b):
                self.same(self.codec.style(self.obj(a,0),"text",**settings), self.obj(b,0))

    def test_scene_background(self):
        for a,b,color in [("texto_J","texto_K","#FFFFFF"),("texto_K","texto_L","#0000FF")]:
            with self.subTest(a=a,b=b):
                p=self.codec.project(a)
                p.scenes[0]=self.codec.background(p.scenes[0],color)
                self.assertEqual(p.payload_bytes(),self.codec.project(b).payload_bytes())

    def test_display(self):
        for a,b,kwargs in [
            ("texto_L","texto_M",{"bits":32}),
            ("texto_M","texto_N",{"format":"hex"}),
            ("texto_M","texto_O",{"digits":10}),
        ]:
            with self.subTest(a=a,b=b):
                self.same(self.codec.display(self.obj(a,1),**kwargs),self.obj(b,1))
        self.assertEqual(self.codec.display_info(self.obj("texto_O",1)),{"bits":32,"format":"decimal","digits":10})

    def test_input(self):
        for a,b,kwargs in [
            ("texto_O","texto_P",{"bits":32}),
            ("texto_P","texto_Q",{"maximum":2000000000}),
        ]:
            with self.subTest(a=a,b=b):
                self.same(self.codec.numeric_input(self.obj(a,2),**kwargs),self.obj(b,2))
        self.assertEqual(self.codec.input_info(self.obj("texto_Q",2)),{"bits":32,"max":2000000000})

    def test_switch(self):
        for a,b,kwargs in [
            ("texto_Q","pulso_R",{"mode":"retention"}),
            ("pulso_R","pulso_S",{"mode":"alternating"}),
            ("pulso_R","pulso_T",{"confirm":"press_action"}),
        ]:
            with self.subTest(a=a,b=b):
                self.same(self.codec.style(self.obj(a,3),"switch",**kwargs), self.obj(b,3))

    def test_lamp(self):
        for a,b,kwargs in [
            ("pulso_T","lampara_U",{"off_color":0xfcc0}),
            ("lampara_U","lampara_V",{"on_color":0x0010}),
            ("lampara_V","lampara_W",{"on_pattern":2}),
        ]:
            with self.subTest(a=a,b=b):
                self.same(self.codec.style(self.obj(a,4),"lamp",**kwargs), self.obj(b,4))

    def test_navigation(self):
        for a,b,kwargs in [
            ("nav_X","nav_Y",{"style":0}),
            ("nav_Z","nav_AA",{"fill_color":0x34cc}),
        ]:
            with self.subTest(a=a,b=b):
                self.same(self.codec.style(self.obj(a,5),"nav",**kwargs), self.obj(b,5))

    def test_references_and_fail_closed(self):
        for kind,sig,size in [("rectangle",(3,0),56),("round_rectangle",(4,0),56),("progress_constant",(6,1),108)]:
            obj=self.codec.template(kind)
            self.assertEqual((obj.header_a,obj.header_b),sig)
            self.assertEqual(len(obj.body),size)
        self.assertEqual(rgb565("#FF00FF"),0xf81f)
        self.assertEqual(rgb565("#00FFFF"),0x07ff)
        self.assertEqual(expand565(0x07ff),"#00FFFF")
        with self.assertRaises(SCAError):
            self.codec.style(self.codec.template("lamp"),"text",color="#FFFFFF")
        obj=self.codec.template("text")
        raw=bytearray(obj.body);raw[21]^=1;obj.body=bytes(raw)
        with self.assertRaises(SCAError):
            self.codec.style(obj,"text",color="#FFFFFF")
        with self.assertRaises(SCAError):
            self.codec.style(self.codec.template("text"),"text",font_size=19)
        with self.assertRaises(SCAError):
            self.codec.style(self.codec.template("rectangle"),"text",color=0)
        with self.assertRaises(SCAError):
            self.codec.numeric_input(self.codec.template("input"),bits=16,maximum=2000000000)


    def test_numeric_label_candidate(self):
        from sca_core import decode_qstring
        for kind, name, index, font_offset in [
            ("display", "texto_M", 1, 78),
            ("display", "texto_O", 1, 90),
            ("input", "texto_P", 2, 78),
            ("input", "texto_Q", 2, 78),
        ]:
            with self.subTest(kind=kind, name=name):
                original = self.obj(name,index)
                before = original.body
                font, end = decode_qstring(before,font_offset)
                self.assertEqual(font,"Tahoma")
                candidate = self.codec.numeric_label_candidate(
                    original,kind,font_size=20,bold=1,color="#E2EDF5",
                    align="center",fill_color="#1B2834",fill_pattern=1)
                self.assertEqual(original.body,before)
                self.assertEqual(candidate.strings,original.strings)
                self.assertEqual(candidate.rect,original.rect)
                mask = {44,45,48,end,end+5,end+6,end+7,end+10}
                self.assertTrue(all(a==b for i,(a,b) in enumerate(zip(before,candidate.body)) if i not in mask))
                self.assertEqual(candidate.body[end],20)
                self.assertEqual(candidate.body[end+5],1)
                self.assertEqual(int.from_bytes(candidate.body[end+6:end+8],"little"),rgb565("#E2EDF5"))
                project = self.codec.project(name)
                project.scenes[0].objects[index] = candidate
                restored = parse_sca_bytes(project.build())
                self.same(restored.scenes[0].objects[index],candidate)
        with self.assertRaises(SCAError):
            self.codec.numeric_label_candidate(self.codec.template("text"),"display",font_size=20)
        with self.assertRaises(SCAError):
            self.codec.numeric_label_candidate(self.codec.template("input"),"input",bits=16)

    def test_native_inventory_for_next_style_pairs(self):
        # Publish the original decoded bytes as text in Actions. This is an
        # evidence report, NOT an assertion that an unknown offset is a setter.
        import json
        from sca_core import scan_qstrings
        records = []
        for name in ("texto_A","texto_M","texto_O","texto_P","texto_Q",
                     "pulso_T","lampara_V","nav_X","nav_AA",
                     "nav_AB","nav_AC","nav_AD","nav_AE"):
            project = self.codec.project(name)
            for si,scene in enumerate(project.scenes):
                for oi,obj in enumerate(scene.objects):
                    records.append({"fixture":name,"scene":si,"index":oi,
                        "type":[obj.header_a,obj.header_b],
                        "rect":obj.rect,"meta":scene.meta.hex(),
                        "strings":scan_qstrings(obj.body),"body":obj.body.hex()})
        print("\nNATIVE_STYLE_INVENTORY_BEGIN")
        for record in records:
            print(json.dumps(record,ensure_ascii=True,separators=(",",":")))
        print("NATIVE_STYLE_INVENTORY_END")

if __name__=="__main__":
    unittest.main()
