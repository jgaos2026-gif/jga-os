"""Software-only corruption tests for sb712/radiation_simulation.py (2026-12-17).

This is a SOFTWARE fault-injection simulation (bit flips, truncation,
deletion, ledger edits in files). It is not radiation testing and not
physical qualification of any kind.

Checks: a bit flip, random byte change, truncation and deletion are each
DETECTED by assess_integrity (hash vs manifest), never counted intact;
a missing manifest makes main() exit non-zero (it used to exit 0).
Run: python3 -m unittest discover -s tests -v
"""
import hashlib, io, json, os, random, sys, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "sb712"))
import radiation_simulation as rs  # noqa: E402


def make_root(tmp, n=4):
    trusted = Path(tmp) / "data" / "trusted"
    trusted.mkdir(parents=True)
    manifest = {}
    for i in range(n):
        p = trusted / ("f%d.bin" % i)
        p.write_bytes(os.urandom(256))
        manifest[p.name] = {"trusted_path": str(p), "hash": hashlib.sha256(p.read_bytes()).hexdigest()}
    (Path(tmp) / "data" / "manifest.json").write_text(json.dumps(manifest))
    return Path(tmp), trusted


class TestCorruptionDetected(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root, self.trusted = make_root(self.tmp.name)
        self.sim = rs.RadiationBurstSimulator(self.root)
        self.manifest = self.root / "data" / "manifest.json"

    def tearDown(self):
        self.tmp.cleanup()

    def assess(self):
        return self.sim.assess_integrity(self.manifest)

    def test_clean_baseline_all_intact(self):
        a = self.assess()
        self.assertEqual((a["files_intact"], a["files_corrupted"], a["files_missing"]), (4, 0, 0))

    def test_single_bit_flip_detected(self):
        random.seed(1)
        self.sim.corrupt_byte_flip(self.trusted / "f0.bin", flip_count=1)
        a = self.assess()
        self.assertEqual(a["files_corrupted"], 1)
        self.assertEqual(a["files_intact"], 3)

    def test_every_single_bit_position_detected(self):
        p = self.trusted / "f1.bin"
        orig = p.read_bytes()
        for idx in (0, 127, 255):
            for bit in range(8):
                d = bytearray(orig); d[idx] ^= 1 << bit; p.write_bytes(bytes(d))
                self.assertEqual(self.assess()["files_corrupted"], 1, (idx, bit))
        p.write_bytes(orig)
        self.assertEqual(self.assess()["files_corrupted"], 0)

    def test_truncation_and_partial_write_detected(self):
        p = self.trusted / "f2.bin"
        p.write_bytes(p.read_bytes()[:100])
        self.assertEqual(self.assess()["files_corrupted"], 1)
        p.write_bytes(b"")
        self.assertEqual(self.assess()["files_corrupted"], 1)

    def test_deletion_detected_as_missing(self):
        self.sim.delete_file(self.trusted / "f3.bin")
        a = self.assess()
        self.assertEqual(a["files_missing"], 1)
        self.assertLess(a["integrity_score"], 100)

    def test_corrupt_manifest_is_an_error_not_intact(self):
        self.manifest.write_text("{not json")
        a = self.assess()
        self.assertIn("error", a)
        self.assertEqual(a["files_intact"], 0)

    def test_main_exits_nonzero_without_manifest(self):
        with tempfile.TemporaryDirectory() as empty:
            os.environ["SB712_ROOT"] = empty
            try:
                with redirect_stdout(io.StringIO()) as out:
                    rc = rs.main()
            finally:
                del os.environ["SB712_ROOT"]
        self.assertEqual(rc, 2)
        self.assertNotIn("resurrection queued", out.getvalue())

    def test_main_exits_zero_when_assessments_succeed(self):
        os.environ["SB712_ROOT"] = str(self.root)
        try:
            with redirect_stdout(io.StringIO()):
                rc = rs.main()
        finally:
            del os.environ["SB712_ROOT"]
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
