---
title: Run your first App
description: Preview the Python code for a camera App that asks whether to keep or retake a photo.
---

A camera App can take a picture and ask you whether to keep it or try again. The SDK reads the camera. The Platform runtime sends the question to Studio and publishes the file with the run.

This walkthrough is a draft. It needs a full run on a compatible simulator before publication. The Base101 simulator profile declares the `base` camera. Use that name for the example below and declare `{capability: cameras}` in `capabilities.required` in `app.yaml`. Start from the [Ringfour App template](https://github.com/ringfour/ringfour-template). Give the App a unique `app_key`, set the target architecture to match your simulator, and put the example in `main.py`.

The template's greeting uses Python's standard library. The photo App needs Pillow, SDK 1.0.0, and the Platform runtime. In the release Dockerfile, install Pillow and the SDK dependencies, install the checksum-pinned SDK wheel from `sdk-wheel/`, and install the Platform runtime wheel from the target's `python-wheels/` directory. Allow both staged directories in `.dockerignore`. Follow the Platform's [App authoring guide](https://github.com/ringfour/ringfour-platform/blob/main/docs/apps-authoring.md) for the corresponding `toolchain` configuration.

```python
import os
from pathlib import Path

from PIL import Image
from ringfour import Robot
from ringfour_runtime import artifacts, interactions

with Robot(os.environ["RINGFOUR_AGENT_URL"]) as robot:
    while True:
        pixels = robot.cameras["base"].get_frame().image.copy()
        request = interactions.create(
            "Keep this camera capture or take another?",
            {"keep": "Keep photo", "retake": "Retake photo"},
        )
        decision = interactions.wait(request.request_id)
        if decision.outcome == "retake":
            continue
        if decision.outcome == "keep":
            photo = Path(os.environ["RINGFOUR_ARTIFACT_DIR"]) / "camera.png"
            Image.fromarray(pixels).save(photo)
            artifacts.publish_file(photo)
        break
```

1. Build and publish the App using the [CLI guide](https://ringfour.eu/docs/cli/build-and-publish/).
2. In Studio, select the publishing workspace. Open **Apps**, select the release, and install it on the simulator.
3. Select **Start on** followed by the robot name. Choose **Retake photo** for another capture or **Keep photo** to save the current one.
4. Open **Timeline** and select the run to locate the operator decision.
5. Open the run in **Logbook**. In **Artifacts**, look for `camera.png` after delivery completes.

Change the question in `main.py`, increment `release` in `app.yaml`, then build and publish again. Install that revision on the same simulated robot and look for the new question. Follow the [SDK camera example](https://ringfour.eu/docs/sdk/observations/) when you need to check the stream on its own.
