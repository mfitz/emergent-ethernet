# 3D Emergent Model of Ethernet

A 3D, animated simulation of CSMA/CD on a small Ethernet network, written in
VRML and JavaScript in 2000 as an MSc individual
software project, and now running again in a modern web browser.

**[Run the simulation in your browser](https://mfitz.github.io/emergent-ethernet/)**

## The story

The aim was to show emergent behaviour: complex, unpredictable behaviour
arising from several objects that each follow the same simple rules. Two PCs and
a server share one cable, and each has five messages to send.

While running it with binary exponential backoff, I saw one station repeatedly
win the network while the others waited ever longer. Nothing in the code told it
to do that. I later learned that this is a known phenomenon in real Ethernet,
called the **capture effect**.

My [original write-up from 2000](https://mfitz.github.io/emergent-ethernet/writeup/3dsim.html)
explains the Ethernet concepts, the assumptions behind the model and the
behaviour that emerged. Its instructions are for the browser plug-in of the
time, so for how to use the simulation today, read on.

## Using it

When the page loads, each of the three stations has five messages to send.
Collisions make a sound, but you may need to click the page once before it
plays.

1. Click a station with an amber light to make it transmit. Click a second one
   while the first is still transmitting to cause a collision.
2. To let the stations decide for themselves, click **OPTIONS** and set carrier
   sensing to *Automatic* (see [Options](#options)). You can do this at any
   time, without restarting: carrier sensing takes over from whatever state the
   simulation is in.
3. Reload the page to start again.

### Viewpoints

Right-click the 3D view, choose **Viewpoints** and pick one from the list:

- **Entry Level:** the view you start with
- **Behind the left terminator** and **Behind the right terminator:** looking
  along the cable
- **Ground Level**, **Directly above the network** and **Below the network**
- **Packet-cams:** *Orange1* (left PC), *Green1* and *Green2* (middle PC, one
  for each direction along the cable) and *Purple1* (server). Each rides along
  with its packet. Until the packet is on the move, the camera sits inside the
  hardware, so expect a close-up of grey casing.

You can also click the view and then press **Page Down** or **Page Up** to step
through the viewpoints, or **Home** to return to the first one (on a Mac laptop,
use **fn** with the down, up or left arrow).

### Moving around

Drag to rotate the view and scroll to zoom. If you lose sight of the network,
press **Home**. The right-click menu also offers other ways of moving, under
**Available Viewers**, and a full-screen mode.

## What you are looking at

| On screen | Meaning |
|---|---|
| Amber light | The station has a message and is waiting to send |
| Green light | The station is transmitting |
| Red number above a station | Seconds left in its backoff |
| Large number on a station | Messages it still has to send |
| Coloured spheres | Packets, one colour per station |
| Flashing red sphere | A collision |
| Scoreboard | Collisions, messages sent, attempts per packet and duration |

## Options

Click **OPTIONS** in the bottom left corner.

- **Carrier sensing**
  - *Manual* (default): click a waiting station to make it transmit.
  - *Automatic*: stations listen to the network and decide for themselves.
- **Simulation speed:** *Slow* (default) or *Fast*.
- **Backoff strategy**
  - *Binary Exponential* (default): wait a random time of up to 10 seconds
    after a first collision, then double it each time the same message collides
    again.
  - *Random*: pick a new random time of up to 10 seconds after every collision.
  - *Random Plus*: as Random, but the upper limit grows by 4 seconds with each
    further collision.

To look for the capture effect, choose *Automatic* with *Binary Exponential*.
Every run is different, so it may take a few.

## Running it locally

You need Python 3, a modern browser and an internet connection (the 3D viewer,
[X_ITE](https://create3000.github.io/x_ite/), is loaded from a CDN).

```
python3 serve.py
```

Then open <http://localhost:8001>. `serve.py` is a small local web server that
stops the browser from caching files, so edits show up on reload. Reload the page to
start a new run. You may need to click the page once before sound plays.

Keep the tab in the foreground. Browsers slow down hidden tabs, and at very low
frame rates, the packets jump along the cable and collisions are not counted
reliably.

## Repository layout

```
.
├── .github/workflows/ publishes the sim and write-up to GitHub Pages
├── src/               the simulation as it runs today
│   ├── index.html     loads the world in X_ITE
│   ├── vrml/          VRML models and scripts
│   └── sounds/        the collision sound
├── original/          the project as it was before the 2026 changes
├── serve.py           local web server for src/
├── LICENSE
└── README.md
```

| File in `src/vrml/` | Contents |
|---|---|
| `network.wrl` | The network, scoreboard totals and collision detection |
| `pc.wrl`, `server.wrl` | Station models and their CSMA/CD behaviour |
| `packet.wrl` | Packet movement and copying at junctions |
| `transceiver.wrl`, `terminator.wrl` | Network hardware |
| `statelights.wrl` | Status lights |
| `scoreboard.wrl` | Scoreboard |
| `controlpanel.wrl` | Options panel |

`original/` also holds my write-up from 2000 (`3dsim.html`) and its data
collection form (`testform.html`).

## Changes made in 2026

The original ran in the Cosmo Player browser plug-in. These changes made it work in X_ITE:

- **Loading:** named the PC and server prototypes explicitly in `network.wrl`,
  and redraw the stations in `index.html` once they have loaded.
- **Timers:** backoff and carrier sensing now check elapsed time, instead of
  resetting a timer's progress from a script.
- **Packet copies:** a copy now starts when the original reaches the box that
  owns it, rather than wherever the copy happens to be, and the test allows a
  tiny rounding difference. A copy that arrives now returns home and stops
  at once. Copies are also put home before they are switched on, and a stopped
  packet forgets any earlier collision.
- **Scoreboard:** running totals are held in a separate node, because the
  scripts can no longer read back the scoreboard's input-only fields.
- **Appearance:** smaller text, a solid options panel, a 3:2 view and an opening
  viewpoint set further back.
- **Sound:** removed the cheer that played after each successful transmission.
  It survives in `original/`.
- **Layout:** files moved into `src/`, with sound paths updated to match.

To see every change, compare the files in `src/vrml/` with those in `original/`.

## Licence

Released under the [MIT Licence](LICENSE).
