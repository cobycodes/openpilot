<p align="center">
  <img src="openpilot/selfdrive/assets/clempilot/logo.png" alt="Clementine, the clempilot logo" width="180">
</p>

<h1 align="center">clempilot</h1>

<p align="center">
  <b>A personal, downstream fork of <a href="https://github.com/sunnypilot/sunnypilot">sunnypilot</a> for the 2027 Kia Seltos</b>
</p>

## Overview

clempilot is a personal, non-commercial project that adds 2027 Kia Seltos support to [sunnypilot](https://github.com/sunnypilot/sunnypilot), a driver assistance system based on comma.ai's [openpilot](https://github.com/commaai/openpilot). It is maintained by one person, the owner of [IP Clem](https://ipclem.com), and tested on one car.

It is a **fork**, not a separate product. clempilot stays downstream of sunnypilot: updates are merged in from sunnypilot periodically, and only a small set of changes is kept on top.

> [!NOTE]
> clempilot is not an official sunnypilot release, and it is not affiliated with, endorsed by or supported by sunnypilot or comma.ai. Please don't contact them for help with this fork. To use sunnypilot in your own car, install [the official project](https://github.com/sunnypilot/sunnypilot).

> [!WARNING]
> This is experimental driver assistance software. It does not make a car self-driving. The driver must pay attention and be ready to take over at all times. Use it at your own risk.

## Changes from sunnypilot

| Area | Change |
|---|---|
| Vehicle support | 2027 Kia Seltos: steering, cruise buttons, turn signals and safety checks |
| Branding | clempilot name, logo and loading screen |
| Updater | Skips old component versions that are no longer available upstream |

Everything else comes from sunnypilot and openpilot. Release notes are in [CHANGELOG.md](CHANGELOG.md).

## Related repositories

| Repository | Role |
|---|---|
| [cobycodes/openpilot](https://github.com/cobycodes/openpilot) | This repository: the main clempilot software |
| [cobycodes/opendbc](https://github.com/cobycodes/opendbc) | Car support and safety code, including the 2027 Kia Seltos |
| [sunnypilot/sunnypilot](https://github.com/sunnypilot/sunnypilot) | Direct upstream of this fork |
| [commaai/openpilot](https://github.com/commaai/openpilot) | Original project that sunnypilot is based on |

## User data

By default, clempilot uploads the driving data to comma servers, the same as sunnypilot. You can also access your data through [comma connect](https://connect.comma.ai/).

clempilot is open source software. The user is free to disable data collection if they wish to do so.

clempilot logs the road-facing camera, CAN, GPS, IMU, magnetometer, thermal sensors, crashes, and operating system logs.
The driver-facing camera and microphone are only logged if you explicitly opt-in in settings.

By using this software, you understand that use of this software or its related services will generate certain types of user data, which may be logged and stored at the sole discretion of comma. By accepting this agreement, you grant an irrevocable, perpetual, worldwide right to comma for the use of this data.

If you turn on **sunnylink**, the device also connects to sunnypilot's servers. sunnylink is run by sunnypilot, not by this project.

## Licensing

**This project uses software from Haibin Wen and SUNNYPILOT LLC and is licensed under a custom license requiring permission for use.** See [LICENSE.md](LICENSE.md).

sunnypilot is released under the [MIT License](LICENSE). This repository includes original work as well as significant portions of code derived from [openpilot by comma.ai](https://github.com/commaai/openpilot), which is also released under the MIT license with additional disclaimers.

The original openpilot license notice, including comma.ai’s indemnification and alpha software disclaimer, is reproduced below as required:

> openpilot is released under the MIT license. Some parts of the software are released under other licenses as specified.
>
> Any user of this software shall indemnify and hold harmless Comma.ai, Inc. and its directors, officers, employees, agents, stockholders, affiliates, subcontractors and customers from and against all allegations, claims, actions, suits, demands, damages, liabilities, obligations, losses, settlements, judgments, costs and expenses (including without limitation attorneys’ fees and costs) which arise out of, relate to or result from any use of this software by user.
>
> **THIS IS ALPHA QUALITY SOFTWARE FOR RESEARCH PURPOSES ONLY. THIS IS NOT A PRODUCT.
> YOU ARE RESPONSIBLE FOR COMPLYING WITH LOCAL LAWS AND REGULATIONS.
> NO WARRANTY EXPRESSED OR IMPLIED.**

For full license terms, please see the [`LICENSE`](LICENSE) file.

## Acknowledgments

clempilot exists because of the work of the [sunnypilot](https://github.com/sunnypilot/sunnypilot) and [openpilot](https://github.com/commaai/openpilot) contributors, who wrote nearly all of this code. If you find it useful, please consider [supporting sunnypilot](https://github.com/sponsors/sunnyhaibin).
