# MG400 Station Hub

One page for the MG400 cell: the robot (simulated or real), the slot picker, the live 3D twin, a
DobotStudio-style jog pad and the twin checks.

Hub käivitub alati simulatsioonis. Pärisroboti ühendus ootab ühist
MG400 lüüsi ja kohalikku luba. [Brauseri taasesitus](../sim/viewer/README.md)
võimaldab kaksikut vaadata ilma Hubita.

From the repository root, with the virtual environment from the [simulation setup](../sim/README.md#käivitamine):

```powershell
cd 3d-print/hub
../sim/.venv/Scripts/python.exe -m pip install -r requirements.txt
../sim/.venv/Scripts/python.exe hub.py
```

```sh
cd 3d-print/hub
../sim/.venv/bin/python -m pip install -r requirements.txt
../sim/.venv/bin/python hub.py
```

Open `http://127.0.0.1:8020`. The shared layout uses Windows serial port names (tool camera COM5,
pressure COM4). Keep the standalone Slot Picker and Hub from opening the same ports at the same time.

## Simulatsioon ja pärisrežiim

Simulatsioon kasutab `sim_robot.py` ja liigendi mudelit
`sim/mg400_kin.py`. Käivitamisel ja režiimivahetusel on Motion väljas.
Varasem `.mode` fail ei mõjuta käivitust. Ühise lüüsi adapterita ei saa
pärisrežiimi valida ega käske pärisrobotile saata. Testides kasutatakse
pärisrežiimi kontrolliks kohalikku võltsrobotit.

**One motion lock for the whole hub.** Every request that can move the arm (jog, picker drive, go above, move
glass, cycle, probe) is refused by the server until the **Motion** switch at the top of the Jog tab is on.
It stays on until it is switched off, the robot is switched or the hub restarts. A jog pressed while it is
off makes the switch blink. STOP / Esc always works.

**Layout.** Drag the bar between the 3D view and the panel to resize it (double-click resets, arrow keys
nudge, the arrow collapses the panel; the size is remembered in this browser). The view cube in the 3D corner
turns the view to a face (TOP, X±, Y± in robot axes); Fit and Tool are the two fixed views. Enable robot and
Clear error appear only when they are needed; messages pop up under the top bar.

After a dropped link, check the controller state, reconnect, enable the follower as needed and verify
the **Motion** switch before moving. The physical emergency stop remains the hardware stop.

## Tabs

- **Jog** — two pads like DobotStudio. Cartesian: X± / Y± and Z± / R±. Joint: J1± / J2± and J3± / J4±; a joint
  step is turned into a Cartesian target through the robot's joint model (R = J1 + J4) and checked against
  the joint limits before it is sent. Steps 0.2 / 1 / 5 / 10 or **Hold**: moves at the set speed while
  the key is held and brakes smoothly on release (the page renews it every 0.1 s; without a renewal for 0.35 s
  the arm brakes by itself). R alone turns with the controller's MoveJog(J4±), since the MG400 ignores a ServoP
  that changes only R. Keys: arrows X/Y, PgUp/PgDn Z, Q/E R, Esc = STOP. Pump suck / blow / off.
- **Picker** — the slot picker (Drive / Edit layout / Test, teach points, glass cycle, refit CSV) on whichever
  robot is selected. Hub version `static/picker.html` (same API as `lab2/slot-picker/index.html`, which still
  works on its own): status chips for robot, vacuum sensor and camera, and an **Events** log (moves, teach points,
  runs, saved rounds, errors; Copy for the devlog) instead of the status block; STOP, speed and camera live in the hub.
- **Tests** — the twin checks on the current `layout.json`: dry run (as the robot runs it and the planned
  full cycle), refit rounds 2-5, calibration error tolerance, scene audit, rebuild of the 3D scene, and
  the hub self-test. Each gets pass / warn / fail, a one-line summary and its full output.
- **Camera** — the XIAO tool camera stream.

The 3D stage follows the selected robot live (**Live arm**) or plays the planned cycle with the
dry-run verdict on the timeline (**Cycle replay**). Scene: `sim/viewer/data`; it is rebuilt by itself after
**Save layout** in the picker and when the hub starts with a layout newer than the scene. **Put glasses back**
shows only while a 3D glass is away from the input holder.
**Webcam** shows the table webcam on the post (Verbatim 49580 UHD, picked by name, any other camera from the
list) in the same area, 3840×2160 when the camera gives it. The browser opens the camera itself, so the
Windows Camera app or a video call must not hold it. **Save frame** stores a full-size JPEG in
`lab2/webcam-frames/` (git-ignored).

- **Glasses follow the pump** in Live arm: when the pump starts sucking with the cup on a glass (within 12 mm),
  the glass rides with the cup; on blow / off it stays where it was released. Picture only, the robot cannot
  see a glass.
- **Picker → Edit layout:** each holder is one block with its full name. Drag it, or click it and use the arrow
  keys / the arrow pad (Delete removes, Esc lets go). Drag over empty cells to add a holder. The workstation
  cell of the cycle moves with its holder when the layout is saved (the picker alone left it behind).

## Tests

```powershell
cd 3d-print/hub/tests
../../sim/.venv/Scripts/python.exe -m unittest -v test_hub test_real_robot test_workspace
```

```sh
cd 3d-print/hub/tests
../../sim/.venv/bin/python -m unittest -v test_hub test_real_robot test_workspace
```

`test_hub` covers simulation, joint jog, the local API and switching to a fake Real backend.
`test_real_robot` drives only `fake_mg400.py` on loopback. `test_workspace` tests the paper-frame
calibration and writes test files to a temporary directory. Its Smart Solutions integration case
needs the sibling clone under the name `smart-solutions-course`. Run the suites in an isolated
checkout with the physical robot and serial devices disconnected. The Hub tests can generate a
viewer scene and attempt to open the camera and pressure ports configured in the Lab 2 layout.


## Turvapiirid pärast 29.11.2026 muudatust

Hubi tavakäivitus on simulatsioon. Varem kirjeldatud pärisroboti
otseühendus ja vana `.mode` taastamine on peatatud kuni ühise lüüsi
ning kohaliku loa sidumiseni. Hoidmisel jäävad J1–J3 lukku kuni
ohutu ajapiiri stendikontrollini.

Picker avaneb Hubi aadressil `/picker`. Eraldiseisva skripti `--check`
kontrollib lahtrite paigutust. Kaamerapiltidele jääb varasem 20 000 000
baidi JPEG-piir. Muud JSON-päringud on piiratud 64 KiB-ga.

Three.js versiooni 0.160.0 moodulid pärinevad [npm-i ametlikust paketist](https://www.npmjs.com/package/three/v/0.160.0).
Arhiivi SHA-512 kontrolliti registri `dist.integrity` väärtusega ja
valitud failid kopeeriti muutmata kujul. [MIT-litsents](static/vendor/three/LICENSE).
