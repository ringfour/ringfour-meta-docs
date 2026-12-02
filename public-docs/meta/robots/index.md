---
title: Check a robot profile
description: Distinguish the interfaces a profile declares from the configurations verified on a real robot.
---

Ringfour Virtual at commit `5aa636a` mounts the [Base101 simulator profile](https://github.com/robocore-labs/base101/blob/1f1a4004ac7dfb2257b8ce7a6e40fa4a9a795ece/profiles/base101.yaml). That profile declares a camera named `base`, mobility, lidar, and IMU. It has no joint groups.

The profile loaded and the camera name appeared in sync and async SDK clients during a loopback check without ROS. Camera frames and navigation still need a live simulator check. Physical Base101 deployments use a separate profile with their own ROS topic mappings.

See [Validate a robot profile](https://ringfour.eu/docs/agent/validate-a-profile/) for the checks to run against the deployed ROS graph.

## XLeRobot

The [XLeRobot integration page](https://ringfour.eu/robots/xlerobot/) records acceptance of the App execution lifecycle in MuJoCo with ROS 2 Jazzy. That evidence applies to the tested simulator configuration. A pinned Ringfour profile is still needed to verify the mappings for this walkthrough. Physical hardware validation is pending.
