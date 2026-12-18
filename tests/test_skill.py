import json, os, sys, tempfile, unittest
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,"scripts"))
from PIL import Image
from route_request import route
from validate_profile import validate
from originality_score import score
from slice_scroll import slice_scroll
from contact_sheet import contact_sheet
from make_pdf import make_pdf
from check_export import check
from contrast_check import ratio
from validate_skill import validate as validate_skill

class ComicForgeTests(unittest.TestCase):
    def test_structure(self): self.assertTrue(validate_skill(ROOT)["valid"])
    def test_router_mix(self):
        r=route("Buat mix cultivation 40% system 30% komedi 20% misteri 10%")
        self.assertEqual(r["mode"],"mix"); self.assertIn("cultivation",r["genres"])
    def test_profiles(self):
        for name in ["sembilan-menit.json","guru-tanpa-nama.json","pintu-terakhir.json"]:
            data=json.load(open(os.path.join(ROOT,"profiles",name)))
            self.assertEqual(validate(data),[])
    def test_originality(self):
        data=json.load(open(os.path.join(ROOT,"examples/sample-originality.json")))
        self.assertTrue(score(data)["pass"])
    def test_generic_rejected(self):
        data={k:4 for k in ["premise","world_rules","characters","visual","episode_engine"]}
        self.assertFalse(score(data)["pass"])
    def test_image_scripts(self):
        with tempfile.TemporaryDirectory() as d:
            src=os.path.join(d,"scroll.png"); Image.new("RGB",(800,2600),"navy").save(src)
            slices=slice_scroll(src,os.path.join(d,"slices"),1280)
            self.assertEqual(len(slices),3)
            self.assertTrue(check(slices[0],800,1280)["valid"])
            sheet=contact_sheet(slices,os.path.join(d,"sheet.png"),cols=3)
            self.assertTrue(os.path.isfile(sheet))
            pdf=make_pdf(slices,os.path.join(d,"comic.pdf"))
            self.assertTrue(os.path.getsize(pdf)>0)
    def test_contrast(self):
        self.assertGreater(ratio("#000000","#ffffff"),20)
        self.assertLess(ratio("#777777","#888888"),2)

if __name__=="__main__": unittest.main()
