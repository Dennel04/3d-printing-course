"""Hub self-test: the simulated MG400, the joint jog maths and the hub HTTP API (Simulation mode only,
nothing is sent to a real robot). Run: ../../sim/.venv/Scripts/python -m unittest -v test_hub"""
import base64
import json
import math
import socket
import sys
import threading
import time
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest.mock import Mock

HUB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HUB))
import hub  # noqa: E402
from sim_robot import SimRobot, Z_FLOOR  # noqa: E402
from real_robot import DobotMG400, RealRobot  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fake_mg400 import FakeMG400  # noqa: E402


def wait_idle(robot, timeout=10.0):
    t0 = time.time()
    while robot.call("/status")["target"] is not None:
        if time.time() - t0 > timeout:
            raise AssertionError("simulated arm did not arrive")
        time.sleep(0.02)


class SimRobotTest(unittest.TestCase):
    def setUp(self):
        self.r = SimRobot(pose=(300, 0, -50, 33), speed_ratio=100)

    def test_move_arrives(self):
        self.assertTrue(self.r.call("/move", {"x": 320, "y": 40, "z": -80, "r": 40})["ok"])
        wait_idle(self.r)
        self.assertEqual(self.r.call("/status")["pose"], [320, 40, -80, 40])

    def test_jog_adds_to_the_target(self):
        self.r.call("/jog", {"axis": "z", "delta": -5})
        self.r.call("/jog", {"axis": "z", "delta": -5})
        wait_idle(self.r)
        self.assertAlmostEqual(self.r.call("/status")["pose"][2], -60, places=3)

    def test_out_of_reach_is_refused(self):
        reply = self.r.call("/move", {"x": 600, "y": 0, "z": 0})
        self.assertFalse(reply["ok"])
        self.assertIn("out of reach", reply["error"])

    def test_z_floor_clamps(self):
        reply = self.r.call("/move", {"x": 330, "y": 0, "z": -400})
        if reply["ok"]:
            self.assertEqual(reply["clamped"]["z"], Z_FLOOR)

    def test_status_joints_match_pose(self):
        s = self.r.call("/status")
        x, y, z = hub.kin.forward(*s["joints"][:3])
        self.assertLess(math.dist((x, y, z), s["pose"][:3]), 0.01)
        self.assertAlmostEqual(s["joints"][0] + s["joints"][3], s["pose"][3], places=2)

    def test_disabled_robot_does_not_move(self):
        self.r.call("/disable")
        self.assertFalse(self.r.call("/move", {"x": 310, "y": 0, "z": -50})["ok"])

    def hold(self, axis, sign, secs):
        """Like the page's Hold key: /jog_hold every 100 ms, poses sampled every 50 ms."""
        poses, t0, renew = [], time.monotonic(), 0.0      # sampled slower than the 20 ms sim tick
        while time.monotonic() - t0 < secs:
            if time.monotonic() >= renew:
                self.assertTrue(self.r.call("/jog_hold", {"axis": axis, "dir": sign})["ok"])
                renew = time.monotonic() + 0.1
            poses.append(self.r.call("/status")["pose"])
            time.sleep(0.05)
        return poses

    def test_held_jog_moves_without_stopping_between_calls(self):
        self.r.speed_ratio = 10                               # 30 mm/s, 0.5 s ramp
        poses = self.hold("x", 1, 1.5)
        steps = [b[0] - a[0] for a, b in zip(poses, poses[1:])]
        cruise = steps[len(steps) // 2:]
        self.assertGreater(min(cruise), 0)                    # never stands still while held
        self.assertLess(max(cruise) / (sum(cruise) / len(cruise)), 2.5)   # no surges between calls
        x = poses[-1][0]
        self.assertTrue(self.r.call("/jog_hold", {"dir": 0})["ok"])
        wait_idle(self.r)
        braked = self.r.call("/status")["pose"][0] - x
        self.assertLess(braked, 30 * 30 / (2 * 60) + 2)       # braking distance v^2/2a, no lead run-on

    def test_held_jog_brakes_when_the_page_goes_quiet(self):
        self.hold("y", 1, 0.5)
        wait_idle(self.r, timeout=3)                          # no renewal: stops by itself

    def test_held_jog_stops_at_the_floor(self):
        self.r.speed_ratio = 100
        self.r.pose = [330.0, 0.0, Z_FLOOR + 5, 33.0]
        self.hold("z", -1, 0.8)
        self.r.call("/jog_hold", {"dir": 0})
        wait_idle(self.r)
        self.assertAlmostEqual(self.r.call("/status")["pose"][2], Z_FLOOR, places=3)

    def test_pump(self):
        self.assertTrue(self.r.call("/pump", {"mode": "suck"})["ok"])
        self.assertEqual(self.r.call("/status")["pump_mode"], "suck")
        self.assertFalse(self.r.call("/pump", {"mode": "vent"})["ok"])


class JointJogTest(unittest.TestCase):
    status = {"pose": [300.0, 0.0, -50.0, 33.0]}

    def test_j1_turns_about_the_base(self):
        t = hub.joint_target(self.status, "j1", 5)
        self.assertAlmostEqual(math.hypot(t["x"], t["y"]), 300, places=2)
        self.assertAlmostEqual(math.degrees(math.atan2(t["y"], t["x"])), 5, places=2)
        self.assertAlmostEqual(t["r"], 38, places=2)      # R = J1 + J4, J4 kept

    def test_j4_turns_only_r(self):
        t = hub.joint_target(self.status, "j4", -3)
        self.assertAlmostEqual(t["x"], 300, places=2)
        self.assertAlmostEqual(t["r"], 30, places=2)

    def test_j2_changes_reach_not_angle(self):
        t = hub.joint_target(self.status, "j2", 2)
        self.assertGreater(math.hypot(t["x"], t["y"]), 300)
        self.assertAlmostEqual(t["y"], 0, places=2)

    def test_limit_is_refused(self):
        with self.assertRaises(ValueError):
            hub.joint_target(self.status, "j3", 200)


class GlassTrackingTest(unittest.TestCase):
    """The 3D view picks a glass up when the pump sucks on it and leaves it where the pump stops."""

    @classmethod
    def setUpClass(cls):
        cls.live = hub.LivePose()
        t0 = time.time()
        while cls.live.twin is None and cls.live.error is None and time.time() - t0 < 120:
            time.sleep(0.2)
        if cls.live.twin is None:
            raise unittest.SkipTest(f"twin not loaded: {cls.live.error}")

    def pose_over(self, gx, gy, gz):
        tw = self.live._twin_mod
        ox, oy = tw.cup_offset(tw.TOOL_R)
        return gx - ox, gy - oy, self.live.twin.robot_z_for_tip(gz + 1.0)

    def test_pick_carry_place(self):
        live = self.live
        live.glasses = {"glass 1": [300.0, 40.0, 10.0], "glass 2": [300.0, -40.0, 10.0]}
        live.carried = None
        x, y, z = self.pose_over(300.0, 40.0, 10.0)
        live.poses(x, y, z + 30, 33, pump="suck")          # sucking in the air picks nothing
        self.assertIsNone(live.carried)
        live.poses(x, y, z, 33, pump="suck")
        self.assertEqual(live.carried, "glass 1")
        live.poses(x + 20, y, z + 50, 33, pump="suck")
        self.assertAlmostEqual(live.glasses["glass 1"][0], 320.0, places=1)
        live.poses(x + 20, y, z + 50, 33, pump="blow")
        self.assertIsNone(live.carried)
        live.poses(x, y, z + 50, 33, pump="off")
        self.assertAlmostEqual(live.glasses["glass 1"][0], 320.0, places=1)   # stays where it was released
        self.assertEqual(live.glasses["glass 2"], [300.0, -40.0, 10.0])


class WorkstationCellTest(unittest.TestCase):
    """A moved workstation holder takes its chosen cell along (the real cycle goes to that cell)."""
    L, N = "ABCDEFG", [5, 4, 3, 2, 1, -1, -2, -3, -4, -5]

    def layout(self, cells, ws_cell):
        return {"holders": [{"name": "WS", "cells": cells}], "cycle": {"roles": {"workstation": "WS"}, "workstation_cell": ws_cell}}

    def follow(self, lay, before):
        saved = []
        new = hub.follow_workstation_cell(lay, before, saved.append, self.L, self.N)
        return new, saved

    def test_cell_moves_with_the_holder(self):
        lay = self.layout(["C+4", "C+5", "B+4", "B+5"], "C+1")
        new, saved = self.follow(lay, {"WS": ["C-1", "C+1", "B-1", "B+1"]})
        self.assertEqual(new, "C+5")                       # C+1 was the column next to the robot's X axis: shift 4 left
        self.assertEqual(lay["cycle"]["workstation_cell"], "C+5")
        self.assertEqual(len(saved), 1)

    def test_cell_inside_the_holder_is_left_alone(self):
        lay = self.layout(["C-1", "C+1", "B-1", "B+1"], "C+1")
        new, saved = self.follow(lay, {"WS": ["C-1", "C+1", "B-1", "B+1"]})
        self.assertIsNone(new)
        self.assertEqual(lay["cycle"]["workstation_cell"], "C+1")
        self.assertEqual(saved, [])

    def test_reshaped_holder_falls_back_to_its_first_cell(self):
        lay = self.layout(["D+2", "D+3"], "C+1")
        self.follow(lay, {"WS": ["C-1", "C+1", "B-1", "B+1"]})
        self.assertIsNone(lay["cycle"]["workstation_cell"])  # cycle.py then uses cells[0]


class SceneStaleTest(unittest.TestCase):
    def test_older_scene_is_stale(self):
        import os
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            lab, data = Path(d) / "lab", Path(d) / "data"
            (lab / "slot-picker").mkdir(parents=True)
            data.mkdir()
            layout, scene = lab / "slot-picker" / "layout.json", data / "scene.glb"
            old = hub.VIEWER_DATA
            hub.VIEWER_DATA = data
            try:
                layout.write_text("{}")
                self.assertTrue(hub.scene_stale(lab))          # no scene yet
                scene.write_bytes(b"glb")
                os.utime(layout, (1, 1))
                self.assertFalse(hub.scene_stale(lab))
                os.utime(layout, None)
                os.utime(scene, (1, 1))
                self.assertTrue(hub.scene_stale(lab))          # layout saved after the last rebuild
            finally:
                hub.VIEWER_DATA = old


class RealStartupPolicyTest(unittest.TestCase):
    def test_restart_is_simulated_and_requires_a_local_gate(self):
        real = Mock()
        robots = hub.Robots(real, SimRobot())
        self.assertEqual(robots.mode, "sim")
        with self.assertRaisesRegex(ValueError, "local approval"):
            robots.select_mode("real")
        real.call.assert_not_called()


class HubApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        cls.port = s.getsockname()[1]
        s.close()
        # Real = a fake MG400 on localhost: the tests switch to Real and must never reach the lab arm
        cls.fake = FakeMG400()
        real = RealRobot(driver_factory=DobotMG400, ip="127.0.0.1", command_timeout=0.5, ports=cls.fake.ports,
                         settings_port=cls.fake.settings_port)
        cls.approvals = set()
        def confirm(proof):
            if not isinstance(proof, str) or proof not in cls.approvals:
                return False
            cls.approvals.remove(proof)
            return True
        handler, cls.robots = hub.build(hub.HERE.parent / "lab2", cls.port, real=real, confirm_real=confirm)
        cls.server = ThreadingHTTPServer(("127.0.0.1", cls.port), handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.robots.sim.speed_ratio = 30

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.robots.real.call("/disconnect")
        cls.fake.close()

    def approve_real(self):
        self.approvals.add("synthetic-local-approval")
        return self.req("/hub/mode", {"mode": "real", "local_approval": "synthetic-local-approval"})

    def req(self, path, body=None):
        r = urllib.request.Request(f"http://127.0.0.1:{self.port}{path}",
                                   data=None if body is None else json.dumps(body).encode(),
                                   headers={"Content-Type": "application/json"})
        try:
            return json.load(urllib.request.urlopen(r, timeout=10))
        except urllib.error.HTTPError as e:
            return json.load(e)

    def test_page_and_picker_load(self):
        for path in ("/", "/picker"):
            body = urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=10).read()
            self.assertIn(b"<html", body.lower()[:400])

    def test_picker_page_is_the_hub_version(self):
        body = urllib.request.urlopen(f"http://127.0.0.1:{self.port}/picker", timeout=10).read().decode()
        self.assertIn('id="log"', body)          # event log instead of the old status block
        self.assertNotIn('id="status"', body)

    def test_state_starts_in_simulation(self):
        s = self.req("/hub/state")
        self.assertEqual(s["mode"], "sim")
        self.assertTrue(s["robot"]["simulation"])
        self.assertEqual(len(s["robot"]["joints"]), 4)

    def test_motion_is_locked_until_armed(self):
        self.req("/hub/arm", {"armed": False})
        r = self.req("/hub/jog", {"space": "cart", "axis": "z", "delta": -1})
        self.assertFalse(r["ok"])
        self.assertIn("Motion is off", r["error"])
        self.assertFalse(self.req("/api/goto", {"cell": "D+2", "hover_z": -110})["ok"])
        self.assertTrue(self.req("/hub/arm", {"armed": True})["armed"])
        self.assertTrue(self.req("/hub/state")["motion"]["armed"])

    def test_mode_switch_locks_motion(self):
        self.req("/hub/arm", {"armed": True})
        self.assertTrue(self.approve_real()["ok"])
        self.req("/hub/mode", {"mode": "sim"})
        self.assertFalse(self.req("/hub/state")["motion"]["armed"])

    def test_cartesian_and_joint_jog(self):
        self.req("/hub/arm", {"armed": True})
        z0 = self.req("/hub/state")["robot"]["pose"][2]
        self.assertTrue(self.req("/hub/jog", {"space": "cart", "axis": "z", "delta": -2})["ok"])
        wait_idle(self.robots.sim)
        self.assertAlmostEqual(self.req("/hub/state")["robot"]["pose"][2], z0 - 2, places=2)
        self.assertTrue(self.req("/hub/jog", {"space": "joint", "axis": "j1", "delta": 3})["ok"])
        wait_idle(self.robots.sim)

    def test_held_jog_over_http(self):
        self.req("/hub/arm", {"armed": False})
        self.assertFalse(self.req("/hub/jog_hold", {"space": "cart", "axis": "z", "dir": -1})["ok"])
        self.assertTrue(self.req("/hub/jog_hold", {"dir": 0})["ok"])          # release always passes
        self.req("/hub/arm", {"armed": True})
        for space, axis in (("cart", "z"), ("joint", "j1"), ("joint", "j4")):
            p0 = self.req("/hub/state")["robot"]["pose"]
            for _ in range(5):
                self.assertTrue(self.req("/hub/jog_hold", {"space": space, "axis": axis, "dir": 1})["ok"])
                time.sleep(0.1)
            self.assertTrue(self.req("/hub/jog_hold", {"dir": 0})["ok"])
            wait_idle(self.robots.sim)
            self.assertNotEqual(self.req("/hub/state")["robot"]["pose"], p0, f"{space} {axis} did not move")
        self.assertFalse(self.req("/hub/jog_hold", {"space": "joint", "axis": "j9", "dir": 1})["ok"])

    def test_jog_rejects_big_steps_and_bad_axes(self):
        self.req("/hub/arm", {"armed": True})
        self.assertFalse(self.req("/hub/jog", {"space": "cart", "axis": "z", "delta": -50})["ok"])
        self.assertFalse(self.req("/hub/jog", {"space": "joint", "axis": "j9", "delta": 1})["ok"])

    def test_slot_picker_api_runs_on_the_simulation(self):
        lay = self.req("/api/layout")
        self.assertIn("cells", lay)
        st = self.req("/api/state")
        self.assertEqual(st["robot"]["mode_name"], "ENABLED")

    def test_mode_switch(self):
        self.assertFalse(self.req("/hub/mode", {"mode": "real"})["ok"])
        self.assertTrue(self.approve_real()["ok"])
        self.assertEqual(self.req("/hub/state")["mode"], "real")
        self.assertTrue(self.req("/hub/mode", {"mode": "sim"})["ok"])
        self.assertFalse(self.req("/hub/mode", {"mode": "both"})["ok"])
        self.assertFalse(self.req("/hub/mode", {
            "mode": "real", "local_approval": "synthetic-local-approval",
        })["ok"])

    def test_real_joint_hold_is_refused(self):
        self.assertTrue(self.approve_real()["ok"])
        try:
            self.assertTrue(self.req("/hub/arm", {"armed": True})["ok"])
            for axis in ("j1", "j2", "j3"):
                reply = self.req("/hub/jog_hold", {"space": "joint", "axis": axis, "dir": 1})
                self.assertFalse(reply["ok"])
                self.assertIn("blocked", reply["error"])
        finally:
            self.req("/hub/mode", {"mode": "sim"})

    def test_malformed_and_oversize_json_are_rejected(self):
        for route in ("/hub/arm", "/api/goto"):
            for body, status in ((b"[]", 400), (b"{", 400), (b'{"x":1e999}', 400),
                                 (b" " * 65537, 413)):
                request = urllib.request.Request(
                    f"http://127.0.0.1:{self.port}{route}",
                    data=body, headers={"Content-Type": "application/json"},
                )
                with self.assertRaises(urllib.error.HTTPError) as error:
                    urllib.request.urlopen(request, timeout=5)
                self.assertEqual(error.exception.code, status)

    def test_three_modules_are_served_locally(self):
        base = f"http://127.0.0.1:{self.port}"
        page = urllib.request.urlopen(base + "/", timeout=5).read()
        self.assertNotIn(b"cdn.jsdelivr.net", page)
        for suffix in ("build/three.module.min.js", "examples/jsm/controls/OrbitControls.js",
                       "examples/jsm/loaders/GLTFLoader.js", "examples/jsm/environments/RoomEnvironment.js",
                       "examples/jsm/utils/BufferGeometryUtils.js", "LICENSE"):
            with urllib.request.urlopen(base + "/static/vendor/three/" + suffix, timeout=5) as reply:
                self.assertGreater(len(reply.read()), 100)

    def test_webcam_frame_is_saved(self):
        def post(body):
            return self.req("/hub/webcam/frame", {"jpeg": base64.b64encode(body).decode()})
        self.assertFalse(post(b"not a picture")["ok"])
        jpeg = b"\xff\xd8\xff\xe0" + b"x" * (5 * 1024 * 1024)
        reply = post(jpeg)
        self.assertTrue(reply["ok"])
        saved = hub.HERE.parent / "lab2" / "webcam-frames" / reply["name"]
        self.addCleanup(saved.unlink, missing_ok=True)
        self.assertEqual(saved.stat().st_size, len(jpeg))

    def test_webcam_json_cannot_exceed_encoded_jpeg_limit(self):
        limit = 4 * ((hub.WEBCAM_MAX_BYTES + 2) // 3) + 1024
        request = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/hub/webcam/frame",
            data=b"{}", headers={"Content-Type": "application/json", "Content-Length": str(limit + 1)},
        )
        with self.assertRaises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(request, timeout=5)
        self.assertEqual(error.exception.code, 413)

    def test_foreign_origin_is_refused(self):
        r = urllib.request.Request(f"http://127.0.0.1:{self.port}/hub/mode", data=b'{"mode":"real"}',
                                   headers={"Content-Type": "application/json", "Origin": "http://evil.example"})
        with self.assertRaises(urllib.error.HTTPError) as e:
            urllib.request.urlopen(r, timeout=5)
        self.assertEqual(e.exception.code, 403)


if __name__ == "__main__":
    unittest.main()
