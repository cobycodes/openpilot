<p align="center">
  <img src="openpilot/selfdrive/assets/clempilot/logo.png" alt="Clementine, the clempilot logo" width="180">
</p>

<h1 align="center">clempilot</h1>

**clempilot is a personal fork of [sunnypilot](https://github.com/sunnypilot/sunnypilot).** It is a personal, non-commercial project to get a **2027 Kia Seltos** working, and to try out ideas along the way.

sunnypilot is itself a fork of comma.ai's [openpilot](https://github.com/commaai/openpilot). clempilot follows sunnypilot and picks up its updates over time.

This is not a sunnypilot release. It is not made, endorsed or supported by sunnypilot or comma.ai, so please don't ask them for help with it. **If you want sunnypilot for your own car, use [the official project](https://github.com/sunnypilot/sunnypilot) instead.**

Made by the owner of [IP Clem](https://ipclem.com).

> **You must pay attention and be ready to take over at all times.** This is experimental software, tested by one person on one car. Use it at your own risk.

## What is different from sunnypilot

* 2027 Kia Seltos support: steering, cruise buttons, turn signals and safety checks
* clempilot name, logo and loading screen

The car code is in [cobycodes/opendbc](https://github.com/cobycodes/opendbc). Everything else comes from sunnypilot and openpilot.

## 📊 User Data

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

## Thanks

Nearly all of this is the work of the [sunnypilot](https://github.com/sunnypilot/sunnypilot) and [openpilot](https://github.com/commaai/openpilot) contributors. If you find it useful, please [support sunnypilot](https://github.com/sponsors/sunnyhaibin).
